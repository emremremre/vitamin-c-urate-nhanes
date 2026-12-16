"""Confirmatory test of the inverted U between serum vitamin C and serum urate in NHANES III (1988-1994).

Preregistration: ../onkayit_nhanes3/PREREGISTRATION.md

Usage (from the project folder):
    python -I kod/analiz_nhanes3.py ornek            # sample flow and covariate summaries; no urate model
    python -I kod/analiz_nhanes3.py sahte [tekrar]   # whole pipeline with SIMULATED urate (code check, power)
    python -I kod/analiz_nhanes3.py gercek           # the real analysis; refuses to run unless the
                                                     # preregistration file matches the recorded SHA-256

Survey variance: Taylor linearization with SDPSTRA6 / SDPPSU6, df = PSUs - strata (functions from analiz.py).
"""
import hashlib
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import analiz as A  # noqa: E402  (anket_wls, dogrusal_kombinasyon, egfr_ckdepi2021)
from analiz_artefakt import rcs_taban  # noqa: E402  (same spline basis as the original analysis)
import nhanes3_oku as N  # noqa: E402

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VERI = os.path.join(KOK, "veri", "nhanes3")
ONKAYIT = os.path.join(KOK, "onkayit_nhanes3", "PREREGISTRATION.md")
ONKAYIT_SHA = os.path.join(KOK, "onkayit_nhanes3", "PREREGISTRATION.sha256")

KIRILMA = A.KIRILMA                    # (0.4, 1.2) mg/dL, fixed in the original preregistration
RCS_YUZDELIK = (5, 27.5, 50, 72.5, 95)  # unweighted percentiles of vitamin C, as in the original analysis
RCS_NOKTALAR = (0.2, 0.7, 1.4)         # contrasts f(0.7)-f(0.2) and f(1.4)-f(0.7), fixed in advance
ESNEK_YUZDELIK = (5, 35, 65, 95)       # S5: knots for age and BMI splines (unweighted percentiles)
DILIMLER = [0, 0.1, 0.2, 0.3, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4, 1.7, 2.0, np.inf]  # bands of Figure 1
REF_DILIM = (0.4, 0.6)

# Missing-value codes from the NHANES III codebooks ("blank but applicable" and similar).
EKSIK = {
    "DMPPIR": [888888], "BMPBMI": [8888], "CEP": [8888], "VCP": [8888], "UAP": [8888],
    "COP": [88888, 8888], "DRPNALCO": [8888, 88888], "HAX1A": [8, 9], "MAPF12R": [8, 9],
}


def _temizle(d):
    for s, kodlar in EKSIK.items():
        if s in d:
            d.loc[d[s].isin(kodlar), s] = np.nan
    return d


def ham_veri():
    lab = N.oku(VERI, "lab", ["DMARETHN", "HSSEX", "HSAGEIR", "DMPPIR", "SDPPHASE", "SDPPSU6", "SDPSTRA6",
                              "WTPFEX6", "VCP", "UAP", "CEP"])
    lab2 = N.oku(VERI, "lab2", ["COP"])
    exam = N.oku(VERI, "exam", ["BMPBMI", "MAPF12R"])
    dr = N.oku(VERI, "examdr", ["DRPSTAT", "DRPNALCO"])
    ax = N.oku(VERI, "adultx", ["HAX1A"])
    d = (lab.merge(lab2, on="SEQN", how="left").merge(exam, on="SEQN", how="left")
            .merge(dr, on="SEQN", how="left").merge(ax, on="SEQN", how="left"))
    return _temizle(d)


def hazirla(d):
    """Same steps and order as the original analysis (analiz.hazirla)."""
    adim = {"lab file, all ages": len(d)}
    d = d[d.HSAGEIR >= 20]; adim["aged 20+"] = len(d)
    d = d[d.MAPF12R.fillna(2) != 1]; adim["not pregnant"] = len(d)
    d = d[d.WTPFEX6 > 0]; adim["MEC exam weight > 0"] = len(d)
    d = d.dropna(subset=["UAP", "VCP"]); adim["urate and vitamin C measured"] = len(d)
    d = d.dropna(subset=["CEP", "BMPBMI", "COP", "DRPNALCO", "DMPPIR"]); adim["all covariates present"] = len(d)
    d = d.copy()
    kadin = (d.HSSEX == 2).values
    d["kadin"] = kadin.astype(float)
    d["scr_std"] = 0.960 * d.CEP - 0.184  # Selvin et al. 2007 calibration, given in the NHANES III lab notes
    d["egfr"] = A.egfr_ckdepi2021(d.scr_std.values, d.HSAGEIR.values, kadin)
    d["log_kot"] = np.log(d.COP.clip(lower=0.011))
    d["w"] = d.WTPFEX6
    return d, adim


def tasarim(d, sekil):
    x = d.VCP.values
    if sekil == "dogrusal":
        cols = {"vic": x}
    elif sekil == "parcali":
        k1, k2 = KIRILMA
        cols = {"vic": x, "vic_k1": np.maximum(x - k1, 0), "vic_k2": np.maximum(x - k2, 0)}
    elif sekil == "rcs":
        t = np.percentile(x, RCS_YUZDELIK)
        B = rcs_taban(x, t)
        cols = {f"rcs{i}": B[:, i] for i in range(B.shape[1])}
    elif sekil == "dilim":
        cols = {}
        for lo, hi in zip(DILIMLER[:-1], DILIMLER[1:]):
            if (lo, hi) == REF_DILIM:
                continue
            cols[f"d_{lo}_{hi}"] = ((x >= lo) & (x < hi)).astype(float)
    cols.update({
        "sabit": np.ones(len(d)),
        "yas": d.HSAGEIR.values, "kadin": d.kadin.values,
        "pir": d.DMPPIR.values, "bmi": d.BMPBMI.values,
        "egfr": d.egfr.values, "log_kot": d.log_kot.values,
        "alkol": d.DRPNALCO.values,
        "faz2": (d.SDPPHASE.values == 2).astype(float),
    })
    for e in [2, 3, 4]:  # reference: 1 = non-Hispanic white
        cols[f"etnik_{e}"] = (d.DMARETHN.values == e).astype(float)
    return pd.DataFrame(cols)


def model(d, y, sekil):
    X = tasarim(d, sekil)
    return A.anket_wls(X, y, d.w, d.SDPSTRA6, d.SDPPSU6)


def egimler(d, y):
    b, V, df, tek = model(d, y, "parcali")
    L = A.dogrusal_kombinasyon
    return {
        "dusuk": L(b, V, df, {"vic": 1}),
        "orta": L(b, V, df, {"vic": 1, "vic_k1": 1}),
        "yuksek": L(b, V, df, {"vic": 1, "vic_k1": 1, "vic_k2": 1}),
        "dusuk_eksi_orta": L(b, V, df, {"vic_k1": -1}),
        "df": df, "tek_psu": tek,
    }


def egimler_esnek(d, y):
    """S5: primary piecewise model, but age and BMI enter as restricted cubic splines (4 knots)."""
    X = tasarim(d, "parcali").drop(columns=["yas", "bmi"])
    for deg, kol in [("HSAGEIR", "yas"), ("BMPBMI", "bmi")]:
        x = d[deg].values
        B = rcs_taban(x, np.percentile(x, ESNEK_YUZDELIK))
        for i in range(B.shape[1]):
            X[f"{kol}_{i}"] = B[:, i]
    b, V, df, _ = A.anket_wls(X, y, d.w, d.SDPSTRA6, d.SDPPSU6)
    L = A.dogrusal_kombinasyon
    return {"dusuk": L(b, V, df, {"vic": 1}), "yuksek": L(b, V, df, {"vic": 1, "vic_k1": 1, "vic_k2": 1})}


def rcs_karsitliklar(d, y):
    x = d.VCP.values
    t = np.percentile(x, RCS_YUZDELIK)
    b, V, df, _ = model(d, y, "rcs")
    taban = {v: rcs_taban(np.array([v]), t)[0] for v in RCS_NOKTALAR}
    a, m, c = RCS_NOKTALAR

    def fark(p, q):
        return A.dogrusal_kombinasyon(b, V, df, {f"rcs{i}": taban[q][i] - taban[p][i] for i in range(len(t) - 1)})
    izgara = np.linspace(t[0], t[-1], 200)
    tb = rcs_taban(izgara, t)
    egri = tb @ b[[f"rcs{i}" for i in range(len(t) - 1)]].values
    return {"yukselen": fark(a, m), "dusen": fark(m, c), "tepe": float(izgara[np.argmax(egri)]), "dugumler": t}


def dilim_sonuclari(d, y):
    b, V, df, _ = model(d, y, "dilim")
    out = []
    for lo, hi in zip(DILIMLER[:-1], DILIMLER[1:]):
        x = d.VCP.values
        sec = (x >= lo) & (x < hi)
        if (lo, hi) == REF_DILIM:
            out.append((lo, hi, int(sec.sum()), 0.0, 0.0, 0.0))
            continue
        est, se, l, h, p = A.dogrusal_kombinasyon(b, V, df, {f"d_{lo}_{hi}": 1})
        out.append((lo, hi, int(sec.sum()), est, l, h))
    return out


def karar(s):
    """Decision rule, as written in the preregistration (section 7)."""
    lo, hi = s["dusuk"], s["yuksek"]
    yukselen = lo[2] > 0   # rising arm: lower 95% limit of the slope below 0.4 mg/dL is above zero
    dusen = hi[3] < 0      # falling arm: upper 95% limit of the slope above 1.2 mg/dL is below zero
    if yukselen and dusen:
        return "REPLICATED"
    if (yukselen and hi[0] < 0) or (dusen and lo[0] > 0):
        return "PARTLY REPLICATED"
    return "NOT REPLICATED"


def yukselen_kol(s):
    return "rising arm REPLICATED" if s["dusuk"][2] > 0 else "rising arm NOT replicated"


def analiz(d, y, etiket):
    s = egimler(d, y)
    s["karar"] = karar(s)
    s["etiket"] = etiket
    d60 = d[d.egfr >= 60]
    s["s1_egfr60"] = egimler(d60, y[d.egfr.values >= 60])
    s["s1_n"] = len(d60)
    s["s2_rcs"] = rcs_karsitliklar(d, y)
    kul = (d.HAX1A == 2).values
    s["s4_n"] = int(kul.sum())
    s["s4_takviyesiz"] = egimler(d[kul], y[kul])
    s["s3_dilim"] = dilim_sonuclari(d, y)
    s["s5_esnek"] = egimler_esnek(d, y)
    return s


def yaz(s, d):
    def f(t):
        est, se, lo, hi, p = t
        return f"{est:+.3f}  (95% CI {lo:+.3f} to {hi:+.3f}, p={p:.4f})"
    print(f"=== {s['etiket']}  n={len(d)}  df={s['df']}  single-PSU strata={s['tek_psu']}")
    print("Primary: piecewise slopes, change in urate (mg/dL) per 1 mg/dL vitamin C")
    print(f"  below 0.4      {f(s['dusuk'])}")
    print(f"  0.4 to 1.2     {f(s['orta'])}")
    print(f"  above 1.2      {f(s['yuksek'])}")
    print(f"  low minus mid  {f(s['dusuk_eksi_orta'])}")
    print(f"DECISION: {s['karar']}  ({yukselen_kol(s)})")
    e = s["s1_egfr60"]
    print(f"S1 eGFR>=60 (n={s['s1_n']}): low {f(e['dusuk'])}\n                     high {f(e['yuksek'])}")
    r = s["s2_rcs"]
    print(f"S2 RCS knots {np.round(r['dugumler'], 3)}; peak of fitted curve at {r['tepe']:.2f} mg/dL")
    print(f"   f(0.7)-f(0.2) {f(r['yukselen'])}\n   f(1.4)-f(0.7) {f(r['dusen'])}")
    print("S3 bands (difference from 0.4-0.6 mg/dL):")
    for lo, hi, n, est, l, h in s["s3_dilim"]:
        print(f"   {lo:>4}-{hi:<4} n={n:5d}  {est:+.3f} ({l:+.3f} to {h:+.3f})")
    t = s["s4_takviyesiz"]
    print(f"S4 supplement non-users (n={s['s4_n']}): low {f(t['dusuk'])}\n                     high {f(t['yuksek'])}")
    e = s["s5_esnek"]
    print(f"S5 age and BMI as splines: low {f(e['dusuk'])}\n                     high {f(e['yuksek'])}")


def ornek():
    d, adim = hazirla(ham_veri())
    print("Sample flow:")
    for k, v in adim.items():
        print(f"  {k:32s} {v}")
    w = d.w.values
    x = d.VCP.values
    print(f"Strata {d.SDPSTRA6.nunique()}, PSUs {d.groupby(['SDPSTRA6', 'SDPPSU6']).ngroups}")
    print(f"Phase 1 / 2: {(d.SDPPHASE == 1).sum()} / {(d.SDPPHASE == 2).sum()}")
    print("Vitamin C (weighted shares):",
          f"<0.2 {w[x < 0.2].sum() / w.sum():.3f}, <0.4 {w[x < 0.4].sum() / w.sum():.3f},",
          f">1.2 {w[x > 1.2].sum() / w.sum():.3f}; n<0.4 = {(x < 0.4).sum()}, n>1.2 = {(x > 1.2).sum()}")
    print(f"Vitamin C unweighted percentiles {RCS_YUZDELIK}: {np.round(np.percentile(x, RCS_YUZDELIK), 3)}")
    print(f"Supplement use (HAX1A): {d.HAX1A.value_counts(dropna=False).to_dict()}")
    for s in ["HSAGEIR", "BMPBMI", "egfr", "DMPPIR", "DRPNALCO", "COP"]:
        print(f"  {s:9s} weighted mean {np.average(d[s], weights=w):8.2f}  min {d[s].min():8.2f}  max {d[s].max():8.2f}")
    return d


def sahte(tekrar=200, tohum=20261211):
    """Simulated urate: fixed covariate effects + normal noise + a planted inverted U. Checks that the
    pipeline recovers the planted slopes and estimates power. Real urate is not read in this mode."""
    d, _ = hazirla(ham_veri())
    d = d.drop(columns=["UAP"])
    rng = np.random.default_rng(tohum)
    x = d.VCP.values
    k1, k2 = KIRILMA
    sigma = 1.10  # residual SD of the primary model in NHANES 2017-2018 (1.13) and 2003-2006 (1.06)
    temel = 4.0 + 0.010 * d.HSAGEIR.values - 1.2 * d.kadin.values + 0.06 * d.BMPBMI.values
    print(f"n = {len(d)}, residual SD {sigma}, {tekrar} replicates per scenario")
    for b_dusuk, b_yuksek in [(0.0, 0.0), (0.40, -0.25), (0.60, -0.25), (0.87, -0.25), (0.60, -0.15)]:
        ekilen = b_dusuk * np.minimum(x, k1) + b_yuksek * np.maximum(x - k2, 0)
        dus, yuk, se_d, se_y, g_d, g_y, ikisi = [], [], [], [], [], [], []
        for _ in range(tekrar):
            y = temel + ekilen + rng.normal(0, sigma, len(d))
            s = egimler(d, y)
            dus.append(s["dusuk"][0]); yuk.append(s["yuksek"][0])
            se_d.append(s["dusuk"][1]); se_y.append(s["yuksek"][1])
            g_d.append(s["dusuk"][2] > 0); g_y.append(s["yuksek"][3] < 0)
            ikisi.append(karar(s))
        print(f"planted low {b_dusuk:+.2f} high {b_yuksek:+.2f}: estimates {np.mean(dus):+.3f} / {np.mean(yuk):+.3f}; "
              f"SE {np.mean(se_d):.3f} / {np.mean(se_y):.3f}; power low {np.mean(g_d):.2f}, "
              f"high {np.mean(g_y):.2f}; decision shares: "
              + ", ".join(f"{k} {np.mean([v == k for v in ikisi]):.3f}"
                          for k in ["REPLICATED", "PARTLY REPLICATED", "NOT REPLICATED"]))
    y = temel + rng.normal(0, sigma, len(d))
    yaz(analiz(d, y, "SIMULATED urate, no vitamin C effect (pipeline check only)"), d)


def gercek():
    beklenen = open(ONKAYIT_SHA, encoding="ascii").read().split()[0].strip().lower()
    simdiki = hashlib.sha256(open(ONKAYIT, "rb").read()).hexdigest()
    if simdiki != beklenen:
        sys.exit(f"Preregistration hash mismatch: file {simdiki}, recorded {beklenen}. Not running.")
    d, adim = hazirla(ham_veri())
    for k, v in adim.items():
        print(f"  {k:32s} {v}")
    yaz(analiz(d, d.UAP.values, "NHANES III 1988-1994, real data"), d)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    mod = sys.argv[1] if len(sys.argv) > 1 else "ornek"
    if mod == "ornek":
        ornek()
    elif mod == "sahte":
        sahte(int(sys.argv[2]) if len(sys.argv) > 2 else 200)
    elif mod == "gercek":
        gercek()
    else:
        sys.exit(__doc__)
