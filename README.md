<p align="center">
  <img src="assets/advent-of-code.svg" alt="A cozy winter night with a glowing Christmas tree, a star, a mug of cocoa and falling snow" width="100%">
</p>

# Advent of Code

Solutions to the [Advent of Code](https://adventofcode.com) puzzles, written as [marimo](https://marimo.io) notebooks with one notebook per day.

## Layout

```
src/aoc/                shared helper code
notebooks/<year>/       one marimo notebook per puzzle day
data/<year>/            puzzle inputs (not tracked in git)
```

## Usage

Install dependencies with `uv sync`, then start marimo:

```
uv run marimo
```

To open a specific notebook, pass its path:

```
uv run marimo edit notebooks/2015/2015_day_01.py
```

marimo is the development format. Each notebook is also exported to a Jupyter notebook (`.ipynb`) next to it, so the code can be read in the browser. GitHub's `.ipynb` preview makes the code easier to inspect than the marimo `.py` files.

## Puzzle overview

| Year | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2015 | $\color{gold}{\bigstar}$ | $\color{gold}{\bigstar}$ | $\color{gold}{\bigstar}$ | $\color{gold}{\bigstar}$ | $\color{gold}{\bigstar}$ | $\color{gold}{\bigstar}$ | $\color{gold}{\bigstar}$ | $\color{gold}{\bigstar}$ | $\color{gold}{\bigstar}$ | $\color{gold}{\bigstar}$ |   | $\color{gold}{\bigstar}$ |   | $\color{gold}{\bigstar}$ | $\color{gold}{\bigstar}$ | $\color{gold}{\bigstar}$ | $\color{gold}{\bigstar}$ | $\color{gold}{\bigstar}$ |   |   |   |   |   |   |   |
| 2025 | $\color{gold}{\bigstar}$ | $\color{gold}{\bigstar}$ | $\color{gold}{\bigstar}$ | $\color{gold}{\bigstar}$ | $\color{gold}{\bigstar}$ | $\color{gold}{\bigstar}$ | $\color{gold}{\bigstar}$ | $\color{gold}{\bigstar}$ | $\color{gold}{\bigstar}$ | $\color{gold}{\bigstar}$ | $\color{gold}{\bigstar}$ |   | ➖ | ➖ | ➖ | ➖ | ➖ | ➖ | ➖ | ➖ | ➖ | ➖ | ➖ | ➖ | ➖ |
| 2026 | $\color{gold}{\bigstar}$ | $\color{gold}{\bigstar}$ | $\color{gold}{\bigstar}$ | $\color{gold}{\bigstar}$ | $\color{silver}{\bigstar}$ | $\color{gold}{\bigstar}$ | $\color{silver}{\bigstar}$ | $\color{silver}{\bigstar}$ |   |   | $\color{silver}{\bigstar}$ |   | ➖ | ➖ | ➖ | ➖ | ➖ | ➖ | ➖ | ➖ | ➖ | ➖ | ➖ | ➖ | ➖ |

$\color{gold}{\bigstar}$ both parts solved · $\color{silver}{\bigstar}$ only part 1 solved

## Algorithms and tags

| Year | Puzzle | Related to algorithm? | Description / tags |
| --- | --- | --- | --- |
| 2025 | [1](notebooks/2025/2025_day_01.ipynb) | - | Modular arithmetic, circular motion |
| 2025 | [2](notebooks/2025/2025_day_02.ipynb) | - | Modular arithmetic, string processing, pattern matching |
| 2025 | [3](notebooks/2025/2025_day_03.ipynb) | - | Arithmetic |
| 2025 | [4](notebooks/2025/2025_day_04.ipynb) | Flood fill algorithm | Grid-based traversal, iterative propagation |
| 2025 | [5](notebooks/2025/2025_day_05.ipynb) | - | Interval checking, linear scan |
| 2025 | [6](notebooks/2025/2025_day_06.ipynb) | - | Matrix traversal, reverse computation, basic arithmetic |
| 2025 | [7](notebooks/2025/2025_day_07.ipynb) | DFS / BFS | Tree traversal, graph simulation |
| 2025 | [8](notebooks/2025/2025_day_08.ipynb) | MST / Kruskal's algorithm | MST, graph |
| 2025 | [9](notebooks/2025/2025_day_09.ipynb) | Graham's scan / Jarvis march | Geometry, grid-based analysis, convex hulls |
| 2025 | [10](notebooks/2025/2025_day_10.ipynb) | Simplex algorithm / Branch and Bound | Linear algebra, linear optimization, integer linear programming |
| 2025 | [11](notebooks/2025/2025_day_11.ipynb) | DFS | Graph traversal, pathfinding, directed graphs, constraint-based traversal, recursive search |
| 2025 | [12](notebooks/2025/2025_day_12.ipynb) | Bin packing / tiling problem | Bin packing problem, polyomino fitting problem, tiling problem, backtracking, CSP |
| 2026 | [1](notebooks/2026/2026_day_01.ipynb) | - | Frequency counting, sorting |
| 2026 | [2](notebooks/2026/2026_day_02.ipynb) | - | Modular arithmetic, cyclic sequences, ordering optimization |
| 2026 | [3](notebooks/2026/2026_day_03.ipynb) | - | Geometry, grid-based analysis, vector rotation, combinatorics |
| 2026 | [4](notebooks/2026/2026_day_04.ipynb) | - | String processing, periodicity, pattern matching with wildcards |
| 2026 | [6](notebooks/2026/2026_day_06.ipynb) | BFS | Graph traversal, grid reconstruction, rotations and reflections |
