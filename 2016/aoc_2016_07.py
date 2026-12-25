import re
from pathlib import Path

INPUT_PATH = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"
lines = INPUT_PATH.read_text(encoding="utf-8").splitlines()


def has_abba(string):
    return any(
        a == d and b == c and a != b
        for a, b, c, d in zip(string, string[1:], string[2:], string[3:])
    )


def supports_tls(address):
    # Every second part is the content of a pair of square brackets
    parts = re.split(r"[\[\]]", address)
    outside, inside = parts[::2], parts[1::2]
    return any(map(has_abba, outside)) and not any(map(has_abba, inside))


def func1():
    return sum(supports_tls(line) for line in lines)


if __name__ == "__main__":
    print(f"Solution Part A: {func1()}")
