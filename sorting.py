"""
sorting.py  -  Phase 2: Package prioritisation
----------------------------------------------
Parcels are ordered by DEADLINE (earlier first); ties are broken by
PRIORITY (higher first).

Merge sort is the main algorithm: O(n log n) in best/avg/worst case and
STABLE. Quick sort and insertion sort are included only for the runtime
comparison in benchmark.py.
"""
import random


def parcel_key(p):
    """Sort key: earliest deadline first, then highest priority first."""
    return (p["deadline"], -p["priority"])


# ---------------------------------------------------------------- merge sort
def merge_sort(arr, key=parcel_key):
    """Divide & conquer. Time O(n log n), space O(n)."""
    if len(arr) <= 1:
        return arr[:]
    mid = len(arr) // 2
    left = merge_sort(arr[:mid], key)
    right = merge_sort(arr[mid:], key)
    return _merge(left, right, key)


def _merge(left, right, key):
    result, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        # '<=' keeps the sort stable
        if key(left[i]) <= key(right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


# ---------------------------------------------------------------- quick sort
def quick_sort(arr, key=parcel_key):
    """Random pivot + 3-way partition. Avg O(n log n), worst O(n^2)."""
    if len(arr) <= 1:
        return arr[:]
    pivot = key(random.choice(arr))
    less = [x for x in arr if key(x) < pivot]
    equal = [x for x in arr if key(x) == pivot]
    greater = [x for x in arr if key(x) > pivot]
    return quick_sort(less, key) + equal + quick_sort(greater, key)


# ------------------------------------------------------------ insertion sort
def insertion_sort(arr, key=parcel_key):
    """Simple but O(n^2) - good for tiny inputs only."""
    a = arr[:]
    for i in range(1, len(a)):
        cur = a[i]
        j = i - 1
        while j >= 0 and key(a[j]) > key(cur):
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = cur
    return a


if __name__ == "__main__":
    demo = [
        {"id": 1, "deadline": 3, "priority": 2},
        {"id": 2, "deadline": 1, "priority": 5},
        {"id": 3, "deadline": 3, "priority": 4},
        {"id": 4, "deadline": 2, "priority": 1},
    ]
    print([p["id"] for p in merge_sort(demo)])  # expected: [2, 4, 3, 1]