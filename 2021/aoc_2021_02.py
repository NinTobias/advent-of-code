from pathlib import Path

INPUT_PATH = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"
lines = INPUT_PATH.read_text(encoding="utf-8").splitlines()
commands = [(direction, int(value)) for direction, value in map(str.split, lines)]


def func1():
    position = depth = 0
    for direction, value in commands:
        if direction == "forward":
            position += value
        else:
            depth += value if direction == "down" else -value
    return position * depth


def func2():
    position = depth = aim = 0
    for direction, value in commands:
        if direction == "forward":
            position += value
            depth += aim * value
        else:
            aim += value if direction == "down" else -value
    return position * depth


if __name__ == "__main__":
    print(f"Solution Part A: {func1()}")
    print(f"Solution Part B: {func2()}")
