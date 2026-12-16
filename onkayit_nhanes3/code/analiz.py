"""C vitamini ~ ürik asit, NHANES. Ön kayıt: ../HIPOTEZ_onkayit.md

Kullanım:
    python -I analiz.py <veri_klasoru> kesif     # 2017-2018
    python -I analiz.py <veri_klasoru> tekrar    # 2003-2004 + 2005-2006

Varyans: anket tasarımına göre Taylor doğrusallaştırması (tabaka içinde PSU toplamları),
serbestlik derecesi = PSU sayısı - tabaka sayısı. statsmodels kullanılmıyor.
"""
import sys
import numpy as np
import pandas as pd
from scipy import stats

KIRILMA = (0.4, 1.2)  # mg/dL, ön kayıtta sabit

DONGULER = {
    "kesif": [("J", dict(demo="DEMO_J", bio="BIOPRO_J", vic="VIC_J", bmx="BMX_J", cot="COT_J", dr="DR1TOT_J"))],
    "tekrar": [
        ("C", dict(demo="DEMO_C", bio="L40_C", vic="L06VIT_C", bmx="BMX_C", cot="L06COT_C", dr="DR1TOT_C")),
        ("D", dict(demo="DEMO_D", bio="BIOPRO_D", vic="VIC_D", bmx="BMX_D", cot="COT_D", dr="DR1TOT_D")),
    ],
}


def oku(klasor, ad, sutunlar):
    d = pd.read_sas(f"{klasor}/{ad}.xpt", format="xport")
    d = d[["SEQN"] + sutunlar].copy()
    # pandas XPT okuyucusu 0 değerini 5.4e-79 gibi çok küçük bir sayı olarak getiriyor: 0'a çevir.
    sayisal = d.select_dtypes("number").columns
    d[sayisal] = d[sayisal].mask(d[sayisal].abs() < 1e-30, 0.0)
    return d


def egfr_ckdepi2021(scr, yas, kadin):
    k = np.where(kadin, 0.7, 0.9)
    a = np.where(kadin, -0.241, -0.302)
    r = scr / k
    return 142 * np.minimum(r, 1) ** a * np.maximum(r, 1) ** -1.200 * 0.9938 ** yas * np.where(kadin, 1.012, 1.0)


def dongu_yukle(klasor, kod, f):
    demo = oku(klasor, f["demo"], ["RIAGENDR", "RIDAGEYR", "RIDRETH1", "INDFMPIR", "RIDEXPRG",
                                   "WTMEC2YR", "SDMVSTRA", "SDMVPSU"])
    d = (demo.merge(oku(klasor, f["bio"], ["LBXSUA", "LBXSCR"]), on="SEQN", how="left")
             .merge(oku(klasor, f["vic"], ["LBXVIC"]), on="SEQN", how="left")
             .merge(oku(klasor, f["bmx"], ["BMXBMI"]), on="SEQN", how="left")
             .merge(oku(klasor, f["cot"], ["LBXCOT"]), on="SEQN", how="left")
             .merge(oku(klasor, f["dr"], ["DR1TALCO"]), on="SEQN", how="left"))
    if kod == "D":  # NHANES 2005-2006 kreatinin kalibrasyonu (BIOPRO_D belgesindeki denklem)
        d["LBXSCR"] = -0.016 + 0.978 * d["LBXSCR"]
    d["dongu"] = kod
    return d


def hazirla(d, n_dongu):
    adim = {"toplam": len(d)}
    d = d[d.RIDAGEYR >= 20]; adim["20+ yaş"] = len(d)
    d = d[d.RIDEXPRG.fillna(2) != 1]; adim["gebe değil"] = len(d)
    d = d[d.WTMEC2YR > 0]; adim["muayene ağırlığı > 0"] = len(d)
    d = d.dropna(subset=["LBXSUA", "LBXVIC"]); adim["ürik asit + C vit ölçülmüş"] = len(d)
    d = d.dropna(subset=["LBXSCR", "BMXBMI", "LBXCOT", "DR1TALCO", "INDFMPIR"]); adim["düzeltmeler eksiksiz"] = len(d)
    d = d.copy()
    kadin = (d.RIAGENDR == 2).values
    d["kadin"] = kadin.astype(float)
    d["egfr"] = egfr_ckdepi2021(d.LBXSCR.values, d.RIDAGEYR.values, kadin)
    d["log_kot"] = np.log(d.LBXCOT.clip(lower=0.011))
    d["w"] = d.WTMEC2YR / n_dongu
    return d, adim


def tasarim(d, sekil):
    x = d.LBXVIC.values
    if sekil == "dogrusal":
        cols = {"vic": x}
    else:
        k1, k2 = KIRILMA
        cols = {"vic": x, "vic_k1": np.maximum(x - k1, 0), "vic_k2": np.maximum(x - k2, 0)}
    cols.update({
        "sabit": np.ones(len(d)),
        "yas": d.RIDAGEYR.values, "kadin": d.kadin.values,
        "pir": d.INDFMPIR.values, "bmi": d.BMXBMI.values,
        "egfr": d.egfr.values, "log_kot": d.log_kot.values,
        "alkol": d.DR1TALCO.values,
    })
    for e in [1, 2, 4, 5]:  # referans: 3 = Hispanik olmayan beyaz
        cols[f"etnik_{e}"] = (d.RIDRETH1.values == e).astype(float)
    if d.dongu.nunique() > 1:
        for k in sorted(d.dongu.unique())[1:]:
            cols[f"dongu_{k}"] = (d.dongu.values == k).astype(float)
    return pd.DataFrame(cols)


def anket_wls(X, y, w, strata, psu):
    Xv = X.values
    W = w.values
    XtWX = Xv.T @ (Xv * W[:, None])
    bread = np.linalg.inv(XtWX)
    b = bread @ (Xv.T @ (W * y))
    e = y - Xv @ b
    U = Xv * (W * e)[:, None]
    df_u = pd.DataFrame(U)
    df_u["h"] = strata.values
    df_u["i"] = psu.values
    psu_top = df_u.groupby(["h", "i"]).sum()
    meat = np.zeros((Xv.shape[1], Xv.shape[1]))
    tabaka, tek_psu = 0, 0
    for h, g in psu_top.groupby(level=0):
        nh = len(g)
        if nh < 2:
            tek_psu += 1
            continue
        tabaka += 1
        c = g.values - g.values.mean(axis=0)
        meat += nh / (nh - 1) * c.T @ c
    V = bread @ meat @ bread
    df = len(psu_top) - psu_top.index.get_level_values(0).nunique()
    return pd.Series(b, index=X.columns), pd.DataFrame(V, index=X.columns, columns=X.columns), df, tek_psu


def dogrusal_kombinasyon(b, V, df, agirlik):
    a = pd.Series(agirlik).reindex(b.index).fillna(0).values
    est = float(a @ b.values)
    se = float(np.sqrt(a @ V.values @ a))
    t = est / se
    p = 2 * stats.t.sf(abs(t), df)
    q = stats.t.ppf(0.975, df)
    return est, se, est - q * se, est + q * se, p


def calistir(klasor, ad):
    parcalar = [dongu_yukle(klasor, k, f) for k, f in DONGULER[ad]]
    ham = pd.concat(parcalar, ignore_index=True)
    d, adim = hazirla(ham, len(parcalar))
    y = d.LBXSUA.values
    sonuc = {"adim": adim, "n": len(d)}

    # C vitamini dağılımı (ağırlıklı payları)
    w = d.w.values
    x = d.LBXVIC.values
    sonuc["dagilim"] = {
        "< 0,4": float(w[x < KIRILMA[0]].sum() / w.sum()),
        "0,4-1,2": float(w[(x >= KIRILMA[0]) & (x <= KIRILMA[1])].sum() / w.sum()),
        "> 1,2": float(w[x > KIRILMA[1]].sum() / w.sum()),
        "n < 0,4": int((x < KIRILMA[0]).sum()),
        "n > 1,2": int((x > KIRILMA[1]).sum()),
        "ort_urik": float(np.average(y, weights=w)),
    }

    def model(dd, sekil):
        X = tasarim(dd, sekil)
        return anket_wls(X, dd.LBXSUA.values, dd.w, dd.SDMVSTRA, dd.SDMVPSU)

    b, V, df, tek = model(d, "dogrusal")
    sonuc["df"] = df
    sonuc["tek_psu_tabaka"] = tek
    sonuc["genel"] = dogrusal_kombinasyon(b, V, df, {"vic": 1})

    b, V, df, _ = model(d, "parcali")
    sonuc["egim_dusuk"] = dogrusal_kombinasyon(b, V, df, {"vic": 1})
    sonuc["egim_orta"] = dogrusal_kombinasyon(b, V, df, {"vic": 1, "vic_k1": 1})
    sonuc["egim_yuksek"] = dogrusal_kombinasyon(b, V, df, {"vic": 1, "vic_k1": 1, "vic_k2": 1})
    sonuc["fark_dusuk_eksi_orta"] = dogrusal_kombinasyon(b, V, df, {"vic_k1": -1})            # <0: düşük daha dik
    sonuc["fark_dusuk_eksi_yuksek"] = dogrusal_kombinasyon(b, V, df, {"vic_k1": -1, "vic_k2": -1})
    sonuc["fark_yuksek_eksi_orta"] = dogrusal_kombinasyon(b, V, df, {"vic_k2": 1})             # <0: yüksek daha dik

    # Duyarlılık: eGFR >= 60
    d60 = d[d.egfr >= 60]
    b, V, df, _ = model(d60, "dogrusal")
    sonuc["duy_n"] = len(d60)
    sonuc["duy_genel"] = dogrusal_kombinasyon(b, V, df, {"vic": 1})
    b, V, df, _ = model(d60, "parcali")
    sonuc["duy_dusuk"] = dogrusal_kombinasyon(b, V, df, {"vic": 1})
    sonuc["duy_orta"] = dogrusal_kombinasyon(b, V, df, {"vic": 1, "vic_k1": 1})
    sonuc["duy_yuksek"] = dogrusal_kombinasyon(b, V, df, {"vic": 1, "vic_k1": 1, "vic_k2": 1})
    return sonuc


def yaz(s):
    def f(t):
        est, se, lo, hi, p = t
        return f"{est:+.3f}  (%95 GA {lo:+.3f} / {hi:+.3f}, p={p:.4f})"
    print("Örneklem adımları:")
    for k, v in s["adim"].items():
        print(f"  {k:30s} {v}")
    print(f"Serbestlik derecesi: {s['df']}, tek PSU'lu tabaka: {s['tek_psu_tabaka']}")
    dg = s["dagilim"]
    print(f"C vit dağılımı (ağırlıklı): <0,4 %{dg['< 0,4']*100:.1f} (n={dg['n < 0,4']}), "
          f"0,4-1,2 %{dg['0,4-1,2']*100:.1f}, >1,2 %{dg['> 1,2']*100:.1f} (n={dg['n > 1,2']}); "
          f"ort. ürik asit {dg['ort_urik']:.2f} mg/dL")
    print("\nEğimler: C vitamini 1 mg/dL artınca ürik asit değişimi (mg/dL)")
    print(f"  Genel (doğrusal)         {f(s['genel'])}")
    print(f"  Düşük bölge  (<0,4)      {f(s['egim_dusuk'])}")
    print(f"  Orta bölge   (0,4-1,2)   {f(s['egim_orta'])}")
    print(f"  Yüksek bölge (>1,2)      {f(s['egim_yuksek'])}")
    print("Fark testleri")
    print(f"  düşük - orta             {f(s['fark_dusuk_eksi_orta'])}")
    print(f"  düşük - yüksek           {f(s['fark_dusuk_eksi_yuksek'])}")
    print(f"  yüksek - orta            {f(s['fark_yuksek_eksi_orta'])}")
    print(f"Duyarlılık (eGFR>=60, n={s['duy_n']})")
    print(f"  Genel                    {f(s['duy_genel'])}")
    print(f"  Düşük / orta / yüksek    {s['duy_dusuk'][0]:+.3f} / {s['duy_orta'][0]:+.3f} / {s['duy_yuksek'][0]:+.3f}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    klasor, ad = sys.argv[1], sys.argv[2]
    yaz(calistir(klasor, ad))
