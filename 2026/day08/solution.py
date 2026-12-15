"""Advent of Code 2026 - Day 8
https://adventofcode.com/2026/day/8
"""
from __future__ import annotations

import sys
from math import isqrt
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from aoc import *  # noqa: E402,F401,F403  (ints, lines, grid, neighbors4, ...)

# Fill these in from the puzzle text
EXAMPLE_PART1 = "dceacbed"
EXAMPLE_PART2 = "edebcaac"


def parse(text: str):
    return [line.split(': ')[1] for line in lines(text)]


def part1(data):

    # just run the steps until the string reaches past the end of the password
    # step n copies the n letters starting at the nth letter (1-indexed), reversed, onto the end
    # the string only grows by n each step so this stays small

    seed, start, length = data[0], int(data[1]), int(data[2])

    word = seed
    n = 1

    while len(word) < start - 1 + length:
        word += word[n - 1:2 * n - 1][::-1]
        n += 1

    return word[start - 1:start - 1 + length]


def letter_at(seed, pos):

    # pos is 0-indexed. step n adds n letters at positions len(seed) + T(n-1) up to len(seed) + T(n), T(k) = k(k+1)/2
    # the jth letter step n adds is the reversed copy of word[n-1:2n-1], so it's word[2n-2-j]
    # that jumps pos from ~n^2/2 back down to ~2n, so only a handful of jumps until we're inside the seed

    while pos >= len(seed):
        q = pos - len(seed)
        m = (isqrt(8 * q + 1) - 1) // 2
        n = m + 1
        j = q - m * (m + 1) // 2
        pos = 2 * n - 2 - j

    return seed[pos]


def part2(data):

    # the string would be ~10^14 letters long so can't build it anymore
    # instead trace each password letter back to where it was copied from

    seed, start, length = data[0], int(data[1]) + 100000000000000, int(data[2])

    return "".join(letter_at(seed, start - 1 + i) for i in range(length))
