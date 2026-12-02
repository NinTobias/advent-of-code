from pathlib import Path

INPUT_PATH = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"

raw = INPUT_PATH.read_text(encoding="utf-8").split()
initial_banks = [int(bank) for bank in raw]


def redistribute(lst):
    lst = lst.copy()
    m = max(lst)
    i = lst.index(m)
    lst[i] = 0
    for j in range(1, m + 1):
        lst[(i + j) % len(lst)] += 1
    return lst


def redistribute_banks(banks):
    seen_at, cycles = {}, 0
    while (state := tuple(banks)) not in seen_at:
        seen_at[state] = cycles
        banks = redistribute(banks)
        cycles += 1
    return cycles, cycles - seen_at[state]
        

def func1():
    return redistribute_banks(initial_banks)[0]


def func2():
    return redistribute_banks(initial_banks)[1]


if __name__ == "__main__":
    print(f"Solution Part A: {func1()}")
    print(f"Solution Part B: {func2()}")