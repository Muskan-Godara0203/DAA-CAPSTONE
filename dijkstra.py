"""
dijkstra.py  -  Phase 3: Shortest paths
---------------------------------------
Graph format: adjacency dictionary
    graph = { node: { neighbour: distance, ... }, ... }
All distances are non-negative (required by Dijkstra).

Time O((V + E) log V) with a binary heap.
"""
import heapq


def dijkstra(graph, source):
    """Returns (dist, prev). dist[v] = shortest distance source -> v."""
    dist = {node: float("inf") for node in graph}
    prev = {node: None for node in graph}
    dist[source] = 0
    heap = [(0, source)]

    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:            # stale entry, skip
            continue
        for v, w in graph[u].items():
            nd = d + w
            if nd < dist[v]:       # relaxation
                dist[v] = nd
                prev[v] = u
                heapq.heappush(heap, (nd, v))
    return dist, prev


def get_path(prev, source, target):
    """Rebuilds the node sequence source -> target from the prev map."""
    path, node = [], target
    while node is not None:
        path.append(node)
        node = prev[node]
    path.reverse()
    return path if path and path[0] == source else []


def shortest_paths_between(graph, nodes):
    """
    Runs Dijkstra from each node in `nodes` and returns
        dist_matrix[a][b] -> shortest distance
        path_matrix[a][b] -> list of nodes on that shortest path
    """
    dist_matrix, path_matrix = {}, {}
    for a in nodes:
        dist, prev = dijkstra(graph, a)
        dist_matrix[a], path_matrix[a] = {}, {}
        for b in nodes:
            dist_matrix[a][b] = dist[b]
            path_matrix[a][b] = get_path(prev, a, b)
    return dist_matrix, path_matrix


if __name__ == "__main__":
    g = {0: {1: 4, 2: 1}, 1: {0: 4, 2: 2, 3: 5}, 2: {0: 1, 1: 2, 3: 8}, 3: {1: 5, 2: 8}}
    d, p = dijkstra(g, 0)
    print(d)                    # {0: 0, 1: 3, 2: 1, 3: 8}
    print(get_path(p, 0, 3))    # [0, 2, 1, 3]