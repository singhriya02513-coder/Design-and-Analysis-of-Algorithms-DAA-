# K.R. Mangalam University

# MINI-COURIER PLANNER
## Design and Analysis of Algorithms — Capstone Project Report

| Detail | Information |
|---|---|
| Submitted by | Riya Kumari |
| Roll Number | 2501420032 |
| Programme | B.Tech CSE |
| Department | School of Engineering and Technology (SOET) |
| Subject | Design and Analysis of Algorithms (DAA) |
| Submitted to | Mr. Vishwanil Suman |
| Academic Session | 2026–2027 |

---

## 1. Introduction
The Mini-Courier Planner is a Python-based educational prototype for parcel prioritization, vehicle-capacity planning and delivery-route construction. It integrates core techniques from Design and Analysis of Algorithms in one workflow.

## 2. Problem Statement
Given parcel details, a vehicle weight limit and a weighted road graph, prioritize parcels, select a feasible high-value subset, and construct an approximate route through the selected delivery destinations. Measure the runtime of important algorithmic components.

## 3. Objectives
- Sort parcels by descending priority and then earlier deadline.
- Maximize selected parcel value without exceeding vehicle capacity.
- Compute shortest paths over a non-negative weighted graph.
- Construct a delivery order using a Nearest Neighbour heuristic.
- Compare algorithm runtimes for increasing input sizes.

## 4. Design and Data
Each parcel contains an ID, destination, weight (kg), deadline, priority and value. The road network is represented by an adjacency list. The supplied sample graph is undirected and explicitly stores each road in both directions. Vehicle capacity and parcel weights are positive integers.

## 5. Algorithms
### 5.1 Merge Sort
Divide-and-conquer sorting with key `(-priority, deadline)`.
Time complexity: O(n log n); auxiliary space: O(n).

### 5.2 0/1 Knapsack Dynamic Programming
`dp[i][c]` stores the maximum value obtainable using the first `i` parcels and capacity `c`. The algorithm compares excluding a parcel with including it when it fits, then backtracks to recover the chosen parcels.
Time and space complexity: O(nW), where `n` is parcel count and `W` is integer capacity.

### 5.3 Dijkstra's Algorithm
A min-heap based shortest-path algorithm for non-negative edge weights. Parent pointers allow path reconstruction.
Time complexity: O((V+E) log V); graph and auxiliary space: O(V+E).

### 5.4 Nearest Neighbour Approximation
Starting at the depot, repeatedly visit the unvisited destination with the smallest Dijkstra shortest-path distance from the current stop. This is a greedy approximation, not an exact TSP solver. Approximate route-planning time for `k` stops: O(k(V+E) log V), excluding small selection and path-reconstruction overhead.

## 6. Sample Execution
The included six-parcel sample uses a 15 kg vehicle capacity. The program calculates the selected parcel set and route directly from `data/parcels.json`. Run the program to obtain the exact output for the current dataset.

## 7. Performance Testing
`benchmark.py` tests 10, 50, 100, 200 and 400 parcels. It performs five trials per algorithm and records average runtimes in `benchmark_results.csv`; the chart is saved to `charts/runtime_comparison.png`. Results depend on hardware and system load. Knapsack runtime depends on both parcel count and capacity, whereas Merge Sort depends primarily on parcel count.

## 8. Advantages
- Integrates four DAA techniques in one application.
- Knapsack DP provides a capacity-feasible, maximum-value selection.
- Dijkstra provides shortest paths between individual stops.
- A separate benchmark script supports repeatable experiments.

## 9. Limitations
- Uses sample data and a simplified static road graph.
- Nearest Neighbour does not guarantee the globally shortest tour.
- Knapsack maximizes value, not priority.
- No traffic, GPS, time-dependent travel, multiple vehicles or live courier integration.

## 10. Future Scope
Possible improvements include multiple vehicles, delivery time windows, package dimensions, traffic-aware edge weights, map visualization, route caching, a user interface and repeated benchmarks over more input sizes and capacities.

## 11. Conclusion
The prototype demonstrates an integrated workflow using Merge Sort, 0/1 Knapsack DP, Dijkstra and Nearest Neighbour. It produces a prioritized parcel list, capacity-constrained packing plan, approximate delivery order and runtime evidence. It is intended for academic demonstration and algorithm analysis.

## 12. References
1. Cormen, T. H., Leiserson, C. E., Rivest, R. L., and Stein, C. *Introduction to Algorithms*, 3rd ed., MIT Press, 2009.
2. Sedgewick, R., and Wayne, K. *Algorithms*, Addison-Wesley.
3. Python Software Foundation. Python Documentation: https://docs.python.org/3/
4. Matplotlib Development Team. Matplotlib Documentation: https://matplotlib.org/stable/
