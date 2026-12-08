"""Recompute the Digital Euro Comparative Adoption Readiness Index from the normalized indicators.

Usage (from the repository root):
    python scripts/compute_index.py

Reads  data/processed/normalized_indicators.csv
Writes output/computed_scores.csv (dimension scores, arithmetic and geometric final scores, ranks)
Only the Python standard library is needed.
"""
import csv
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIMENSIONS = {
    "D1": [f"V{i}" for i in range(1, 5)],    # Digital Readiness and Capabilities
    "D2": [f"V{i}" for i in range(5, 10)],   # Access and Infrastructure
    "D3": [f"V{i}" for i in range(10, 13)],  # Digital Behavior and Preferences
    "D4": [f"V{i}" for i in range(13, 18)],  # Security and Trust
}


def ranks(values):
    order = sorted(values, key=values.get, reverse=True)
    return {k: i + 1 for i, k in enumerate(order)}


def main():
    with open(ROOT / "data/processed/normalized_indicators.csv", newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    results = []
    for r in rows:
        dims = {d: sum(float(r[v]) for v in vs) / len(vs) for d, vs in DIMENSIONS.items()}   # Equation 2
        arithmetic = sum(dims.values()) / len(dims)                                          # Equation 3
        geometric = math.prod(dims.values()) ** (1 / len(dims))                              # Equation 4
        results.append({"country": r["country"], "iso_code": r["iso_code"], **dims,
                        "final_arithmetic": arithmetic, "final_geometric": geometric})

    ra = ranks({x["iso_code"]: x["final_arithmetic"] for x in results})
    rg = ranks({x["iso_code"]: x["final_geometric"] for x in results})
    results.sort(key=lambda x: ra[x["iso_code"]])

    out_dir = ROOT / "output"
    out_dir.mkdir(exist_ok=True)
    fields = ["country", "iso_code", "D1", "D2", "D3", "D4", "final_arithmetic", "rank_arithmetic", "final_geometric", "rank_geometric"]
    with open(out_dir / "computed_scores.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for x in results:
            w.writerow({**{k: (round(v, 3) if isinstance(v, float) else v) for k, v in x.items()},
                        "rank_arithmetic": ra[x["iso_code"]], "rank_geometric": rg[x["iso_code"]]})

    print(f"{'Country':<12} {'Arith.':>7} {'Rank':>4} {'Geom.':>7} {'Rank':>4}")
    for x in results:
        print(f"{x['country']:<12} {x['final_arithmetic']:7.2f} {ra[x['iso_code']]:4d} {x['final_geometric']:7.2f} {rg[x['iso_code']]:4d}")
    print(f"\nWrote {out_dir / 'computed_scores.csv'}")


if __name__ == "__main__":
    main()
