import re
from pathlib import Path

INPUT_PATH = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"
OPERATORS = {"NOT": "~", "AND": "&", "OR": "|", "LSHIFT": "<<", "RSHIFT": ">>"}

lines = INPUT_PATH.read_text(encoding="utf-8").splitlines()


def to_python(line):
    """Turn an instruction such as 'x AND y -> d' into the assignment 'd_ = (x_ & y_) % 65536'."""
    source, target = line.split(" -> ")
    for name, symbol in OPERATORS.items():
        source = source.replace(name, symbol)
    # The underscore avoids clashes with keywords such as "if", "in", "is" and "as"
    source = re.sub(r"[a-z]+", lambda wire: wire[0] + "_", source)
    return f"{target}_ = ({source}) % 65536"


def run_circuit(instructions):
    wires = {}
    pending = [to_python(line) for line in instructions]
    while pending:
        waiting = []
        for statement in pending:
            try:
                exec(statement, {}, wires)
            except NameError:
                waiting.append(statement)
        pending = waiting
    return wires["a_"]


def func1():
    return run_circuit(lines)


def func2():
    others = [line for line in lines if not line.endswith(" -> b")]
    return run_circuit([*others, f"{func1()} -> b"])


if __name__ == "__main__":
    print(f"Solution Part A: {func1()}")
    print(f"Solution Part B: {func2()}")
