from pathlib import Path

INPUT_PATH = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"
lines = INPUT_PATH.read_text(encoding="utf-8").splitlines()
depths = [int(line) for line in lines]


def count_increases(values):
    return sum(a < b for a, b in zip(values, values[1:]))


def func1():
    return count_increases(depths)


def func2():
    return count_increases([sum(depths[i : i + 3]) for i in range(len(depths) - 2)])


if __name__ == "__main__":
    print(f"Solution Part A: {func1()}")
    print(f"Solution Part B: {func2()}")
