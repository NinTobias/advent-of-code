from pathlib import Path

INPUT_PATH = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"
lines = INPUT_PATH.read_text(encoding="utf-8").splitlines()
masses = [int(line) for line in lines]


def fuel(mass):
    return mass // 3 - 2


def total_fuel(mass):
    total = 0
    while (mass := fuel(mass)) > 0:
        total += mass
    return total


def func1():
    return sum(fuel(mass) for mass in masses)


def func2():
    return sum(total_fuel(mass) for mass in masses)


if __name__ == "__main__":
    print(f"Solution Part A: {func1()}")
    print(f"Solution Part B: {func2()}")
