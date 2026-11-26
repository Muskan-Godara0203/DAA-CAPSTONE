"""
main.py  -  Mini-Courier Planner (integrated pipeline)
Usage:  python main.py [data/small.json]
"""
import sys
import time

from data_utils import load_dataset
from sorting import merge_sort
from knapsack import knapsack_dp, print_dp_table
from dijkstra import shortest_paths_between
from tsp import nearest_neighbor, two_opt, route_length, expand_route


def main(path="data/small.json"):
    data = load_dataset(path)
    parcels, graph = data["parcels"], data["graph"]
    capacity, depot = data["capacity"], data["depot"]

    print("=" * 60)
    print(f" MINI-COURIER PLANNER   dataset: {path}")
    print("=" * 60)
    print(f"Parcels: {len(parcels)} | Graph nodes: {len(graph)} | Truck capacity: {capacity}")

    # ---------------- Phase 2a: sorting
    t = time.perf_counter()
    sorted_parcels = merge_sort(parcels)
    t_sort = time.perf_counter() - t
    print("\n[1] Parcels sorted by (deadline, priority):")
    print(f"    {'ID':>4} {'Wt':>4} {'Prio':>5} {'DL':>3} {'Dest':>5}")
    for p in sorted_parcels[:15]:
        print(f"    {p['id']:>4} {p['weight']:>4} {p['priority']:>5} {p['deadline']:>3} {p['destination']:>5}")
    if len(sorted_parcels) > 15:
        print(f"    ... ({len(sorted_parcels) - 15} more)")

    # ---------------- Phase 2b: knapsack
    t = time.perf_counter()
    best_value, chosen, dp = knapsack_dp(sorted_parcels, capacity)
    t_knap = time.perf_counter() - t
    print(f"\n[2] Knapsack: best total priority = {best_value}")
    print(f"    Selected parcels: {[p['id'] for p in chosen]}")
    print(f"    Total weight: {sum(p['weight'] for p in chosen)} / {capacity}")
    if len(parcels) <= 15:                       # table only for small data
        print_dp_table(dp, sorted_parcels, capacity)

    # ---------------- Phase 3a: Dijkstra between stops
    stops = sorted({depot} | {p["destination"] for p in chosen})
    t = time.perf_counter()
    dist, paths = shortest_paths_between(graph, stops)
    t_dij = time.perf_counter() - t
    print(f"\n[3] Dijkstra: stops to visit (incl. depot {depot}): {stops}")

    # ---------------- Phase 3b: TSP
    t = time.perf_counter()
    route = nearest_neighbor(dist, stops, depot)
    t_tsp = time.perf_counter() - t
    full_route = expand_route(paths, route)
    print("\n[4] Nearest-neighbour route (stops):", " -> ".join(map(str, route)))
    print("    Full path through graph :", " -> ".join(map(str, full_route)))
    print(f"    Total route length      : {route_length(dist, route)}")

    improved = two_opt(dist, route)
    print(f"    After 2-opt (bonus)     : {route_length(dist, improved)}  {improved}")

    print("\n[5] Runtime (seconds)")
    print(f"    Sorting   : {t_sort:.6f}")
    print(f"    Knapsack  : {t_knap:.6f}")
    print(f"    Dijkstra  : {t_dij:.6f}")
    print(f"    TSP (NN)  : {t_tsp:.6f}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "data/small.json")