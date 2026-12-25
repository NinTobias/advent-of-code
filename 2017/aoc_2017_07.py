from pathlib import Path

INPUT_PATH = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"

lines = INPUT_PATH.read_text(encoding="utf-8").splitlines()
stuff = [
    (split_line[0], int(split_line[1][1:-1]), [child.strip(",") for child in split_line[3:]])
    for split_line in [line.split(" ") for line in lines]
]
nodes = {name: (weight, children) for name, weight, children in stuff}


def find_weight(name):
    weight, children = nodes[name]
    return weight + sum(find_weight(child) for child in children)


def find_different(l : list[int]):
    if l[0] == l[1]:
        return 2, l[2]-l[0]
    elif l[0] == l[2]:
        return 1, l[1]-l[0]
    else:
        return 0, l[0]-l[1]


def func1():
    parents = {node[0] for node in stuff}
    children = {child for node in stuff for child in node[2]}
    return set.difference(parents, children).pop()


def func2():
    for name in nodes:
        # if the node is a leaf node, go to the next node
        if not (children := nodes[name][1]):
            continue
        sums_of_children = [find_weight(child) for child in children]
        # if all the children have the same value, go to the next node
        if len(set(sums_of_children)) == 1:
            continue
        zipped = list(zip(children, sums_of_children))
        print(zipped)
        different, difference = find_different(sums_of_children)
        print(nodes[zipped[different][0]])
        return(nodes[zipped[different][0]][0] - difference) 


if __name__ == "__main__":
    print(f"Solution Part A: {func1()}")
    print(f"Solution Part B: {func2()}")