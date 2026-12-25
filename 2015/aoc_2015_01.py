from pathlib import Path

INPUT_PATH = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"
instructions = INPUT_PATH.read_text(encoding="utf-8").strip()


def func1():
    return instructions.count("(") - instructions.count(")")


def func2():
    floor = 0
    for position, char in enumerate(instructions, start=1):
        floor += 1 if char == "(" else -1
        if floor == -1:
            return position


if __name__ == "__main__":
    print(f"Solution Part A: {func1()}")
    print(f"Solution Part B: {func2()}")
