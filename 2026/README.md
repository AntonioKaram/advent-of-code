# Advent of Code 2026

My solutions for [Advent of Code 2026](https://adventofcode.com/2026) (12 days).

## Layout

```
dayXX/
  solution.py   ← write parse(), part1(), part2() here
  example.txt   ← paste the example from the puzzle text
  input.txt     ← your puzzle input (git-ignored)
  notes.md      ← scratch notes
aoc/            ← shared helpers (ints, lines, blocks, grid, neighbors4/8, DIRS4, ...)
run.py          ← runs a day
fetch.py        ← downloads your input
```

## Daily workflow

1. Read the puzzle and paste the example into `dayXX/example.txt`.
2. Set `EXAMPLE_PART1 = <answer from the puzzle>` at the top of `solution.py`.
3. Write `parse` and `part1`, then iterate with:
   ```bash
   uv run run.py 1 --check
   ```
4. Once the example passes, fetch your input and run it for real:
   ```bash
   uv run fetch.py 1
   uv run run.py 1 -p 1
   ```
5. Repeat for part 2.

`python3 run.py ...` works too (or `source .venv/bin/activate` first to use Python 3.13).

## run.py options

| Command | What it does |
|---|---|
| `run.py 5` | both parts on `input.txt` |
| `run.py 5 -p 2` | only part 2 |
| `run.py 5 -e` | run on `example.txt` |
| `run.py 5 --check` | run `example.txt`, compare with `EXAMPLE_PART1/2` |
| `run.py 5 -f test2.txt` | run any file inside `day05/` |

## Fetching input

Grab the `session` cookie from adventofcode.com in your browser's dev tools and
save it to `.session` (git-ignored), or `export AOC_SESSION=...`.
Optionally `export AOC_USER_AGENT="my-aoc-fetcher (contact: you@example.com)"`,
as the AoC site asks tools to identify themselves.
