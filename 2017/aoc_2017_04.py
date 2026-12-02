from collections import Counter
from pathlib import Path

INPUT_PATH = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"

raw = INPUT_PATH.read_text(encoding="utf-8").splitlines()
lines = [passphrase.split() for passphrase in raw]


def test_phrase(phrase):
    return len(Counter(phrase)) == len(phrase)


def is_permutation(s1: str, s2: str) -> bool:
    if len(s1) != len(s2):
        return False
    return Counter(s1) == Counter(s2)


def test_permutable_phrase(phrase):
    return not any(is_permutation(comp[0], comp[1]) for comp in [(x, y) for index1, x in enumerate(phrase) for index2, y in enumerate(phrase) if index1 != index2])


def func1():
    return sum(test_phrase(passphrase) for passphrase in lines)


def func2():
    return sum(test_permutable_phrase(passphrase) for passphrase in lines)


if __name__ == "__main__":
    print(f"Solution Part A: {func1()}")
    print(f"Solution Part B: {func2()}")