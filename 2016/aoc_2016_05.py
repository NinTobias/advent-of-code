import hashlib
from itertools import count
from pathlib import Path

INPUT_PATH = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"
door_id = INPUT_PATH.read_text(encoding="utf-8").strip()


def func2():
    password = [""] * 8
    for number in count():
        digest = hashlib.md5(f"{door_id}{number}".encode()).hexdigest()
        if digest.startswith("00000") and digest[5] in "01234567":
            position = int(digest[5])
            if not password[position]:
                password[position] = digest[6]
                if all(password):
                    return "".join(password)


if __name__ == "__main__":
    print(f"Solution Part B: {func2()}")
