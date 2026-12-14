"""Advent of Code 2026 - Day 7
https://adventofcode.com/2026/day/7
"""
from __future__ import annotations

import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from aoc import *  # noqa: E402,F401,F403  (ints, lines, grid, neighbors4, ...)

# Fill these in from the puzzle text
EXAMPLE_PART1 = "10185,13797"
EXAMPLE_PART2 = None


def parse(text: str):
    return [line.split(' ') for line in lines(text)]


def part1(data):

    # keep passing over the instructions, filling in any location whose inputs are already known
    # stop once a full pass doesn't find anything new
    # some locations show up more than once / never resolve, that's the extra unrelated stuff

    known = {}
    found_new = True

    while found_new:
        found_new = False

        for words in data:
            name = words[0]

            if name in known:
                continue

            if words[2] == 'at':
                x, y = words[3].split(',')
                known[name] = (int(x), int(y))
                found_new = True

            elif words[3] == 'from' and words[4] in known:
                dx, dy = words[2].split(',')
                x, y = known[words[4]]
                known[name] = (x + int(dx), y + int(dy))
                found_new = True

            elif words[2] == 'between' and words[3] in known and words[5] in known:
                x_1, y_1 = known[words[3]]
                x_2, y_2 = known[words[5]]
                known[name] = ((x_1 + x_2) // 2, (y_1 + y_2) // 2)
                found_new = True

    x, y = known['SHOVEL']
    return f"{x},{y}"


def solve(data, axis):

    # every instruction is a linear equation on one axis (x is axis 0, y is axis 1):
    #   n is at v          ->  n = v
    #   n is d from o      ->  n - o = d
    #   n is between a, b  ->  2n - a - b = 0
    # solved[name] = (coeffs, const) means name = const + sum(coeff * name we don't know yet)
    # once coeffs is empty, that location is pinned down

    solved = {}

    for words in data:
        name = words[0]

        if words[2] == 'at':
            coeffs = {name: Fraction(1)}
            const = Fraction(int(words[3].split(',')[axis]))

        elif words[3] == 'from':
            coeffs = {name: Fraction(1)}
            coeffs[words[4]] = coeffs.get(words[4], Fraction(0)) - 1
            const = Fraction(int(words[2].split(',')[axis]))

        else:
            coeffs = {name: Fraction(2)}
            coeffs[words[3]] = coeffs.get(words[3], Fraction(0)) - 1
            coeffs[words[5]] = coeffs.get(words[5], Fraction(0)) - 1
            const = Fraction(0)

        # swap in everything already solved for
        for other in [o for o in coeffs if o in solved]:
            c = coeffs.pop(other)
            other_coeffs, other_const = solved[other]

            for free, f in other_coeffs.items():
                coeffs[free] = coeffs.get(free, Fraction(0)) + c * f
            const -= c * other_const

        coeffs = {k: v for k, v in coeffs.items() if v != 0}

        if not coeffs:
            continue

        # solve this equation for one of its names, then swap that into everything solved so far
        pivot, c = coeffs.popitem()
        pivot_coeffs = {k: -v / c for k, v in coeffs.items()}
        pivot_const = const / c

        for other, (other_coeffs, other_const) in solved.items():
            if pivot in other_coeffs:
                f = other_coeffs.pop(pivot)

                for free, g in pivot_coeffs.items():
                    other_coeffs[free] = other_coeffs.get(free, Fraction(0)) + f * g
                solved[other] = ({k: v for k, v in other_coeffs.items() if v != 0}, other_const + f * pivot_const)

        solved[pivot] = (pivot_coeffs, pivot_const)

    return {name: const for name, (coeffs, const) in solved.items() if not coeffs}


def part2(data):

    # the giant X is just the location named X
    # so treat the whole list as a system of equations and solve x and y separately

    xs = solve(data, 0)
    ys = solve(data, 1)

    if 'X' not in xs or 'X' not in ys:
        return None

    return f"{xs['X']},{ys['X']}"
