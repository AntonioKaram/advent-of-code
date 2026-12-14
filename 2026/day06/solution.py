"""Advent of Code 2026 - Day 6
https://adventofcode.com/2026/day/6
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from aoc import *  # noqa: E402,F401,F403  (ints, lines, grid, neighbors4, ...)

# Fill these in from the puzzle text
EXAMPLE_PART1 = 6
EXAMPLE_PART2 = "12,22"


def parse(text: str):
    return lines(text)


def bfs(start, connections):
    dists = {start: 0}
    queue = deque([start])

    while queue:
        light = queue.popleft()

        for next_light in connections[light]:
            if next_light not in dists:
                dists[next_light] = dists[light] + 1
                queue.append(next_light)

    return dists


def part1(data):

    # corners are the only lights with exactly 2 wires
    # the middle is the only light that's the same distance from all 4 corners
    # shortcut to find center of graph

    connections = defaultdict(set)

    for line in data:
        light, others = line.split('-')

        for other in others.split(','):
            connections[int(light)].add(int(other))
            connections[int(other)].add(int(light))

    corners = [light for light, wires in connections.items() if len(wires) == 2]
    corner_dists = [bfs(corner, connections) for corner in corners]

    for light in connections:
        if len(set(dists[light] for dists in corner_dists)) == 1:
            return light

    return None


def part2(data):

    # lay the lights out on a plain grid first, using 2 corners next to each other:
    # from corner a, dist = row + col. from corner b (same row, other end), dist = row + (n - 1 - col)
    # then try all 8 flips/rotations and every spacing until lights 1, 2, 3 are where they should

    connections = defaultdict(set)

    for line in data:
        light, others = line.split('-')

        for other in others.split(','):
            connections[int(light)].add(int(other))
            connections[int(other)].add(int(light))

    if len(connections) == 9:
        placements = {1: (11, 20), 2: (10, 22), 3: (12, 20)}
        target = 7
    else:
        placements = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
        target = 2026

    n = int(len(connections) ** 0.5)

    corners = [light for light, wires in connections.items() if len(wires) == 2]
    dists_a = bfs(corners[0], connections)
    corner_b = next(corner for corner in corners if dists_a[corner] == n - 1)
    dists_b = bfs(corner_b, connections)

    grid_pos = {}

    for light in connections:
        row = (dists_a[light] + dists_b[light] - (n - 1)) // 2
        col = (dists_a[light] - dists_b[light] + (n - 1)) // 2
        grid_pos[light] = (row, col)

    orientations = [
        lambda r, c: (r, c), lambda r, c: (-c, r), lambda r, c: (-r, -c), lambda r, c: (c, -r),
        lambda r, c: (r, -c), lambda r, c: (-c, -r), lambda r, c: (-r, c), lambda r, c: (c, r),
    ]

    max_spacing = max(abs(v) for x, y in placements.values() for v in (x, y)) + 1

    for orient in orientations:

        for spacing in range(1, max_spacing):
            x_1, y_1 = placements[1]
            r_1, c_1 = orient(*grid_pos[1])
            x_off = x_1 - spacing * r_1
            y_off = y_1 - spacing * c_1

            def place(light):
                r, c = orient(*grid_pos[light])
                return (x_off + spacing * r, y_off + spacing * c)

            if all(place(light) == coords for light, coords in placements.items()):
                x, y = place(target)
                return f"{x},{y}"

    return None
