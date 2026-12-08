"""Advent of Code 2026 - Day 2
https://adventofcode.com/2026/day/2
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

def distance(start, end):
    # location here will be any letter from the program 'r','o','y', 'g', 'b', 'v'
    legend = 'roygbv'
    return legend.index(end) - legend.index(start) if legend.index(end) > legend.index(start) else len(legend) - (legend.index(start) - legend.index(end)) 
    

def part1(data):
    current = 'r'
    distance_traveled = 0
    
    # iterate through the instructions and calculate the distance traveled
    for instruction in data[0]:
        distance_traveled += distance(current, instruction)
        current = instruction
    
    return distance_traveled


def part2(data):    
    # naive solution: calulate the distance for each remaining instruction and choose the longest
    # that's exponential in time
    
    # linear in time solution: current location then a "circular" string of the popping remaing instructions
    # the circular string is the revers of roygbv, which is vbygor.
    # start at the current location and then mofe left to right, circularly popping the program instructions
    
    # priority queue solution would be to use a heap to pop the next instruction with the longest distance from the current location
    # but that would be more complex than necessary
    
    instructions = Counter(data[0])
    circ_str = 'roygbv'
    result = ''
    
    tracker = circ_str.index('r')
    while instructions.total() > 0:
        
        if instructions[circ_str[tracker]] > 0:
            result += circ_str[tracker]
            instructions[circ_str[tracker]] -= 1
        else:
            tracker -= 1
                        
    return part1([result])
