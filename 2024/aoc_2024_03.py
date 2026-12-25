import re
from pathlib import Path

INPUT_PATH = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"

memory = "".join(INPUT_PATH.read_text(encoding="utf-8").splitlines())


def multiply_instruction(instruction: str) -> int:
    instr = instruction.replace("mul(", "").replace(")", "").split(",")
    return int(instr[0]) * int(instr[1])


def func1():
    instructions = re.findall(r"mul\(\d+,\d+\)", memory)
    return sum(multiply_instruction(instruction) for instruction in instructions)


def func2():
    instructions = re.findall(r"mul\(\d+,\d+\)|do\(\)|don't\(\)", memory)
    valid_instructions = []
    copy_element = True
    for instruction in instructions:
        if instruction == "do()":
            copy_element = True
        elif instruction == "don't()":
            copy_element = False
        elif copy_element:
            valid_instructions.append(instruction)
    return sum(multiply_instruction(instruction) for instruction in valid_instructions)


if __name__ == "__main__":
    print(f"Solution Part A: {func1()}")
    print(f"Solution Part B: {func2()}")
