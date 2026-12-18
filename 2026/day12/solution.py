"""Advent of Code 2026 - Day 12
https://adventofcode.com/2026/day/12
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from aoc import *  # noqa: E402,F401,F403  (ints, lines, grid, neighbors4, ...)

# Fill these in from the puzzle
EXAMPLE_PART1 = 19472200
EXAMPLE_PART2 = None


SIDES = 'NESW'
STEP = {'N': (-1, 0), 'E': (0, 1), 'S': (1, 0), 'W': (0, -1)}
OPPOSITE = {'N': 'S', 'S': 'N', 'E': 'W', 'W': 'E'}


def parse(text: str):

    # rooms[name] = (template, mundane), both as lists of strings

    rooms = {}
    parts = re.split(r'Room "(.)":\n\n', text)[1:]

    for name, body in zip(parts[::2], parts[1::2]):
        template, mundane = body.strip('\n').split('\n\n')
        rooms[name] = (template.split('\n'), mundane.split('\n'))

    return rooms


def door_dists(mundane):

    # every mundane room only has a door in the middle of each side
    # BFS from each door to get the steps between every pair of doors (inf if they don't connect)

    n = len(mundane)
    m = n // 2
    doors = {'N': (0, m), 'E': (m, n - 1), 'S': (n - 1, m), 'W': (m, 0)}

    dists = {}

    for a in SIDES:
        seen = {doors[a]: 0}
        queue = deque([doors[a]])

        while queue:
            pos = queue.popleft()

            for r, c in neighbors4(pos):
                if 0 <= r < n and 0 <= c < n and mundane[r][c] == '.' and (r, c) not in seen:
                    seen[(r, c)] = seen[pos] + 1
                    queue.append((r, c))

        for b in SIDES:
            dists[(a, b)] = seen.get(doors[b], float('inf'))

    return dists


def grid_search(template, dists, sources, is_target):

    # dijkstra over a grid of blocks where each block is just its 4 middle doors
    # a node is (row, col, side): standing at that block's door on that side
    # moves: walk inside the block to another of its doors (cost from dists), or step through the door into the neighbor (cost 1)

    n = len(template)
    best = {}
    queue = []

    for source in sources:
        best[source] = 0
        heappush(queue, (0, source))

    while queue:
        steps, (r, c, side) = heappop(queue)

        if steps > best[(r, c, side)]:
            continue

        if is_target(r, c, side):
            return steps

        moves = []

        for other in SIDES:
            cost = dists[template[r][c]][(side, other)]

            if other != side and cost != float('inf'):
                moves.append(((r, c, other), steps + cost))

        dr, dc = STEP[side]

        if 0 <= r + dr < n and 0 <= c + dc < n:
            moves.append(((r + dr, c + dc, OPPOSITE[side]), steps + 1))

        for node, new_steps in moves:
            if new_steps < best.get(node, float('inf')):
                best[node] = new_steps
                heappush(queue, (new_steps, node))

    return float('inf')


def level_up(rooms, dists):

    # a block one level bigger is the room's template, filled with blocks one level smaller
    # its middle door on each side is the middle door of the middle sub block on that side
    # so its door to door distances come from a search over the template using the smaller blocks' distances

    new_dists = {}

    for name, (template, _) in rooms.items():
        n = len(template)
        m = n // 2
        middle = {'N': (0, m), 'E': (m, n - 1), 'S': (n - 1, m), 'W': (m, 0)}

        new_dists[name] = {}

        for a in SIDES:
            for b in SIDES:
                if a == b:
                    new_dists[name][(a, b)] = 0
                    continue

                target = middle[b] + (b,)
                new_dists[name][(a, b)] = grid_search(template, dists, [middle[a] + (a,)], lambda r, c, side: (r, c, side) == target)

    return new_dists


def part1(data, expansions=8):

    # the full map is way too big to build (19^10 tiles across), so work up in levels instead
    # level 0 = mundane rooms, each one just 4 doors with distances between them
    # every level up, a block is the template filled with the previous level's blocks
    # only the middle door of each side ever matters: the other spots on a block's edge never connect through
    # (checked against actually expanding the map for small numbers of expansions)
    # after 8 expansions, search room T's template with those blocks from any left door to any right door

    rooms = data
    dists = {name: door_dists(mundane) for name, (_, mundane) in rooms.items()}

    for _ in range(expansions):
        dists = level_up(rooms, dists)

    template = rooms['T'][0]
    n = len(template)

    return grid_search(template, dists, [(r, 0, 'W') for r in range(n)], lambda r, c, side: c == n - 1 and side == 'E')


def part2(data):
    return None
