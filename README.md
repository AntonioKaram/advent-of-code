# Advent of Code

This repo just tracks my solutions for [Advent of Code](https://adventofcode.com) in Python.

I had Claude Code build a workbench dir to pull the input from the site and be able to rapidly test / iterate / check answers, so these lines will be in every file:

```
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from aoc import *  # noqa: E402,F401,F403  (ints, lines, grid, neighbors4, ...)

# Fill these in from the puzzle text
EXAMPLE_PART1 = None
EXAMPLE_PART2 = None


def parse(text: str):
```

Disclaimer: No, I did not use AI for the solutions.
