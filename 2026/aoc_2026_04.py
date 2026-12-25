from pathlib import Path

INPUT_PATH = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"

lines = INPUT_PATH.read_text(encoding="utf-8").splitlines()
print(lines)

def find_minimum_instruction(barcode):
    length = len(barcode)
    for i in range(1, length+1): 
        valid = True
        windows = length // i if length % i == 0 else length // i + 1
        for j in range(1, windows):
            if not is_valid_substring(barcode[0 : i], barcode[j * i : (j+1) * i]):
                valid = False
                break
        if valid:
            if "?" in barcode:
                if i >= len(set(barcode))-1:
                    print(i)
                    return i
                valid = False
                break
            print(i)
            return i
                
    print(length)
    return length

            
    
def is_valid_substring(s1, s2):
    for i in range(min(len(s1), len(s2))):
        if (s1[i] != s2[i]) and (s1[i] != '?') and (s2[i] != '?'):
            return False
    return True


def func1():
    return sum(find_minimum_instruction(line) for line in lines)


def func2():
    pass


if __name__ == "__main__":
    print(f"Solution Part A: {func1()}")
    print(f"Solution Part B: {func2()}")