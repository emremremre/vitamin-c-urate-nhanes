"""H6: takviye dozu ve ürik asit (SVCT1 ortak taşıyıcı modeli). Ön kayıt: ../HIPOTEZ_H6_onkayit.md

Kullanım: python -I analiz_h6.py <veri_klasoru>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # yalnız kendi kodumuz

import numpy as np
import pandas as pd

import analiz as A
import takviye_doz as T
from analiz_artefakt import rcs_taban

DONGU = {"J": A.DONGULER["kesif"][0][1], "C": A.DONGULER["tekrar"][0][1], "D": A.DONGULER["tekrar"][1][1]}


def yukle(klasor, kod, icerik):
    f = DONGU[kod]
    d = A.dongu_yukle(klasor, kod, f)
    dz = T.doz_2017_18(klasor, icerik) if kod == "J" else T.doz_2003_06(klasor, f"DSQ1_{kod}", f"DSQ2_{kod}", icerik)
    d = d.merge(dz[["SEQN", "takviye_vc_doz", "DSDCOUNT"]], on="SEQN", how="left")
    return d.merge(A.oku(klasor, f["dr"], ["DR1TVC"]), on="SEQN", how="left")


def hazirla(ham, n):
    d, adim = A.hazirla(ham, n)
    adim["doz hesaplanmış"] = int(d.takviye_vc_doz.notna().sum())
    d = d[d.takviye_vc_doz > 0].copy()
    adim["takviyeden C vit > 0"] = len(d)
    d["log2_doz"] = np.log2(d.takviye_vc_doz)
    return d, adim


def fit(d, X):
    return A.anket_wls(X, d.LBXSUA.values, d.w, d.SDMVSTRA, d.SDMVPSU)


def f(t):
    est, se, lo, hi, p = t
    return f"{est:+.3f}  (%95 GA {lo:+.3f} / {hi:+.3f}, p={p:.4f})"


def ana(d):
    X = A.tasarim(d, "parcali")
    X["log2_doz"] = d.log2_doz.values
    b, V, df, tek = fit(d, X)
    return A.dogrusal_kombinasyon(b, V, df, {"log2_doz": 1}), df, tek


def p2(d):
    X = A.tasarim(d, "parcali")
    x = d.takviye_vc_doz.values
    X["doz_100_500"] = ((x > 100) & (x <= 500)).astype(float)
    X["doz_500_ust"] = (x > 500).astype(float)
    b, V, df, _ = fit(d, X)
    return (A.dogrusal_kombinasyon(b, V, df, {"doz_100_500": 1}),
            A.dogrusal_kombinasyon(b, V, df, {"doz_500_ust": 1}),
            A.dogrusal_kombinasyon(b, V, df, {"doz_500_ust": 1, "doz_100_500": -1}),
            {"<=100": int((x <= 100).sum()), "100-500": int(((x > 100) & (x <= 500)).sum()), ">500": int((x > 500).sum())})


def s1(d):
    dd = d.dropna(subset=["DSDCOUNT", "DR1TVC"])
    X = A.tasarim(dd, "parcali")
    X["log2_doz"] = dd.log2_doz.values
    X["takviye_sayisi"] = dd.DSDCOUNT.values
    X["besin_vc_100"] = dd.DR1TVC.values / 100
    b, V, df, _ = fit(dd, X)
    return A.dogrusal_kombinasyon(b, V, df, {"log2_doz": 1}), len(dd)


def s2(d):
    dd = d[d.egfr >= 60]
    t, _, _ = ana(dd)
    return t, len(dd)


def s3(d):
    x = d.LBXVIC.values
    t = np.percentile(x, [5, 27.5, 50, 72.5, 95])
    X = A.tasarim(d, "dogrusal").drop(columns=["vic"])
    B = rcs_taban(x, t)
    for i in range(B.shape[1]):
        X[f"rcs{i}"] = B[:, i]
    X["log2_doz"] = d.log2_doz.values
    b, V, df, _ = fit(d, X)
    return A.dogrusal_kombinasyon(b, V, df, {"log2_doz": 1}), t


def karar_p1(t):
    est, _, lo, hi, _ = t
    if hi < 0:
        return "TUTTU"
    if est < 0:
        return "negatif, GA sıfırı içeriyor"
    return "TUTMADI (sıfır ya da pozitif)"


def kume(d, ad, adim):
    print(f"\n=== {ad} ===")
    for k, v in adim.items():
        print(f"  {k:30s} {v}")
    rho = d.takviye_vc_doz.rank().corr(d.LBXVIC.rank())
    print(f"P0: doz ~ serum C vit Spearman r = {rho:.3f}")
    t, df, tek = ana(d)
    print(f"Serbestlik derecesi {df}, tek PSU'lu tabaka {tek}")
    print(f"P1: log2(doz) katsayısı (ürik asit, mg/dL, doz iki katına çıkınca)  {f(t)}  -> {karar_p1(t)}")
    a, b_, c, n = p2(d)
    print(f"P2: doz basamakları n={n}  (referans <=100 mg/gün)")
    print(f"     100-500  {f(a)}")
    print(f"     >500     {f(b_)}")
    print(f"     >500 eksi 100-500  {f(c)}")
    t1, n1 = s1(d)
    print(f"S1: + takviye sayısı + besinden C vit (n={n1})  {f(t1)}")
    t2, n2 = s2(d)
    print(f"S2: eGFR >= 60 (n={n2})                     {f(t2)}")
    t3, dug = s3(d)
    print(f"S3: serum C vit kübik spline                {f(t3)}  (düğümler {np.round(dug, 2).tolist()})")
    return t


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    klasor = sys.argv[1]
    icerik = T.vc_icerik(klasor)
    J = yukle(klasor, "J", icerik)
    CD = pd.concat([yukle(klasor, k, icerik) for k in ["C", "D"]], ignore_index=True)
    dj, aj = hazirla(J, 1)
    dcd, acd = hazirla(CD, 2)
    tj = kume(dj, "KEŞİF 2017-2018", aj)
    tcd = kume(dcd, "TEKRAR 2003-2006", acd)
    kj, kcd = karar_p1(tj), karar_p1(tcd)
    print("\nKARAR (ön kayıttaki ölçüte göre):")
    if kj == "TUTTU" and kcd == "TUTTU":
        print("  H6 DESTEKLENDİ")
    elif tj[0] >= 0 or tcd[0] >= 0:
        print("  H6 ÇÜRÜDÜ (bir veri setinde β sıfır ya da pozitif)")
    elif kj == "TUTTU" or kcd == "TUTTU":
        print("  H6 KISMEN DESTEKLENDİ")
    else:
        print("  H6 ÇÜRÜDÜ (iki veri setinde de GA sıfırı içeriyor)")
