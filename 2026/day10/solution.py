"""Advent of Code 2026 - Day 10
https://adventofcode.com/2026/day/10
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from aoc import *  # noqa: E402,F401,F403  (ints, lines, grid, neighbors4, ...)

# Fill these in from the puzzle text so `python3 run.py 10 --check` can verify you.
EXAMPLE_PART1 = 48384
EXAMPLE_PART2 = 21 * 16 * 34


def parse(text: str):
    return [grid(region) for region in blocks(text)]


def bfs(start, region):
    dists = {start: 0}
    queue = deque([start])

    while queue:
        pos = queue.popleft()

        for next_pos in neighbors4(pos):
            if region.get(next_pos, '#') != '#' and next_pos not in dists:
                dists[next_pos] = dists[pos] + 1
                queue.append(next_pos)

    return dists


def fewest_moves(region):

    # robots are all the same, so it only matters which robot ends up in which shelter
    # if one robot would walk through another, they can just swap jobs (the blocked one keeps going, the other stops) for the same total
    # so it's the easiest way to pair robots with shelters but 12! pairings is too many -> dp over (next robot, shelters already taken)

    robots = [pos for pos, tile in region.items() if tile == '@']
    shelters = [pos for pos, tile in region.items() if tile == 'S']

    robot_dists = [bfs(robot, region) for robot in robots]

    @cache
    def best(i, taken):
        if i == len(robots):
            return 0

        cheapest = float('inf')

        for j, shelter in enumerate(shelters):
            if taken & (1 << j) or shelter not in robot_dists[i]:
                continue

            cheapest = min(cheapest, robot_dists[i][shelter] + best(i + 1, taken | (1 << j)))

        return cheapest

    return best(0, 0)


def part1(data):
    return prod(fewest_moves(region) for region in data)


DIRECTIONS = [(-1, 0), (1, 0), (0, -1), (0, 1)]


def compartment(robot, region):

    # every robot is walled off in its own little maze with exactly 1 shelter, so robots never bump into each other
    # number the maze's tiles, then moves[d][i] = where a robot on tile i ends up after instruction d

    tiles = list(bfs(robot, region))
    index = {pos: i for i, pos in enumerate(tiles)}

    moves = [[index.get((pos[0] + dr, pos[1] + dc), i) for i, pos in enumerate(tiles)] for dr, dc in DIRECTIONS]
    start = index[robot]
    goal = next(i for i, pos in enumerate(tiles) if region[pos] == 'S')

    return moves, start, goal


def pair_dists(comp_a, comp_b):

    # exact fewest instructions to get 2 robots into their shelters together, from every pair of tiles
    # BFS backwards from (shelter, shelter) over reversed moves

    moves_a, _, goal_a = comp_a
    moves_b, _, goal_b = comp_b

    came_from = defaultdict(list)

    for a in range(len(moves_a[0])):
        for b in range(len(moves_b[0])):
            for d in range(4):
                came_from[(moves_a[d][a], moves_b[d][b])].append((a, b))

    dists = {(goal_a, goal_b): 0}
    queue = deque([(goal_a, goal_b)])

    while queue:
        state = queue.popleft()

        for prev in came_from[state]:
            if prev not in dists:
                dists[prev] = dists[state] + 1
                queue.append(prev)

    return dists


def broadcast_moves(region):

    # state = which tile every robot is on. plain BFS over that blows up with 12 robots (millions of states)
    # A* instead: any 2 robots on their own already need pair_dists instructions, so the max over all pairs
    # never overestimates and it's a really tight guess -> only a few hundred states get looked at

    robots = sorted(pos for pos, tile in region.items() if tile == '@')
    comps = [compartment(robot, region) for robot in robots]

    pairs = [(a, b, pair_dists(comps[a], comps[b])) for a, b in combinations(range(len(comps)), 2)]

    def guess(state):
        return max((dists.get((state[a], state[b]), float('inf')) for a, b, dists in pairs), default=0)

    start = tuple(comp[1] for comp in comps)
    goal = tuple(comp[2] for comp in comps)

    best = {start: 0}
    queue = [(guess(start), 0, start)]

    while queue:
        _, steps, state = heappop(queue)

        if state == goal:
            return steps

        if steps > best[state]:
            continue

        for d in range(4):
            next_state = tuple(comp[0][d][tile] for comp, tile in zip(comps, state))

            if steps + 1 < best.get(next_state, float('inf')):
                best[next_state] = steps + 1
                heappush(queue, (steps + 1 + guess(next_state), steps + 1, next_state))

    return None


def part2(data):
    return prod(broadcast_moves(region) for region in data)
