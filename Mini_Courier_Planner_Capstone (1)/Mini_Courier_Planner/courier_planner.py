"""Mini-Courier Planner: an educational DAA capstone prototype."""
from __future__ import annotations
import heapq
import json
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA_FILE = ROOT / "data" / "parcels.json"


def merge_sort_parcels(parcels):
    """Sort by descending priority, then ascending deadline (HH:MM)."""
    if len(parcels) <= 1:
        return parcels[:]
    mid = len(parcels) // 2
    left = merge_sort_parcels(parcels[:mid])
    right = merge_sort_parcels(parcels[mid:])

    def key(p):
        return (-int(p["priority"]), p["deadline"])

    merged, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    return merged + left[i:] + right[j:]


def knapsack(parcels, capacity):
    """Return the maximum-value feasible parcel set and its DP table."""
    n = len(parcels)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        weight = int(parcels[i - 1]["weight"])
        value = int(parcels[i - 1]["value"])
        for cap in range(capacity + 1):
            dp[i][cap] = dp[i - 1][cap]
            if weight <= cap:
                dp[i][cap] = max(
                    dp[i][cap],
                    value + dp[i - 1][cap - weight]
                )

    selected = []
    cap = capacity
    for i in range(n, 0, -1):
        if dp[i][cap] != dp[i - 1][cap]:
            selected.append(parcels[i - 1])
            cap -= int(parcels[i - 1]["weight"])
    selected.reverse()
    return selected, dp[n][capacity], dp


def dijkstra(graph, start):
    """Shortest distances and parent pointers from start; edge weights >= 0."""
    distances = {node: float("inf") for node in graph}
    parents = {node: None for node in graph}
    if start not in graph:
        raise ValueError(f"Start node {start!r} is not in the graph.")
    distances[start] = 0
    queue = [(0, start)]

    while queue:
        current_distance, node = heapq.heappop(queue)
        if current_distance != distances[node]:
            continue
        for neighbour, weight in graph[node].items():
            if weight < 0:
                raise ValueError("Dijkstra requires non-negative edge weights.")
            candidate = current_distance + weight
            if candidate < distances[neighbour]:
                distances[neighbour] = candidate
                parents[neighbour] = node
                heapq.heappush(queue, (candidate, neighbour))
    return distances, parents


def reconstruct_path(parents, start, destination):
    if start == destination:
        return [start]
    if destination not in parents or parents[destination] is None:
        return []
    path, current = [], destination
    while current is not None:
        path.append(current)
        if current == start:
            break
        current = parents[current]
    if path[-1] != start:
        return []
    return list(reversed(path))


def nearest_neighbour_route(graph, start, destinations):
    """Greedy route ordering; each leg uses Dijkstra's shortest path."""
    remaining = set(destinations)
    remaining.discard(start)
    current = start
    route = [start]
    legs = []
    total_distance = 0

    while remaining:
        distances, parents = dijkstra(graph, current)
        reachable = [(distances[d], d) for d in remaining
                     if d in distances and distances[d] < float("inf")]
        if not reachable:
            raise ValueError(
                "Some delivery destinations cannot be reached from the current route."
            )
        distance, next_stop = min(reachable)
        path = reconstruct_path(parents, current, next_stop)
        legs.append({
            "from": current, "to": next_stop,
            "distance": distance, "path": path
        })
        total_distance += distance
        route.append(next_stop)
        remaining.remove(next_stop)
        current = next_stop

    return route, total_distance, legs


def load_data():
    with DATA_FILE.open("r", encoding="utf-8") as file:
        data = json.load(file)
    required = {"depot", "vehicle_capacity", "parcels", "graph"}
    missing = required - data.keys()
    if missing:
        raise ValueError(f"Missing top-level data fields: {sorted(missing)}")
    return data


def run_planner(data=None, show=True):
    data = data or load_data()
    parcels = data["parcels"]
    capacity = int(data["vehicle_capacity"])
    graph = data["graph"]
    depot = data["depot"]

    sort_start = time.perf_counter()
    prioritized = merge_sort_parcels(parcels)
    sort_time = time.perf_counter() - sort_start

    pack_start = time.perf_counter()
    selected, total_value, dp = knapsack(prioritized, capacity)
    pack_time = time.perf_counter() - pack_start

    destinations = list(dict.fromkeys(p["destination"] for p in selected))
    route_start = time.perf_counter()
    route, distance, legs = nearest_neighbour_route(graph, depot, destinations)
    route_time = time.perf_counter() - route_start

    result = {
        "prioritized": prioritized,
        "selected": selected,
        "total_weight": sum(int(p["weight"]) for p in selected),
        "total_value": total_value,
        "route": route,
        "route_distance": distance,
        "legs": legs,
        "runtimes": {
            "merge_sort_seconds": sort_time,
            "knapsack_seconds": pack_time,
            "route_seconds": route_time
        },
        "dp_table": dp
    }

    if show:
        print("\n" + "=" * 62)
        print("                 MINI-COURIER PLANNER")
        print("=" * 62)
        print("\n1) PARCEL PRIORITIZATION — MERGE SORT")
        for p in prioritized:
            print(f'{p["id"]:5} | Destination: {p["destination"]:2} | '
                  f'Priority: {p["priority"]} | Deadline: {p["deadline"]}')
        print("\n2) OPTIMAL PACKING — 0/1 KNAPSACK DP")
        print(f"Vehicle capacity: {capacity} kg")
        if selected:
            for p in selected:
                print(f'{p["id"]:5} -> {p["destination"]:2} | '
                      f'{p["weight"]:2} kg | value {p["value"]}')
        else:
            print("No parcels selected.")
        print(f'Total load: {result["total_weight"]}/{capacity} kg')
        print(f'Total selected value: {total_value}')
        print("\n3) DELIVERY ROUTE — DIJKSTRA + NEAREST NEIGHBOUR")
        print("Visit order:", " -> ".join(route))
        for leg in legs:
            print(f'  {" -> ".join(leg["path"])} ({leg["distance"]} km)')
        print(f"Total route distance: {distance} km")
        print("\n4) ALGORITHM RUNTIME")
        for name, seconds in result["runtimes"].items():
            print(f"{name.replace('_', ' ').title():24}: {seconds:.8f} seconds")
        print("\n5) SUMMARY")
        print(f"Parcels received: {len(parcels)}")
        print(f"Parcels selected: {len(selected)}")
        print(f"Vehicle load: {result['total_weight']}/{capacity} kg")
        print(f"Delivery stops: {len(destinations)}")
        print(f"Estimated route: {distance} km")
        print("=" * 62)
    return result


if __name__ == "__main__":
    run_planner()
