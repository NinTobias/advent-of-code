from pathlib import Path

INPUT_PATH = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"

raw = INPUT_PATH.read_text(encoding="utf-8").splitlines()
lines = [int(line) for line in raw]


def func1():
    line = lines.copy()
    current = count = 0
    while 0 <= current < len(line):
        offset = line[current]
        line[current] += 1
        current += offset
        count += 1
    return count


def func2():
    line = lines.copy()
    current = count = 0
    while 0 <= current < len(line):
        offset = line[current]
        line[current] += -1 if offset >= 3 else 1
        current += offset
        count += 1
    return count


if __name__ == "__main__":
    print(f"Solution Part A: {func1()}")
    print(f"Solution Part B: {func2()}")