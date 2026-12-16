"""NHANES III (1988-1994) sabit genişlikli .dat dosyalarını, CDC'nin .sas düzen dosyalarındaki
INPUT bloğuna göre okur. Yalnız istenen sütunlar okunur."""
import re

import pandas as pd


def duzen(sas_yolu):
    """INPUT bloğundan değişken -> (başlangıç, bitiş), 1 tabanlı ve kapalı aralık."""
    metin = open(sas_yolu, encoding="latin1").read()
    blok = metin[re.search(r"\bINPUT\b", metin).end():]
    blok = blok[: blok.index(";")]
    konum = {}
    for m in re.finditer(r"([A-Z][A-Z0-9_]*)\s+\$?\s*(\d+)(?:\s*-\s*(\d+))?", blok):
        bas = int(m.group(2))
        konum[m.group(1)] = (bas, int(m.group(3)) if m.group(3) else bas)
    return konum


def oku(klasor, ad, sutunlar):
    konum = duzen(f"{klasor}/{ad}.sas")
    eksik = [s for s in sutunlar if s not in konum]
    if eksik:
        raise KeyError(f"{ad}.sas içinde yok: {eksik}")
    tum = ["SEQN"] + [s for s in sutunlar if s != "SEQN"]
    specs = [(konum[s][0] - 1, konum[s][1]) for s in tum]
    d = pd.read_fwf(f"{klasor}/{ad}.dat", colspecs=specs, names=tum, header=None,
                    dtype=str, encoding="latin1")
    for s in tum:
        d[s] = pd.to_numeric(d[s].str.strip(), errors="coerce")
    return d
