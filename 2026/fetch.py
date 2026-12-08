#!/usr/bin/env python3
"""Download your puzzle input into dayXX/input.txt.

Needs your adventofcode.com session cookie, either in the AOC_SESSION
environment variable or in a `.session` file next to this script.
(Browser dev tools → Application/Storage → Cookies → `session`.)

    python fetch.py 3
"""
from __future__ import annotations

import os
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
YEAR = 2026


def session() -> str:
    token = os.environ.get("AOC_SESSION", "").strip()
    f = ROOT / ".session"
    if not token and f.exists():
        token = f.read_text().strip()
    if not token:
        sys.exit("Set AOC_SESSION or put your session cookie in .session")
    return token


def main() -> None:
    if len(sys.argv) != 2 or not sys.argv[1].isdigit() or not 1 <= int(sys.argv[1]) <= 12:
        sys.exit("usage: python fetch.py DAY   (1-12)")
    day = int(sys.argv[1])
    dest = ROOT / f"day{day:02d}" / "input.txt"
    if dest.exists() and dest.read_text().strip():
        sys.exit(f"{dest.relative_to(ROOT)} already has content; not re-downloading.")

    req = urllib.request.Request(
        f"https://adventofcode.com/{YEAR}/day/{day}/input",
        headers={
            "Cookie": f"session={session()}",
            # AoC asks automated tools to identify themselves; set AOC_USER_AGENT
            # to something like "my-aoc-fetcher (contact: you@example.com)".
            "User-Agent": os.environ.get("AOC_USER_AGENT", "personal-aoc-input-fetcher"),
        },
    )
    try:
        with urllib.request.urlopen(req) as resp:
            dest.write_bytes(resp.read())
    except urllib.error.HTTPError as e:
        sys.exit(f"HTTP {e.code}: {'puzzle not unlocked yet?' if e.code == 404 else 'bad/expired session cookie?'}")
    print(f"Saved {dest.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
