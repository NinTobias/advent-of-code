import re
from pathlib import Path

INPUT_PATH = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"
REQUIRED_FIELDS = {"byr", "iyr", "eyr", "hgt", "hcl", "ecl", "pid"}
EYE_COLORS = {"amb", "blu", "brn", "gry", "grn", "hzl", "oth"}

blocks = INPUT_PATH.read_text(encoding="utf-8").split("\n\n")
passports = [dict(field.split(":") for field in block.split()) for block in blocks]


def has_required_fields(passport):
    return REQUIRED_FIELDS <= passport.keys()


def has_valid_height(height):
    value, unit = height[:-2], height[-2:]
    if unit == "cm":
        return 150 <= int(value) <= 193
    if unit == "in":
        return 59 <= int(value) <= 76
    return False


def has_valid_values(passport):
    return (
        1920 <= int(passport["byr"]) <= 2002
        and 2010 <= int(passport["iyr"]) <= 2020
        and 2020 <= int(passport["eyr"]) <= 2030
        and has_valid_height(passport["hgt"])
        and re.fullmatch(r"#[0-9a-f]{6}", passport["hcl"]) is not None
        and passport["ecl"] in EYE_COLORS
        and re.fullmatch(r"\d{9}", passport["pid"]) is not None
    )


def func1():
    return sum(has_required_fields(passport) for passport in passports)


def func2():
    return sum(
        has_required_fields(passport) and has_valid_values(passport) for passport in passports
    )


if __name__ == "__main__":
    print(f"Solution Part A: {func1()}")
    print(f"Solution Part B: {func2()}")
