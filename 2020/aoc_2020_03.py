from math import prod
from pathlib import Path

INPUT_PATH = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"
SLOPES = [(1, 1), (3, 1), (5, 1), (7, 1), (1, 2)]

lines = INPUT_PATH.read_text(encoding="utf-8").splitlines()


def count_trees(right, down):
    # The map repeats to the right
    return sum(line[i * right % len(line)] == "#" for i, line in enumerate(lines[::down]))


def func1():
    return count_trees(3, 1)


def func2():
    return prod(count_trees(right, down) for right, down in SLOPES)


if __name__ == "__main__":
    print(f"Solution Part A: {func1()}")
    print(f"Solution Part B: {func2()}")
