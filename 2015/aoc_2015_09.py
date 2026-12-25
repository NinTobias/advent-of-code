from pathlib import Path

INPUT_PATH = Path(__file__).parent / "Inputs" / f"{Path(__file__).stem}.txt"
lines = INPUT_PATH.read_text(encoding="utf-8").splitlines()
routes = [line.split() for line in lines]
cities = sorted({city for start, _, end, _, _ in routes for city in (start, end)})


class Graph:
    def __init__(self, nodes):
        self.nodes = nodes
        self.adjacency = [[None] * len(nodes) for _ in nodes]

    def add_edge(self, start, end, weight):
        i, j = self.nodes.index(start), self.nodes.index(end)
        self.adjacency[i][j] = self.adjacency[j][i] = weight


def build_graph():
    graph = Graph(cities)
    for start, _, end, _, distance in routes:
        graph.add_edge(start, end, int(distance))
    return graph


# TODO: find the shortest route through all cities


if __name__ == "__main__":
    for row in build_graph().adjacency:
        print(row)
