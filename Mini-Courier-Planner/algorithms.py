"""Core algorithms: merge sort, 0/1 knapsack, Dijkstra, and Nearest Neighbor TSP."""
from __future__ import annotations
import time
import random


def parcel_key(parcel):
    """Sort by descending priority, then ascending deadline."""
    return (-parcel["priority"], parcel["deadline"], parcel["id"])


def merge_sort_parcels(parcels):
    """Return a new list sorted by priority/deadline using Merge Sort."""
    if len(parcels) <= 1:
        return list(parcels)
    mid = len(parcels) // 2
    left = merge_sort_parcels(parcels[:mid])
    right = merge_sort_parcels(parcels[mid:])
    result, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if parcel_key(left[i]) <= parcel_key(right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def knapsack_01(parcels, capacity):
    """
    0/1 Knapsack using bottom-up dynamic programming.
    Each parcel can be selected at most once.
    Returns selected parcels, total weight, total value, and DP table.
    """
    n = len(parcels)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        weight = parcels[i - 1]["weight"]
        value = parcels[i - 1]["value"]
        for cap in range(capacity + 1):
            dp[i][cap] = dp[i - 1][cap]
            if weight <= cap:
                dp[i][cap] = max(dp[i][cap], value + dp[i - 1][cap - weight])

    selected = []
    cap = capacity
    for i in range(n, 0, -1):
        if dp[i][cap] != dp[i - 1][cap]:
            parcel = parcels[i - 1]
            selected.append(parcel)
            cap -= parcel["weight"]
    selected.reverse()
    total_weight = sum(p["weight"] for p in selected)
    total_value = sum(p["value"] for p in selected)
    return selected, total_weight, total_value, dp


def dijkstra(graph, source):
    """Compute shortest distances and predecessor map from source."""
    distances = {node: float("inf") for node in graph}
    previous = {node: None for node in graph}
    visited = set()
    distances[source] = 0

    while len(visited) < len(graph):
        current = None
        best = float("inf")
        for node in graph:
            if node not in visited and distances[node] < best:
                best = distances[node]
                current = node
        if current is None:
            break
        visited.add(current)
        for neighbor, weight in graph[current].items():
            if neighbor not in visited:
                candidate = distances[current] + weight
                if candidate < distances[neighbor]:
                    distances[neighbor] = candidate
                    previous[neighbor] = current
    return distances, previous


def reconstruct_path(previous, source, destination):
    """Reconstruct a shortest path from Dijkstra's predecessor map."""
    path = []
    current = destination
    while current is not None:
        path.append(current)
        if current == source:
            break
        current = previous[current]
    path.reverse()
    return path if path and path[0] == source else []


def nearest_neighbor_tsp(start, destinations, distance_matrix):
    """
    Approximate a tour by repeatedly visiting the nearest unvisited node.
    The route returns to the depot when possible.
    """
    unvisited = set(destinations)
    route = [start]
    current = start
    total = 0
    while unvisited:
        reachable = [(distance_matrix[current].get(node, float("inf")), node)
                     for node in unvisited]
        distance, next_node = min(reachable)
        if distance == float("inf"):
            raise ValueError(f"No path from {current} to any remaining destination.")
        total += distance
        route.append(next_node)
        unvisited.remove(next_node)
        current = next_node
    back = distance_matrix[current].get(start, float("inf"))
    if back != float("inf"):
        total += back
        route.append(start)
    return route, total


def benchmark_algorithms(sizes=(50, 100, 200, 400), repeats=3):
    """Generate reproducible-style random parcel sets and measure Merge Sort."""
    rows = []
    for size in sizes:
        sample = [{"id": str(i), "priority": random.randint(1, 5),
                   "deadline": random.randint(1, 1000)} for i in range(size)]
        elapsed = []
        for _ in range(repeats):
            start = time.perf_counter()
            merge_sort_parcels(sample)
            elapsed.append(time.perf_counter() - start)
        rows.append({"input_size": size, "average_seconds": sum(elapsed) / repeats})
    return rows
