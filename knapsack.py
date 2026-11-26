"""
knapsack.py  -  Phase 2: Box filling (0/1 Knapsack, Dynamic Programming)
-----------------------------------------------------------------------
Truck capacity = knapsack capacity (in weight units).
Parcel weight  = item weight.
Parcel priority = item value  (we want to deliver the most important
parcels in one trip).

dp[i][c] = best total priority using the first i parcels with capacity c
    dp[i][c] = dp[i-1][c]                                   (skip parcel i)
    dp[i][c] = max(dp[i-1][c], dp[i-1][c-w_i] + v_i)        (if w_i <= c)

Time O(n*W), space O(n*W) for the table (O(W) for the 1-D version).
"""
from itertools import combinations


def knapsack_dp(parcels, capacity):
    """Returns (best_value, chosen_parcels, dp_table)."""
    n = len(parcels)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        w = parcels[i - 1]["weight"]
        v = parcels[i - 1]["priority"]
        for c in range(capacity + 1):
            dp[i][c] = dp[i - 1][c]                       # skip
            if w <= c and dp[i - 1][c - w] + v > dp[i][c]:
                dp[i][c] = dp[i - 1][c - w] + v           # take

    # backtrack to find WHICH parcels were taken
    chosen, c = [], capacity
    for i in range(n, 0, -1):
        if dp[i][c] != dp[i - 1][c]:
            chosen.append(parcels[i - 1])
            c -= parcels[i - 1]["weight"]
    chosen.reverse()
    return dp[n][capacity], chosen, dp


def knapsack_1d(parcels, capacity):
    """Space-optimised version (value only). Time O(n*W), space O(W)."""
    dp = [0] * (capacity + 1)
    for p in parcels:
        w, v = p["weight"], p["priority"]
        for c in range(capacity, w - 1, -1):   # go backwards: each item once
            dp[c] = max(dp[c], dp[c - w] + v)
    return dp[capacity]


def knapsack_bruteforce(parcels, capacity):
    """O(2^n) checker - only use for n <= ~15 to validate the DP."""
    best = 0
    for r in range(len(parcels) + 1):
        for combo in combinations(parcels, r):
            if sum(p["weight"] for p in combo) <= capacity:
                best = max(best, sum(p["priority"] for p in combo))
    return best


def print_dp_table(dp, parcels, capacity, max_cols=21):
    """Prints the DP table (first max_cols capacities) as evidence."""
    cols = min(capacity + 1, max_cols)
    print("\nDP table (rows = parcels considered, cols = capacity)")
    print("        " + " ".join(f"{c:3d}" for c in range(cols)))
    for i, row in enumerate(dp):
        label = "none" if i == 0 else f"P{parcels[i - 1]['id']}"
        print(f"{label:>6}: " + " ".join(f"{x:3d}" for x in row[:cols]))
    if capacity + 1 > cols:
        print(f"  ... (showing capacities 0..{cols - 1} of {capacity})")


if __name__ == "__main__":
    items = [
        {"id": 1, "weight": 10, "priority": 60},
        {"id": 2, "weight": 20, "priority": 100},
        {"id": 3, "weight": 30, "priority": 120},
    ]
    best, chosen, _ = knapsack_dp(items, 50)
    print(best, [p["id"] for p in chosen])  # expected: 220 [2, 3]