"""Run a small Merge Sort benchmark and save CSV data and a chart."""
import csv
from pathlib import Path
from algorithms import benchmark_algorithms

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

def main():
    rows = benchmark_algorithms()
    csv_path = OUT / "runtime_results.csv"
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["input_size", "average_seconds"])
        writer.writeheader()
        writer.writerows(rows)

    try:
        import matplotlib.pyplot as plt
        sizes = [r["input_size"] for r in rows]
        times = [r["average_seconds"] for r in rows]
        plt.figure(figsize=(8, 5))
        plt.plot(sizes, times, marker="o")
        plt.title("Merge Sort Runtime vs Input Size")
        plt.xlabel("Number of parcels")
        plt.ylabel("Average runtime (seconds)")
        plt.grid(True)
        plt.tight_layout()
        chart = OUT / "runtime_chart.png"
        plt.savefig(chart)
        print(f"Chart saved to {chart}")
    except ImportError:
        print("matplotlib is not installed. CSV saved; install it with: pip install matplotlib")
    print(f"Benchmark data saved to {csv_path}")
    for row in rows:
        print(row)

if __name__ == "__main__":
    main()
