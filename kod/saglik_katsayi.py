"""SAGLIK analizinde M1'deki sağlık göstergelerinin ürik asitle ilişkisi (planda yoktu, sonradan; karara girmez).
Mühürlü analiz_saglik.py değişmeden kullanılır. Kullanım: python -I kod/saglik_katsayi.py"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
import pandas as pd
import analiz as A
import analiz_saglik as S

K = {"albümin, 1 g/dL": {"alb": 1}, "CRP iki katı": {"log_crp": 0.6931}, "hastane yatışı": {"hastane": 1},
     "sağlık orta (mükemmele göre)": {"saglik_4": 1}, "sağlık kötü": {"saglik_5": 1}, "kilo kaybı >=%20": {"kayip_20": 1},
     "diyabet": {"diyabet": 1}, "kalp": {"kalp": 1}, "inme": {"inme": 1}, "kanser": {"kanser": 1}, "akciğer": {"akciger": 1}}
R = {k: [] for k in K}
for ad, s, X in S.yukle():
    m = s[S.SAGLIK_KOL].notna().all(axis=1)
    XX = pd.concat([X[m], S.ek_tasarim(s)[m]], axis=1)
    b, V, df, _ = A.anket_wls(XX, s.urik.values[m.values], s.w[m], s.strata[m], s.psu[m])
    for k, a in K.items():
        R[k].append(A.dogrusal_kombinasyon(b, V, df, a))
for k, l in R.items():
    print(f"{k:30s} BİRLEŞİK {S.f(S.birlestir(l, [t[1] for t in l]))}   |  " + "  ".join(f"{t[0]:+.2f} ({t[2]:+.2f}/{t[3]:+.2f})" for t in l))
