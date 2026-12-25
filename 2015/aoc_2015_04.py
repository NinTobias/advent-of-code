import hashlib
from itertools import count
from pathlib import Path

INPUT_PATH = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"
secret_key = INPUT_PATH.read_text(encoding="utf-8").strip()


def find_number(prefix):
    for number in count():
        digest = hashlib.md5(f"{secret_key}{number}".encode()).hexdigest()
        if digest.startswith(prefix):
            return number


def func1():
    return find_number("00000")


def func2():
    return find_number("000000")


if __name__ == "__main__":
    print(f"Solution Part A: {func1()}")
    print(f"Solution Part B: {func2()}")
