from pathlib import Path

INPUT_PATH = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"
lines = INPUT_PATH.read_text(encoding="utf-8").splitlines()
boxes = [sorted(int(side) for side in line.split("x")) for line in lines]


def paper(box):
    a, b, c = box
    return 3 * a * b + 2 * b * c + 2 * a * c


def ribbon(box):
    a, b, c = box
    return 2 * a + 2 * b + a * b * c


def func1():
    return sum(paper(box) for box in boxes)


def func2():
    return sum(ribbon(box) for box in boxes)


if __name__ == "__main__":
    print(f"Solution Part A: {func1()}")
    print(f"Solution Part B: {func2()}")
