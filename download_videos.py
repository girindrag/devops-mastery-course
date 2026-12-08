#!/usr/bin/env python3
"""Download DevOps YouTube courses offline into ./videos/ via yt-dlp."""

from __future__ import annotations

import argparse
from pathlib import Path
import shutil
import subprocess
import sys

COURSE_ROOT = Path(__file__).resolve().parent
VIDEOS_DIR = COURSE_ROOT / "videos"

TRACK_VIDEOS: dict[str, tuple[str, str]] = {
    "linux": (
        "Introduction to Linux – Full Course for Beginners (6h07m)",
        "https://www.youtube.com/watch?v=sWbUDq4S6Y8",
    ),
    "networking": (
        "Computer Networking Course - Network Engineering (9h24m)",
        "https://www.youtube.com/watch?v=qiQR5rTSshw",
    ),
    "bash": (
        "Bash Scripting Tutorial for Beginners (48m)",
        "https://www.youtube.com/watch?v=tK9Oc6AEnR4",
    ),
    "git": (
        "Complete Git and GitHub Tutorial (1h12m)",
        "https://www.youtube.com/watch?v=apGV9Kg7ics",
    ),
    "github-actions": (
        "GitHub Actions Tutorial - CI/CD Pipeline with Docker (32m)",
        "https://www.youtube.com/watch?v=R8_veQiYBjI",
    ),
    "docker": (
        "Docker Tutorial for Beginners - Full Course (2h46m)",
        "https://www.youtube.com/watch?v=3c-iBn73dDE",
    ),
    "terraform": (
        "Terraform Course - Automate AWS Infrastructure (2h21m)",
        "https://www.youtube.com/watch?v=SLB_c_ayRMo",
    ),
    "kubernetes": (
        "Kubernetes Tutorial for Beginners - Full Course (3h37m)",
        "https://www.youtube.com/watch?v=X48VuDVv0do",
    ),
    "it-master": (
        "IT Fundamentals (Linux, Networking, Git, Cloud - 13h02m)",
        "https://www.youtube.com/watch?v=4m9j6hlbf4g",
    ),
}


def cmd_list() -> int:
    """Lists all DevOps video tracks and any offline media files in videos/."""
    VIDEOS_DIR.mkdir(parents=True, exist_ok=True)
    print(f"Offline video folder: {VIDEOS_DIR}\n")
    for track, (title, _) in TRACK_VIDEOS.items():
        track_dir = VIDEOS_DIR / track
        files = sorted(
            p for p in track_dir.glob("*") if p.is_file() and p.suffix in {".mp4", ".mkv", ".webm"}
        ) if track_dir.is_dir() else []
        if files:
            total_mb = sum(p.stat().st_size for p in files) / (1024 ** 2)
            status = f"{len(files)} file(s), {total_mb:.0f} MiB"
        else:
            status = "not downloaded"
        print(f"  {track:<15} {title:<58} [{status}]")
    print("\nExample:")
    print("  python3 download_videos.py pull --track bash --quality 720")
    return 0


def pull_track(
    track: str,
    *,
    quality: int = 720,
    custom_url: str | None = None,
    dry_run: bool = False,
) -> Path:
    """Downloads a track video into videos/<track>/ using yt-dlp."""
    if track not in TRACK_VIDEOS:
        raise ValueError(f"Unknown track '{track}'. Valid tracks: {list(TRACK_VIDEOS)}")
    _, default_url = TRACK_VIDEOS[track]
    url = custom_url or default_url

    out_dir = VIDEOS_DIR / track
    out_dir.mkdir(parents=True, exist_ok=True)
    template = str(out_dir / "%(title)s.%(ext)s")
    fmt = f"bestvideo[height<={quality}]+bestaudio/best[height<={quality}]"

    if dry_run:
        print(f"[DRY-RUN] Would download {url} -> {out_dir} (max {quality}p)")
        return out_dir

    yt_dlp = shutil.which("yt-dlp")
    if not yt_dlp:
        raise RuntimeError(
            "yt-dlp is not installed. Run `brew install yt-dlp ffmpeg` first."
        )

    subprocess.run(
        [yt_dlp, "-f", fmt, "--merge-output-format", "mp4", "-o", template, url],
        check=True,
    )
    return out_dir


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="download_videos.py",
        description="Manage offline DevOps YouTube tutorials inside ./videos/.",
    )
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("list", help="List available tracks and local download status.")

    pull_p = sub.add_parser("pull", help="Download a track (or custom URL) into ./videos/.")
    pull_p.add_argument("--track", choices=tuple(TRACK_VIDEOS), help="Track name to download.")
    pull_p.add_argument("--all", action="store_true", help="Download all 9 tracks into ./videos/.")
    pull_p.add_argument("--url", default=None, help="Optional custom YouTube video/playlist URL.")
    pull_p.add_argument("--quality", type=int, default=720, help="Max video height (default: 720).")
    pull_p.add_argument("--dry-run", action="store_true", help="Preview download without running yt-dlp.")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.command == "list":
        return cmd_list()

    targets = list(TRACK_VIDEOS) if args.all else ([args.track] if args.track else [])
    if not targets:
        print("Specify --track <name> or --all.", file=sys.stderr)
        return 2

    try:
        for t in targets:
            pull_track(t, quality=args.quality, custom_url=args.url, dry_run=args.dry_run)
    except (RuntimeError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
