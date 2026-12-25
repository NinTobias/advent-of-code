from pathlib import Path

INPUT_PATH = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"
MOVES = {"U": (0, 1), "D": (0, -1), "L": (-1, 0), "R": (1, 0)}

lines = INPUT_PATH.read_text(encoding="utf-8").splitlines()
wires = [line.split(",") for line in lines]


def trace(wire):
    """Return every point of a wire with the number of steps to reach it first."""
    x = y = steps = 0
    points = {}
    for path in wire:
        dx, dy = MOVES[path[0]]
        for _ in range(int(path[1:])):
            x, y, steps = x + dx, y + dy, steps + 1
            points.setdefault((x, y), steps)
    return points


def func1():
    points1, points2 = map(trace, wires)
    return min(abs(x) + abs(y) for x, y in points1.keys() & points2.keys())


def func2():
    points1, points2 = map(trace, wires)
    return min(points1[point] + points2[point] for point in points1.keys() & points2.keys())


if __name__ == "__main__":
    print(f"Solution Part A: {func1()}")
    print(f"Solution Part B: {func2()}")
