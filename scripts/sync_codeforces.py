#!/usr/bin/env python3
"""Sync Codeforces profile, submissions, and contest history into progress/."""

import csv
import json
import os
import sys
import time
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

HANDLE = os.environ.get("CF_HANDLE", "abhishekmishra028")
BASE_URL = "https://codeforces.com/api"
OUTPUT_DIR = Path("progress")
USER_AGENT = "competitive-programming-progress-sync/1.0"


def api_get(method, params):
    url = f"{BASE_URL}/{method}?{urlencode(params)}"
    request = Request(url, headers={"User-Agent": USER_AGENT})
    for attempt in range(4):
        try:
            with urlopen(request, timeout=30) as response:
                payload = json.loads(response.read().decode("utf-8"))
            if payload.get("status") != "OK":
                raise RuntimeError(
                    f"Codeforces API error for {method}: {payload.get('comment', 'unknown error')}"
                )
            return payload["result"]
        except (HTTPError, URLError, TimeoutError) as exc:
            if attempt == 3:
                raise RuntimeError(f"Could not reach Codeforces API ({method}): {exc}") from exc
            time.sleep(2 ** attempt)
    raise RuntimeError(f"Codeforces API request failed: {method}")


def utc_date(timestamp):
    if not timestamp:
        return ""
    return datetime.fromtimestamp(timestamp, timezone.utc).strftime("%Y-%m-%d")


def write_csv(path, fieldnames, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def update_readme_dashboard():
    root = Path(__file__).resolve().parent.parent
    dashboard_path = root / "progress" / "dashboard.md"
    readme_path = root / "README.md"

    start_marker = "<!-- CODEFORCES:START -->"
    end_marker = "<!-- CODEFORCES:END -->"

    if not dashboard_path.exists():
        raise FileNotFoundError("progress/dashboard.md not found")

    if not readme_path.exists():
        raise FileNotFoundError("README.md not found")

    readme = readme_path.read_text(encoding="utf-8")
    dashboard = dashboard_path.read_text(encoding="utf-8").strip()

    if start_marker not in readme or end_marker not in readme:
        raise ValueError("Codeforces dashboard markers missing in README.md")

    before, remaining = readme.split(start_marker, 1)
    _, after = remaining.split(end_marker, 1)

    updated_readme = (
        before
        + start_marker
        + "\n\n"
        + dashboard
        + "\n\n"
        + end_marker
        + after
    )

    readme_path.write_text(updated_readme, encoding="utf-8")

    print("README.md updated with Codeforces dashboard!")

def sync():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    users = api_get("user.info", {"handles": HANDLE})
    if not users:
        raise RuntimeError(f"Codeforces handle not found: {HANDLE}")
    user = users[0]

    # Codeforces user.status supports up to 100,000 submissions per request.
    submissions = api_get(
        "user.status",
        {"handle": HANDLE, "from": 1, "count": 100000},
    )
    contests = api_get("user.rating", {"handle": HANDLE})

    grouped = defaultdict(list)
    for submission in submissions:
        problem = submission.get("problem", {})
        if "contestId" not in problem or "index" not in problem:
            continue
        key = f'{problem["contestId"]}{problem["index"]}'
        grouped[key].append(submission)

    problem_rows = []
    solved_by_rating = Counter()
    solved_by_tag = Counter()
    solved_count = 0

    for problem_id, items in grouped.items():
        items.sort(key=lambda item: item.get("creationTimeSeconds", 0))
        latest = items[-1]
        accepted = [
            item for item in items
            if item.get("verdict") == "OK"
        ]
        problem = latest.get("problem", {})
        is_solved = bool(accepted)
        if is_solved:
            solved_count += 1
            rating = problem.get("rating")
            if rating is not None:
                solved_by_rating[int(rating // 100) * 100] += 1
            for tag in problem.get("tags", []):
                solved_by_tag[tag] += 1

        first_submission = items[0].get("creationTimeSeconds")
        first_accepted = (
            min(item.get("creationTimeSeconds", 0) for item in accepted)
            if accepted else None
        )
        last_submission = latest.get("creationTimeSeconds")

        problem_rows.append({
            "problem_id": problem_id,
            "name": problem.get("name", ""),
            "rating": problem.get("rating", ""),
            "tags": "; ".join(problem.get("tags", [])),
            "status": "Solved" if is_solved else "Not solved",
            "submissions": len(items),
            "accepted_submissions": len(accepted),
            "first_submission_utc": utc_date(first_submission),
            "first_accepted_utc": utc_date(first_accepted),
            "last_submission_utc": utc_date(last_submission),
            "latest_verdict": latest.get("verdict", "In queue"),
            "url": f'https://codeforces.com/problemset/problem/{problem.get("contestId")}/{problem.get("index")}',
        })

    problem_rows.sort(
        key=lambda row: (
            int(row["rating"]) if row["rating"] != "" else 0,
            row["problem_id"],
        )
    )
    problem_fields = [
        "problem_id", "name", "rating", "tags", "status", "submissions",
        "accepted_submissions", "first_submission_utc", "first_accepted_utc",
        "last_submission_utc", "latest_verdict", "url",
    ]
    write_csv(OUTPUT_DIR / "problems.csv", problem_fields, problem_rows)

    contest_rows = []
    for contest in contests:
        old_rating = contest.get("oldRating", 0)
        new_rating = contest.get("newRating", 0)
        contest_rows.append({
            "date_utc": utc_date(contest.get("ratingUpdateTimeSeconds")),
            "contest_id": contest.get("contestId", ""),
            "contest": contest.get("contestName", ""),
            "rank": contest.get("rank", ""),
            "old_rating": old_rating,
            "new_rating": new_rating,
            "change": new_rating - old_rating,
            "url": f'https://codeforces.com/contest/{contest.get("contestId")}',
        })
    contest_rows.sort(key=lambda row: row["date_utc"])
    write_csv(
        OUTPUT_DIR / "contests.csv",
        ["date_utc", "contest_id", "contest", "rank", "old_rating", "new_rating", "change", "url"],
        contest_rows,
    )

    total_submissions = len(submissions)
    rating = user.get("rating", "Unrated")
    max_rating = user.get("maxRating", "—")
    rating_title = user.get("rank", "Unrated")
    max_rating_title = user.get("maxRank", "—")

    lines = [
        "# Codeforces Progress",
        "",
        f"Automatically synced for **[{HANDLE}](https://codeforces.com/profile/{HANDLE})**.",
        "",
        f"> Last synced: {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')}",
        "",
        "## Overview",
        "",
        "| Metric | Value |",
        "|---|---:|",
        f"| Current rating | {rating} ({rating_title}) |",
        f"| Highest rating | {max_rating} ({max_rating_title}) |",
        f"| Unique solved problems | {solved_count} |",
        f"| Submissions retrieved | {total_submissions} |",
        f"| Contests | {len(contest_rows)} |",
        "",
        "## Solved problems by rating",
        "",
        "| Rating | Solved |",
        "|---:|---:|",
    ]

    if solved_by_rating:
        for bucket in sorted(solved_by_rating):
            label = f"{bucket}–{bucket + 99}"
            lines.append(f"| {label} | {solved_by_rating[bucket]} |")
    else:
        lines.append("| — | 0 |")

    lines += [
        "",
        "## Solved problems by tag",
        "",
        "| Tag | Solved |",
        "|---|---:|",
    ]
    if solved_by_tag:
        for tag, count in solved_by_tag.most_common():
            lines.append(f"| {tag} | {count} |")
    else:
        lines.append("| — | 0 |")

    lines += [
        "",
        "## Files",
        "",
        "- [All problem submissions](problems.csv)",
        "- [Contest rating history](contests.csv)",
        "",
        "## Notes",
        "",
        "- Data comes from the public Codeforces API.",
        "- A problem is counted as solved if at least one retrieved submission has verdict `OK`.",
        "- The API request retrieves up to 100,000 recent submissions; very old submissions may be outside that window if the account exceeds this limit.",
        "- Dates are shown in UTC.",
        "- This tracker does not record whether a solution was independent or editorial-assisted.",
        "",
    ]

    (OUTPUT_DIR / "dashboard.md").write_text("\n".join(lines), encoding="utf-8")
    update_readme_dashboard()
    print(
        f"Synced {HANDLE}: {solved_count} solved problems, "
        f"{total_submissions} submissions, {len(contest_rows)} contests."
    )


if __name__ == "__main__":
    try:
        sync()
    except Exception as error:
        print(f"ERROR: {error}", file=sys.stderr)
        sys.exit(1)
