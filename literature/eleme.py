"""Tarama sonuçlarının otomatik ön elemesi. Kalanlar elle okunur.

Kullanım: python -I eleme.py <ham_klasoru> <cikti.tsv>
"""
import json
import os
import re
import sys

KIMYA = re.compile(r"electrod|sensor|voltammetr|electrochem|nanocompos|nanopartic|nanotube|graphene|amperometr|"
                   r"chromatograph|simultaneous(ly)? determin|detection limit|limit of detection|capillary electrophor|"
                   r"fluorescen\w* probe|spectrophotometr|assay interference|interferen", re.I)
HAYVAN_BASLIK = re.compile(r"\b(rats?|mice|mouse|rabbits?|bovine|chickens?|broilers?|fish|pigs?|piglets?|dogs?|"
                           r"cattle|cows?|sheep|horses?|hens?|quail|primates?|monkeys?|in vitro|cell line)\b", re.I)
ILISKI = re.compile(r"associat|correlat|cross-sectional|cohort|nhanes|regression|quartile|tertile|odds ratio|"
                    r"supplement|randomi|population|participants|subjects|patients|dose", re.I)


def main(ham, cikti):
    gorulen, satirlar, sayac = set(), [], {"toplam": 0, "kimya": 0, "hayvan": 0, "ilişki yok": 0, "kalan": 0}
    for ad in ["P2", "P3", "P4", "E1", "P1"]:
        for k in json.load(open(os.path.join(ham, f"{ad}.json"), encoding="utf-8")):
            anahtar = k.get("pmid") or k.get("pmc") or k.get("baslik")
            if anahtar in gorulen:
                continue
            gorulen.add(anahtar)
            sayac["toplam"] += 1
            metin = f"{k.get('baslik', '')} {k.get('ozet', '') or ''}"
            if KIMYA.search(metin):
                sayac["kimya"] += 1
                continue
            if HAYVAN_BASLIK.search(k.get("baslik", "")):
                sayac["hayvan"] += 1
                continue
            if ad == "P1" and not ILISKI.search(metin):
                sayac["ilişki yok"] += 1
                continue
            sayac["kalan"] += 1
            satirlar.append((ad, k.get("pmid") or "", k.get("pmc") or "", k.get("yil", ""), k.get("baslik", "").replace("\t", " ")))
    with open(cikti, "w", encoding="utf-8") as f:
        f.write("kume\tpmid\tpmc\tyil\tbaslik\n")
        for s in satirlar:
            f.write("\t".join(s) + "\n")
    print(sayac)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main(sys.argv[1], sys.argv[2])
