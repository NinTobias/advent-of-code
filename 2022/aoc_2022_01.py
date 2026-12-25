from pathlib import Path

INPUT_PATH = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"

lines = INPUT_PATH.read_text(encoding="utf-8").splitlines()


def func1():
    totals = []
    cur_max = 0
    for line in lines:
        if line == "":
            totals.append(cur_max)
            cur_max = 0
        else:
            cur_max += int(line)
    totals.sort(reverse=True)
    return totals


if __name__ == "__main__":
    print(f"Solution Part A: {func1()[0]}")
    print(f"Solution Part B: {sum(func1()[:3])}")
