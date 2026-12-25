from math import inf as INFINITY
from pathlib import Path

INPUT_PATH = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"

raw = INPUT_PATH.read_text(encoding="utf-8").splitlines()
offsets = [int(line) for line in raw]


def run_simulation(threshold):
    jumps = offsets.copy()
    position = count = 0
    length = len(jumps)
    while 0 <= position < length:
        offset = jumps[position]
        jumps[position] += -1 if offset >= threshold else 1
        position += offset
        count += 1
    return count


def func1():
    # Offsets never reach infinity, so they always increase.
    return run_simulation(threshold=INFINITY)


def func2():
    return run_simulation(threshold=3)


if __name__ == "__main__":
    print(f"Solution Part A: {func1()}")
    print(f"Solution Part B: {func2()}")
