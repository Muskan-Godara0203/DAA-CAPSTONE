"""
data_utils.py  -  Dataset generation and loading
------------------------------------------------
Dataset JSON format:
{
  "capacity": 50,
  "depot": 0,
  "parcels": [{"id":1,"weight":8,"priority":4,"deadline":3,"destination":5}, ...],
  "graph":   {"0": {"1": 7, "2": 3}, "1": {"0": 7}, ...}   # undirected
}
"""
import json
import random


def generate_dataset(n_parcels, n_nodes, capacity, seed=42):
    rnd = random.Random(seed)
    graph = {i: {} for i in range(n_nodes)}

    def add_edge(a, b):
        w = rnd.randint(1, 20)
        graph[a][b] = w
        graph[b][a] = w

    # random spanning tree -> graph is guaranteed connected
    for i in range(1, n_nodes):
        add_edge(i, rnd.randrange(i))
    # extra edges so that shortest paths are interesting
    for _ in range(n_nodes):
        a, b = rnd.sample(range(n_nodes), 2)
        if b not in graph[a]:
            add_edge(a, b)

    parcels = [{
        "id": i + 1,
        "weight": rnd.randint(1, 20),
        "priority": rnd.randint(1, 10),
        "deadline": rnd.randint(1, 10),
        "destination": rnd.randint(1, n_nodes - 1),   # node 0 = depot
    } for i in range(n_parcels)]

    return {"capacity": capacity, "depot": 0, "parcels": parcels, "graph": graph}


def save_dataset(data, path):
    with open(path, "w") as f:
        json.dump(data, f, indent=2)


def load_dataset(path):
    with open(path) as f:
        data = json.load(f)
    # JSON keys are strings -> convert back to int node ids
    data["graph"] = {int(u): {int(v): w for v, w in nb.items()}
                     for u, nb in data["graph"].items()}
    return data


if __name__ == "__main__":
    save_dataset(generate_dataset(8, 7, 40, seed=1), "data/small.json")
    save_dataset(generate_dataset(60, 30, 200, seed=2), "data/large.json")
    print("Created data/small.json and data/large.json")