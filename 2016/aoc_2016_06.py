from pathlib import Path

INPUT_PATH = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"
lines = INPUT_PATH.read_text(encoding="utf-8").splitlines()
columns = ["".join(column) for column in zip(*lines)]


def func1():
    return "".join(max(set(column), key=column.count) for column in columns)


def func2():
    return "".join(min(set(column), key=column.count) for column in columns)


if __name__ == "__main__":
    print(f"Solution Part A: {func1()}")
    print(f"Solution Part B: {func2()}")
