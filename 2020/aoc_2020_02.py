from pathlib import Path

INPUT_PATH = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"
lines = INPUT_PATH.read_text(encoding="utf-8").splitlines()


def parse(line):
    limits, letter, password = line.split()
    low, high = map(int, limits.split("-"))
    return low, high, letter[0], password


def is_valid_part1(line):
    low, high, letter, password = parse(line)
    return low <= password.count(letter) <= high


def is_valid_part2(line):
    first, second, letter, password = parse(line)
    return (password[first - 1] == letter) != (password[second - 1] == letter)


def func1():
    return sum(is_valid_part1(line) for line in lines)


def func2():
    return sum(is_valid_part2(line) for line in lines)


if __name__ == "__main__":
    print(f"Solution Part A: {func1()}")
    print(f"Solution Part B: {func2()}")
