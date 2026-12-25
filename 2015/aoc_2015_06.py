import re
from pathlib import Path

INPUT_PATH = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"
lines = INPUT_PATH.read_text(encoding="utf-8").splitlines()


def parse(line):
    action = "toggle" if line.startswith("toggle") else line.split()[1]
    x1, y1, x2, y2 = map(int, re.findall(r"\d+", line))
    return action, x1, y1, x2, y2


def func2():
    brightness = [[0] * 1000 for _ in range(1000)]
    for action, x1, y1, x2, y2 in map(parse, lines):
        for x in range(x1, x2 + 1):
            row = brightness[x]
            for y in range(y1, y2 + 1):
                if action == "on":
                    row[y] += 1
                elif action == "toggle":
                    row[y] += 2
                elif row[y] > 0:
                    row[y] -= 1
    return sum(map(sum, brightness))


if __name__ == "__main__":
    print(f"Solution Part B: {func2()}")
