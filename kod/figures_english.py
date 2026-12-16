"""Figures 1 and 2 of the paper, drawn from the band estimates.

Usage (from the package folder): python -I kod/figures_english.py <folder with the two csv files> <output folder>
"""
import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

INK, GREY, LINE, BAND = "#1f2937", "#6b7280", "#d1d5db", "#f3f4f6"
FIGURES = [("figure1.png", "dilimler.csv", "NHANES 2003–2006 and 2017–2018 (n = 11,306)"),
           ("figure2.png", "dilimler_nhanes3.csv", "NHANES III, 1988–1994 (n = 12,920)")]


def draw(csv, title, out):
    t = pd.read_csv(csv)
    reference = t.alt_ga == t.ust_ga
    d, r = t[~reference], t[reference]
    fig, ax = plt.subplots(figsize=(7, 4.6), dpi=300)
    ax.axvspan(0, 0.4, color=BAND, zorder=0, lw=0)
    ax.axhline(0, color=GREY, lw=1, zorder=1)
    ax.plot(t.ortanca, t.fark, color=LINE, lw=1.5, zorder=2)
    ax.vlines(d.ortanca, d.alt_ga, d.ust_ga, color=INK, lw=1.5, zorder=3)
    ax.plot(d.ortanca, d.fark, "o", ms=6.5, color=INK, mec="white", mew=1, zorder=4)
    ax.plot(r.ortanca, r.fark, "o", ms=7, color="white", mec=INK, mew=1.5, zorder=4)
    ax.annotate("reference band\n0.4–0.6 mg/dL", (r.ortanca.iloc[0], 0), (0.5, 0.3), ha="center", va="bottom",
                fontsize=9, color=GREY, arrowprops=dict(arrowstyle="-", color=GREY, lw=0.8, shrinkB=6))
    ax.set(xlim=(0, 2.4), ylim=(-0.65, 0.45), xlabel="Serum vitamin C, mg/dL (weighted median of the band)",
           ylabel="Adjusted difference in serum urate, mg/dL")
    ax.set_title(title, loc="left", fontsize=11, color=INK)
    ax.spines[["top", "right"]].set_visible(False)
    ax.tick_params(colors=INK)
    fig.tight_layout()
    fig.savefig(out, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    source, target = sys.argv[1], sys.argv[2]
    os.makedirs(target, exist_ok=True)
    for name, csv, title in FIGURES:
        draw(os.path.join(source, csv), title, os.path.join(target, name))
        print("written", name)
