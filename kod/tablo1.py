"""Makale Tablo 1: analiz örnekleminin anket ağırlıklı özellikleri, iki veri seti ayrı.

Kullanım: python -I tablo1.py <veri_klasoru>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import numpy as np
import pandas as pd

import analiz as A


def ort(x, w):
    return float(np.average(x, weights=w))


def yuzdelik(x, w, q):
    s = np.argsort(x)
    cw = np.cumsum(w[s]) / w.sum()
    return float(np.interp(q, cw, x[s]))


def ozet(d):
    w = d.w.values
    kot = d.LBXCOT.values
    vic = d.LBXVIC.values
    ua = d.LBXSUA.values
    kadin = d.kadin.values == 1
    hiper = np.where(kadin, ua > 6.0, ua > 7.0)
    dsq = d.DSD010.map({1: 1.0, 2: 0.0})
    m = dsq.notna().values
    s = {
        "n": len(d),
        "Age, years, mean": ort(d.RIDAGEYR, w),
        "Women, %": 100 * ort(kadin, w),
        "Non-Hispanic White, %": 100 * ort(d.RIDRETH1 == 3, w),
        "Non-Hispanic Black, %": 100 * ort(d.RIDRETH1 == 4, w),
        "Mexican American or other Hispanic, %": 100 * ort(d.RIDRETH1.isin([1, 2]), w),
        "Other or multiracial, %": 100 * ort(d.RIDRETH1 == 5, w),
        "Body mass index, kg/m2, mean": ort(d.BMXBMI, w),
        "eGFR, mL/min/1.73 m2, mean": ort(d.egfr, w),
        "eGFR < 60, %": 100 * ort(d.egfr < 60, w),
        "Serum cotinine >= 10 ng/mL, %": 100 * ort(kot >= 10, w),
        "Any dietary supplement in past 30 days, %": 100 * ort(dsq.values[m], w[m]),
        "Serum vitamin C, mg/dL, median": yuzdelik(vic, w, 0.5),
        "Serum vitamin C, mg/dL, 25th percentile": yuzdelik(vic, w, 0.25),
        "Serum vitamin C, mg/dL, 75th percentile": yuzdelik(vic, w, 0.75),
        "Serum vitamin C < 0.2 mg/dL (deficiency), %": 100 * ort(vic < 0.2, w),
        "Serum vitamin C < 0.4 mg/dL, %": 100 * ort(vic < 0.4, w),
        "Serum vitamin C > 1.2 mg/dL, %": 100 * ort(vic > 1.2, w),
        "Serum urate, mg/dL, mean": ort(ua, w),
        "Hyperuricemia, % (>7.0 men, >6.0 women)": 100 * ort(hiper, w),
    }
    return s


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    klasor = sys.argv[1]
    dsq = {"J": "DSQTOT_J", "C": "DSQ1_C", "D": "DSQ1_D"}
    sonuc = {}
    for ad, grup in [("2017-2018", "kesif"), ("2003-2006", "tekrar")]:
        parcalar = []
        for kod, f in A.DONGULER[grup]:
            d = A.dongu_yukle(klasor, kod, f)
            parcalar.append(d.merge(A.oku(klasor, dsq[kod], ["DSD010"]), on="SEQN", how="left"))
        d, _ = A.hazirla(pd.concat(parcalar, ignore_index=True), len(parcalar))
        sonuc[ad] = ozet(d)
    t = pd.DataFrame(sonuc)
    print(t.round(2).to_string())
