"""
tsp.py  -  Phase 3: Overall delivery route (TSP approximation)
--------------------------------------------------------------
Nearest-Neighbour heuristic: from the current stop always go to the
closest unvisited stop, then return to the depot.
Time O(k^2) for k stops. NOT optimal (can be much worse than the best
tour) but fast and simple.

two_opt() is an optional improvement step (bonus / optimisation idea).
"""


def nearest_neighbor(dist, nodes, start):
    """dist[a][b] = shortest distance. Returns closed tour [start, ..., start]."""
    unvisited = set(nodes) - {start}
    route, current = [start], start
    while unvisited:
        nxt = min(unvisited, key=lambda n: dist[current][n])
        route.append(nxt)
        unvisited.remove(nxt)
        current = nxt
    route.append(start)          # return to depot
    return route


def route_length(dist, route):
    return sum(dist[route[i]][route[i + 1]] for i in range(len(route) - 1))


def two_opt(dist, route):
    """Repeatedly reverses segments while that shortens the tour."""
    best = route[:]
    improved = True
    while improved:
        improved = False
        for i in range(1, len(best) - 2):
            for j in range(i + 1, len(best) - 1):
                new = best[:i] + best[i:j + 1][::-1] + best[j + 1:]
                if route_length(dist, new) < route_length(dist, best):
                    best, improved = new, True
    return best


def expand_route(path_matrix, route):
    """Turns the stop sequence into the full list of graph nodes visited."""
    full = [route[0]]
    for a, b in zip(route, route[1:]):
        full.extend(path_matrix[a][b][1:])   # [1:] avoids repeating node a
    return full


if __name__ == "__main__":
    d = {0: {0: 0, 1: 2, 2: 9}, 1: {0: 2, 1: 0, 2: 3}, 2: {0: 9, 1: 3, 2: 0}}
    r = nearest_neighbor(d, [0, 1, 2], 0)
    print(r, route_length(d, r))   # [0, 1, 2, 0] 14