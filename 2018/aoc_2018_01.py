from itertools import cycle
from pathlib import Path

INPUT_PATH = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"
lines = INPUT_PATH.read_text(encoding="utf-8").splitlines()
changes = [int(line) for line in lines]


def func1():
    return sum(changes)


def func2():
    frequency = 0
    seen = {frequency}
    for change in cycle(changes):
        frequency += change
        if frequency in seen:
            return frequency
        seen.add(frequency)


if __name__ == "__main__":
    print(f"Solution Part A: {func1()}")
    print(f"Solution Part B: {func2()}")
