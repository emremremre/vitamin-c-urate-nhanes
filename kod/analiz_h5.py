"""H5: yedek antioksidan tüketimi. Ön kayıt: ../HIPOTEZ_H5_onkayit.md

Kullanım: python -I analiz_h5.py <veri_klasoru>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # yalnız kendi kodumuz (analiz.py)

import numpy as np
import pandas as pd

import analiz as A

DONGU = {"J": A.DONGULER["kesif"][0][1], "C": A.DONGULER["tekrar"][0][1], "D": A.DONGULER["tekrar"][1][1]}
CRP = {"C": ("L11_C", "LBXCRP", 10.0), "D": ("CRP_D", "LBXCRP", 10.0), "J": ("HSCRP_J", "LBXHSCRP", 1.0)}


def yukle(klasor, kod):
    f = DONGU[kod]
    d = A.dongu_yukle(klasor, kod, f)
    d = d.merge(A.oku(klasor, f["bio"], ["LBXSTB"]), on="SEQN", how="left")
    dosya, sutun, carpan = CRP[kod]
    c = A.oku(klasor, dosya, [sutun])
    c["crp"] = c[sutun] * carpan
    return d.merge(c[["SEQN", "crp"]], on="SEQN", how="left")


def f(t):
    est, se, lo, hi, p = t
    return f"{est:+.3f}  (%95 GA {lo:+.3f} / {hi:+.3f}, p={p:.4f})"


def etkilesim(d, grup, ad):
    dd = d.dropna(subset=[grup]).copy()
    g = dd[grup].values
    X = A.tasarim(dd, "parcali")
    X["g"] = g
    X["g_vic"] = g * X["vic"].values
    X["g_vic_k1"] = g * X["vic_k1"].values
    X["g_vic_k2"] = g * X["vic_k2"].values
    b, V, df, tek = A.anket_wls(X, dd.LBXSUA.values, dd.w, dd.SDMVSTRA, dd.SDMVPSU)
    L = lambda a: A.dogrusal_kombinasyon(b, V, df, a)
    alt = dd.LBXVIC.values < A.KIRILMA[0]
    print(f"  [{ad}] n={len(dd)}, düşük bölgede grup=1 n={(alt & (g == 1)).sum()}, grup=0 n={(alt & (g == 0)).sum()}")
    print(f"    düşük bölge eğimi, grup=0   {f(L({'vic': 1}))}")
    print(f"    düşük bölge eğimi, grup=1   {f(L({'vic': 1, 'g_vic': 1}))}")
    r_dus = L({"g_vic": 1})
    print(f"    ETKİLEŞİM düşük bölge       {f(r_dus)}")
    r_orta = L({"g_vic": 1, "g_vic_k1": 1})
    print(f"    etkileşim orta bölge        {f(r_orta)}")
    print(f"    etkileşim yüksek bölge      {f(L({'g_vic': 1, 'g_vic_k1': 1, 'g_vic_k2': 1}))}")
    return r_dus, r_orta


def bilirubin(d):
    dd = d.dropna(subset=["LBXSTB"])
    X = A.tasarim(dd, "parcali")
    b, V, df, _ = A.anket_wls(X, dd.LBXSTB.values, dd.w, dd.SDMVSTRA, dd.SDMVPSU)
    L = lambda a: A.dogrusal_kombinasyon(b, V, df, a)
    r4 = L({"vic": 1})
    print(f"  [bilirubin, mg/dL] n={len(dd)}")
    print(f"    düşük bölge   {f(r4)}")
    print(f"    orta bölge    {f(L({'vic': 1, 'vic_k1': 1}))}")
    print(f"    yüksek bölge  {f(L({'vic': 1, 'vic_k1': 1, 'vic_k2': 1}))}")
    return r4


def r0(d):
    x, w = d.LBXVIC.values, d.w.values
    print("R0: grupların payı (ağırlıklı), C vitamini bölgelerine göre")
    for ad, m in [("< 0,4", x < 0.4), ("0,4-1,2", (x >= 0.4) & (x <= 1.2)), ("> 1,2", x > 1.2)]:
        s = (w[m] * d.sigara.values[m]).sum() / w[m].sum()
        mc = m & d.yuksek_crp.notna().values
        c = (w[mc] * d.yuksek_crp.values[mc]).sum() / w[mc].sum()
        print(f"  {ad:8s} sigara içen %{s*100:.0f}   yüksek CRP %{c*100:.0f}")


def kume(d, ad):
    print(f"\n=== {ad}  (n={len(d)}) ===")
    r1 = etkilesim(d, "sigara", "sigara")
    r2 = etkilesim(d, "yuksek_crp", "yüksek CRP")
    r4 = bilirubin(d)
    return r1, r2, r4


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    klasor = sys.argv[1]
    hepsi = pd.concat([yukle(klasor, k) for k in ["C", "D", "J"]], ignore_index=True)
    d, adim = A.hazirla(hepsi, 3)
    d["sigara"] = (d.LBXCOT >= 10).astype(float)
    d["yuksek_crp"] = np.where(d.crp.isna(), np.nan, (d.crp >= 3).astype(float))
    adim["CRP ölçülmüş"] = int(d.crp.notna().sum())
    adim["bilirubin ölçülmüş"] = int(d.LBXSTB.notna().sum())
    print("Örneklem adımları (3 döngü birlikte):")
    for k, v in adim.items():
        print(f"  {k:30s} {v}")
    r0(d)
    kume(d, "Birleşik 2003-2006 + 2017-2018")
    kume(d[d.dongu == "J"], "2017-2018")
    kume(d[d.dongu != "J"], "2003-2006")
