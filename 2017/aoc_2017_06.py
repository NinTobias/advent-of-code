from pathlib import Path

INPUT_PATH = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"

raw = INPUT_PATH.read_text(encoding="utf-8").split()
initial_banks = [int(bank) for bank in raw]


def cyclic_add(lst):
    lst = lst.copy()
    i = lst.index(m := max(lst))
    lst[i] = 0
    for j in range(1, m + 1):
        lst[(i + j) % len(lst)] += 1
    return lst


def redistribute_banks(banks, cycle_only: bool):
    seen_at = {}
    cycles = 0
    while (state := tuple(banks)) not in seen_at:
        seen_at[state] = cycles
        banks = cyclic_add(banks)
        cycles += 1
    return cycles - seen_at[state] if cycle_only else cycles
        

def func1():
    return redistribute_banks(initial_banks, cycle_only=False)


def func2():
    return redistribute_banks(initial_banks, cycle_only=True)


if __name__ == "__main__":
    print(f"Solution Part A: {func1()}")
    print(f"Solution Part B: {func2()}")