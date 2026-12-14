"""Advent of Code 2026 - Day 5
https://adventofcode.com/2026/day/5
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from aoc import *  # noqa: E402,F401,F403  (ints, lines, grid, neighbors4, ...)

# Fill these in from the puzzle
EXAMPLE_PART1 = 4268
EXAMPLE_PART2 = 35332647


# Operations regex
APPEND = r"\[\d\]"
REPLACE_0 = r"\[0->\d\]"
MULTIPLY = r"\[\*\d\]"
DIVIDE = r"\[\/\d\]"
REPLACE = r"\[\d->\d\]"
OCT = r"\[oct\]"
BKSP = r"\[bksp\]"

ROOT_OPS = [APPEND, REPLACE_0]
MOD_OPS = [MULTIPLY, DIVIDE, REPLACE, OCT, BKSP]
ALL_OPS = ROOT_OPS + MOD_OPS


def parse(text: str):
    return text[:-1].split(' ')


def compute(x: int, op: str):
    if bool(re.fullmatch(APPEND, op)):
        return int(str(x) + str(op[1]))
    if bool(re.fullmatch(MULTIPLY, op)):
        return int(x * int(op[2]))
    if bool(re.fullmatch(REPLACE, op)):
        return int(str(x).replace(op[1], op[4]))
    if bool(re.fullmatch(DIVIDE, op)):
        return int(x // int(op[2])) if x != 0 else 0
    if bool(re.fullmatch(OCT, op)):
        return int(f"{x:o}")
    if bool(re.fullmatch(BKSP, op)):
        return int(str(x)[:-1]) if len(str(x)) > 1 else 0    

def part1(data):
    reachable_nums = set()
    
    root_op_pattern = re.compile("|".join(ROOT_OPS))
    available_root_operations = [s for s in data if root_op_pattern.fullmatch(s)]
    
    mod_op_pattern = re.compile("|".join(MOD_OPS))
    available_mod_operations = [s for s in data if mod_op_pattern.fullmatch(s)]
    
    all_ops = set(available_root_operations + available_mod_operations)
    
    # basically iterate on every "3 length" permutation starting with a root op
    print(available_root_operations)
    print(available_mod_operations)
    
    # BFS here (personal choice over DFS, but this lends itself well to recursion as well)
    for op in available_root_operations:
        layer_1 = compute(0, op)
        reachable_nums.add(layer_1)
        
        for i in range(2):
            for op_2 in all_ops:
                layer_2 = compute(layer_1, op_2)
                reachable_nums.add(layer_2)
                
                for op_3 in all_ops:
                    layer_3 = compute(layer_2, op_3)
                    reachable_nums.add(layer_3)
                    
    return sum(reachable_nums)
                
def part2(data):

    # every number on the screen is a state, and the screen caps at 4 digits so there's at most 10k
    # BFS again over those states
    # a button that would go over 4 digits does nothing, so that just keeps us on the same number

    reachable_nums = {0}

    all_op_pattern = re.compile("|".join(ALL_OPS))
    all_ops = set(s for s in data if all_op_pattern.fullmatch(s))

    queue = deque([0])

    while queue:
        num = queue.popleft()

        for op in all_ops:
            next_num = compute(num, op)

            if next_num > 9999:
                continue

            if next_num not in reachable_nums:
                reachable_nums.add(next_num)
                queue.append(next_num)

    return sum(reachable_nums)
