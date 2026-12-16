"""Düşük uçtaki desen artefakt mı? Ön kayıt: ../ARTEFAKT_onkayit.md

Kullanım: python -I analiz_artefakt.py <veri_klasoru> <cikti_klasoru>
Şekil verisi <cikti_klasoru>/dilimler.csv dosyasına yazılır.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # yalnız kendi kodumuz (analiz.py)

import numpy as np
import pandas as pd

import analiz as A

DONGU = {"J": A.DONGULER["kesif"][0][1], "C": A.DONGULER["tekrar"][0][1], "D": A.DONGULER["tekrar"][1][1]}
FAST = {"J": "FASTQX_J", "D": "FASTQX_D", "C": "PH_C"}
DILIM = [0, 0.1, 0.2, 0.3, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4, 1.7, 2.0, np.inf]
REF_DILIM = 4  # 0,4-0,6


def yukle(klasor, kod):
    f = DONGU[kod]
    d = A.dongu_yukle(klasor, kod, f)
    d = d.merge(A.oku(klasor, FAST[kod], ["PHAFSTHR", "PHAFSTMN", "PHDSESN"]), on="SEQN", how="left")
    return d.merge(A.oku(klasor, f["bmx"], ["BMXARMC"]), on="SEQN", how="left")


def egim(d, X):
    b, V, df, _ = A.anket_wls(X, d.LBXSUA.values, d.w, d.SDMVSTRA, d.SDMVPSU)
    return A.dogrusal_kombinasyon(b, V, df, {"vic": 1})


def temel(d):
    return egim(d, A.tasarim(d, "parcali"))


def siniflandir(t, ref):
    est, _, lo, hi, _ = t
    if lo > 0:
        return "DAYANIKLI"
    if est > 0 and est >= 0.5 * ref:
        return "ZAYIFLATTI"
    return "YOK ETTİ"


def f(t):
    est, se, lo, hi, p = t
    return f"{est:+.3f}  (%95 GA {lo:+.3f} / {hi:+.3f}, p={p:.4f})"


def agirlikli_yuzdelik(x, w, q):
    s = np.argsort(x)
    cw = np.cumsum(w[s]) / w.sum()
    return np.interp(q, cw, x[s])


def rcs_taban(x, t):
    k = len(t)
    olcek = (t[-1] - t[0]) ** 2
    p3 = lambda u: np.maximum(u, 0) ** 3
    kol = [x]
    for j in range(k - 2):
        kol.append((p3(x - t[j]) - p3(x - t[k - 2]) * (t[k - 1] - t[j]) / (t[k - 1] - t[k - 2])
                    + p3(x - t[k - 1]) * (t[k - 2] - t[j]) / (t[k - 1] - t[k - 2])) / olcek)
    return np.column_stack(kol)


def k2c(d):
    x = d.LBXVIC.values
    t = np.percentile(x, [5, 27.5, 50, 72.5, 95])
    X = A.tasarim(d, "dogrusal").drop(columns=["vic"])
    B = rcs_taban(x, t)
    adlar = [f"rcs{i}" for i in range(B.shape[1])]
    for i, a in enumerate(adlar):
        X[a] = B[:, i]
    b, V, df, _ = A.anket_wls(X, d.LBXSUA.values, d.w, d.SDMVSTRA, d.SDMVPSU)
    fark = rcs_taban(np.array([0.1]), t)[0] - rcs_taban(np.array([0.4]), t)[0]
    return A.dogrusal_kombinasyon(b, V, df, dict(zip(adlar, fark))), t


def k3a(d):
    X = A.tasarim(d, "parcali")
    X = X.drop(columns=[c for c in X.columns if c == "sabit" or c.startswith("dongu_")])
    psu = d.SDMVSTRA.astype(int).astype(str) + "_" + d.SDMVPSU.astype(int).astype(str)
    for p in sorted(psu.unique()):
        X[f"psu_{p}"] = (psu.values == p).astype(float)
    return egim(d, X), psu.nunique()


def k3b(d):
    dd = d.dropna(subset=["PHDSESN", "PHAFSTHR"]).copy()
    dd = dd[dd.PHDSESN.isin([0, 1, 2])]
    X = A.tasarim(dd, "parcali")
    X["oturum_ogle"] = (dd.PHDSESN.values == 1).astype(float)
    X["oturum_aksam"] = (dd.PHDSESN.values == 2).astype(float)
    X["aclik_saat"] = dd.PHAFSTHR.values + dd.PHAFSTMN.fillna(0).values / 60
    return dd, egim(dd, X)


def k4a(d):
    dd = d.dropna(subset=["BMXARMC"]).copy()
    X = A.tasarim(dd, "parcali").drop(columns=["egfr"])
    X["log_kreatinin"] = np.log(dd.LBXSCR.values)
    X["kol_cevresi"] = dd.BMXARMC.values
    return dd, egim(dd, X)


def dilimler(d):
    x = d.LBXVIC.values
    idx = np.digitize(x, DILIM[1:-1])  # 0..11
    X = A.tasarim(d, "dogrusal").drop(columns=["vic"])
    adlar = []
    for i in range(len(DILIM) - 1):
        if i == REF_DILIM:
            continue
        a = f"dilim{i}"
        X[a] = (idx == i).astype(float)
        adlar.append((i, a))
    b, V, df, _ = A.anket_wls(X, d.LBXSUA.values, d.w, d.SDMVSTRA, d.SDMVPSU)
    satirlar = []
    w = d.w.values
    for i in range(len(DILIM) - 1):
        m = idx == i
        n = int(m.sum())
        orta = float(agirlikli_yuzdelik(x[m], w[m], 0.5))  # dilimin ağırlıklı ortancası (şekilde x konumu)
        if i == REF_DILIM:
            satirlar.append(dict(dilim=i, alt=DILIM[i], ust=DILIM[i + 1], ortanca=orta, n=n, fark=0.0, alt_ga=0.0, ust_ga=0.0))
            continue
        est, se, lo, hi, p = A.dogrusal_kombinasyon(b, V, df, {f"dilim{i}": 1})
        satirlar.append(dict(dilim=i, alt=DILIM[i], ust=DILIM[i + 1], ortanca=orta, n=n, fark=est, alt_ga=lo, ust_ga=hi))
    return pd.DataFrame(satirlar)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    klasor, cikti = sys.argv[1], sys.argv[2]
    hepsi = pd.concat([yukle(klasor, k) for k in ["C", "D", "J"]], ignore_index=True)
    d, adim = A.hazirla(hepsi, 3)
    print(f"Örneklem: {len(d)}")

    t0 = temel(d)
    ref = t0[0]
    print(f"\nTEMEL düşük bölge eğimi              {f(t0)}")
    sonuc = []

    def yaz(ad, t, ref_yerel=None, n=None):
        r = ref if ref_yerel is None else ref_yerel
        s = siniflandir(t, r)
        kucul = (r - t[0]) / r * 100
        ek = f", n={n}" if n else ""
        print(f"{ad:38s} {f(t)}  küçülme %{kucul:.0f}  -> {s}{ek}")
        sonuc.append((ad, s))

    # K1
    d1a = d[d.LBXVIC >= 0.1]
    yaz("K1a C vit < 0,1 çıkarıldı", temel(d1a), n=len(d1a))
    alt, ust = agirlikli_yuzdelik(d.LBXSUA.values, d.w.values, [0.01, 0.99])
    d1b = d[(d.LBXSUA >= alt) & (d.LBXSUA <= ust)]
    yaz(f"K1b ürik asit %1-%99 ({alt:.1f}-{ust:.1f})", temel(d1b), n=len(d1b))

    # K2
    eski = A.KIRILMA
    A.KIRILMA = (0.3, 1.2)
    yaz("K2a düşük kırılma 0,3", temel(d))
    A.KIRILMA = (0.5, 1.2)
    yaz("K2b düşük kırılma 0,5", temel(d))
    A.KIRILMA = eski
    fark, dugum = k2c(d)
    s = "DAYANIKLI" if fark[3] < 0 else ("ZAYIFLATTI" if fark[0] < 0 else "YOK ETTİ")
    print(f"{'K2c spline: ürik(0,1) - ürik(0,4)':38s} {f(fark)}  -> {s}  (düğümler {np.round(dugum, 2).tolist()})")
    sonuc.append(("K2c spline", s))

    # K3
    t3a, npsu = k3a(d)
    yaz(f"K3a tabaka×PSU sabit etkisi ({npsu} PSU)", t3a)
    d3b, t3b = k3b(d)
    yaz("K3b oturum + açlık (aynı örneklem temel)", t3b, ref_yerel=temel(d3b)[0], n=len(d3b))
    print(f"{'    bu örneklemde temel':38s} {f(temel(d3b))}")

    # K4
    d4a, t4a = k4a(d)
    yaz("K4a kreatinin + kol çevresi", t4a, ref_yerel=temel(d4a)[0], n=len(d4a))
    print(f"{'    bu örneklemde temel':38s} {f(temel(d4a))}")
    d4b = d[d.egfr <= 120]
    yaz("K4b eGFR > 120 çıkarıldı", temel(d4b), n=len(d4b))

    print("\nGENEL:", "desen artefakt değil" if all(s != "YOK ETTİ" for _, s in sonuc) else "desen ŞÜPHELİ")

    tab = dilimler(d)
    os.makedirs(cikti, exist_ok=True)
    tab.to_csv(os.path.join(cikti, "dilimler.csv"), index=False)
    print("\nDilimler (referans 0,4-0,6; düzeltilmiş ürik asit farkı, mg/dL):")
    print(tab.to_string(index=False, float_format=lambda v: f"{v:.3f}"))
