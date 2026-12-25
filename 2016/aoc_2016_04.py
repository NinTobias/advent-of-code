import re
from pathlib import Path
from string import ascii_lowercase as ALPHABET

INPUT_PATH = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"
lines = INPUT_PATH.read_text(encoding="utf-8").splitlines()
rooms = [re.fullmatch(r"([a-z-]+)-(\d+)\[([a-z]+)\]", line).groups() for line in lines]


def checksum(name):
    letters = name.replace("-", "")
    ranking = sorted(set(letters), key=lambda char: (-letters.count(char), char))
    return "".join(ranking[:5])


def real_rooms():
    return [(name, int(sector)) for name, sector, check in rooms if checksum(name) == check]


def decrypt(name, sector):
    shift = sector % 26
    return name.translate(str.maketrans(ALPHABET + "-", ALPHABET[shift:] + ALPHABET[:shift] + " "))


def func1():
    return sum(sector for _, sector in real_rooms())


def func2():
    return next(sector for name, sector in real_rooms() if "northpole" in decrypt(name, sector))


if __name__ == "__main__":
    print(f"Solution Part A: {func1()}")
    print(f"Solution Part B: {func2()}")
