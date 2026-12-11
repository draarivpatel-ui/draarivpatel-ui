import unittest
from datetime import date, timedelta
from xml.etree import ElementTree

from unittest import mock

import profile_stats
from profile_stats import ADVISORY_URL, Stats, StatsError, build_svg, streak_metrics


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

    def test_advisory_urls_must_be_real_advisory_links(self):
        self.assertTrue(ADVISORY_URL.match("https://github.com/goreleaser/goreleaser/security/advisories/GHSA-9r5f-rcwj-xjr9"))
        self.assertFalse(ADVISORY_URL.match("not-a-url"))
        self.assertFalse(ADVISORY_URL.match("https://github.com/o/r/security/advisories/GHSA-0000-0000-0000"))


if __name__ == "__main__":
    unittest.main()
