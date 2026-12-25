from pathlib import Path

INPUT_PATH = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"
numbers = [int(number) for number in INPUT_PATH.read_text(encoding="utf-8").split()]


def is_triangle(sides):
    a, b, c = sorted(sides)
    return a + b > c


def func1():
    rows = [numbers[i : i + 3] for i in range(0, len(numbers), 3)]
    return sum(is_triangle(row) for row in rows)


def func2():
    # Triangles are listed in columns, so each block of 9 numbers holds three of them
    columns = [numbers[i + k : i + k + 7 : 3] for i in range(0, len(numbers), 9) for k in range(3)]
    return sum(is_triangle(column) for column in columns)


if __name__ == "__main__":
    print(f"Solution Part A: {func1()}")
    print(f"Solution Part B: {func2()}")
