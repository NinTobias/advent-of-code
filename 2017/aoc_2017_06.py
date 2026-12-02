from pathlib import Path

INPUT_PATH = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"

raw = INPUT_PATH.read_text(encoding="utf-8").split()
banks = [int(bank) for bank in raw]


def cyclic_add(lst):
    lst = lst.copy()
    max_value = max(lst)
    max_index = lst.index(max_value)
    lst[max_index] = 0
    for i in range(1, max_value + 1):
        lst[(max_index + i) % len(lst)] += 1
    return lst


def redistribute_banks(lst, only_cycle=False):
    check_set = [lst]
    while True:
        cycled = cyclic_add(lst)
        if cycled not in check_set:
            check_set.append(cycled)
            lst = cycled
        else:
            check_set.append(cycled)
            return len(check_set) - 1 - only_cycle * check_set.index(cycled)
        

def func1():
    return redistribute_banks(banks, only_cycle=True)


def func2():
    return redistribute_banks(banks, only_cycle=False)


if __name__ == "__main__":
    print(f"Solution Part A: {func1()}")
    print(f"Solution Part B: {func2()}")