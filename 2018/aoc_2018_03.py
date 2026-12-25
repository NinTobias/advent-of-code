import re
from pathlib import Path

INPUT_PATH = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"
lines = INPUT_PATH.read_text(encoding="utf-8").splitlines()
claims = [tuple(map(int, re.findall(r"\d+", line))) for line in lines]


def claimed_cells(claim):
    _, left, top, width, height = claim
    return ((x, y) for x in range(left, left + width) for y in range(top, top + height))


def count_claims():
    fabric = [[0] * 1000 for _ in range(1000)]
    for claim in claims:
        for x, y in claimed_cells(claim):
            fabric[y][x] += 1
    return fabric


def func1():
    return sum(cell > 1 for row in count_claims() for cell in row)


def func2():
    fabric = count_claims()
    for claim in claims:
        if all(fabric[y][x] == 1 for x, y in claimed_cells(claim)):
            return claim[0]


if __name__ == "__main__":
    print(f"Solution Part A: {func1()}")
    print(f"Solution Part B: {func2()}")
