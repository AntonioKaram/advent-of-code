#!/usr/bin/env python3
"""Run an Advent of Code day.

    python run.py 3            # run day 3 on input.txt, both parts
    python run.py 3 -e         # run on example.txt
    python run.py 3 -p 2       # only part 2
    python run.py 3 --check    # compare example output to EXAMPLE_PART1/2
    python run.py 3 -f other.txt
"""
from __future__ import annotations

import argparse
import importlib.util
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def load(day: int):
    path = ROOT / f"day{day:02d}" / "solution.py"
    if not path.exists():
        sys.exit(f"No solution at {path}")
    spec = importlib.util.spec_from_file_location(f"day{day:02d}", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def read_input(day: int, filename: str) -> str:
    path = ROOT / f"day{day:02d}" / filename
    text = path.read_text() if path.exists() else ""
    if not text.strip():
        hint = "  (try: python fetch.py %d)" % day if filename == "input.txt" else ""
        sys.exit(f"{path.relative_to(ROOT)} is empty{hint}")
    return text


def run_part(mod, n: int, text: str):
    # Parse fresh for each part so part 1 can't mutate part 2's data.
    data = mod.parse(text)
    start = time.perf_counter()
    answer = getattr(mod, f"part{n}")(data)
    ms = (time.perf_counter() - start) * 1000
    return answer, ms


def main() -> None:
    ap = argparse.ArgumentParser(description="Run an Advent of Code 2026 solution")
    ap.add_argument("day", type=int, choices=range(1, 13), metavar="DAY")
    ap.add_argument("-p", "--part", type=int, choices=(1, 2))
    ap.add_argument("-e", "--example", action="store_true", help="use example.txt")
    ap.add_argument("-f", "--file", help="input file inside the day folder")
    ap.add_argument("-c", "--check", action="store_true",
                    help="run example.txt and compare to EXAMPLE_PART1/EXAMPLE_PART2")
    args = ap.parse_args()

    mod = load(args.day)
    parts = [args.part] if args.part else [1, 2]

    if args.check:
        text = read_input(args.day, args.file or "example.txt")
        ok = True
        for n in parts:
            expected = getattr(mod, f"EXAMPLE_PART{n}", None)
            answer, ms = run_part(mod, n, text)
            if expected is None:
                print(f"Part {n}: {answer!r}  (no EXAMPLE_PART{n} set)  [{ms:.1f} ms]")
            elif str(answer) == str(expected):
                print(f"Part {n}: {answer!r}  ✅ matches example  [{ms:.1f} ms]")
            else:
                ok = False
                print(f"Part {n}: {answer!r}  ❌ expected {expected!r}  [{ms:.1f} ms]")
        sys.exit(0 if ok else 1)

    filename = args.file or ("example.txt" if args.example else "input.txt")
    text = read_input(args.day, filename)
    print(f"Day {args.day} — {filename}")
    for n in parts:
        answer, ms = run_part(mod, n, text)
        print(f"  Part {n}: {answer}  [{ms:.1f} ms]")


if __name__ == "__main__":
    main()
