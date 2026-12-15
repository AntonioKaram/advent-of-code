"""Advent of Code 2026 - Day 9
https://adventofcode.com/2026/day/9
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from aoc import *  # noqa: E402,F401,F403  (ints, lines, grid, neighbors4, ...)

# Fill these in from the puzzle text
EXAMPLE_PART1 = 290521
EXAMPLE_PART2 = 662985


# which directions each trace connects to, as (row, col) steps
SHAPES = {
    '|': {(-1, 0), (1, 0)},
    '-': {(0, -1), (0, 1)},
    'F': {(1, 0), (0, 1)},
    '7': {(1, 0), (0, -1)},
    'L': {(-1, 0), (0, 1)},
    'J': {(-1, 0), (0, -1)},
}

PRINT_TIMES = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}


def parse(text: str):
    return grid(text)


def possible(pos, d, board, options):

    # returns (could this tile connect in direction d, could it not connect in direction d)
    # obstructions and off the board never connect

    if board.get(pos, '#') == '#':
        return False, True

    might_connect = any(d in SHAPES[shape] for shape in options[pos])
    might_not = any(d not in SHAPES[shape] for shape in options[pos])

    return might_connect, might_not


def part1(data):

    # every damaged tile starts out as any of the 6 shapes
    # a shape only stays if every side agrees with the neighbor:
    # if it connects toward a neighbor, that neighbor has to be able to connect back, and same for not connecting
    # whenever a tile loses options, recheck its damaged neighbors. stop when nothing changes
    # anything left with exactly 1 option is deduced

    board = data
    options = {}

    for pos, tile in board.items():
        if tile == '.':
            options[pos] = set(SHAPES)
        elif tile != '#':
            options[pos] = {tile}

    queue = deque(pos for pos, tile in board.items() if tile == '.')

    while queue:
        pos = queue.popleft()
        keep = set()

        for shape in options[pos]:
            fits = True

            for d in DIRS4:
                neighbor = (pos[0] + d[0], pos[1] + d[1])
                back = (-d[0], -d[1])
                might_connect, might_not = possible(neighbor, back, board, options)

                if d in SHAPES[shape] and not might_connect:
                    fits = False
                if d not in SHAPES[shape] and not might_not:
                    fits = False

            if fits:
                keep.add(shape)

        if keep != options[pos]:
            options[pos] = keep

            for neighbor in neighbors4(pos):
                if board.get(neighbor) == '.':
                    queue.append(neighbor)

    total_time = 0

    for (row, col), shapes in options.items():
        if len(shapes) == 1:
            total_time += PRINT_TIMES[next(iter(shapes))] * (1 + row + 1000 * col)

    return total_time


class Contradiction(Exception):
    pass


def wire_key(a, b):
    return (a, b) if a < b else (b, a)


def find(parent, x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


def set_wire(state, wire, value, queue):

    # value is 1 (connected) or 0 (not connected)
    # connected wires get joined into paths (union find). each path remembers its 2 ends
    # if a path's 2 ends are next to each other, that wire would close a small loop, so it has to be 0
    # (unless the path already has every trace in it, then it's the final wire closing the big loop)

    wires, parent, ends, size = state['wires'], state['parent'], state['ends'], state['size']

    if wires[wire] is not None:
        if wires[wire] != value:
            raise Contradiction
        return

    wires[wire] = value
    queue.extend(wire)

    if value == 0:
        return

    a, b = wire
    root_a, root_b = find(parent, a), find(parent, b)

    if root_a == root_b:
        if size[root_a] != state['num_traces']:
            raise Contradiction
        state['closed'] = True
        return

    end_a = ends[root_a][1] if ends[root_a][0] == a else ends[root_a][0]
    end_b = ends[root_b][1] if ends[root_b][0] == b else ends[root_b][0]

    parent[root_a] = root_b
    size[root_b] += size[root_a]
    ends[root_b] = (end_a, end_b)

    shortcut = wire_key(end_a, end_b)

    if size[root_b] != state['num_traces'] and wires.get(shortcut, 0) is None:
        set_wire(state, shortcut, 0, queue)


def propagate(state, queue):

    # same idea as part 1 but per wire: every trace needs exactly 2 connected wires
    # 2 already connected -> the rest are 0. only 2 left that could be -> both are 1

    wires, incident = state['wires'], state['incident']

    while queue:
        pos = queue.pop()

        num_on = sum(1 for wire in incident[pos] if wires[wire] == 1)
        unknown = [wire for wire in incident[pos] if wires[wire] is None]

        if num_on > 2 or num_on + len(unknown) < 2:
            raise Contradiction

        if unknown and num_on == 2:
            for wire in unknown:
                set_wire(state, wire, 0, queue)

        elif unknown and num_on + len(unknown) == 2:
            for wire in unknown:
                set_wire(state, wire, 1, queue)


def copy_state(state):
    new_state = dict(state)

    for key in ('wires', 'parent', 'ends', 'size'):
        new_state[key] = dict(state[key])

    return new_state


def search(state):

    # propagation alone leaves a few wires unknown, so guess one (connected first, then not) and recurse
    # guess next to the trace with the fewest unknown wires so contradictions show up fast

    wires, incident = state['wires'], state['incident']

    best_wire = None
    fewest = 5

    for pos, pos_wires in incident.items():
        unknown = [wire for wire in pos_wires if wires[wire] is None]

        if unknown and len(unknown) < fewest:
            best_wire = unknown[0]
            fewest = len(unknown)

    if best_wire is None:
        return state if state['closed'] else None

    for value in (1, 0):
        new_state = copy_state(state)
        queue = []

        try:
            set_wire(new_state, best_wire, value, queue)
            propagate(new_state, queue)
        except Contradiction:
            continue

        solved = search(new_state)

        if solved:
            return solved

    return None


def part2(data):

    # every non obstruction tile has to be part of one giant closed loop
    # think of it as wires between neighboring traces: each wire is connected, not connected, or unknown
    # fill in what the intact traces force, propagate, then guess + backtrack on whatever's left

    board = data
    traces = [pos for pos, tile in board.items() if tile != '#']

    incident = {pos: [] for pos in traces}

    for pos in traces:
        for neighbor in neighbors4(pos):
            if board.get(neighbor, '#') != '#':
                incident[pos].append(wire_key(pos, neighbor))

    state = {
        'wires': {wire: None for pos in traces for wire in incident[pos]},
        'parent': {pos: pos for pos in traces},
        'ends': {pos: (pos, pos) for pos in traces},
        'size': {pos: 1 for pos in traces},
        'incident': incident,
        'num_traces': len(traces),
        'closed': False,
    }

    queue = []

    for pos in traces:
        tile = board[pos]

        if tile == '.':
            queue.append(pos)
            continue

        for d in DIRS4:
            neighbor = (pos[0] + d[0], pos[1] + d[1])
            wire = wire_key(pos, neighbor)

            if wire in state['wires']:
                set_wire(state, wire, 1 if d in SHAPES[tile] else 0, queue)

    propagate(state, queue)
    solved = search(state)

    total_time = 0

    for pos in traces:
        directions = set()

        for wire in incident[pos]:
            if solved['wires'][wire] == 1:
                other = wire[1] if wire[0] == pos else wire[0]
                directions.add((other[0] - pos[0], other[1] - pos[1]))

        shape = next(s for s, connects in SHAPES.items() if connects == directions)
        total_time += PRINT_TIMES[shape] * (1 + pos[0] + 1000 * pos[1])

    return total_time
