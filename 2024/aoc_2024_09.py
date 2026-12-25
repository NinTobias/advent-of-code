from pathlib import Path

INPUT_PATH = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"

line = INPUT_PATH.read_text(encoding="utf-8").strip()


def expand_file():
    free_spaces = []
    files_with_id = []
    for i in range(len(line)):
        if i % 2 == 0:
            files_with_id.append(str(i // 2) * int(line[i]))
        else:
            free_spaces.append(int(line[i]) * ".")

    return [val for pair in zip(files_with_id, free_spaces) for val in pair]


# TODO: file IDs with more than one digit need their own blocks
def compress_file(expanded_file: str) -> str:
    """Compact the files by moving the rightmost block to the leftmost free space."""
    blocks = list(expanded_file)  # Convert string to a mutable list
    while "." in blocks:
        first_free_spot = blocks.index(".")
        rightmost_block = blocks[-1]

        if rightmost_block == ".":
            blocks.pop()
        else:
            blocks[first_free_spot] = rightmost_block
            blocks.pop()
    return "".join(blocks)


def func1():
    file = compress_file(expand_file())
    return sum(i * int(file[i]) for i in range(len(file)))


def func2():
    pass


if __name__ == "__main__":
    print(expand_file())
