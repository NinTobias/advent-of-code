from pathlib import Path

INPUT_PATH = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"
blocks = INPUT_PATH.read_text(encoding="utf-8").split("\n\n")
groups = [[set(person) for person in block.split()] for block in blocks]


def func1():
    return sum(len(set.union(*group)) for group in groups)


def func2():
    return sum(len(set.intersection(*group)) for group in groups)


if __name__ == "__main__":
    print(f"Solution Part A: {func1()}")
    print(f"Solution Part B: {func2()}")
