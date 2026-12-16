"""Kayıtlı analizin fonksiyonlarını değiştirmeden çağırır; sonuçları tam basamakla yazar, dilim CSV'si ve örneklem özeti üretir."""
import sys, os, json
sys.path.insert(0, "kod"); sys.stdout.reconfigure(encoding="utf-8")
import numpy as np, pandas as pd, analiz_nhanes3 as M
d, adim = M.hazirla(M.ham_veri()); y = d.UAP.values
s = M.analiz(d, y, "NHANES III")
json.dump(s, open("denetim_nhanes3/ham_sonuc.json", "w"), default=lambda o: o.tolist() if hasattr(o, "tolist") else float(o), indent=1)
for k in ("dusuk", "orta", "yuksek", "dusuk_eksi_orta"): print(k, *(f"{v:.5f}" for v in s[k]))
for k in ("s1_egfr60", "s4_takviyesiz", "s5_esnek"): print(k, *(f"| {a} " + " ".join(f"{v:.5f}" for v in s[k][a]) for a in ("dusuk", "yuksek")))
print({k: (np.round(v, 5).tolist() if not isinstance(v, float) else round(v, 4)) for k, v in s["s2_rcs"].items()})
w = d.w.values; x = d.VCP.values
def q(v, p):
    i = np.argsort(v); c = np.cumsum(w[i]) / w.sum(); return float(v[i][np.searchsorted(c, p)])
R = []
for lo, hi, n, e, l, h in s["s3_dilim"]:
    m = (x >= lo) & (x < hi); i = np.argsort(x[m]); c = np.cumsum(w[m][i]) / w[m].sum()
    R.append(dict(alt=lo, ust=hi, ortanca=x[m][i][np.searchsorted(c, .5)], n=n, fark=e, alt_ga=l, ust_ga=h))
t = pd.DataFrame(R); t.to_csv("sekil/dilimler_nhanes3.csv", index=False); print(t.round(5).to_string())
A = lambda v: round(float(np.average(v, weights=w)), 3)
hu = np.where(d.kadin == 1, y > 6, y > 7)
print("yas", A(d.HSAGEIR), "kadin", A(d.kadin), "bmi", A(d.BMPBMI), "egfr", A(d.egfr), "egfr<60", A(d.egfr < 60), "kot>=10", A(d.COP >= 10),
      "etnik 1-4", [A(d.DMARETHN == i) for i in (1, 2, 3, 4)], "takviye", A((d.HAX1A == 1)), "urat", A(y), "hiperu", A(hu),
      "vitC ortanca/IQR", [round(q(x, p), 3) for p in (.5, .25, .75)], "<.2", A(x < .2), "<.4", A(x < .4), ">1.2", A(x > 1.2))
