"""Advent of Code 2026 - Day 3
https://adventofcode.com/2026/day/3
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from aoc import *  # noqa: E402,F401,F403  (ints, lines, grid, neighbors4, ...)

# Fill these in from the puzzle text
EXAMPLE_PART1 = None
EXAMPLE_PART2 = None


def parse(text: str):
    return grid(text)


def part1(data):
    
    num_squares = 0
    corner_coords = {k for k, v in data.items() if v == "#"}

    rows = defaultdict(set)

    for y, x in corner_coords:
        rows[y].add((y, x))

    for a in corner_coords:

        aligned_candidates = {(y,x) for y, x in rows[a[0]] if x > a[1]}

        if len(aligned_candidates) == 0:
            continue

        for b in aligned_candidates:
            l = b[1] - a[1]

            c = (a[0] + l, a[1])
            d = (b[0] + l, b[1])

            if (c in corner_coords) and (d in corner_coords):
                num_squares += 1

    return num_squares


def part2(data):

    num_squares = 0
    corner_coords = {k for k, v in data.items() if v == "#"}

    for a in corner_coords:

        for b in corner_coords:

            if a == b:
                continue

            dy = b[0] - a[0]
            dx = b[1] - a[1]

            c = (a[0] - dx, a[1] + dy)
            d = (b[0] - dx, b[1] + dy)

            if (c in corner_coords) and (d in corner_coords):
                num_squares += 1

    return num_squares // 4
