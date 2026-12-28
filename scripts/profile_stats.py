"""Generate the GitHub profile cards from the contribution calendar and PR search."""

import json
import os
import re
import sys
import tempfile
from dataclasses import asdict, dataclass
from datetime import date, timedelta
from email.utils import parsedate_to_datetime
from html import escape
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
USER = "draarivpatel-ui"
API = "https://api.github.com"
ONE_DAY = timedelta(days=1)
PAGE_SIZE = 100
SEARCH_LIMIT = 1000
MIN_CALENDAR_DAYS = 365
ADVISORY_URL = re.compile(r"https://github\.com/[A-Za-z0-9-]+/(?!\.\.?/)[A-Za-z0-9_.-]+/security/advisories/(GHSA(?:-[23456789cfghjmpqrvwx]{4}){3})")

CALENDAR_QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
    }
  }
}
"""

PALETTES = {
    # Surface, first tile, border, number, label, detail, first number.
    "light": ("#ffffff", "#edf8f1", "#d0d7de", "#1f2328", "#1f2328", "#4d5967", "#11683e"),
    "dark": ("#0d1117", "#12251c", "#30363d", "#f0f6fc", "#f0f6fc", "#a0adba", "#78d6a0"),
}


class StatsError(Exception):
    """A failed request or incomplete data that should leave the cards alone."""


@dataclass(frozen=True)
class Stats:
    contributions: int
    merged_prs: int
    projects: int
    advisories: int
    current_streak: int
    longest_streak: int
    busiest_day: int


def github_json(token, endpoint, *, params=None, payload=None):
    query = f"?{urlencode(params)}" if params else ""
    request = Request(
        f"{API}{endpoint}{query}",
        data=json.dumps(payload).encode("utf-8") if payload is not None else None,
        headers={
            "Accept": "application/vnd.github+json",
            "Content-Type": "application/json",
        },
    )
    request.add_unredirected_header("Authorization", f"Bearer {token}")
    try:
        with urlopen(request, timeout=20) as response:
            return json.load(response), response.headers.get("Date")
    except HTTPError as error:
        raise StatsError(f"GitHub returned HTTP {error.code} for {endpoint}") from None
    except (OSError, ValueError):
        raise StatsError(f"Could not read the GitHub response for {endpoint}") from None


def streak_metrics(days, today):
    """Return the current streak, longest streak, and highest daily count."""
    current = longest = running = busiest = 0
    previous = None
    for day, count in sorted(days.items()):
        if day > today:
            break
        if previous is not None and day - previous != ONE_DAY:
            running = 0
        running = running + 1 if count else 0
        longest = max(longest, running)
        busiest = max(busiest, count)
        # Today's zero does not undo the streak ending yesterday.
        if day == today - ONE_DAY or (day == today and count):
            current = running
        previous = day
    return current, longest, busiest


def contribution_metrics(token):
    result, response_date = github_json(
        token, "/graphql", payload={"query": CALENDAR_QUERY, "variables": {"login": USER}}
    )
    if result.get("errors"):
        raise StatsError("GitHub GraphQL could not return the contribution calendar")

    calendar = result["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    days = {}
    for week in calendar["weeks"]:
        for row in week["contributionDays"]:
            day = date.fromisoformat(row["date"])
            count = row["contributionCount"]
            if day in days or type(count) is not int or count < 0:
                raise StatsError("GitHub returned an invalid contribution calendar day")
            days[day] = count
    total = calendar["totalContributions"]
    if not days or type(total) is not int or sum(days.values()) != total:
        raise StatsError("GitHub's daily contributions do not match its calendar total")

    today = parsedate_to_datetime(response_date).date()
    if any(count for day, count in days.items() if day > today):
        raise StatsError("GitHub returned contributions dated after today")
    # Only days up to today count for coverage, totals, streaks and the busiest day.
    days = {day: count for day, count in days.items() if day <= today}
    if not days:
        raise StatsError("GitHub returned a contribution calendar with missing days")
    first, last = min(days), max(days)
    if (last - first).days + 1 != len(days) or len(days) < MIN_CALENDAR_DAYS:
        raise StatsError("GitHub returned a contribution calendar with missing days")
    if last < today - ONE_DAY:
        raise StatsError("GitHub's contribution calendar does not reach today")
    current, longest, busiest = streak_metrics(days, today)
    return sum(days.values()), current, longest, busiest


def pull_request_metrics(token):
    search = f"author:{USER} type:pr is:merged is:public -user:{USER}"
    seen = set()
    projects = set()
    total = None
    for number in range(1, SEARCH_LIMIT // PAGE_SIZE + 1):
        page, _ = github_json(
            token, "/search/issues",
            params={"q": search, "per_page": PAGE_SIZE, "page": number, "sort": "created", "order": "asc"},
        )
        count = page["total_count"]
        if page["incomplete_results"] is not False or type(count) is not int or count < 0:
            raise StatsError("GitHub returned an incomplete pull request search")
        if count > SEARCH_LIMIT:
            raise StatsError("The pull request search exceeds GitHub's 1,000-result limit")
        if total is not None and total != count:
            raise StatsError("The pull request count changed during pagination")
        total = count
        if len(page["items"]) != min(PAGE_SIZE, total - len(seen)):
            raise StatsError("GitHub returned a short or inconsistent pull request page")
        for pull in page["items"]:
            if pull["id"] in seen:
                raise StatsError("GitHub repeated a pull request during pagination")
            seen.add(pull["id"])
            projects.add(pull["repository_url"].casefold())
        if len(seen) == total:
            return total, len(projects)
    raise StatsError("GitHub did not return all matching pull requests")


def collect_stats(token):
    contributions, current, longest, busiest = contribution_metrics(token)
    merged_prs, projects = pull_request_metrics(token)
    advisories = json.loads((ROOT / "data/advisories.json").read_text(encoding="utf-8"))
    return Stats(contributions, merged_prs, projects, count_advisories(advisories), current, longest, busiest)


def count_advisories(advisories):
    if not isinstance(advisories, list) or not advisories:
        raise StatsError("The advisory list must contain unique published advisory URLs")
    ids = set()
    for url in advisories:
        match = ADVISORY_URL.fullmatch(url) if isinstance(url, str) else None
        if match is None or match.group(1).casefold() in ids:
            raise StatsError("The advisory list must contain unique published advisory URLs")
        ids.add(match.group(1).casefold())
    return len(ids)


def build_svg(stats, theme, title="GitHub stats"):
    surface, tint, border, ink, label, detail, accent = PALETTES[theme]
    project_word = "project" if stats.projects == 1 else "projects"
    day_word = "day" if stats.current_streak == 1 else "days"
    tiles = (
        (stats.contributions, "Contributions", "past year"),
        (stats.merged_prs, "Merged PRs", f"into {stats.projects:,} {project_word}"),
        (stats.advisories, "Advisories", "published"),
        (stats.current_streak, "Current streak", day_word),
        (stats.busiest_day, "Busiest day", "contributions"),
    )
    description = (
        f"{stats.contributions:,} contributions in the past year. "
        f"{stats.merged_prs:,} merged pull requests into {stats.projects:,} {project_word} owned by others. "
        f"{stats.advisories:,} published security advisories. "
        f"Current streak of {stats.current_streak:,} {day_word}. "
        f"Busiest day with {stats.busiest_day:,} contributions."
    )
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="820" height="192" viewBox="0 0 820 192"',
        '     role="img" aria-labelledby="title" aria-describedby="description">',
        f'  <title id="title">{escape(title)}</title>',
        f'  <desc id="description">{escape(description)}</desc>',
        f'  <rect x=".5" y=".5" width="819" height="191" rx="12" fill="{surface}" stroke="{border}"/>',
        f'  <path d="M12 1H164V191H12A11 11 0 0 1 1 180V12A11 11 0 0 1 12 1Z" fill="{tint}"/>',
        f'  <path d="M164 24v144m164-144v144m164-144v144m164-144v144" stroke="{border}"/>',
        '  <g font-family="-apple-system, BlinkMacSystemFont, Segoe UI, Helvetica, Arial, sans-serif">',
    ]
    for index, (value, heading, caption) in enumerate(tiles):
        x = 18 + 164 * index
        number = f"{value:,}"
        size = min(48, 252 // len(number))
        color = accent if index == 0 else ink
        parts.extend([
            f'    <text x="{x}" y="86" fill="{color}" font-size="{size}" font-weight="700">{escape(number)}</text>',
            f'    <text x="{x}" y="123" fill="{label}" font-size="19" font-weight="600">{escape(heading)}</text>',
            f'    <text x="{x}" y="147" fill="{detail}" font-size="17">{escape(caption)}</text>',
        ])
    parts.extend(["  </g>", "</svg>", ""])
    return "\n".join(parts)


def write_cards(stats):
    cards = {theme: build_svg(stats, theme) for theme in PALETTES}
    directory = ROOT / "assets/stats"
    directory.mkdir(parents=True, exist_ok=True)
    staged = []
    try:
        # Write and close every card before replacing any, so a failed write leaves both originals.
        for theme, svg in cards.items():
            target = directory / f"overview-{theme}.svg"
            handle, temp_name = tempfile.mkstemp(dir=directory, prefix=f".overview-{theme}-", suffix=".tmp")
            staged.append((temp_name, target))
            with os.fdopen(handle, "wb") as temp_file:
                temp_file.write(svg.encode("utf-8"))
            mode = target.stat().st_mode & 0o777 if target.exists() else 0o644
            os.chmod(temp_name, mode)
        for temp_name, target in staged:
            os.replace(temp_name, target)
    finally:
        for temp_name, _ in staged:
            if os.path.exists(temp_name):
                os.unlink(temp_name)


def main():
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        print("profile stats: GITHUB_TOKEN is required", file=sys.stderr)
        return 1
    try:
        stats = collect_stats(token)
    except StatsError as error:
        print(f"profile stats: {error}; existing cards unchanged", file=sys.stderr)
        return 1
    except (OSError, KeyError, TypeError, ValueError, AttributeError):
        print("profile stats: invalid GitHub or advisory data; existing cards unchanged", file=sys.stderr)
        return 1

    try:
        write_cards(stats)
    except OSError:
        print("profile stats: could not write the SVG cards", file=sys.stderr)
        return 1
    print(json.dumps(asdict(stats)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
