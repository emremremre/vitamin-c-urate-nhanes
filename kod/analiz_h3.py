"""H3: C vitamininin kaynağı (meyve şekeri / takviye) ve ürik asit. Ön kayıt: ../HIPOTEZ_H3_onkayit.md

Kullanım: python -I analiz_h3.py <veri_klasoru>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # yalnız kendi kodumuz (analiz.py)

import numpy as np
import pandas as pd

import analiz as A

DONGU = {
    "J": dict(A.DONGULER["kesif"][0][1], iff="DR1IFF_J", dsq="DSQTOT_J"),
    "C": dict(A.DONGULER["tekrar"][0][1], iff="DR1IFF_C", dsq="DSQ1_C"),
    "D": dict(A.DONGULER["tekrar"][1][1], iff="DR1IFF_D", dsq="DSQ1_D"),
}


def meyve_sekeri(klasor, ad):
    d = pd.read_sas(f"{klasor}/{ad}.xpt", format="xport")[["SEQN", "DR1IFDCD", "DR1ISUGR"]]
    kod = d.DR1IFDCD.dropna().astype(np.int64).astype(str).reindex(d.index)
    meyve = kod.str.startswith("6").fillna(False)
    suyu = (kod.str.startswith("612") | kod.str.startswith("64")).fillna(False)
    d["meyve"] = np.where(meyve, d.DR1ISUGR, 0.0)
    d["meyve_suyu"] = np.where(suyu, d.DR1ISUGR, 0.0)
    g = d.groupby("SEQN")[["meyve", "meyve_suyu"]].sum()
    g["butun_meyve"] = g.meyve - g.meyve_suyu
    return g.reset_index()


def yukle(klasor, kod):
    f = DONGU[kod]
    d = A.dongu_yukle(klasor, kod, f)
    tot = A.oku(klasor, f["dr"], ["DR1DRSTZ", "DR1TSUGR", "DR1TKCAL", "DR1TPROT"])
    dsq_cols = ["DSD010"] + (["DSQTVC"] if kod == "J" else [])
    dsq = A.oku(klasor, f["dsq"], dsq_cols)
    d = d.merge(tot, on="SEQN", how="left").merge(meyve_sekeri(klasor, f["iff"]), on="SEQN", how="left")
    d = d.merge(dsq, on="SEQN", how="left")
    for c in ["meyve", "meyve_suyu", "butun_meyve"]:
        d[c] = d[c].fillna(0.0)  # besin kaydı olup meyve yemeyen = 0
    d["takviye"] = d.DSD010.map({1: 1.0, 2: 0.0})
    if kod == "J":
        # Takviye kullanmayanlarda (DSD010 = 2) DSQTVC boş gelir: onlar 0 sayılır.
        vc = d.DSQTVC
        d["takviye_vc"] = np.where(d.DSD010 == 2, 0.0,
                                   np.where(vc > 0, 1.0, np.where(vc.notna(), 0.0, np.nan)))
    else:
        d["takviye_vc"] = np.nan
    return d


def hazirla(ham, n):
    d, adim = A.hazirla(ham, n)
    d = d[d.DR1DRSTZ == 1].dropna(subset=["DR1TSUGR", "DR1TKCAL", "DR1TPROT"]).copy()
    adim["güvenilir besin kaydı"] = len(d)
    d["meyve10"] = d.meyve / 10
    d["suyu10"] = d.meyve_suyu / 10
    d["butun10"] = d.butun_meyve / 10
    d["diger10"] = (d.DR1TSUGR - d.meyve) / 10
    d["kcal100"] = d.DR1TKCAL / 100
    d["prot10"] = d.DR1TPROT / 10
    return d, adim


def X_m0(d):
    return A.tasarim(d, "parcali")


def X_m1(d, ayri=False):
    X = A.tasarim(d, "parcali")
    if ayri:
        X["suyu10"] = d.suyu10.values
        X["butun10"] = d.butun10.values
    else:
        X["meyve10"] = d.meyve10.values
    X["diger10"] = d.diger10.values
    X["kcal100"] = d.kcal100.values
    X["prot10"] = d.prot10.values
    return X


def fit(d, X, y=None):
    y = d.LBXSUA.values if y is None else y
    return A.anket_wls(X, y, d.w, d.SDMVSTRA, d.SDMVPSU)


def lk(b, V, df, a):
    return A.dogrusal_kombinasyon(b, V, df, a)


def f(t):
    est, se, lo, hi, p = t
    return f"{est:+.3f}  (%95 GA {lo:+.3f} / {hi:+.3f}, p={p:.4f})"


def kume(d, ad):
    print(f"\n=== {ad}  (n={len(d)}) ===")
    b0, V0, df0, _ = fit(d, X_m0(d))
    b1, V1, df1, _ = fit(d, X_m1(d))
    dus0 = lk(b0, V0, df0, {"vic": 1})
    dus1 = lk(b1, V1, df1, {"vic": 1})
    yuk0 = lk(b0, V0, df0, {"vic": 1, "vic_k1": 1, "vic_k2": 1})
    yuk1 = lk(b1, V1, df1, {"vic": 1, "vic_k1": 1, "vic_k2": 1})
    kuculme = (dus0[0] - dus1[0]) / dus0[0] * 100
    print(f"Düşük bölge eğimi  M0 {f(dus0)}")
    print(f"Düşük bölge eğimi  M1 {f(dus1)}")
    print(f"  küçülme: %{kuculme:.0f}")
    print(f"Yüksek bölge eğimi M0 {f(yuk0)}")
    print(f"Yüksek bölge eğimi M1 {f(yuk1)}")
    print(f"M1 meyve+suyu şekeri (10 g/gün)  {f(lk(b1, V1, df1, {'meyve10': 1}))}")
    print(f"M1 diğer şeker (10 g/gün)        {f(lk(b1, V1, df1, {'diger10': 1}))}")
    print(f"M1 enerji (100 kcal)             {f(lk(b1, V1, df1, {'kcal100': 1}))}")
    print(f"M1 protein (10 g)                {f(lk(b1, V1, df1, {'prot10': 1}))}")
    return dict(dus0=dus0, dus1=dus1, kuculme=kuculme)


def p1(d):
    alt = d[d.LBXVIC < A.KIRILMA[0]]
    X = pd.DataFrame({"sabit": np.ones(len(alt)), "vic": alt.LBXVIC.values})
    if alt.dongu.nunique() > 1:
        for k in sorted(alt.dongu.unique())[1:]:
            X[f"dongu_{k}"] = (alt.dongu.values == k).astype(float)
    b, V, df, _ = A.anket_wls(X, alt.meyve.values, alt.w, alt.SDMVSTRA, alt.SDMVPSU)
    print(f"\nP1: düşük bölgede (n={len(alt)}) C vit 1 mg/dL artınca meyve+suyu şekeri (g/gün): {f(lk(b, V, df, {'vic': 1}))}")


def p0(d, sutun="takviye"):
    dd = d.dropna(subset=[sutun])
    x, w = dd.LBXVIC.values, dd.w.values
    for ad, m in [("< 0,4", x < 0.4), ("0,4-1,2", (x >= 0.4) & (x <= 1.2)), ("> 1,2", x > 1.2)]:
        pay = (w[m] * dd[sutun].values[m]).sum() / w[m].sum()
        print(f"  {ad:8s} takviye kullanan payı %{pay*100:.0f}  (n={m.sum()}, kullanmayan n={(dd[sutun].values[m]==0).sum()})")


def p4(d, sutun="takviye"):
    yuk = d[(d.LBXVIC > A.KIRILMA[1])].dropna(subset=[sutun]).copy()
    kullanmayan = int((yuk[sutun] == 0).sum())
    X = A.tasarim(yuk, "dogrusal")
    X["takviye"] = yuk[sutun].values
    X["vic_x_takviye"] = yuk.LBXVIC.values * yuk[sutun].values
    b, V, df, tek = fit(yuk, X)
    print(f"P4 ({sutun}): yüksek bölge n={len(yuk)}, kullanmayan n={kullanmayan}, tek PSU'lu tabaka {tek}")
    print(f"  kullanmayanlarda eğim  {f(lk(b, V, df, {'vic': 1}))}")
    print(f"  kullananlarda eğim     {f(lk(b, V, df, {'vic': 1, 'vic_x_takviye': 1}))}")
    print(f"  etkileşim (fark)       {f(lk(b, V, df, {'vic_x_takviye': 1}))}")
    if kullanmayan < 200:
        print("  -> kullanmayan < 200: ön kayda göre YETERSİZ GÜÇ")


def kesif_ayri(d):
    b, V, df, _ = fit(d, X_m1(d, ayri=True))
    print("\nKeşif niteliğinde (karar dışı): meyve suyu ve bütün meyve şekeri ayrı, 10 g/gün")
    print(f"  meyve suyu    {f(lk(b, V, df, {'suyu10': 1}))}")
    print(f"  bütün meyve   {f(lk(b, V, df, {'butun10': 1}))}")
    print(f"  düşük bölge eğimi bu modelde {f(lk(b, V, df, {'vic': 1}))}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    klasor = sys.argv[1]
    hepsi = pd.concat([yukle(klasor, k) for k in ["C", "D", "J"]], ignore_index=True)
    d, adim = hazirla(hepsi, 3)
    print("Örneklem adımları (3 döngü birlikte):")
    for k, v in adim.items():
        print(f"  {k:30s} {v}")

    sonuc = {}
    sonuc["birlesik"] = kume(d, "Birleşik 2003-2006 + 2017-2018")
    sonuc["J"] = kume(d[d.dongu == "J"], "2017-2018")
    sonuc["CD"] = kume(d[d.dongu != "J"], "2003-2006")

    p1(d)
    print("\nP0: takviye kullanımı bölgelere göre (birleşik)")
    p0(d)
    print()
    p4(d)
    print("\nİkincil tanım, yalnız 2017-2018: takviyeden C vitamini > 0")
    dj = d[d.dongu == "J"]
    p0(dj, "takviye_vc")
    p4(dj, "takviye_vc")
    kesif_ayri(d)

    print("\nÖzet: düşük bölge eğimi küçülmesi  birleşik %{:.0f}, 2017-18 %{:.0f}, 2003-06 %{:.0f}".format(
        sonuc["birlesik"]["kuculme"], sonuc["J"]["kuculme"], sonuc["CD"]["kuculme"]))
