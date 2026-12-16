"""H4: düşük C vitamini ucundaki pozitif eğim ve kan şekeri (HbA1c). Ön kayıt: ../HIPOTEZ_H4_onkayit.md

Kullanım: python -I analiz_h4.py <veri_klasoru>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # yalnız kendi kodumuz (analiz.py)

import numpy as np
import pandas as pd

import analiz as A

GHB = {"C": "L10_C", "D": "GHB_D", "J": "GHB_J"}
DONGU = {"J": A.DONGULER["kesif"][0][1], "C": A.DONGULER["tekrar"][0][1], "D": A.DONGULER["tekrar"][1][1]}
HBA1C_KIRILMA = (5.7, 6.5, 8.0)


def yukle(klasor, kod):
    d = A.dongu_yukle(klasor, kod, DONGU[kod])
    return d.merge(A.oku(klasor, GHB[kod], ["LBXGH"]), on="SEQN", how="left")


def X_m0(d):
    return A.tasarim(d, "parcali")


def X_m2a(d):
    X = A.tasarim(d, "parcali")
    h = d.LBXGH.values
    X["hba1c"] = h
    for k in HBA1C_KIRILMA:
        X[f"hba1c_k{k}"] = np.maximum(h - k, 0)
    return X


def fit(d, X):
    return A.anket_wls(X, d.LBXSUA.values, d.w, d.SDMVSTRA, d.SDMVPSU)


def f(t):
    est, se, lo, hi, p = t
    return f"{est:+.3f}  (%95 GA {lo:+.3f} / {hi:+.3f}, p={p:.4f})"


def dusuk(b, V, df):
    return A.dogrusal_kombinasyon(b, V, df, {"vic": 1})


def kume(d, ad):
    print(f"\n=== {ad}  (n={len(d)}) ===")
    b0, V0, df0, _ = fit(d, X_m0(d))
    m0 = dusuk(b0, V0, df0)
    b2, V2, df2, _ = fit(d, X_m2a(d))
    m2a = dusuk(b2, V2, df2)
    d2b = d[d.LBXGH < 6.5]
    b3, V3, df3, _ = fit(d2b, X_m0(d2b))
    m2b = dusuk(b3, V3, df3)
    k_a = (m0[0] - m2a[0]) / m0[0] * 100
    k_b = (m0[0] - m2b[0]) / m0[0] * 100
    print(f"Düşük bölge eğimi M0              {f(m0)}")
    print(f"Düşük bölge eğimi M2a (+HbA1c)    {f(m2a)}   küçülme %{k_a:.0f}")
    print(f"Düşük bölge eğimi M2b (HbA1c<6,5, n={len(d2b)}) {f(m2b)}   küçülme %{k_b:.0f}")
    # Q2: HbA1c > 8 bölgesinde HbA1c eğimi
    a = {"hba1c": 1}
    for k in HBA1C_KIRILMA:
        a[f"hba1c_k{k}"] = 1
    print(f"Q2: M2a'da HbA1c > 8 bölgesinde eğim (1 puan başına) {f(A.dogrusal_kombinasyon(b2, V2, df2, a))}")
    print(f"    HbA1c 6,5-8 bölgesinde eğim                       "
          f"{f(A.dogrusal_kombinasyon(b2, V2, df2, {'hba1c': 1, 'hba1c_k5.7': 1, 'hba1c_k6.5': 1}))}")
    return k_a, k_b


def q1(d):
    x, w, h = d.LBXVIC.values, d.w.values, d.LBXGH.values
    print("\nQ1: HbA1c ≥ 6,5 ve ≥ 8 olanların payı (ağırlıklı), C vitamini bölgelerine göre")
    for ad, m in [("< 0,4", x < 0.4), ("0,4-1,2", (x >= 0.4) & (x <= 1.2)), ("> 1,2", x > 1.2)]:
        p65 = (w[m] * (h[m] >= 6.5)).sum() / w[m].sum()
        p8 = (w[m] * (h[m] >= 8.0)).sum() / w[m].sum()
        print(f"  {ad:8s} ≥6,5: %{p65*100:.1f}   ≥8: %{p8*100:.1f}   (n={m.sum()})")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    klasor = sys.argv[1]
    hepsi = pd.concat([yukle(klasor, k) for k in ["C", "D", "J"]], ignore_index=True)
    d, adim = A.hazirla(hepsi, 3)
    d = d.dropna(subset=["LBXGH"]).copy()
    adim["HbA1c ölçülmüş"] = len(d)
    print("Örneklem adımları (3 döngü birlikte):")
    for k, v in adim.items():
        print(f"  {k:30s} {v}")
    q1(d)
    sonuc = {
        "birlesik": kume(d, "Birleşik 2003-2006 + 2017-2018"),
        "J": kume(d[d.dongu == "J"], "2017-2018"),
        "CD": kume(d[d.dongu != "J"], "2003-2006"),
    }
    print("\nÖzet küçülme (M2a / M2b):")
    for k, (a, b) in sonuc.items():
        print(f"  {k:9s} %{a:.0f} / %{b:.0f}")
