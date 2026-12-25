from math import inf
from pathlib import Path

INPUT_PATH = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"

lines = INPUT_PATH.read_text(encoding="utf-8").split(" ") + [""]

def parse_buttons(possible_values=None, cutoff=None):
    possible_values = [0] if possible_values is None else possible_values
    sol = set()

    for value in possible_values:
        text = str(value)
        candidates = {
            "[4]": int(text + "4"),
            "[6]": int(text + "6"),
            "[*9]": value * 9,
            "[*7]": value * 7,
            "[/2]": value // 2,
            "[1->9]": int(text.replace("1", "9")),
            "[0->9]": int(text.replace("0", "9")),
            "[oct]": int(oct(value)[2:]),
            "[bksp]": int(text[-1]) if len(text) > 1 else 0,
        }

        for instr in lines:
            if instr in candidates:
                candidate = candidates[instr]
                sol.add(candidate if candidate < cutoff else 0)

    return sum(sol), list(sol)


def func1():
    possible_values = [0]
    for _ in range(3):
        _, possible_values = parse_buttons(possible_values=possible_values, cutoff=inf)
    return sum(possible_values)


def func2():
    possible_values = [0]
    current_max = 0
    while True:
        total, possible_values = parse_buttons(possible_values=possible_values, cutoff=9999)
        if total == current_max:
            return total
        current_max = total
    

if __name__ == "__main__":
    print(f"Solution Part A: {func1()}")
    print(f"Solution Part B: {func2()}")