from pathlib import Path

INPUT_PATH = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"

raw = INPUT_PATH.read_text(encoding="utf-8").splitlines()
lines = [instr[1] for instr in [d.split("=") for d in raw]]
for index, instr in enumerate(lines):
    if "if" in instr:
        lines[index] = instr + " else acc"
    
steps = [eval(f"lambda acc: {expr}") for expr in lines]

def run(acc):
    for step in steps:
        acc = step(acc)
    return acc


def func1():
    return run(2026)


def func2():
    counter, sol = 0, []
    for i in range(-1000, 1000):
        if run(i) == 2026:
            counter += 1
            sol.append(i)
    print(sol)
    return counter 


if __name__ == "__main__":
    print(f"Solution Part A: {func1()}")
    print(f"Solution Part B: {func2()}")