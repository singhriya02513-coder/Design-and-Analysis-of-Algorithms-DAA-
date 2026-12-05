"""Benchmark Merge Sort and 0/1 Knapsack for increasing parcel counts."""
from pathlib import Path
import random
import time
import statistics
import csv
import matplotlib.pyplot as plt
from courier_planner import merge_sort_parcels, knapsack

ROOT = Path(__file__).resolve().parent
CHART_DIR = ROOT / "charts"
CHART_DIR.mkdir(exist_ok=True)


def make_parcels(count, seed=42):
    rng = random.Random(seed + count)
    return [
        {
            "id": f"P{i:04d}", "destination": f"D{i}",
            "weight": rng.randint(1, 10),
            "deadline": f"{rng.randint(8, 17):02d}:{rng.choice([0, 15, 30, 45]):02d}",
            "priority": rng.randint(1, 5),
            "value": rng.randint(10, 100)
        }
        for i in range(count)
    ]


def measure(function, repeats=5):
    samples = []
    for _ in range(repeats):
        start = time.perf_counter()
        function()
        samples.append(time.perf_counter() - start)
    return statistics.mean(samples)


def main():
    sizes = [10, 50, 100, 200, 400]
    capacity = 50
    rows = []
    print("Parcels | Merge Sort (s) | Knapsack DP (s)")
    print("-" * 49)
    for size in sizes:
        parcels = make_parcels(size)
        sort_time = measure(lambda: merge_sort_parcels(parcels))
        dp_time = measure(lambda: knapsack(parcels, capacity))
        rows.append((size, sort_time, dp_time))
        print(f"{size:7} | {sort_time:14.8f} | {dp_time:14.8f}")

    csv_path = ROOT / "benchmark_results.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["parcel_count", "merge_sort_seconds", "knapsack_dp_seconds"])
        writer.writerows(rows)

    plt.figure(figsize=(8, 5))
    plt.plot([r[0] for r in rows], [r[1] for r in rows],
             marker="o", label="Merge Sort")
    plt.plot([r[0] for r in rows], [r[2] for r in rows],
             marker="o", label="0/1 Knapsack DP")
    plt.xlabel("Number of parcels")
    plt.ylabel("Average runtime (seconds)")
    plt.title("Mini-Courier Planner — Runtime Comparison")
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()
    output = CHART_DIR / "runtime_comparison.png"
    plt.savefig(output, dpi=160)
    print(f"\nChart saved to: {output}")
    print(f"CSV saved to: {csv_path}")


if __name__ == "__main__":
    main()
