from pathlib import Path

INPUT_PATH = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"
lines = INPUT_PATH.read_text(encoding="utf-8").splitlines()


def binary_search(string, size):
    """Halve the range for every character: F and L keep the lower half, B and R the upper one."""
    start, end = 0, size
    for char in string:
        middle = (start + end) // 2
        if char in "FL":
            end = middle
        else:
            start = middle
    return start


def seat_id(boarding_pass):
    return binary_search(boarding_pass[:7], 128) * 8 + binary_search(boarding_pass[7:], 8)


def func1():
    return max(seat_id(line) for line in lines)


def func2():
    ids = sorted(seat_id(line) for line in lines)
    return next(a + 1 for a, b in zip(ids, ids[1:]) if b != a + 1)


if __name__ == "__main__":
    print(f"Solution Part A: {func1()}")
    print(f"Solution Part B: {func2()}")
