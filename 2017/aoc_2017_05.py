from pathlib import Path

INPUT_PATH = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"

raw = INPUT_PATH.read_text(encoding="utf-8").splitlines()
lines = [int(line) for line in raw]


def run_simulation(threshold):
    line = lines.copy()
    current = count = 0
    length = len(line)
    while 0 <= current < length:
        offset = line[current]
        line[current] += -1 if offset >= threshold else 1
        current += offset
        count += 1
    return count


def func1():
    return run_simulation(float("inf"))


def func2():
    return run_simulation(3)


if __name__ == "__main__":
    print(f"Solution Part A: {func1()}")
    print(f"Solution Part B: {func2()}")