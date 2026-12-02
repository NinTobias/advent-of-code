from pathlib import Path

input_path = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"
translations = {"r": "1", "o": "2", "y": "3", "g": "4", "b": "5", "v": "6"}
instr = [int(char) for char in ("r" + input_path.read_text(encoding="utf-8"))
        .translate(str.maketrans(translations))]


def total_distance(instructions):
    return sum((instructions[i+1] - instructions[i]) % 6 or 6 for i in range(len(instructions)-1))


def func1():
    return total_distance(instr)


def func2():
    return total_distance(sorted(instr, key=lambda c: (1 - c) % 6))


if __name__ == "__main__":
    print(f"Solution Part A: {func1()}")
    print(f"Solution Part B: {func2()}")