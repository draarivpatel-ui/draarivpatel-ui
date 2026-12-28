import unittest
from datetime import date, timedelta
from xml.etree import ElementTree

from unittest import mock

import profile_stats
from profile_stats import Stats, StatsError, build_svg, streak_metrics


class ProfileStatsTest(unittest.TestCase):
    def test_streaks_ignore_today_if_empty_but_not_earlier_zeroes(self):
        today = date(2026, 1, 10)
        counts = [1, 12, 1, 0, 2, 3, 0]
        days = {today - timedelta(days=6 - i): count for i, count in enumerate(counts)}
        self.assertEqual(streak_metrics(days, today), (2, 3, 12))

        days[today] = 4
        self.assertEqual(streak_metrics(days, today), (3, 3, 12))
        days[today - timedelta(days=1)] = 0
        self.assertEqual(streak_metrics(days, today), (1, 3, 12))

    def test_missing_days_do_not_connect_streaks(self):
        today = date(2026, 1, 10)
        days = {today - timedelta(days=2): 5, today: 1, today + timedelta(days=1): 100}
        self.assertEqual(streak_metrics(days, today), (1, 1, 5))
        self.assertEqual(streak_metrics({}, today), (0, 0, 0))

    def test_cards_escape_text_and_render_all_tile_values(self):
        stats = Stats(4321, 58, 19, 7, 12, 15, 96)
        title = 'Stats & <notes> "today"'
        namespace = "{http://www.w3.org/2000/svg}"
        for theme in ("light", "dark"):
            with self.subTest(theme=theme):
                svg = build_svg(stats, theme, title)
                self.assertIn("Stats &amp; &lt;notes&gt; &quot;today&quot;", svg)
                card = ElementTree.fromstring(svg)
                self.assertEqual(card.findtext(f"{namespace}title"), title)
                labels = {node.text for node in card.iter(f"{namespace}text")}
                self.assertTrue({"4,321", "58", "into 19 projects", "7", "12", "96"} <= labels)

    def test_calendar_with_a_missing_day_is_rejected(self):
        start = date(2025, 12, 1)
        rows = [{"date": (start + timedelta(days=i)).isoformat(), "contributionCount": 1} for i in range(370) if i != 200]
        result = {"data": {"user": {"contributionsCollection": {"contributionCalendar": {
            "totalContributions": len(rows), "weeks": [{"contributionDays": rows}]}}}}}
        response_date = "Sat, 05 Dec 2026 12:00:00 GMT"
        with mock.patch.object(profile_stats, "github_json", return_value=(result, response_date)):
            with self.assertRaises(StatsError):
                profile_stats.contribution_metrics("token")

    def calendar(self, counts, end):
        start = end - timedelta(days=len(counts) - 1)
        rows = [{"date": (start + timedelta(days=i)).isoformat(), "contributionCount": c} for i, c in enumerate(counts)]
        return {"data": {"user": {"contributionsCollection": {"contributionCalendar": {
            "totalContributions": sum(counts), "weeks": [{"contributionDays": rows}]}}}}}

    def metrics(self, result):
        with mock.patch.object(profile_stats, "github_json", return_value=(result, "Sat, 05 Dec 2026 12:00:00 GMT")):
            return profile_stats.contribution_metrics("token")

    def test_future_days_are_rejected_or_left_out(self):
        today = date(2026, 12, 5)
        with self.assertRaises(StatsError):
            self.metrics(self.calendar([1] * 365 + [7], today + timedelta(days=1)))
        with self.assertRaises(StatsError):
            self.metrics(self.calendar([1] * 364 + [0], today + timedelta(days=1)))
        self.assertEqual(self.metrics(self.calendar([1] * 365 + [0], today + timedelta(days=1)))[0], 365)

    def collect(self, advisories):
        with mock.patch.object(profile_stats, "contribution_metrics", return_value=(10, 1, 2, 3)), \
                mock.patch.object(profile_stats, "pull_request_metrics", return_value=(4, 2)), \
                mock.patch.object(profile_stats.Path, "read_text", return_value=profile_stats.json.dumps(advisories)):
            return profile_stats.collect_stats("token")

    def test_advisories_are_exact_links_counted_once_by_id(self):
        good = "https://github.com/goreleaser/goreleaser/security/advisories/GHSA-9r5f-rcwj-xjr9"
        self.assertEqual(self.collect([good]).advisories, 1)
        bad_lists = [
            [],
            ["not-a-url"],
            ["https://github.com/o/r/security/advisories/GHSA-0000-0000-0000"],
            [good, good.replace("goreleaser/goreleaser", "GoReleaser/goreleaser")],
            [good, good.upper().replace("HTTPS://GITHUB.COM", "https://github.com")],
            ["https://github.com/o/r?x=/security/advisories/GHSA-9r5f-rcwj-xjr9"],
            ["https://github.com/o/./security/advisories/GHSA-9r5f-rcwj-xjr9"],
            ["https://github.com/o/../security/advisories/GHSA-9r5f-rcwj-xjr9"],
            [good + "\n"],
        ]
        for advisories in bad_lists:
            with self.subTest(advisories=advisories), self.assertRaises(StatsError):
                self.collect(advisories)

    def test_failed_second_write_keeps_both_cards_and_modes(self):
        import os, tempfile
        from pathlib import Path as RealPath
        with tempfile.TemporaryDirectory() as root:
            cards = RealPath(root) / "assets/stats"
            cards.mkdir(parents=True)
            for theme in profile_stats.PALETTES:
                (cards / f"overview-{theme}.svg").write_text("old")
                os.chmod(cards / f"overview-{theme}.svg", 0o644)
            stats = Stats(1, 2, 3, 4, 5, 6, 7)
            real_fdopen = os.fdopen
            calls = []
            class FailingWrite:
                def __init__(self, handle):
                    self.handle = handle
                def __enter__(self):
                    return self
                def __exit__(self, *exc):
                    self.handle.close()
                def write(self, data):
                    raise OSError("disk full")
            def failing_fdopen(*args, **kwargs):
                handle = real_fdopen(*args, **kwargs)
                calls.append(1)
                return FailingWrite(handle) if len(calls) == 2 else handle
            with mock.patch.object(profile_stats, "ROOT", RealPath(root)):
                with mock.patch.object(profile_stats.os, "fdopen", failing_fdopen), self.assertRaises(OSError):
                    profile_stats.write_cards(stats)
                for theme in profile_stats.PALETTES:
                    self.assertEqual((cards / f"overview-{theme}.svg").read_text(), "old")
                self.assertEqual(sorted(p.name for p in cards.iterdir()), ["overview-dark.svg", "overview-light.svg"])
                profile_stats.write_cards(stats)
                for theme in profile_stats.PALETTES:
                    target = cards / f"overview-{theme}.svg"
                    self.assertIn("<svg", target.read_text())
                    self.assertEqual(target.stat().st_mode & 0o777, 0o644)

if __name__ == "__main__":
    unittest.main()
