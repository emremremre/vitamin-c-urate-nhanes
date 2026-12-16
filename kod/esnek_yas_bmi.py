"""Sonradan (post hoc) kontrol: yaş ve BMI düz çizgi yerine kısıtlı kübik spline ile girince parçalı C vitamini eğimleri.
Post hoc check: piecewise vitamin C slopes when age and body mass index enter as restricted cubic splines.

İlk çalıştırmanın (11.12.2026, sonuc_esnek_yas_bmi.txt) kodu saklanmamıştı; bu dosya 15.12.2026'da yeniden yazıldı
ve o çıktıyla aynı sayıları verdiği denetlendi. / The code of the first run (11 December 2026) was not kept. This file
was rewritten on 15 December 2026 and checked to give the same numbers as that run.

Kullanım / usage: python -I kod/esnek_yas_bmi.py veri
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import numpy as np
import pandas as pd

import analiz as A
from analiz_artefakt import rcs_taban

DUGUM = {"RCS 4 düğüm (5/35/65/95)": (5, 35, 65, 95), "RCS 5 düğüm (5/27.5/50/72.5/95)": (5, 27.5, 50, 72.5, 95)}


def egimler(d, yuzdelik=None):
    X = A.tasarim(d, "parcali")
    if yuzdelik:
        X = X.drop(columns=["yas", "bmi"])
        for kaynak, ad in [("RIDAGEYR", "yas"), ("BMXBMI", "bmi")]:
            x = d[kaynak].values
            B = rcs_taban(x, np.percentile(x, yuzdelik))
            for i in range(B.shape[1]):
                X[f"{ad}_{i}"] = B[:, i]
    b, V, df, _ = A.anket_wls(X, d.LBXSUA.values, d.w, d.SDMVSTRA, d.SDMVPSU)
    L = lambda a: A.dogrusal_kombinasyon(b, V, df, a)
    return {"düşük": L({"vic": 1}), "orta": L({"vic": 1, "vic_k1": 1}), "yüksek": L({"vic": 1, "vic_k1": 1, "vic_k2": 1})}


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    klasor = sys.argv[1]
    print("SONRADAN analiz: yaş ve BMI esnek (RCS) alınınca parçalı C vit eğimleri\n")
    for ad in ("kesif", "tekrar"):
        parca = [A.dongu_yukle(klasor, k, f) for k, f in A.DONGULER[ad]]
        d, _ = A.hazirla(pd.concat(parca, ignore_index=True), len(parca))
        for isim, y in [("doğrusal (ana model)", None), *DUGUM.items()]:
            s = egimler(d, y)
            print(f"{ad:6s} {isim:32s} " + " | ".join(
                f"{k} {t[0]:+.3f} ({t[2]:+.3f}/{t[3]:+.3f}) p={t[4]:.4f}" for k, t in s.items()))
        print()
