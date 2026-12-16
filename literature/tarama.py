"""PubMed ve Europe PMC taraması. Protokol: ../LITERATUR_protokol.md

Kullanım:
    python -I tarama.py sayim <cikti_klasoru>     # yalnız sonuç sayıları
    python -I tarama.py indir <cikti_klasoru>     # başlık + özetleri indir (JSON)
"""
import json
import os
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

ARAC = "evrimsel_tip_tarama"
INSAN = ' NOT (animals[mh] NOT humans[mh])'
VC = '("ascorbic acid"[tiab] OR ascorbate[tiab] OR "vitamin C"[tiab])'
UA = '("uric acid"[tiab] OR urate[tiab] OR hyperuric*[tiab])'
P1 = f'({VC} AND {UA} AND (serum[tiab] OR plasma[tiab] OR blood[tiab])){INSAN}'
PUBMED = {
    "P1": P1,
    "P2": f'({P1}) AND (nonlinear[tiab] OR non-linear[tiab] OR "U-shaped"[tiab] OR inverted[tiab] OR "J-shaped"[tiab] '
          f'OR "L-shaped"[tiab] OR threshold[tiab] OR spline*[tiab] OR "dose-response"[tiab] OR curvilinear[tiab])',
    "P3": f'{VC} AND ("uric acid"[tiab] OR urate[tiab]) AND (tubular[tiab] OR "renal leak"[tiab] OR SLC23A1[tiab] '
          f'OR SVCT1[tiab] OR URAT1[tiab] OR SLC22A12[tiab] OR SLC2A9[tiab] OR GLUT9[tiab] OR "fractional excretion"[tiab])',
    "P4": f'{VC} AND ("uric acid"[tiab] OR urate[tiab] OR gout[tiab]) AND "mendelian randomization"[tiab]',
}
EPMC = {
    "E1": '("serum vitamin C" OR "plasma vitamin C" OR "serum ascorbic acid" OR "plasma ascorbic acid" '
          'OR "serum ascorbate" OR "plasma ascorbate" OR "circulating vitamin C") AND ("uric acid" OR urate) '
          'AND ("inverted U" OR "inverted-U" OR "U-shaped" OR "non-linear" OR nonlinear OR "J-shaped" '
          'OR "L-shaped" OR "restricted cubic spline" OR "threshold effect")',
}


def getir(url):
    req = urllib.request.Request(url, headers={"User-Agent": ARAC})
    for deneme in range(4):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read()
        except Exception as e:  # ağ hatasında kısa bekleyip tekrar
            if deneme == 3:
                raise
            time.sleep(2 + deneme * 2)


def pubmed_ara(sorgu):
    q = urllib.parse.urlencode({"db": "pubmed", "term": sorgu, "retmax": 10000, "retmode": "json", "tool": ARAC})
    j = json.loads(getir("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?" + q))
    time.sleep(0.4)
    return int(j["esearchresult"]["count"]), j["esearchresult"]["idlist"]


def pubmed_ozet(idler):
    kayit = []
    for i in range(0, len(idler), 200):
        q = urllib.parse.urlencode({"db": "pubmed", "id": ",".join(idler[i:i + 200]), "retmode": "xml", "tool": ARAC})
        kok = ET.fromstring(getir("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?" + q))
        time.sleep(0.4)
        for m in kok.findall(".//PubmedArticle"):
            pmid = m.findtext(".//PMID")
            baslik = "".join(m.find(".//ArticleTitle").itertext()) if m.find(".//ArticleTitle") is not None else ""
            ozet = " ".join("".join(a.itertext()) for a in m.findall(".//Abstract/AbstractText"))
            yil = m.findtext(".//PubDate/Year") or m.findtext(".//PubDate/MedlineDate") or ""
            dergi = m.findtext(".//Journal/ISOAbbreviation") or ""
            pmc = next((a.text for a in m.findall(".//ArticleId") if a.get("IdType") == "pmc"), None)
            kayit.append(dict(pmid=pmid, pmc=pmc, yil=yil[:4], dergi=dergi, baslik=baslik, ozet=ozet))
    return kayit


def epmc_ara(sorgu, hepsi=False):
    sonuc, imlec, toplam = [], "*", None
    while True:
        q = urllib.parse.urlencode({"query": sorgu, "format": "json", "pageSize": 1000,
                                    "resultType": "core" if hepsi else "lite", "cursorMark": imlec})
        j = json.loads(getir("https://www.ebi.ac.uk/europepmc/webservices/rest/search?" + q))
        toplam = j.get("hitCount", 0)
        if not hepsi:
            return toplam, []
        for r in j.get("resultList", {}).get("result", []):
            sonuc.append(dict(pmid=r.get("pmid"), pmc=r.get("pmcid"), yil=str(r.get("pubYear", "")),
                              dergi=r.get("journalInfo", {}).get("journal", {}).get("isoabbreviation", ""),
                              baslik=r.get("title", ""), ozet=r.get("abstractText", ""), kaynak=r.get("source")))
        yeni = j.get("nextCursorMark")
        if not yeni or yeni == imlec or len(sonuc) >= toplam:
            return toplam, sonuc
        imlec = yeni


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    kip, cikti = sys.argv[1], sys.argv[2]
    os.makedirs(cikti, exist_ok=True)
    for ad, s in PUBMED.items():
        n, idler = pubmed_ara(s)
        print(f"{ad}: {n}")
        if kip == "indir":
            k = pubmed_ozet(idler)
            json.dump(k, open(os.path.join(cikti, f"{ad}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for ad, s in EPMC.items():
        n, k = epmc_ara(s, hepsi=(kip == "indir"))
        print(f"{ad}: {n}")
        if kip == "indir":
            json.dump(k, open(os.path.join(cikti, f"{ad}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
