from pathlib import Path

INPUT_PATH = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"

lines = INPUT_PATH.read_text(encoding="utf-8").splitlines()
formated_list = [line.split() for line in lines]
sorted_left_list = sorted([int(line[0]) for line in formated_list])
sorted_right_list = sorted([int(line[1]) for line in formated_list])


def func1():
    return sum(
        [abs(sorted_left_list[i] - sorted_right_list[i]) for i in range(len(sorted_left_list))]
    )


def func2():
    return sum(
        [sorted_right_list.count(location_ID) * location_ID for location_ID in sorted_left_list]
    )


if __name__ == "__main__":
    print(f"Solution Part A: {func1()}")
    print(f"Solution Part B: {func2()}")
