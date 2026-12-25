from pathlib import Path

INPUT_PATH = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"
TARGET = 19690720

program = [int(value) for value in INPUT_PATH.read_text(encoding="utf-8").split(",")]


def run_program(noun, verb):
    memory = program.copy()
    memory[1], memory[2] = noun, verb
    pointer = 0
    while memory[pointer] != 99:
        opcode, a, b, target = memory[pointer : pointer + 4]
        memory[target] = memory[a] + memory[b] if opcode == 1 else memory[a] * memory[b]
        pointer += 4
    return memory[0]


def func1():
    return run_program(12, 2)


def func2():
    for noun in range(100):
        for verb in range(100):
            if run_program(noun, verb) == TARGET:
                return 100 * noun + verb


if __name__ == "__main__":
    print(f"Solution Part A: {func1()}")
    print(f"Solution Part B: {func2()}")
