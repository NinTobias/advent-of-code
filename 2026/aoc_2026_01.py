import heapq
from math import prod
from operator import itemgetter
from pathlib import Path

cwd = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"

with open(cwd, encoding="utf-8") as f:
    lines = [int(line.rstrip("\n")) for line in f]

def build_dict():
    dictionary = {}
    for ident in lines:
        if ident in dictionary :
            dictionary [ident] += 1
        else:
            dictionary [ident] = 1
    return dictionary 

def func1(d):
    largest = heapq.nlargest(3, d.items(), key=itemgetter(1))
    return prod(ident for ident, _ in largest)

def func2(d):
    smallest = heapq.nsmallest(3, d.items(), key=itemgetter(1))
    return prod(ident for ident, _ in smallest)

if __name__ == '__main__':
    ids = build_dict()
    print(f'Solution Part A: {func1(ids)}')
    print(f'Solution Part B: {func2(ids)}')