"""Small helpers that come up constantly in Advent of Code.

Imported in every solution with `from aoc import *`.
"""
from __future__ import annotations

import re
from collections import Counter, defaultdict, deque  # noqa: F401
from functools import cache, lru_cache  # noqa: F401
from heapq import heappop, heappush  # noqa: F401
from itertools import combinations, permutations, product  # noqa: F401
from math import gcd, lcm, prod  # noqa: F401

try:
    from itertools import pairwise
except ImportError:  # Python < 3.10
    def pairwise(it):
        it = list(it)
        return zip(it, it[1:])

__all__ = [
    "Counter", "defaultdict", "deque", "cache", "lru_cache", "heappop", "heappush",
    "combinations", "pairwise", "permutations", "product", "gcd", "lcm", "prod", "re",
    "lines", "blocks", "ints", "grid", "find", "neighbors4", "neighbors8",
    "DIRS4", "DIRS8", "in_bounds", "show_grid",
]

# Directions as (row, col) deltas: up, right, down, left
DIRS4 = [(-1, 0), (0, 1), (1, 0), (0, -1)]
DIRS8 = DIRS4 + [(-1, -1), (-1, 1), (1, -1), (1, 1)]


def lines(text: str) -> list[str]:
    """Non-empty-trailing list of lines."""
    return text.rstrip("\n").split("\n")


def blocks(text: str) -> list[str]:
    """Split input on blank lines (for multi-section inputs)."""
    return text.rstrip("\n").split("\n\n")


def ints(s: str) -> list[int]:
    """All integers in a string, including negatives: 'x=-3, y=12' -> [-3, 12]."""
    return [int(x) for x in re.findall(r"-?\d+", s)]


def grid(text: str) -> dict[tuple[int, int], str]:
    """Parse a character grid into {(row, col): char}."""
    return {(r, c): ch for r, row in enumerate(lines(text)) for c, ch in enumerate(row)}


def find(g: dict, target: str) -> list[tuple[int, int]]:
    """All positions in a grid dict holding `target`."""
    return [p for p, ch in g.items() if ch == target]


def neighbors4(p: tuple[int, int]):
    r, c = p
    return [(r + dr, c + dc) for dr, dc in DIRS4]


def neighbors8(p: tuple[int, int]):
    r, c = p
    return [(r + dr, c + dc) for dr, dc in DIRS8]


def in_bounds(p: tuple[int, int], rows: int, cols: int) -> bool:
    return 0 <= p[0] < rows and 0 <= p[1] < cols


def show_grid(g: dict, default: str = ".") -> None:
    """Print a grid dict (handy for debugging)."""
    rs = [r for r, _ in g]
    cs = [c for _, c in g]
    for r in range(min(rs), max(rs) + 1):
        print("".join(str(g.get((r, c), default)) for c in range(min(cs), max(cs) + 1)))
