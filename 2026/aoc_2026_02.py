from pathlib import Path

INPUT_PATH = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"
TRANSLATIONS = {"r": "1", "o": "2", "y": "3", "g": "4", "b": "5", "v": "6"}

raw = "r" + INPUT_PATH.read_text(encoding="utf-8")
instr = [int(char) for char in raw.translate(str.maketrans(TRANSLATIONS))]


def total_distance(instructions):
    return sum(
        (instructions[i + 1] - instructions[i]) % 6 or 6 for i in range(len(instructions) - 1)
    )


def func1():
    return total_distance(instr)


def func2():
    return total_distance(sorted(instr, key=lambda c: (1 - c) % 6))


if __name__ == "__main__":
    print(f"Solution Part A: {func1()}")
    print(f"Solution Part B: {func2()}")
