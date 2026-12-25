from pathlib import Path

INPUT_PATH = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"

lines = INPUT_PATH.read_text(encoding="utf-8").splitlines()

def traverse(grid):
    counter = 0
    for x in range(len(grid)):
        for y in range(len(grid)):
            if grid[x][y] == '.':
                continue
            counter += check_number_of_squares(grid, x, y)
    return counter


def check_number_of_squares(grid, x_offset, y_offset):
    # from the top left corner, try to find three other corners
    counter = 0
    for i in range(1, min(len(grid) - x_offset, len(grid) - y_offset)):
        if grid[x_offset][y_offset+i] == grid[x_offset+i][y_offset] == grid[x_offset+i][y_offset+i] == '#':
            counter += 1
    return counter


def func1():
    print(traverse(lines))


def func2():
    pass


if __name__ == "__main__":
    print(f"Solution Part A: {func1()}")
    print(f"Solution Part B: {func2()}")