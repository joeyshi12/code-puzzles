from collections import deque


def find_distances(node: int, graph: dict[int, list[int]]) -> dict[int, int]:
    """Finds all distances from given node in the graph"""
    queue = deque([node])
    distances = {node: 0}
    dist = 1
    while queue:
        for _ in range(len(queue)):
            u = queue.popleft()
            for v in graph[u]:
                if v in distances:
                    continue
                distances[v] = dist
                queue.append(v)
        dist += 1
    return distances


def triangulate_center(graph: dict[int, list[int]]) -> int:
    distance_maps = []
    for node, neighbours in graph.items():
        if len(neighbours) != 2:
            continue
        distance_maps.append(find_distances(node, graph))
        if len(distance_maps) >= 3:
            break

    for node in graph:
        dist = distance_maps[0][node]
        if all(dist_map[node] == dist for dist_map in distance_maps[1:]):
            return node

    raise Exception("Failed to find center node")



def main():
    #filename = "test.txt"
    filename = "input.txt"
    graph = {}
    with open(filename, "r") as f:
        for line in f:
            node1, neighbours = line.split("-")
            u = int(node1)
            if u not in graph:
                graph[u] = []
            for node2 in neighbours.split(","):
                v = int(node2)
                if v not in graph:
                    graph[v] = []
                graph[u].append(v)
                graph[v].append(u)

    center = triangulate_center(graph)
    print(center)


if __name__ == "__main__":
    main()
