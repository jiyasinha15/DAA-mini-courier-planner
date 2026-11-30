"""Integrated Mini-Courier Planner for the DAA capstone assignment."""
from __future__ import annotations
import csv
import json
import os
import time
from pathlib import Path
from algorithms import (
    merge_sort_parcels, knapsack_01, dijkstra,
    reconstruct_path, nearest_neighbor_tsp, benchmark_algorithms
)

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
OUTPUTS = ROOT / "outputs"


def load_parcels(path=DATA / "parcels.csv"):
    parcels = []
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            parcels.append({
                "id": row["id"],
                "destination": row["destination"],
                "priority": int(row["priority"]),
                "deadline": int(row["deadline"]),
                "weight": int(row["weight"]),
                "value": int(row["value"]),
            })
    return parcels


def load_graph(path=DATA / "graph.json"):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    return data["nodes"], data["edges"], data["depot"]


def build_adjacency(nodes, edges):
    graph = {node: {} for node in nodes}
    for edge in edges:
        a, b, distance = edge["from"], edge["to"], int(edge["distance"])
        graph[a][b] = distance
        graph[b][a] = distance
    return graph


def build_distance_matrix(graph, nodes):
    matrix = {}
    for source in nodes:
        distances, _ = dijkstra(graph, source)
        matrix[source] = distances
    return matrix


def choose_trip(parcels, capacity):
    # Higher priority comes first; for ties, earlier deadline comes first.
    ordered = merge_sort_parcels(parcels)
    selected, total_weight, total_value, dp = knapsack_01(ordered, capacity)
    return ordered, selected, total_weight, total_value, dp


def plan_route(selected, depot, distance_matrix):
    destinations = list(dict.fromkeys(p["destination"] for p in selected))
    if not destinations:
        return [depot], 0
    return nearest_neighbor_tsp(depot, destinations, distance_matrix)



def display_route_legs(route, graph):
    print("\nIndividual Shortest Paths:")

    for source, destination in zip(route, route[1:]):
        distances, previous = dijkstra(graph, source)
        path = reconstruct_path(previous, source, destination)

        print(
            f"{source} -> {destination}: "
            f"{' -> '.join(path)}, "
            f"Distance = {distances[destination]}"
        )


def save_results(ordered, selected, total_weight, total_value, route, route_distance):
    OUTPUTS.mkdir(exist_ok=True)
    result = {
        "prioritized_parcels": ordered,
        "selected_parcels": selected,
        "packing": {
            "capacity": CAPACITY,
            "total_weight": total_weight,
            "total_value": total_value,
        },
        "route": route,
        "route_distance": route_distance,
    }
    with open(OUTPUTS / "latest_result.json", "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2)


CAPACITY = 15


def run_planner():
    print("=" * 62)
    print("                 MINI-COURIER PLANNER")
    print("=" * 62)
    parcels = load_parcels()
    nodes, edges, depot = load_graph()
    graph = build_adjacency(nodes, edges)

    try:
        capacity = int(input(f"Enter vehicle capacity (kg) [default {CAPACITY}]: ").strip() or CAPACITY)
        if capacity < 0:
            raise ValueError
    except ValueError:
        print("Invalid capacity. Using default capacity.")
        capacity = CAPACITY

    start = time.perf_counter()
    ordered, selected, total_weight, total_value, dp = choose_trip(parcels, capacity)
    sort_pack_time = time.perf_counter() - start

    print("\n1) PARCEL PRIORITIZATION")
    print("ID   Destination       Priority  Deadline  Weight  Value")
    for p in ordered:
        print(f'{p["id"]:<4} {p["destination"]:<16} {p["priority"]:<9} '
              f'{p["deadline"]:<9} {p["weight"]:<7} {p["value"]}')

    print("\n2) 0/1 KNAPSACK PACKING PLAN")
    if selected:
        for p in selected:
            print(f'- {p["id"]}: {p["destination"]}, {p["weight"]} kg, value {p["value"]}')
    else:
        print("No parcels fit within the selected capacity.")
    print(f"Total packed weight: {total_weight}/{capacity} kg")
    print(f"Total parcel value: {total_value}")


    print("\nDP TABLE (0/1 KNAPSACK)")
    print("Rows = Parcels considered, Columns = Capacity")

    print("Cap:", " ".join(str(c) for c in range(capacity + 1)))
    for i, row in enumerate(dp):
        print(f"{i:>3}:", " ".join(str(v) for v in row))

    start = time.perf_counter()
    distance_matrix = build_distance_matrix(graph, nodes)
    route, route_distance = plan_route(selected, depot, distance_matrix)
    route_time = time.perf_counter() - start

    
    print("\n3) SHORTEST PATH / DELIVERY ROUTE")
    print(f"Depot: {depot}")

    display_route_legs(route, graph)

    print("\nApproximate visit order: " + " -> ".join(route))
    print(f"Total route distance: {route_distance} distance units")


    print("\n4) PERFORMANCE SNAPSHOT")
    print(f"Sorting + knapsack time: {sort_pack_time:.8f} seconds")
    print(f"Graph + route planning time: {route_time:.8f} seconds")

    save_results(ordered, selected, total_weight, total_value, route, route_distance)
    print(f"\nSaved detailed output to: {OUTPUTS / 'latest_result.json'}")
    print("\nNote: The route uses Dijkstra shortest-path distances between locations,")
    print("then the Nearest Neighbor heuristic to choose an approximate tour.")


if __name__ == "__main__":
    run_planner()
