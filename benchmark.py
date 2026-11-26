"""
benchmark.py  -  Phase 4: Performance testing
---------------------------------------------
Runs the pipeline on growing input sizes, checks correctness and saves
runtime charts into charts/.   Usage:  python benchmark.py
"""
import random
import time

import matplotlib
matplotlib.use("Agg")          # no GUI needed
import matplotlib.pyplot as plt

from data_utils import generate_dataset
from sorting import merge_sort, quick_sort, insertion_sort, parcel_key
from knapsack import knapsack_dp, knapsack_1d, knapsack_bruteforce
from dijkstra import shortest_paths_between
from tsp import nearest_neighbor


def timed(fn, *args):
    t = time.perf_counter()
    out = fn(*args)
    return out, time.perf_counter() - t


def correctness_checks():
    print("--- Correctness checks ---")
    for seed in range(5):
        d = generate_dataset(12, 8, 40, seed=seed)
        ps = d["parcels"]
        assert merge_sort(ps) == sorted(ps, key=parcel_key), "merge sort wrong"
        assert [parcel_key(x) for x in quick_sort(ps)] == [parcel_key(x) for x in sorted(ps, key=parcel_key)]
        assert [parcel_key(x) for x in insertion_sort(ps)] == [parcel_key(x) for x in sorted(ps, key=parcel_key)]
        best, _, _ = knapsack_dp(ps, d["capacity"])
        assert best == knapsack_1d(ps, d["capacity"]) == knapsack_bruteforce(ps, d["capacity"]), "knapsack mismatch"
    print("Sorting (3 algos) and knapsack (DP vs 1-D vs brute force): all OK\n")


def run_benchmark():
    sizes = [10, 50, 100, 200, 400, 800]
    rows = []
    for n in sizes:
        d = generate_dataset(n, n_nodes=n // 2 + 10, capacity=5 * n, seed=n)
        ps, graph = d["parcels"], d["graph"]

        _, t_merge = timed(merge_sort, ps)
        _, t_quick = timed(quick_sort, ps)
        _, t_ins = timed(insertion_sort, ps)
        sorted_ps = merge_sort(ps)

        (best, chosen, _), t_knap = timed(knapsack_dp, sorted_ps, d["capacity"])
        stops = sorted({0} | {p["destination"] for p in chosen})
        (dist, _), t_dij = timed(shortest_paths_between, graph, stops)
        _, t_tsp = timed(nearest_neighbor, dist, stops, 0)

        rows.append((n, t_merge, t_quick, t_ins, t_knap, t_dij, t_tsp, len(stops)))

    print("--- Runtime (seconds) ---")
    print(f"{'n':>5} {'merge':>9} {'quick':>9} {'insert':>9} {'knapsack':>9} {'dijkstra':>9} {'tsp':>9} {'stops':>6}")
    for r in rows:
        print(f"{r[0]:>5} " + " ".join(f"{x:9.5f}" for x in r[1:7]) + f" {r[7]:>6}")
    return rows


def plot(rows):
    ns = [r[0] for r in rows]
    names = ["Merge sort", "Quick sort", "Insertion sort", "Knapsack DP", "Dijkstra (all stops)", "TSP nearest-neighbour"]

    fig, ax = plt.subplots(1, 2, figsize=(12, 4.5))
    for k in range(3):
        ax[0].plot(ns, [r[1 + k] for r in rows], marker="o", label=names[k])
    ax[0].set_title("Sorting algorithms")
    for k in range(3, 6):
        ax[1].plot(ns, [r[1 + k] for r in rows], marker="o", label=names[k])
    ax[1].set_title("Pipeline components")
    for a in ax:
        a.set_xlabel("Number of parcels (n)")
        a.set_ylabel("Time (s)")
        a.grid(alpha=0.3)
        a.legend()
    plt.tight_layout()
    plt.savefig("charts/runtime_comparison.png", dpi=150)
    print("\nChart saved -> charts/runtime_comparison.png")


if __name__ == "__main__":
    random.seed(0)
    correctness_checks()
    plot(run_benchmark())