from pathlib import Path

INPUT_PATH = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"
MOVES = {"U": (0, 1), "D": (0, -1), "L": (-1, 0), "R": (1, 0)}
KEYPAD = {
    (0, 2): "1",
    (-1, 1): "2", (0, 1): "3", (1, 1): "4",
    (-2, 0): "5", (-1, 0): "6", (0, 0): "7", (1, 0): "8", (2, 0): "9",
    (-1, -1): "A", (0, -1): "B", (1, -1): "C",
    (0, -2): "D",
}  # fmt: skip

lines = INPUT_PATH.read_text(encoding="utf-8").splitlines()


def func2():
    position = (-2, 0)
    code = ""
    for line in lines:
        for char in line:
            dx, dy = MOVES[char]
            target = (position[0] + dx, position[1] + dy)
            if target in KEYPAD:
                position = target
        code += KEYPAD[position]
    return code


if __name__ == "__main__":
    print(f"Solution Part B: {func2()}")
