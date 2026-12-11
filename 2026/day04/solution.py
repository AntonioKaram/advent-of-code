"""Advent of Code 2026 - Day 4
https://adventofcode.com/2026/day/4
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
    return lines(text)


def check(l, barcode):
    slots = {}

    for i, c_bar in enumerate(barcode):
        if c_bar == '?':
            continue

        if slots.setdefault(i % l, c_bar) != c_bar:
            return False
    return True


def part1(data):

    # every position i is in slot i % l of the instructions
    # l works if all the known colors in each slot match, the ?s can be anything
    # start with l = 1 and increase by 1 until it works

    inst_count = 0
    for barcode in data:
        #print(f"\n\nBarcode: {barcode}")

        for l in range(1, len(barcode) + 1):

            #print(f"Checking length {l}")

            if check(l, barcode):
                inst_count += l
                #print(f"Length that worked: {l}")
                break

    return inst_count


def part2(data):
    barcode = ''.join(data)  
    return part1([barcode])
