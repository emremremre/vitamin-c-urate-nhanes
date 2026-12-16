"""Takviyeden günlük C vitamini dozu (mg/gün, son 30 günün ortalaması).

2017-2018: NHANES'in hazır değişkeni DSQTVC (DSQTOT_J).
2003-2006: hazır değişken yok. Ürün düzeyindeki kayıtlardan (DSQ2_C, DSQ2_D) ve NHANES takviye
veritabanından (DSPI ürün bilgisi, DSII içerik bilgisi; 1999 klasöründe, bütün döngüleri kapsar) hesaplanır:

    doz = toplam_ürünler[ (kullanılan gün / 30) x (günlük miktar / porsiyon miktarı x birim çarpanı) x porsiyon başına C vit ]

Bu, NCHS'nin sonraki döngülerde DSQTOT'u hesapladığı yolla aynı mantıktır.
Bağlantı: DSQ2.DSDSUPID = DSPI.DSDSUPID (eski kimlik) -> DSPI.DSDPID = DSII.DSDPID.

Kişi düzeyinde eksik (NaN) sayılan durumlar:
- DSD010 (son 30 günde takviye) boş, reddedildi ya da bilinmiyor;
- kullandığı bir ürün veritabanında eşleşmedi (C vitamini içerip içermediği bilinmiyor);
- C vitamini içeren bir ürününde gün, miktar ya da birim çözülemedi,
  ya da C vitamini miktarı mg'a çevrilemeyen bir birimde (IU, %, bilinmiyor).
"""
import numpy as np
import pandas as pd

# Sayılabilir biçimler (tablet, kapsül, çiğneme, pastil...): DSD122U kodları ve DSDSERVU kodları
SAYI_KULLANIM = {1, 6, 13, 20, 30}                      # tablet/kapsül/hap, pastil, gofret, çiğneme, sakız
SAYI_PORSIYON = {1, 2, 6, 9, 13, 16, 18, 20, 27, 29, 32, 42, 44}
# Hacim (mL'ye çarpan)
HACIM_KULLANIM = {7: 1.0, 12: 5.0, 11: 15.0, 27: 30.0, 18: 240.0}
HACIM_PORSIYON = {10: 1.0, 19: 5.0, 34: 5.0, 17: 15.0, 14: 15.0, 5: 30.0, 37: 240.0, 25: 240.0}
# Aynı birim olmak zorunda olanlar: kullanım kodu -> porsiyon kodları
AYNI_BIRIM = {2: {3}, 3: {4, 39}, 28: {12}, 21: {24}, 23: {31}, 16: {33, 38}, 19: {22}}
VC_MG_CARPAN = {1: 1.0, 4: 0.001, 5: 1000.0}            # mg, mcg, g


def _cozum(q, u, sq, su):
    """Günde kaç porsiyon? Çözülemezse NaN."""
    if not (np.isfinite(q) and np.isfinite(sq)) or sq <= 0 or q <= 0:
        return np.nan
    if u in SAYI_KULLANIM and su in SAYI_PORSIYON:
        return q / sq
    if u in HACIM_KULLANIM and su in HACIM_PORSIYON:
        return q * HACIM_KULLANIM[u] / (sq * HACIM_PORSIYON[su])
    if su in AYNI_BIRIM.get(u, set()):
        return q / sq
    return np.nan


def vc_icerik(klasor):
    """Ürün başına porsiyon bilgisi ve porsiyon başına C vitamini (mg). Anahtarlar: DSDPID (yeni) ve sid (eski kimlik)."""
    pi = pd.read_sas(f"{klasor}/DSPI.xpt", format="xport", encoding="latin1")
    ii = pd.read_sas(f"{klasor}/DSII.xpt", format="xport", encoding="latin1")
    vc = ii[ii.DSDINGR.str.strip().str.upper() == "VITAMIN C"].copy()
    vc["mg"] = vc.DSDQTY * vc.DSDUNIT.map(VC_MG_CARPAN)          # IU, %, bilinmiyor -> NaN
    # bir C vitamini satırı mg'a çevrilemiyorsa ürünün toplamı da bilinmiyor (NaN)
    vc_urun = vc.groupby("DSDPID").mg.apply(lambda s: s.sum() if s.notna().all() else np.nan).rename("vc_mg")
    pi = pi.merge(vc_urun, left_on="DSDPID", right_index=True, how="left")
    pi["vc_mg"] = pi.vc_mg.where(pi.DSDPID.isin(vc_urun.index), 0.0)  # C vitamini satırı yok = 0
    pi["sid"] = pi.DSDSUPID.astype(str).str.strip()
    pi.loc[pi.DSDSUPID.isna() | (pi.sid == "") | (pi.sid == "nan"), "sid"] = np.nan
    return pi[["DSDPID", "sid", "DSDSERVQ", "DSDSERVU", "vc_mg"]]


def _doz_urunden(kisi, ur, icerik, anahtar):
    """kisi: SEQN, DSD010 (+ DSDCOUNT). ur: ürün satırları (SEQN, anahtar, DSD103, DSD122Q, DSD122U)."""
    ic = icerik.dropna(subset=[anahtar]).drop_duplicates(anahtar)
    ur = ur.merge(ic.drop(columns=[c for c in ["DSDPID", "sid"] if c != anahtar]), on=anahtar, how="left")
    gun = ur.DSD103.where(ur.DSD103.between(1, 30))
    miktar = ur.DSD122Q.where(ur.DSD122Q < 7777)
    porsiyon = np.array([_cozum(q, u, sq, su) for q, u, sq, su in
                         zip(miktar, ur.DSD122U, ur.DSDSERVQ, ur.DSDSERVU)])
    ur["vc_var"] = ur.vc_mg.fillna(0) > 0
    ur["katki"] = np.where(ur.vc_mg == 0, 0.0, gun / 30 * porsiyon * ur.vc_mg)
    # ürün eşleşmediyse ya da C vitamini içeren üründe katkı hesaplanamadıysa kişi eksik
    ur["sorun"] = ur.vc_mg.isna() | (ur.vc_var & ~np.isfinite(ur.katki))
    g = ur.groupby("SEQN").agg(doz=("katki", "sum"), sorun=("sorun", "any"), vc_urun=("vc_var", "sum"))
    d = kisi.merge(g, on="SEQN", how="left")
    sorunsuz = d.sorun.astype("boolean").fillna(True).to_numpy(dtype=bool) == False
    d["takviye_vc_doz"] = np.where(d.DSD010 == 2, 0.0, np.where((d.DSD010 == 1) & sorunsuz, d.doz, np.nan))
    d["vc_urun"] = d.vc_urun.fillna(0)
    return d[["SEQN", "takviye_vc_doz", "DSDCOUNT", "vc_urun"]]


def _sifir(s):
    return s.mask(s.abs() < 1e-30, 0.0)  # XPT'de 0 = 5.4e-79


def doz_2003_06(klasor, dsq1_ad, dsq2_ad, icerik):
    kisi = pd.read_sas(f"{klasor}/{dsq1_ad}.xpt", format="xport")[["SEQN", "DSD010", "DSDCOUNT"]]
    kisi["DSDCOUNT"] = _sifir(kisi.DSDCOUNT)
    ur = pd.read_sas(f"{klasor}/{dsq2_ad}.xpt", format="xport", encoding="latin1")
    ur["sid"] = ur.DSDSUPID.astype(str).str.strip()
    return _doz_urunden(kisi, ur, icerik, "sid")


def doz_2017_18(klasor, icerik):
    """Aynı yöntem, ürün dosyası DSQIDS_J (yeni kimlik DSDPID). NCHS'nin DSQTVC'si doğrulama için eklenir."""
    tot = pd.read_sas(f"{klasor}/DSQTOT_J.xpt", format="xport")[["SEQN", "DSD010", "DSQTVC", "DSDCOUNT"]]
    tot["DSDCOUNT"] = _sifir(tot.DSDCOUNT)
    ur = pd.read_sas(f"{klasor}/DSQIDS_J.xpt", format="xport", encoding="latin1")
    d = _doz_urunden(tot[["SEQN", "DSD010", "DSDCOUNT"]], ur, icerik, "DSDPID")
    return d.merge(tot[["SEQN", "DSQTVC"]], on="SEQN", how="left")
