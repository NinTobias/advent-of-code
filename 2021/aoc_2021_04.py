from pathlib import Path

INPUT_PATH = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"
numbers, *blocks = INPUT_PATH.read_text(encoding="utf-8").split("\n\n")
numbers = [int(number) for number in numbers.split(",")]
boards = [[[int(cell) for cell in row.split()] for row in block.splitlines()] for block in blocks]


# TODO: play bingo


if __name__ == "__main__":
    print(f"{len(numbers)} numbers, {len(boards)} boards")
