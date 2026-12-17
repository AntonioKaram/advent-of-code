"""Advent of Code 2026 - Day 11
https://adventofcode.com/2026/day/11
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from aoc import *  # noqa: E402,F401,F403  (ints, lines, grid, neighbors4, ...)

# Fill these in from the puzzle text so `python3 run.py 11 --check` can verify you.
EXAMPLE_PART1 = 3545
EXAMPLE_PART2 = 40


def parse(text: str):

    # each line becomes (op, x, cond, y)
    # op is '+' for acc = acc + X, '-' for acc = X - acc
    # cond is '<', '>' or None when there's no if

    program = []

    for line in lines(text):
        nums = ints(line)
        op = '+' if 'acc +' in line else '-'
        cond = '<' if '<' in line else '>' if '>' in line else None
        y = nums[1] if cond else None
        program.append((op, nums[0], cond, y))

    return program


def run(program, acc):
    for op, x, cond, y in program:

        if cond == '<' and not acc < y:
            continue
        if cond == '>' and not acc > y:
            continue

        if op == '+':
            acc = acc + x
        else:
            acc = x - acc

    return acc


def part1(data):

    # just run the program top to bottom starting with the item number in acc

    return run(data, 2026)


def merge_ranges(ranges):

    # ranges overlap a lot after flipping, and splitting doubles them on every if, so they'd blow up
    # instead keep track of how many ranges cover each spot: sweep over where ranges start (+count) and end (-count)
    # and rebuild non overlapping ranges, each with a count. neighbors with the same count get glued together

    changes = defaultdict(int)

    for lo, hi, count in ranges:
        changes[lo] += count
        changes[hi + 1] -= count

    merged = []
    current = 0
    points = sorted(changes)

    for start, end in zip(points, points[1:]):
        current += changes[start]

        if current == 0:
            continue

        if merged and merged[-1][2] == current and merged[-1][1] == start - 1:
            merged[-1] = (merged[-1][0], end - 1, current)
        else:
            merged.append((start, end - 1, current))

    return merged


def part2(data):

    # can't try every location ID since they're unbounded, so push whole ranges of acc values through instead
    # start with one range covering every integer: (-inf, inf)
    # a condition splits a range into the part that runs and the part that doesn't
    # acc + x shifts a range, x - acc flips it: (lo, hi) -> (x - hi, x - lo)
    # every step is one-to-one, so the count on the range holding 2026 at the end = how many location IDs land there

    ranges = [(float('-inf'), float('inf'), 1)]

    for op, x, cond, y in data:
        next_ranges = []

        for lo, hi, count in ranges:

            if cond == '<':
                runs = (lo, min(hi, y - 1))
                skips = (max(lo, y), hi)
            elif cond == '>':
                runs = (max(lo, y + 1), hi)
                skips = (lo, min(hi, y))
            else:
                runs = (lo, hi)
                skips = None

            if skips and skips[0] <= skips[1]:
                next_ranges.append((skips[0], skips[1], count))

            if runs[0] <= runs[1]:
                if op == '+':
                    next_ranges.append((runs[0] + x, runs[1] + x, count))
                else:
                    next_ranges.append((x - runs[1], x - runs[0], count))

        ranges = merge_ranges(next_ranges)

    return sum(count for lo, hi, count in ranges if lo <= 2026 <= hi)
