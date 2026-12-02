from pathlib import Path

input_path = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"
translations = {"r": "1", "o": "2", "y": "3", "g": "4", "b": "5", "v": "6"}
instr = [int(char) for char in ("r" + input_path.read_text(encoding="utf-8"))
        .translate(str.maketrans(translations))]
sorted_instr = sorted(instr, key=lambda c: (1 - c) % 6)


def func1():
    return sum((instr[i+1] - instr[i]) % 6 or 6 for i in range(len(instr)-1))


def func2():
    return sum((sorted_instr[i+1] - sorted_instr[i]) % 6 or 6 for i in range(len(sorted_instr)-1))


if __name__ == "__main__":
    print(f"Solution Part A: {func1()}")
    print(f"Solution Part B: {func2()}")