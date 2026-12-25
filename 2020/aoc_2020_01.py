from itertools import combinations
from math import prod
from pathlib import Path

INPUT_PATH = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"
lines = INPUT_PATH.read_text(encoding="utf-8").splitlines()
numbers = [int(line) for line in lines]


def find_product(count):
    return next(prod(group) for group in combinations(numbers, count) if sum(group) == 2020)


def func1():
    return find_product(2)


def func2():
    return find_product(3)


if __name__ == "__main__":
    print(f"Solution Part A: {func1()}")
    print(f"Solution Part B: {func2()}")
