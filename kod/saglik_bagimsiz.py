"""SAGLIK analizinin bağımsız denetimi. Proje kodundan hiçbir şey içe aktarmaz.
Farklar: numpy ile satır dilimleme, QR çözümü, varyans için PSU çıkarma (JKn) yöntemi, ayrı yazılmış değişkenler.
Kullanım: python -I kod/saglik_bagimsiz.py"""
import re
import sys

import numpy as np
import pandas as pd

sys.stdout.reconfigure(encoding="utf-8")


def xpt(ad, kol, sag=False):
    d = pd.read_sas(f"veri/{'saglik/' if sag else ''}{ad}.xpt", format="xport").set_index("SEQN")[kol]
    return d.mask(d.abs() < 1e-30, 0.0)


def n3(ad, kol):
    m = re.search(r"\n\s*INPUT\b(.*?);", open(f"veri/nhanes3/{ad}.sas", encoding="latin1").read(), re.S).group(1)
    yer = {}
    for v, a, b in re.findall(r"(\w+)\s+\$?\s*(\d+)\s*(?:-\s*(\d+))?", m):
        yer.setdefault(v, (int(a) - 1, int(b or a)))
    al = ["SEQN"] + kol
    out = [[s[slice(*yer[v])].strip() for v in al] for s in open(f"veri/nhanes3/{ad}.dat", encoding="latin1")]
    d = pd.DataFrame(out, columns=al).replace({"": np.nan, ".": np.nan}).astype(float)
    return d.set_index(d.SEQN.astype(int)).drop(columns="SEQN")


def ckd(cr, yas, kadin):
    o = cr / np.where(kadin, .7, .9)
    return 142 * np.where(o < 1, o ** np.where(kadin, -.241, -.302), o ** -1.2) * .9938 ** yas * np.where(kadin, 1.012, 1)


def ort(d, kodlar):
    """kodlar içinde 1 varsa 1, hepsi 2 ise 0, yoksa eksik"""
    a = d[kodlar].to_numpy()
    return np.select([(a == 1).any(1), (a == 2).all(1)], [1., 0.], np.nan)


def yeni(k):
    g = {"C": ("L40_C", "L06VIT_C", "L06COT_C", "L11_C", "LBXCRP", 1), "D": ("BIOPRO_D", "VIC_D", "COT_D", "CRP_D", "LBXCRP", 1),
         "J": ("BIOPRO_J", "VIC_J", "COT_J", "HSCRP_J", "LBXHSCRP", 10)}[k]
    h = xpt(f"DEMO_{k}", ["RIAGENDR", "RIDAGEYR", "RIDRETH1", "INDFMPIR", "RIDEXPRG", "WTMEC2YR", "SDMVSTRA", "SDMVPSU"])
    for ad, kol, s in [(g[0], ["LBXSUA", "LBXSCR", "LBXSAL"], 0), (g[1], ["LBXVIC"], 0), (g[2], ["LBXCOT"], 0), (g[3], [g[4]], 0),
                       (f"BMX_{k}", ["BMXBMI"], 0), (f"DR1TOT_{k}", ["DR1TALCO"], 0), (f"HUQ_{k}", ["HUQ010", "HUQ071"], 1),
                       (f"DIQ_{k}", ["DIQ010"], 1), (f"WHQ_{k}", ["WHD020", "WHD140"], 1),
                       (f"MCQ_{k}", [f"MCQ160{c}" for c in "BCDEFGKL"] + ["MCQ220", "MCQ230A", "MCQ230B", "MCQ230C"], 1)]:
        h = h.join(xpt(ad, kol, s))
    h = h[(h.RIDAGEYR >= 20) & (h.RIDEXPRG != 1) & (h.WTMEC2YR > 0)]
    h = h.dropna(subset=["LBXSUA", "LBXVIC", "LBXSCR", "BMXBMI", "LBXCOT", "DR1TALCO", "INDFMPIR"])
    kad = (h.RIAGENDR == 2).to_numpy()
    cr = h.LBXSCR * .978 - .016 if k == "D" else h.LBXSCR
    o = pd.DataFrame(dict(y=h.LBXSUA, v=h.LBXVIC, w=h.WTMEC2YR, st=h.SDMVSTRA, ps=h.SDMVPSU, yas=h.RIDAGEYR, kad=kad * 1.,
                          pir=h.INDFMPIR, bmi=h.BMXBMI, gfr=ckd(cr.to_numpy(), h.RIDAGEYR.to_numpy(), kad),
                          kot=np.log(np.maximum(h.LBXCOT, .011)), alk=h.DR1TALCO, etn=h.RIDRETH1, don=float(k == "D")))
    o["alb"], o["crp"] = h.LBXSAL, h[g[4]] / g[5]
    o["gs"] = h.HUQ010.where(h.HUQ010 < 6)
    o["hos"] = ort(h, ["HUQ071"])
    o["dm"] = h.DIQ010.replace({2: 0, 3: 0, 7: np.nan, 9: np.nan})
    o["kalp"], o["inme"], o["akc"], o["kc"] = ort(h, ["MCQ160B", "MCQ160C", "MCQ160D", "MCQ160E"]), ort(h, ["MCQ160F"]), ort(h, ["MCQ160G", "MCQ160K"]), ort(h, ["MCQ160L"])
    t = h[["MCQ230A", "MCQ230B", "MCQ230C"]].to_numpy()
    deri = ~np.isnan(t).all(1) & (np.isnan(t) | (t == 32) | (t == 33)).all(1)
    o["kans"] = np.where((h.MCQ220 == 1) & deri, 0, ort(h, ["MCQ220"]))
    a, b = h.WHD020.mask(h.WHD020 > 7000), h.WHD140.mask(h.WHD140 > 7000)
    o["kay"] = np.maximum(0, (1 - a / b) * 100).round(9)  # tam %10 sınırı: 1 - 180/200 ikilik tabanda 9,999... verir
    return o


def uc():
    h = n3("lab", ["DMARETHN", "HSSEX", "HSAGEIR", "DMPPIR", "SDPPHASE", "SDPPSU6", "SDPSTRA6", "WTPFEX6", "VCP", "UAP", "CEP", "AMP", "CRP"])
    for ad, kol in [("lab2", ["COP"]), ("exam", ["BMPBMI", "MAPF12R"]), ("examdr", ["DRPNALCO"]),
                    ("adult", ["HAB1", "HAB4", "HAC1C", "HAC1D", "HAC1F", "HAC1G", "HAC1O", "HAD1", "HAD3", "HAD4", "HAF10", "HAM6S", "HAM10S"])]:
        h = h.join(n3(ad, kol))
    h = h[(h.HSAGEIR >= 20) & (h.MAPF12R != 1) & (h.WTPFEX6 > 0)]
    for c, s in dict(DMPPIR=888888, VCP=8888, UAP=8888, CEP=8888, COP=8888, BMPBMI=8888, DRPNALCO=8888, CRP=8888, AMP=888).items():
        h[c] = h[c].mask(h[c] >= s)
    h = h.dropna(subset=["UAP", "VCP", "CEP", "BMPBMI", "COP", "DRPNALCO", "DMPPIR"])
    kad = (h.HSSEX == 2).to_numpy()
    o = pd.DataFrame(dict(y=h.UAP, v=h.VCP, w=h.WTPFEX6, st=h.SDPSTRA6, ps=h.SDPPSU6, yas=h.HSAGEIR, kad=kad * 1., pir=h.DMPPIR,
                          bmi=h.BMPBMI, gfr=ckd((.96 * h.CEP - .184).to_numpy(), h.HSAGEIR.to_numpy(), kad),
                          kot=np.log(np.maximum(h.COP, .011)), alk=h.DRPNALCO, etn=h.DMARETHN, don=(h.SDPPHASE == 2) * 1.))
    o["alb"], o["crp"], o["gs"] = h.AMP, h.CRP, h.HAB1.where(h.HAB1 < 6)
    o["hos"] = np.where(h.HAB4 >= 88, np.nan, (h.HAB4 > 0) * 1.)
    o["dm"] = np.where((h.HAD1 == 1) & (h.HAD3 == 1) & (h.HAD4 == 2), 0, ort(h, ["HAD1"]))
    o["kalp"], o["inme"], o["akc"], o["kans"], o["kc"] = ort(h, ["HAC1C", "HAF10"]), ort(h, ["HAC1D"]), ort(h, ["HAC1F", "HAC1G"]), ort(h, ["HAC1O"]), 0.
    o["kay"] = np.maximum(0, (1 - h.HAM6S.mask(h.HAM6S > 800) / h.HAM10S.mask(h.HAM10S > 800)) * 100).round(9)
    return o


HST = ["dm", "kalp", "inme", "kans", "akc", "kc"]


def X_(o, ek):
    c = [np.ones(len(o)), o.v, np.clip(o.v - .4, 0, None), np.clip(o.v - 1.2, 0, None), o.yas, o.kad, o.pir, o.bmi, o.gfr, o.kot, o.alk]
    if o.don.nunique() > 1:
        c.append(o.don)
    c += [(o.etn == e) * 1. for e in sorted(o.etn.unique())[1:]]
    if ek:
        c += [o.alb, np.log(np.maximum(o.crp, .01)), o.hos] + [(o.gs == g) * 1. for g in (2, 3, 4, 5)]
        c += [o[h] for h in HST if o[h].nunique() > 1]
        c += [((o.kay >= a) & (o.kay < b)) * 1. for a, b in [(5, 10), (10, 20), (20, 999)]]
    return np.column_stack([np.asarray(q, float) for q in c])


def coz(X, y, w):
    k = np.sqrt(w)
    q, r = np.linalg.qr(X * k[:, None])
    return np.linalg.solve(r, q.T @ (y * k))


def egim(o, ek):
    X, y, w = X_(o, ek), o.y.to_numpy(), o.w.to_numpy()
    b, var = coz(X, y, w), 0
    st, ps = o.st.to_numpy(), o.ps.to_numpy()
    for h in np.unique(st):
        p = np.unique(ps[st == h])
        if len(p) < 2:
            continue
        for j in p:  # PSU j çıkar, tabakadaki ötekileri büyüt
            ww = np.where(st == h, np.where(ps == j, 0, w * len(p) / (len(p) - 1)), w)
            var += (len(p) - 1) / len(p) * (coz(X[ww > 0], y[ww > 0], ww[ww > 0])[1] - b[1]) ** 2
    return len(o), b[1], var ** .5, b


S = {"2003-2006": pd.concat([yeni("C"), yeni("D")]), "2017-2018": yeni("J"), "NHANES III": uc()}
bil = {}
for ad, o in S.items():
    o = o.dropna()
    sag = o[(o.gs <= 3) & (o[HST].sum(axis=1) == 0) & (o.hos == 0) & (o.alb >= 3.5) & (o.crp <= 1) & (o.kay < 10) & (o.gfr >= 60)]
    bil[ad] = {"M0": egim(o, 0), "M1": egim(o, 1), "R": egim(sag, 0)}
    print(ad, "  ".join(f"{m}: n={r[0]} eğim {r[1]:+.3f} SH(JKn) {r[2]:.3f}" for m, r in bil[ad].items()))
    X1, b1 = X_(o, 1), bil[ad]["M1"][3]
    w, y = o.w.to_numpy(), o.y.to_numpy()
    r2 = lambda X, b: 1 - w @ (y - X @ b) ** 2 / (w @ (y - np.average(y, weights=w)) ** 2)
    ilk = X_(o, 0).shape[1]
    print(f"     R2 {r2(X_(o, 0), bil[ad]['M0'][3]):.3f} -> {r2(X1, b1):.3f}; albümin katsayısı {b1[ilk]:+.3f}, log CRP {b1[ilk+1]:+.3f}, "
          f"hastane {b1[ilk+2]:+.3f}, sağlık orta/kötü {b1[ilk+5]:+.3f}/{b1[ilk+6]:+.3f}, kilo kaybı >=20 {b1[-1]:+.3f}")
for m, ref in [("M0", "M0"), ("M1", "M0"), ("R", "R")]:
    ag = np.array([1 / bil[a][ref][2] ** 2 for a in bil]); b = np.array([bil[a][m][1] for a in bil]); s = np.array([bil[a][m][2] for a in bil])
    e, se = ag @ b / ag.sum(), np.sqrt(ag ** 2 @ s ** 2) / ag.sum()
    print(f"BİRLEŞİK {m}: {e:+.3f} ({e-1.96*se:+.3f} / {e+1.96*se:+.3f})")
