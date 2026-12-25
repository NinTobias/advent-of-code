from pathlib import Path

INPUT_PATH = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"

signal = INPUT_PATH.read_text(encoding="utf-8").strip()


def find_marker(packet_length):
    block = ""
    for index, char in enumerate(signal):
        if len(block) < packet_length:
            block += char
        elif len(set(block)) == packet_length:
            return index
        else:
            block = block[1:] + char


def func1():
    return find_marker(4)


def func2():
    return find_marker(14)


if __name__ == "__main__":
    print(f"Solution Part A: {func1()}")
    print(f"Solution Part B: {func2()}")
