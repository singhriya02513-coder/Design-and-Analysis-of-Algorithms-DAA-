# Mini-Courier Planner (DAA Capstone)

A Python prototype that combines sorting, dynamic programming, graph algorithms,
a greedy TSP approximation, and runtime benchmarking.

## Algorithms
| Component | Algorithm | Purpose | Complexity |
|---|---|---|---|
| Parcel prioritization | Merge Sort | Higher priority first; earlier deadline breaks ties | O(n log n) time, O(n) space |
| Packing | 0/1 Knapsack DP | Maximize total parcel value within integer capacity W | O(nW) time and space |
| Shortest paths | Dijkstra with min-heap | Shortest road path between two stops | O((V+E) log V) |
| Overall stop order | Nearest Neighbour | Greedy approximate route using Dijkstra distances | About O(k(V+E) log V) |

## Requirements
- Python 3.9+
- matplotlib (only required for the benchmark chart)

## Run in VS Code (Windows)
1. Extract the ZIP file.
2. Open the `Mini_Courier_Planner` folder in VS Code.
3. Open Terminal → New Terminal.
4. (Optional but recommended) Create a virtual environment:
   ```powershell
   python -m venv .venv
   .venv\Scripts\activate
   ```
5. Install the chart dependency:
   ```powershell
   pip install -r requirements.txt
   ```
6. Run the main application:
   ```powershell
   python courier_planner.py
   ```
7. Run performance tests:
   ```powershell
   python benchmark.py
   ```

## Input data
Edit `data/parcels.json`:
- `depot`: starting warehouse node
- `vehicle_capacity`: integer capacity in kg
- `parcels`: each parcel has `id`, `destination`, `weight`, `deadline`, `priority`, `value`
- `graph`: weighted adjacency list; this sample graph is undirected and lists both directions

All parcel destinations must be graph nodes. Edge weights must be non-negative.

## How the workflow works
1. Merge Sort prioritizes parcels by descending priority and ascending deadline.
2. Knapsack DP selects a subset with maximum total `value` within vehicle capacity.
3. Selected parcel destinations are deduplicated.
4. Dijkstra finds shortest paths from the current stop.
5. Nearest Neighbour chooses the closest unvisited destination and repeats.
6. The program prints parcel, packing, route and runtime summaries.

## Important interpretation
Priority sorting and Knapsack selection are separate. Knapsack maximizes the `value` field,
not the `priority` field. The route is a heuristic and is not guaranteed to be the globally
shortest travelling-salesperson tour. The project is an educational prototype, not a live
courier service; it does not use GPS, traffic data or multiple vehicles.

## Project structure
```text
Mini_Courier_Planner/
├── courier_planner.py
├── benchmark.py
├── data/
│   └── parcels.json
├── charts/
│   └── runtime_comparison.png
├── screenshots/
├── benchmark_results.csv
├── demo_output.txt
├── REPORT.md
├── requirements.txt
└── README.md
```

## Testing checklist
- Run the sample dataset.
- Change vehicle capacity and confirm selected load never exceeds it.
- Add a parcel and confirm sorting output changes as expected.
- Check that a disconnected destination produces a clear error.
- Run benchmark.py and inspect the generated chart and CSV.

## Academic note
Understand and be ready to explain each algorithm, its input/output, and its complexity.
Replace the sample cover-page details with your own information before submission.
