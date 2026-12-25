from pathlib import Path

INPUT_PATH = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"
lines = INPUT_PATH.read_text(encoding="utf-8").splitlines()


def is_nice_part1(string):
    has_three_vowels = sum(string.count(vowel) for vowel in "aeiou") >= 3
    has_double_letter = any(a == b for a, b in zip(string, string[1:]))
    has_forbidden_pair = any(pair in string for pair in ("ab", "cd", "pq", "xy"))
    return has_three_vowels and has_double_letter and not has_forbidden_pair


def is_nice_part2(string):
    # str.count only counts non-overlapping pairs
    has_repeated_pair = any(string.count(a + b) > 1 for a, b in zip(string, string[1:]))
    has_letter_between = any(a == b for a, b in zip(string, string[2:]))
    return has_repeated_pair and has_letter_between


def func1():
    return sum(is_nice_part1(line) for line in lines)


def func2():
    return sum(is_nice_part2(line) for line in lines)


if __name__ == "__main__":
    print(f"Solution Part A: {func1()}")
    print(f"Solution Part B: {func2()}")
