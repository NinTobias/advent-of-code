from pathlib import Path

INPUT_PATH = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"

lines = INPUT_PATH.read_text(encoding="utf-8").splitlines()


def determine_n_digit_maximum_joltage(s: str, n: int) -> int:
    start = 0
    digits = []
    for k in range(n):
        end = len(s) - (n - k) + 1
        max_digit = -1
        max_pos = start
        for i in range(start, end):
            d = int(s[i])
            if d > max_digit:
                max_digit = d
                max_pos = i
        digits.append(str(max_digit))
        start = max_pos + 1
    return int("".join(digits))


def func1():
    return sum(determine_n_digit_maximum_joltage(line, 2) for line in lines)


def func2():
    return sum(determine_n_digit_maximum_joltage(line, 12) for line in lines)


if __name__ == "__main__":
    print(f"Solution Part A: {func1()}")
    print(f"Solution Part B: {func2()}")
