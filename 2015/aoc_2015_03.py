from pathlib import Path

INPUT_PATH = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"
MOVES = {"^": (0, 1), "v": (0, -1), "<": (-1, 0), ">": (1, 0)}

directions = INPUT_PATH.read_text(encoding="utf-8").strip()


def visited_houses(path):
    x = y = 0
    houses = {(0, 0)}
    for char in path:
        dx, dy = MOVES[char]
        x, y = x + dx, y + dy
        houses.add((x, y))
    return houses


def func1():
    return len(visited_houses(directions))


def func2():
    return len(visited_houses(directions[::2]) | visited_houses(directions[1::2]))


if __name__ == "__main__":
    print(f"Solution Part A: {func1()}")
    print(f"Solution Part B: {func2()}")
