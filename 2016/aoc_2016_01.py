from pathlib import Path

INPUT_PATH = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"
DIRECTIONS = [(0, 1), (1, 0), (0, -1), (-1, 0)]  # north, east, south, west

instructions = INPUT_PATH.read_text(encoding="utf-8").strip().split(", ")


def func1():
    x = y = facing = 0
    for instruction in instructions:
        turn, steps = instruction[0], int(instruction[1:])
        facing = (facing + (1 if turn == "R" else -1)) % 4
        dx, dy = DIRECTIONS[facing]
        x, y = x + dx * steps, y + dy * steps
    return abs(x) + abs(y)


if __name__ == "__main__":
    print(f"Solution Part A: {func1()}")
