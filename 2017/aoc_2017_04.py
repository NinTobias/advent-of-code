from collections import Counter
from pathlib import Path

INPUT_PATH = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"

raw = INPUT_PATH.read_text(encoding="utf-8").splitlines()
lines = [passphrase.split() for passphrase in raw]


def has_no_duplicates(phrase):
    return len(set(phrase)) == len(phrase)


def func1():
    return sum(has_no_duplicates(passphrase) for passphrase in lines)


def func2():
    return sum(
        has_no_duplicates(["".join(sorted(word)) for word in passphrase]) 
        for passphrase in lines
    )


if __name__ == "__main__":
    print(f"Solution Part A: {func1()}")
    print(f"Solution Part B: {func2()}")