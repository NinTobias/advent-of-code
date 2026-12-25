from pathlib import Path

INPUT_PATH = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"

line = INPUT_PATH.read_text(encoding="utf-8").strip()


def func1():
    """Compare each digit with the previous one and sum them up if they are equal"""
    sum = 0
    # enumerate to get the index of the current digit
    for index, _ in enumerate(line):
        # if the current digit is equal to the previous one, add it to the sum
        if line[index] == line[index - 1]:
            sum += int(line[index])
    return sum


def func2():
    """Compare each digit with the digit halfway around the circular list and sum them up if they are equal"""
    sum = 0
    # enumerate to get the index of the current digit
    for index, _ in enumerate(line):
        # if the current digit is equal to the digit halfway around the circular list, add it to the sum
        if line[index] == line[index - len(line) // 2]:
            sum += int(line[index])
    return sum


if __name__ == "__main__":
    print(f"Solution Part A: {func1()}")
    print(f"Solution Part B: {func2()}")
