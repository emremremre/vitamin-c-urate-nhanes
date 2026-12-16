"""NHANES III sonucunun bağımsız denetimi. Projenin kod/ klasöründeki hiçbir fonksiyon kullanılmaz.
Ham satırlar elle dilimlenir, tahmin normal denklemlerle, varyans iki ayrı yoldan hesaplanır:
 (1) Taylor, ayrı yazılmış; (2) NCHS'nin 52 kopya ağırlığı (BRR-Fay, k = 0,3). (2) sonradan eklenmiş bir denetimdir."""
import math, re, sys
import numpy as np
from scipy import stats
sys.stdout.reconfigure(encoding="utf-8")
K = "veri/nhanes3/"

def yerler(ad):
    out, icinde = {}, False
    for satir in open(K + ad + ".sas", encoding="latin1"):
        s = satir.strip()
        if s.upper().startswith("INPUT"):
            icinde, s = True, s[5:].strip()
        if icinde:
            p = s.replace(";", " ").replace("$", " ").split()
            if len(p) >= 2 and re.fullmatch(r"\d+(-\d+)?", p[1]):
                a = p[1].split("-"); out[p[0]] = (int(a[0]) - 1, int(a[-1]))
            if ";" in s:
                break
    return out

def sutun(ad, adlar):
    y = yerler(ad); out = {}
    with open(K + ad + ".dat", encoding="latin1") as f:
        for l in f:
            def g(v):
                t = l[y[v][0]:y[v][1]].strip()
                try: return float(t)
                except ValueError: return None
            out[int(g("SEQN"))] = [g(v) for v in adlar]
    return out

REP = [f"WTPXRP{i}" for i in range(1, 53)]
lab = sutun("lab", ["HSAGEIR", "HSSEX", "DMARETHN", "DMPPIR", "SDPPHASE", "SDPSTRA6", "SDPPSU6", "WTPFEX6", "VCP", "UAP", "CEP"])
lab2 = sutun("lab2", ["COP"]); ex = sutun("exam", ["BMPBMI", "MAPF12R"]); dr = sutun("examdr", ["DRPNALCO"])
rep = sutun("adult", REP)
X, y, w, st, psu, R = [], [], [], [], [], []
for s, (age, sex, eth, pir, ph, stra, ps, wt, vc, ua, cr) in lab.items():
    cot = lab2.get(s, [None])[0]; bmi, preg = ex.get(s, [None, None]); alc = dr.get(s, [None])[0]
    if age is None or age < 20 or preg == 1 or not wt: continue
    if None in (vc, ua, cr, cot, bmi, alc, pir): continue
    if vc == 8888 or ua == 8888 or cr == 8888 or bmi == 8888 or pir == 888888 or cot in (8888, 88888) or alc in (8888, 88888): continue
    scr = 0.960 * cr - 0.184; f = sex == 2
    k, a = (0.7, -0.241) if f else (0.9, -0.302)
    gfr = 142 * min(scr / k, 1) ** a * max(scr / k, 1) ** -1.200 * 0.9938 ** age * (1.012 if f else 1)
    # üç eğim doğrudan katsayı olsun diye parçalı taban: min(x,.4), (x-.4) [0,.8], (x-1.2)+
    X.append([min(vc, .4), min(max(vc - .4, 0), .8), max(vc - 1.2, 0), 1, age, f, pir, bmi, gfr, math.log(max(cot, .011)), alc, ph == 2, eth == 2, eth == 3, eth == 4])
    y.append(ua); w.append(wt); st.append(stra); psu.append(ps); R.append(rep[s])
X, y, w, R = np.array(X, float), np.array(y), np.array(w), np.array(R, float)
st, psu = np.array(st), np.array(psu)
print("n =", len(y), " kopya ağırlığı eksik:", int(np.isnan(R).sum()))
def coz(ww):
    XtW = X.T * ww
    return np.linalg.solve(XtW @ X, XtW @ y)
b = coz(w); e = y - X @ b
ters = np.linalg.inv((X.T * w) @ X)
G = np.zeros((X.shape[1],) * 2); npsu = 0
for h in np.unique(st):
    top = [((X[(st == h) & (psu == p)].T) * (w * e)[(st == h) & (psu == p)]).sum(1) for p in np.unique(psu[st == h])]
    top = np.array(top); npsu += len(top); d = top - top.mean(0); G += len(top) / (len(top) - 1) * d.T @ d
df = npsu - len(np.unique(st)); V1 = ters @ G @ ters
B = np.array([coz(R[:, i]) for i in range(52)]); V2 = ((B - b).T @ (B - b)) / (52 * 0.7 ** 2)
t = stats.t.ppf(.975, df)
for ad, V in (("Taylor", V1), ("52 kopya ağırlığı", V2)):
    print(ad, "df", df)
    for i, n in enumerate(("0,4 altı", "0,4-1,2", "1,2 üstü")):
        se = V[i, i] ** .5; print(f"  {n:9s} {b[i]:+.4f}  se {se:.4f}  GA {b[i]-t*se:+.3f} / {b[i]+t*se:+.3f}  p={2*stats.t.sf(abs(b[i]/se), df):.5f}")
