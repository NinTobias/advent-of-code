from itertools import combinations
from pathlib import Path

INPUT_PATH = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"
lines = INPUT_PATH.read_text(encoding="utf-8").splitlines()


def func1():
    twos = sum(any(line.count(char) == 2 for char in line) for line in lines)
    threes = sum(any(line.count(char) == 3 for char in line) for line in lines)
    return twos * threes


def func2():
    for id1, id2 in combinations(lines, 2):
        common = "".join(a for a, b in zip(id1, id2) if a == b)
        if len(common) == len(id1) - 1:
            return common


if __name__ == "__main__":
    print(f"Solution Part A: {func1()}")
    print(f"Solution Part B: {func2()}")
