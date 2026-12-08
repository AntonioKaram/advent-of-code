"""Advent of Code 2026 - Day 1
https://adventofcode.com/2026/day/1
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from aoc import *  # noqa: E402,F401,F403  (ints, lines, grid, neighbors4, ...)

# Fill these in from the puzzle text so `python3 run.py 1 --check` can verify you.
EXAMPLE_PART1 = None
EXAMPLE_PART2 = None


def parse(text: str):
    return lines(text)


def part1(data):
    
    # counters do the heavy lifting on counting occurences of each ID
    thing_counter = Counter(data)
    
    # top k is an available counter function, but we can also sort the keys by their counts
    top_three = thing_counter.most_common(3)
    
    # get the product of those top threes
    product = 1
    for item, _ in top_three:
        product *= int(item)

    return product


def part2(data):
    
    # very similar to part one, but just least common instead
    thing_counter = Counter(data)
    
    # most_common sorts for us, then just splice the last three
    bottom_three = thing_counter.most_common()[:-4:-1]
    
    # get the product of those bottom threes
    product = 1
    for item, _ in bottom_three:
        product *= int(item)
        
    return product
