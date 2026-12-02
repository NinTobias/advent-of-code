from pathlib import Path

INPUT_PATH = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"

raw = INPUT_PATH.read_text(encoding="utf-8").splitlines()
lines = [int(line) for line in raw]
print(lines)


def calculate_jump_steps(line):
    current, count = 0, 0
    while True:
        temp = current
        current += line[current]
        line[temp] += 1
        count += 1
        if not 0 <= current < len(line):
            break
    return count 


def calculate_jump_steps_2(line):
    current, count = 0, 0
    while True:
        temp = current
        current += line[current]
        if line[temp] > 2:
            line[temp] -= 1
        else:
            line[temp] += 1
        count += 1
        if not 0 <= current < len(line):
            break
    return count


def func1():
    return calculate_jump_steps(lines.copy())


def func2():
    return calculate_jump_steps_2(lines.copy())


if __name__ == "__main__":
    print(f"Solution Part A: {func1()}")
    print(f"Solution Part B: {func2()}")