"""Post hoc comparison of the slopes in the three samples (not part of any plan).

Fits the main piecewise model in NHANES 2003-2006, 2017-2018 and NHANES III, combines the slopes with fixed
inverse-variance weights and tests heterogeneity with Cochran's Q.

Usage (from the package folder): python -I kod/compare_three_samples.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import numpy as np
import pandas as pd
from scipy import stats

import analiz as A
import analiz_nhanes3 as N3

DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "veri")
REGIONS = {"below 0.4": {"vic": 1}, "0.4 to 1.2": {"vic": 1, "vic_k1": 1},
           "above 1.2": {"vic": 1, "vic_k1": 1, "vic_k2": 1}}


def later_sample(name):
    parts = [A.dongu_yukle(DATA, k, f) for k, f in A.DONGULER[name]]
    d, _ = A.hazirla(pd.concat(parts, ignore_index=True), len(parts))
    return A.anket_wls(A.tasarim(d, "parcali"), d.LBXSUA.values, d.w, d.SDMVSTRA, d.SDMVPSU)[:3]


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    d3, _ = N3.hazirla(N3.ham_veri())
    fits = {"2003-2006": later_sample("tekrar"), "2017-2018": later_sample("kesif"),
            "NHANES III": N3.model(d3, d3.UAP.values, "parcali")[:3]}
    for region, weights in REGIONS.items():
        rows = {s: A.dogrusal_kombinasyon(*fit, weights) for s, fit in fits.items()}
        b, se = np.array([r[0] for r in rows.values()]), np.array([r[1] for r in rows.values()])
        w = 1 / se ** 2
        mean, q = (w @ b) / w.sum(), 0.0
        q = float((w * (b - mean) ** 2).sum())
        half = 1.96 * w.sum() ** -0.5
        print(f"{region:10s} " + "  ".join(f"{s} {r[0]:+.3f} (SE {r[1]:.3f})" for s, r in rows.items()))
        print(f"{'':10s} combined {mean:+.3f} ({mean - half:+.3f} to {mean + half:+.3f}); "
              f"heterogeneity Q {q:.2f}, p = {stats.chi2.sf(q, len(b) - 1):.4f}")
