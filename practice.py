#!/usr/bin/env python3
"""Daily DevOps & Infrastructure Mastery tracker and lab checker."""

from __future__ import annotations

import argparse
from datetime import date, timedelta
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys

COURSE_ROOT = Path(__file__).resolve().parent
CURRICULUM_PATH = COURSE_ROOT / "CURRICULUM.md"
PROGRESS_PATH = COURSE_ROOT / ".progress.json"

DAY_LINE_RE = re.compile(r"^- \*\*Day\s+(\d+)\s+—\s+([^*]+)\*\*:\s*(.+)$")
TRACK_HEADER_RE = re.compile(r"^##\s+Track\s+(\d+):\s+([^(]+)\(`([^`]+)`\)")


def parse_curriculum(path: Path = CURRICULUM_PATH) -> dict[int, dict[str, str]]:
    """Parses all 40 days and their track lesson files from CURRICULUM.md."""
    days: dict[int, dict[str, str]] = {}
    current_track = ""
    current_lesson = ""

    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        track_match = TRACK_HEADER_RE.match(line)
        if track_match:
            current_track = f"Track {track_match.group(1)}: {track_match.group(2).strip()}"
            current_lesson = track_match.group(3).strip()
            continue

        day_match = DAY_LINE_RE.match(line)
        if day_match:
            day_num = int(day_match.group(1))
            days[day_num] = {
                "day": str(day_num),
                "track": current_track,
                "lesson_file": current_lesson,
                "title": day_match.group(2).strip(),
                "summary": day_match.group(3).strip(),
            }
    return days


def load_progress(path: Path = PROGRESS_PATH) -> dict[str, str]:
    if not path.is_file():
        return {}
    data = json.loads(path.read_text(encoding="utf-8"))
    return {str(k): str(v) for k, v in data.get("completed", {}).items()}


def save_progress(completed: dict[str, str], path: Path = PROGRESS_PATH) -> None:
    path.write_text(
        json.dumps({"completed": completed}, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )


def compute_streak(completed: dict[str, str], *, today: date | None = None) -> int:
    if not completed:
        return 0
    active_dates = {date.fromisoformat(d) for d in completed.values()}
    cursor = today or date.today()
    if cursor not in active_dates:
        cursor = cursor - timedelta(days=1)
        if cursor not in active_dates:
            return 0
    streak = 0
    while cursor in active_dates:
        streak += 1
        cursor -= timedelta(days=1)
    return streak


def next_incomplete_day(days: dict[int, dict[str, str]], completed: dict[str, str]) -> int:
    for d in sorted(days):
        if str(d) not in completed:
            return d
    return max(days)


def cmd_doctor() -> int:
    """Checks which DevOps and media CLI tools are installed on this Mac."""
    tools = [
        ("bash", "Built into macOS (Tracks 1 & 3)"),
        ("git", "Built into macOS / Xcode CLT (Track 4)"),
        ("curl", "Built into macOS (Track 2)"),
        ("dig", "Built into macOS (Track 2)"),
        ("nc", "Built into macOS (Track 2)"),
        ("gh", "GitHub CLI (Track 4 & 5)"),
        ("docker", "brew install colima docker (Track 6 & Linux sandbox)"),
        ("kubectl", "brew install kubectl (Track 8)"),
        ("terraform", "brew install terraform (Track 7)"),
        ("yt-dlp", "brew install yt-dlp ffmpeg (offline YouTube videos)"),
    ]
    print("DevOps Mastery Course — Mac Tooling Doctor\n")
    missing_optional: list[str] = []
    for name, purpose in tools:
        path = shutil.which(name)
        status = f"OK ({path})" if path else "NOT INSTALLED"
        print(f"  {name:<10} : {status:<35} — {purpose}")
        if not path:
            missing_optional.append(name)

    if missing_optional:
        print("\nOptional installs for later tracks & offline YouTube downloads:")
        print("  brew install colima docker kubectl terraform yt-dlp ffmpeg")
    return 0


def show_day(day_num: int, days: dict[int, dict[str, str]], completed: dict[str, str]) -> int:
    if day_num not in days:
        print(f"Day {day_num} not found (valid: 1..{max(days)}).", file=sys.stderr)
        return 2
    entry = days[day_num]
    done_date = completed.get(str(day_num))
    status = f"DONE ({done_date})" if done_date else "PENDING"

    print(f"Day {day_num}/{max(days)} — {entry['title']} [{status}]")
    print(f"  Track  : {entry['track']}")
    print(f"  Guide  : {COURSE_ROOT / entry['lesson_file']}")
    print(f"  Task   : {entry['summary']}")
    print("\nSuggested commands:")
    print(f"  less {entry['lesson_file']}")
    print(f"  python3 practice.py done {day_num}")
    return 0


def cmd_status(days: dict[int, dict[str, str]], completed: dict[str, str]) -> int:
    total = len(days)
    done_count = sum(1 for d in days if str(d) in completed)
    pct = int((done_count / total) * 100) if total else 0
    bar_filled = int((done_count / total) * 20) if total else 0
    bar = "#" * bar_filled + "-" * (20 - bar_filled)
    streak = compute_streak(completed)

    print(f"DevOps Mastery Course — [{bar}] {done_count}/{total} days ({pct}%)")
    print(f"Current daily streak  : {streak} day(s)")
    if done_count < total:
        nxt = next_incomplete_day(days, completed)
        print(f"Next up               : Day {nxt} — {days[nxt]['title']}")
    else:
        print("All 40 days completed!")
    return 0


def cmd_check() -> int:
    """Runs syntax checks on all Bash exercises and course unit tests."""
    for script in sorted((COURSE_ROOT / "exercises").glob("*.sh")):
        subprocess.run(["bash", "-n", str(script)], check=True)
        print(f"[OK] bash -n {script.name}")
    res = subprocess.run(
        [sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"],
        cwd=COURSE_ROOT,
        check=False,
    )
    return res.returncode


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="practice.py",
        description="Daily DevOps Mastery tracker and lab checker.",
    )
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("doctor", help="Check local Mac tools (bash, git, docker, terraform, kubectl, yt-dlp).")
    sub.add_parser("status", help="Show overall progress and daily streak.")
    sub.add_parser("next", help="Show the next uncompleted day's lesson & task.")
    sub.add_parser("check", help="Validate Bash exercise syntax and run course tests.")

    day_p = sub.add_parser("day", help="Show details for a specific day (1..40).")
    day_p.add_argument("number", type=int, help="Day number (1..40).")

    done_p = sub.add_parser("done", help="Mark a day complete in .progress.json.")
    done_p.add_argument("number", type=int, help="Day number (1..40).")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.command == "doctor":
        return cmd_doctor()
    if args.command == "check":
        return cmd_check()

    days = parse_curriculum()
    completed = load_progress()

    if args.command == "status":
        return cmd_status(days, completed)
    if args.command == "next":
        return show_day(next_incomplete_day(days, completed), days, completed)
    if args.command == "day":
        return show_day(args.number, days, completed)
    if args.command == "done":
        if args.number not in days:
            print(f"Invalid day {args.number} (valid: 1..{max(days)}).", file=sys.stderr)
            return 2
        completed[str(args.number)] = date.today().isoformat()
        save_progress(completed)
        print(f"Marked Day {args.number} ({days[args.number]['title']}) complete!")
        return cmd_status(days, completed)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
