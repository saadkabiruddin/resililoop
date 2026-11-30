"""Plot CUSUM detection time against threshold h from an analyzer roc.csv.

    python eval/plot_threshold.py results/local-matrix/roc.csv results/local-matrix/ttd_vs_h.png
"""
import csv
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

src, dst = sys.argv[1], sys.argv[2]
K, H_NOW = 0.05, 4
rows = [r for r in csv.DictReader(open(src)) if float(r["k"]) == K]
attacks = [("bias", "Bias"), ("ramp", "Slow ramp"), ("forgery", "Forgery"), ("flood", "Flooding")]
colors = ["#1f77b4", "#d62728", "#2ca02c", "#9467bd"]

fig, ax = plt.subplots(figsize=(6.4, 3.0))
for (a, name), col in zip(attacks, colors):
    pts = [(float(r["h"]), float(r[f"ttd_{a}_s"])) for r in rows if r[f"ttd_{a}_s"]]
    ax.plot(*zip(*pts), marker="o", ms=3.5, lw=1.5, color=col, label=name)
ax.axvline(H_NOW, color="0.4", ls="--", lw=1)
ax.text(H_NOW * 1.07, 3.2, f"h = {H_NOW} (used)", fontsize=9, color="0.3")
ax.set_xscale("log")
ax.set_yscale("log")
ax.set_xlabel("CUSUM threshold h", fontsize=10)
ax.set_ylabel("time to detect (s)", fontsize=10)
ax.tick_params(labelsize=9)
from matplotlib.ticker import FuncFormatter
fmt = FuncFormatter(lambda v, _: f"{v:g}")
ax.xaxis.set_major_formatter(fmt)
ax.yaxis.set_major_formatter(fmt)
ax.grid(True, which="major", alpha=0.3)
ax.legend(fontsize=9, frameon=False, loc="center left", bbox_to_anchor=(1.0, 0.5))
fig.tight_layout()
fig.savefig(dst, dpi=200)
