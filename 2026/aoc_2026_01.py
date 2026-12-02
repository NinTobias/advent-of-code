import heapq
from collections import Counter
from math import prod
from operator import itemgetter
from pathlib import Path

INPUT_PATH = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"
lines = INPUT_PATH.read_text(encoding="utf-8").splitlines()
ids = list(map(int, lines))


def count_ids():
    return Counter(ids)


def func1(counted):
    largest = heapq.nlargest(3, counted.items(), key=itemgetter(1))
    return prod(ident for ident, _ in largest)


def func2(counted):
    smallest = heapq.nsmallest(3, counted.items(), key=itemgetter(1))
    return prod(ident for ident, _ in smallest)


if __name__ == "__main__":
    counted_ids = count_ids()
    print(f"Solution Part A: {func1(counted_ids)}")
    print(f"Solution Part B: {func2(counted_ids)}")

