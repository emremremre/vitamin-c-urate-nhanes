"""Düşük uçtaki artış hastalık, zayıflık ya da kötü beslenmeyle mi açıklanıyor? Plan: ../SAGLIK_plan.md

Proje klasöründen:
    python -I kod/analiz_saglik.py ornek    # örneklem ve sağlık ölçümleri; ürik asit hiç okunmaz
    python -I kod/analiz_saglik.py sahte    # bütün hat, UYDURMA ürik asitle (kod kontrolü)
    python -I kod/analiz_saglik.py gercek   # gerçek analiz; plan ya da kod mühürle uyuşmazsa çalışmaz
"""
import hashlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import numpy as np
import pandas as pd
from scipy import stats

import analiz as A
import analiz_nhanes3 as P
import nhanes3_oku as N

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VERI = os.path.join(KOK, "veri")
SAG = os.path.join(VERI, "saglik")
MUHUR = os.path.join(KOK, "SAGLIK_plan.sha256")
SETLER = ["2003-2006", "2017-2018", "NHANES III"]
HASTALIK = ["diyabet", "kalp", "inme", "kanser", "akciger", "karaciger"]
IDRAR = ("THIAZID", "CHLORTHALIDONE", "FUROSEMIDE", "BUMETANIDE", "TORSEMIDE", "METOLAZONE", "INDAPAMIDE",
         "SPIRONOLACTONE", "TRIAMTERENE", "AMILORIDE", "ETHACRYN", "EPLERENONE")
URAT_ILAC = ("ALLOPURINOL", "FEBUXOSTAT", "PROBENECID", "SULFINPYRAZONE", "LESINURAD", "LOSARTAN")
CRP = {"C": ("L11_C", "LBXCRP", 1.0), "D": ("CRP_D", "LBXCRP", 1.0), "J": ("HSCRP_J", "LBXHSCRP", 0.1)}  # mg/dL


def evet(s):
    """1 = evet, 2 = hayır, ötekiler (bilmiyor, yanıt yok) eksik."""
    return s.map({1: 1.0, 2: 0.0})


def veya(*k):
    """Biri evetse 1; hepsi hayırsa 0; yoksa eksik."""
    d = pd.concat(k, axis=1)
    return pd.Series(np.where((d == 1).any(axis=1), 1.0, np.where((d == 0).all(axis=1), 0.0, np.nan)), index=d.index)


def yeni_nhanes(kodlar, ad):
    f = dict(A.DONGULER["kesif"] + A.DONGULER["tekrar"])
    ham = pd.concat([A.dongu_yukle(VERI, k, f[k]) for k in kodlar], ignore_index=True)
    d, _ = A.hazirla(ham, len(kodlar))
    par = []
    for k in kodlar:
        b = d[d.dongu == k]

        def ekle(b, dosya, kol, klasor=SAG):
            return b.merge(A.oku(klasor, dosya, kol), on="SEQN", how="left", validate="1:1")
        b = ekle(b, f[k]["bio"], ["LBXSAL", "LBXSCH"], VERI)
        b = ekle(b, CRP[k][0], [CRP[k][1]], VERI).rename(columns={CRP[k][1]: "crp"})
        b["crp"] *= CRP[k][2]
        b = ekle(b, f[k]["dr"], ["DR1TKCAL", "DR1TPROT"], VERI)
        b = ekle(b, f[k]["bmx"], ["BMXARMC"], VERI)
        b = ekle(b, f"HUQ_{k}", ["HUQ010", "HUQ071"])
        b = ekle(b, f"MCQ_{k}", ["MCQ160B", "MCQ160C", "MCQ160D", "MCQ160E", "MCQ160F", "MCQ160G", "MCQ160K",
                                 "MCQ160L", "MCQ220", "MCQ230A", "MCQ230B", "MCQ230C"])
        b = ekle(b, f"DIQ_{k}", ["DIQ010"])
        b = ekle(b, f"WHQ_{k}", ["WHD020", "WHD140"])
        rx = pd.read_sas(os.path.join(SAG, f"RXQ_RX_{k}.xpt"), format="xport", encoding="latin1")
        ilac = rx.RXDDRUG.fillna("").astype(str).str.upper()
        ilgili = set(rx.SEQN[ilac.apply(lambda s: any(x in s for x in IDRAR + URAT_ILAC))])
        b["ilac"] = b.SEQN.isin(ilgili).astype(float)
        par.append(b)
    d = pd.concat(par, ignore_index=True)
    s = pd.DataFrame({"SEQN": d.SEQN, "w": d.w, "strata": d.SDMVSTRA, "psu": d.SDMVPSU, "vic": d.LBXVIC,
                      "urik": d.LBXSUA, "egfr": d.egfr, "ilac": d.ilac})
    s["alb"], s["log_crp"], s["crp"] = d.LBXSAL, np.log(d.crp.clip(lower=0.01)), d.crp
    s["saglik"] = d.HUQ010.where(d.HUQ010.between(1, 5))
    s["hastane"] = evet(d.HUQ071)
    s["diyabet"] = d.DIQ010.map({1: 1.0, 2: 0.0, 3: 0.0})
    s["kalp"] = veya(*[evet(d[c]) for c in ["MCQ160B", "MCQ160C", "MCQ160D", "MCQ160E"]])
    s["inme"] = evet(d.MCQ160F)
    tur = d[["MCQ230A", "MCQ230B", "MCQ230C"]]
    yalniz_deri = tur.notna().any(axis=1) & (tur.isna() | tur.isin([32, 33])).all(axis=1)
    s["kanser"] = evet(d.MCQ220).mask((d.MCQ220 == 1) & yalniz_deri, 0.0)
    s["akciger"] = veya(evet(d.MCQ160G), evet(d.MCQ160K))
    s["karaciger"] = evet(d.MCQ160L)
    simdi, encok = d.WHD020.where(d.WHD020 < 7000), d.WHD140.where(d.WHD140 < 7000)
    s["kayip"] = (100 * (encok - simdi) / encok).clip(lower=0)
    s["log_kcal"], s["protein"] = np.log(d.DR1TKCAL.where(d.DR1TKCAL > 0)), d.DR1TPROT
    s["kolesterol"], s["kol"] = d.LBXSCH, d.BMXARMC
    X0 = A.tasarim(d, "parcali")
    return ad, s, X0


def nhanes3():
    d, _ = P.hazirla(P.ham_veri())
    for dosya, kol in [("lab", ["AMP", "CRP", "TCP"]), ("exam", ["BMPARMC"]), ("examdr", ["DRPNKCAL", "DRPNPROT"]),
                       ("adult", ["HAB1", "HAB4", "HAC1C", "HAC1D", "HAC1F", "HAC1G", "HAC1M", "HAC1O", "HAD1",
                                  "HAD3", "HAD4", "HAE5A", "HAF10", "HAM6S", "HAM10S"])]:
        d = d.merge(N.oku(P.VERI, dosya, kol), on="SEQN", how="left", validate="1:1")
    s = pd.DataFrame({"SEQN": d.SEQN, "w": d.w, "strata": d.SDPSTRA6, "psu": d.SDPPSU6, "vic": d.VCP,
                      "urik": d.UAP, "egfr": d.egfr})
    # İlaç dosyası elde yok: gut tanısı ya da tansiyon ilacı kullanmak yerine geçer.
    s["ilac"] = ((d.HAC1M == 1) | (d.HAE5A == 1)).astype(float)
    crp = d.CRP.where(d.CRP < 8000)
    s["alb"], s["log_crp"], s["crp"] = d.AMP.where(d.AMP < 80), np.log(crp), crp
    s["saglik"] = d.HAB1.where(d.HAB1.between(1, 5))
    s["hastane"] = d.HAB4.where(d.HAB4 < 88).gt(0).astype(float).where(d.HAB4 < 88)
    s["diyabet"] = evet(d.HAD1).mask((d.HAD1 == 1) & (d.HAD3 == 1) & (d.HAD4 == 2), 0.0)  # yalnız gebelikte
    s["kalp"] = veya(evet(d.HAC1C), evet(d.HAF10))
    s["inme"], s["kanser"] = evet(d.HAC1D), evet(d.HAC1O)
    s["akciger"] = veya(evet(d.HAC1F), evet(d.HAC1G))
    s["karaciger"] = 0.0  # sorulmamış; modele girmez
    simdi, encok = d.HAM6S.where(d.HAM6S < 888), d.HAM10S.where(d.HAM10S < 888)
    s["kayip"] = (100 * (encok - simdi) / encok).clip(lower=0)
    s["log_kcal"], s["protein"] = np.log(d.DRPNKCAL.where(d.DRPNKCAL > 0)), d.DRPNPROT
    s["kolesterol"], s["kol"] = d.TCP.where(d.TCP < 888), d.BMPARMC.where(d.BMPARMC < 8000)
    return "NHANES III", s, P.tasarim(d, "parcali")


SAGLIK_KOL = ["alb", "log_crp", "saglik", "hastane", "kayip"] + HASTALIK
BESLENME_KOL = ["log_kcal", "protein", "kolesterol", "kol"]


def yukle():
    return [yeni_nhanes(["C", "D"], SETLER[0]), yeni_nhanes(["J"], SETLER[1]), nhanes3()]


def ek_tasarim(s, beslenme=False):
    X = pd.DataFrame(index=s.index)
    X["alb"], X["log_crp"], X["hastane"] = s.alb, s.log_crp, s.hastane
    for k in (2, 3, 4, 5):
        X[f"saglik_{k}"] = (s.saglik == k).astype(float)
    for h in HASTALIK:
        if s[h].nunique() > 1:
            X[h] = s[h]
    for lo, hi in [(5, 10), (10, 20), (20, 1000)]:
        X[f"kayip_{lo}"] = ((s.kayip >= lo) & (s.kayip < hi)).astype(float)
    if beslenme:
        for k in BESLENME_KOL:
            X[k] = s[k]
    return X


def egim(s, X, y, m, ek=None):
    """m: alt örneklem. Düşük (<0,4) ve yüksek (>1,2) bölge eğimi."""
    XX = X[m] if ek is None else pd.concat([X[m], ek[m]], axis=1)
    XX = XX.loc[:, [c for c in XX.columns if c == "sabit" or XX[c].nunique() > 1]]
    b, V, df, _ = A.anket_wls(XX, y[m.values], s.w[m], s.strata[m], s.psu[m])
    L = A.dogrusal_kombinasyon
    return {"n": int(m.sum()), "dusuk": L(b, V, df, {"vic": 1}),
            "yuksek": L(b, V, df, {"vic": 1, "vic_k1": 1, "vic_k2": 1}), "b": b}


def saglikli(s):
    return ((s.saglik <= 3) & (s[HASTALIK].sum(axis=1) == 0) & (s.hastane == 0) & (s.alb >= 3.5) & (s.crp <= 1.0)
            & (s.kayip < 10) & (s.egfr >= 60))


def birlestir(liste, agirlik_se):
    """Sabit ağırlık: M0'ın ters varyansı. Aynı ağırlık karşılaştırılan modele de uygulanır."""
    w = 1 / np.array(agirlik_se) ** 2
    b, se = np.array([t[0] for t in liste]), np.array([t[1] for t in liste])
    est, s = (w @ b) / w.sum(), np.sqrt((w ** 2) @ (se ** 2)) / w.sum()
    return est, s, est - 1.96 * s, est + 1.96 * s, 2 * stats.norm.sf(abs(est / s))


def kucul(m0, m1):
    return 100 * (1 - m1[0] / m0[0])


def karar(m0, m1):
    az = kucul(m0, m1) < 50
    if m1[2] > 0 and az:
        return "KALIYOR"
    if m1[2] <= 0 and not az:
        return "AÇIKLANIYOR"
    return "KISMEN"


def karar_saglikli(m0, r):
    if r[2] > 0:
        return "SAĞLIKLILARDA DA VAR"
    return "YÖN AYNI, KESİN DEĞİL" if r[0] >= 0.5 * m0[0] else "SAĞLIKLILARDA GÖRÜLMÜYOR"


def f(t):
    return f"{t[0]:+.3f} ({t[2]:+.3f} / {t[3]:+.3f}) p={t[4]:.4f}"


def analiz(setler, y_ler, yaz=True):
    R = {}
    for (ad, s, X), y in zip(setler, y_ler):
        tam = s[SAGLIK_KOL].notna().all(axis=1)
        tam2 = tam & s[BESLENME_KOL].notna().all(axis=1)
        e1, e2 = ek_tasarim(s), ek_tasarim(s, True)
        sag = tam & saglikli(s)
        R[ad] = {
            "M0": egim(s, X, y, tam), "M1": egim(s, X, y, tam, e1),
            "M0b": egim(s, X, y, tam2), "M2": egim(s, X, y, tam2, e2),
            "R": egim(s, X, y, sag),
            "M0i": egim(s, X, y, tam & (s.ilac == 0)), "M1i": egim(s, X, y, tam & (s.ilac == 0), e1),
            "M1alb": egim(s, X, y, tam, e1[["alb"]]),
            "M1hast": egim(s, X, y, tam, e1.drop(columns=["alb"])),
        }
    B = {}
    for yer in ("dusuk", "yuksek"):
        for m, ref in [("M0", "M0"), ("M1", "M0"), ("M0b", "M0b"), ("M2", "M0b"), ("R", "R"), ("M0i", "M0i"),
                       ("M1i", "M0i"), ("M1alb", "M0"), ("M1hast", "M0")]:
            B[m, yer] = birlestir([R[a][m][yer] for a in R], [R[a][ref][yer][1] for a in R])
    k1 = karar(B["M0", "dusuk"], B["M1", "dusuk"])
    k2 = karar_saglikli(B["M0", "dusuk"], B["R", "dusuk"])
    if yaz:
        ADLAR = {"M0": "M0  eski model, aynı kişiler", "M1": "M1  + sağlık ve zayıflık (BİRİNCİL)",
                 "M0b": "M0b eski model, M2 kişileri", "M2": "M2  M1 + beslenme", "R": "R   yalnız sağlıklılar, eski model",
                 "M0i": "M0i eski model, ilaçsızlar", "M1i": "M1i M1, ilaçsızlar",
                 "M1alb": "ayrıştırma: yalnız albümin", "M1hast": "ayrıştırma: M1, albümin hariç"}
        for yer, bas in [("dusuk", "DÜŞÜK UÇ (< 0,4) eğimi"), ("yuksek", "YÜKSEK UÇ (> 1,2) eğimi, yalnız bilgi")]:
            print(f"\n== {bas}: C vitamini 1 mg/dL artınca ürik asit, mg/dL")
            for m, a in ADLAR.items():
                print(f"{a:40s} BİRLEŞİK {f(B[m, yer])}")
                for ad in R:
                    print(f"      {ad:12s} n={R[ad][m]['n']:6d}  {f(R[ad][m][yer])}")
        M = lambda a: B[a, "dusuk"]
        print(f"\nKüçülme: M1 %{kucul(M('M0'), M('M1')):.0f}, M2 %{kucul(M('M0b'), M('M2')):.0f}, "
              f"M1i %{kucul(M('M0i'), M('M1i')):.0f}, yalnız albümin %{kucul(M('M0'), M('M1alb')):.0f}, "
              f"albümin hariç %{kucul(M('M0'), M('M1hast')):.0f}")
        print(f"BİRİNCİL KARAR (M1): {k1}\nİKİNCİL KARAR (sağlıklılar): {k2}")
    return R, B, k1, k2


def tanim(setler):
    print("Sağlık göstergeleri, C vitamini grubuna göre (ağırlıklı)")
    for ad, s, _ in setler:
        tam = s[SAGLIK_KOL].notna().all(axis=1)
        tam2 = tam & s[BESLENME_KOL].notna().all(axis=1)
        sag = tam & saglikli(s)
        print(f"\n{ad}: temel n={len(s)}, M1 n={tam.sum()}, M2 n={tam2.sum()}, sağlıklı n={sag.sum()} "
              f"(C vit < 0,4 olan {int((sag & (s.vic < 0.4)).sum())}), ilaçsız n={(tam & (s.ilac == 0)).sum()}")
        t = s[tam]
        g = pd.cut(t.vic, [-1, 0.2, 0.4, 1.2, 99], right=False, labels=["<0,2", "0,2-0,4", "0,4-1,2", ">1,2"])
        st = {"albümin g/dL": t.alb, "CRP > 1 mg/dL %": 100 * (t.crp > 1), "sağlığı orta/kötü %": 100 * (t.saglik >= 4),
              "hastane yatışı %": 100 * t.hastane, "herhangi hastalık %": 100 * (t[HASTALIK].sum(axis=1) > 0),
              "en yüksek kilodan >=%10 düşük %": 100 * (t.kayip >= 10), "enerji (log kcal)": t.log_kcal, "protein g": t.protein}
        for k, v in st.items():
            ort = [np.average(v[(g == q) & v.notna()], weights=t.w[(g == q) & v.notna()]) for q in g.cat.categories]
            print(f"  {k:32s}", "  ".join(f"{q} {o:6.2f}" for q, o in zip(g.cat.categories, ort)))


def sahte(setler, tohum=20261214):
    rng = np.random.default_rng(tohum)
    for ad, etki, hast in [("A: C vitamininin etkisi yok, hastalık ürik asidi güçlü düşürüyor", 0.0, 1.0),
                           ("B: gerçek düşük uç etkisi 0,70; hastalık etkisiz", 0.7, 0.0),
                           ("C: ikisi birden", 0.7, 1.0)]:
        m0, m1, r, k = [], [], [], []
        for _ in range(40):
            yl = []
            for _, s, _X in setler:
                e = ek_tasarim(s)
                yuk = (1.2 * (s.alb.fillna(4.2) - 4.2) - 0.5 * (s.saglik.fillna(2) >= 4) - 0.4 * s.hastane.fillna(0)
                       - 0.5 * e.kayip_20)
                yl.append((5.3 + etki * np.minimum(s.vic, 0.4) + hast * yuk + rng.normal(0, 1.1, len(s))).values)
            _, B, k1, _ = analiz(setler, yl, yaz=False)
            m0.append(B["M0", "dusuk"][0]); m1.append(B["M1", "dusuk"][0]); r.append(B["R", "dusuk"][0]); k.append(k1)
        print(f"{ad}\n   ortalama M0 {np.mean(m0):+.3f}, M1 {np.mean(m1):+.3f} (SS {np.std(m1):.3f}), R {np.mean(r):+.3f}; "
              f"kararlar {pd.Series(k).value_counts().to_dict()}")


def muhur_kontrol():
    for satir in open(MUHUR, encoding="utf-8"):
        h, yol = satir.split()
        if hashlib.sha256(open(os.path.join(KOK, yol), "rb").read()).hexdigest() != h:
            sys.exit(f"Mühür uyuşmuyor: {yol}. Çalıştırılmadı.")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    mod = sys.argv[1] if len(sys.argv) > 1 else "ornek"
    if mod == "gercek":
        muhur_kontrol()
    S = yukle()
    if mod != "gercek":
        for _, s, _X in S:
            s.drop(columns=["urik"], inplace=True)
    if mod == "ornek":
        tanim(S)
    elif mod == "sahte":
        sahte(S)
    elif mod == "gercek":
        analiz(S, [s.urik.values for _, s, _X in S])
