import re
from pathlib import Path

INPUT_PATH = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"
lines = INPUT_PATH.read_text(encoding="utf-8").splitlines()
# The first bag of a rule is the outer one, all others are its contents
rules = [re.findall(r"(\w+ \w+) bags?\b", line) for line in lines]


def func1():
    found = {"shiny gold"}
    current = found
    while current:
        current = {outer for outer, *inner in rules if current.intersection(inner)} - found
        found = found | current
    return len(found) - 1


if __name__ == "__main__":
    print(f"Solution Part A: {func1()}")
