import math
from dataclasses import dataclass


@dataclass
class Vec2D:
    x: float
    y: float

    def __add__(self, v: 'Vec2D'):
        return Vec2D(self.x + v.x, self.y + v.y)

    def __sub__(self, v: 'Vec2D'):
        return Vec2D(self.x - v.x, self.y - v.y)


def build_graph(filename: str) -> dict[int, set[int]]:
    graph = {}
    with open(filename, "r") as f:
        for line in f:
            node1, neighbours = line.split("-")
            u = int(node1)
            if u not in graph:
                graph[u] = set()
            for node2 in neighbours.split(","):
                v = int(node2)
                if v not in graph:
                    graph[v] = set()
                graph[u].add(v)
                graph[v].add(u)

    return graph


def construct_grid(graph: dict[int, set[int]]) -> list[list[int]]:
    n = math.isqrt(len(graph))
    grid = [[-1] * n for _ in range(n)]
    visited = set()

    for node, neighbors in graph.items():
        if len(neighbors) <= 2:
            grid[0][0] = node
            visited.add(node)
            break

    assert grid[0][0] != -1

    def dfs(index: int, n: int):
        """Backtracking recursion to construct a valid grid from the graph"""
        if index >= n * n:
            return True

        row = index // n
        col = index % n
        if row > 0 and col > 0:
            top = grid[row - 1][col]
            left = grid[row][col - 1]
            candidates = graph[top].intersection(graph[left])
        elif row > 0:
            candidates = graph[grid[row - 1][col]]
        elif col > 0:
            candidates = graph[grid[row][col - 1]]
        else:
            raise Exception("What? Not scientifically possible!")

        is_corner = row in [0, n - 1] and col in [0, n - 1]
        is_edge = row in [0, n - 1] or col in [0, n - 1]
        for cand in candidates.difference(visited):
            degree = len(graph[cand])
            if is_corner and degree != 2:
                continue
            if not is_corner and is_edge and degree != 3:
                continue
            if not is_edge and degree != 4:
                continue

            grid[row][col] = cand
            visited.add(cand)
            if dfs(index + 1, n):
                return True
            visited.discard(cand)
            grid[row][col] = -1

        return False

    dfs(1, n)
    return grid


def build_node_to_coord_map(grid: list[list[int]]) -> dict[int, Vec2D]:
    coords = {}
    n = len(grid)
    for x in range(n):
        for y in range(n):
            coords[grid[x][y]] = Vec2D(x, y)
    return coords


def find_affine_transform(coords: dict[int, Vec2D],
                          p1: Vec2D,
                          p2: Vec2D,
                          p3: Vec2D,) -> tuple[list[list[int]], list[int]]:
    # TODO: WIP (still broken)

    # Points 1,2,3 in the transformed space
    p1p = coords[1]
    p2p = coords[2]
    p3p = coords[3]

    d12 = p2 - p1
    d13 = p3 - p1
    det = d12.x * d13.y - d12.y * d13.x

    A_inv_x = lambda p: (d13.y * p.x - d12.y * p.y) / det
    A_inv_y = lambda p: (-d13.x * p.x + d12.x * p.y) / det

    d12p = p2p - p1p
    d13p = p3p - p1p

    a = A_inv_x(d12p)
    b = A_inv_y(d12p)
    c = A_inv_x(d13p)
    d = A_inv_y(d13p)
    Q = [[a, b], [c, d]]
    print(Q)
    b = [
        p1p.x - (a * p1p.x + b * p1p.y),
        p1p.y - (c * p1p.x + d * p1p.y),
    ]

    return Q, b


def main():
    # Test
    target = 7
    filename = "test.txt"
    p1 = Vec2D(11, 20)
    p2 = Vec2D(10, 22)
    p3 = Vec2D(12, 20)

    # Input
    #target = 2026
    #filename = "input.txt"
    #p1 = (47, 30)
    #p2 = (29, 59)
    #p3 = (56, 35)

    coords = build_node_to_coord_map(
        construct_grid(build_graph(filename)))

    Q, b = find_affine_transform(coords, p1, p2, p3)
    pt = coords[target]
    x = Q[0][0] * (pt.x - b[0]) + Q[1][0] * (pt.y - b[1])
    y = Q[0][1] * (pt.x - b[0]) + Q[1][1] * (pt.y - b[1])
    print(f"Coordinates = ({x}, {y})")


if __name__ == "__main__":
    main()
