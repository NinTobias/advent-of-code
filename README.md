# Advent of Code

My Python solutions to [Advent of Code](https://adventofcode.com), a yearly series of programming puzzles. Each puzzle has two parts, and the second one usually needs a more general or faster approach.

I use the puzzles to practise algorithms and data structures. I also go back and refactor solutions, which you can follow in the commit history.

## Selected solutions

| Puzzle | Technique |
| --- | --- |
| [2025, day 10](2025/aoc_2025_10.py) | Bitmasks with XOR for part A, integer linear programming with SciPy for part B |
| [2025, day 9](2025/aoc_2025_09.py) | Computational geometry: largest rectangle inside a polygon, with Shapely |
| [2025, day 8](2025/aoc_2025_08.py) | Union-find to cluster points by distance |
| [2025, day 7](2025/aoc_2025_07.py) | Dynamic programming to count paths without listing them |
| [2025, day 5](2025/aoc_2025_05.py) | Sorting and merging intervals |
| [2025, day 3](2025/aoc_2025_03.py) | Greedy choice of the largest n-digit number from a sequence of digits |
| [2017, day 6](2017/aoc_2017_06.py) | Cycle detection with a dictionary of seen states |
| [2017, day 5](2017/aoc_2017_05.py) | One simulation for both parts, controlled by a threshold |

## Progress

| Year | Both parts solved | One part solved |
| --- | --- | --- |
| [2026](2026) | 1, 2, 5, 11 | 3, 4 |
| [2025](2025) | 1–10 | 11 |
| [2024](2024) | 1–5, 7 | 6 |
| [2023](2023) | 1, 2 | 3, 4 |
| [2022](2022) | 1–6, 8 | 9 |
| [2021](2021) | 1, 2 | 3 |
| [2020](2020) | 1–6 | 7 |
| [2019](2019) | 1–3 | |
| [2018](2018) | 1–3 | |
| [2017](2017) | 1, 2, 4–7 | 3 |
| [2016](2016) | 3, 4, 6 | 1, 2, 5, 7 |
| [2015](2015) | 1–5, 7 | 6 |

Unfinished parts are marked with a `TODO` or left out. I restructured the scripts from before 2022 with the help of the AI assistant Claude.

## Running a solution

You need Python 3.9 or later.

```bash
git clone https://github.com/NinTobias/advent-of-code.git
cd advent-of-code
pip install -r requirements.txt
```

Puzzle inputs are different for every user, so you need your own. Save it in the `Inputs` folder of that year, under the same name as the script. Git ignores this folder.

```
2025/
├── Inputs/
│   └── aoc_2025_01.txt
└── aoc_2025_01.py
```

Then run the script:

```bash
python 2025/aoc_2025_01.py
```

`func1()` solves part A and `func2()` solves part B.

## Libraries

Most solutions use only the standard library. [NumPy](https://numpy.org), [SciPy](https://scipy.org) and [Shapely](https://shapely.readthedocs.io) are used where they fit the problem.
