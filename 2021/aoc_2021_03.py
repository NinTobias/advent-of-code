from pathlib import Path

INPUT_PATH = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"
lines = INPUT_PATH.read_text(encoding="utf-8").splitlines()


def func1():
    gamma = epsilon = ""
    for column in zip(*lines):
        has_more_ones = column.count("1") >= column.count("0")
        gamma += "1" if has_more_ones else "0"
        epsilon += "0" if has_more_ones else "1"
    return int(gamma, 2) * int(epsilon, 2)


if __name__ == "__main__":
    print(f"Solution Part A: {func1()}")
