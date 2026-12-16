# Serum urate and low serum vitamin C: code, plans and outputs

This package accompanies the preprint "Serum urate rises with serum vitamin C at low concentrations in US adults: a finding from NHANES 2003–2006 and 2017–2018, confirmed in a preregistered test in NHANES III" by Emre Öktem, independent researcher, Bursa, Türkiye.

It contains the analysis plans, the analysis code, the full output of every analysis, including those that did not support the hypotheses, and a script that repeats all of it from the public data.

## How to repeat the analysis

You need Python 3.12 and about 1 GB of free disk space. No survey package is needed; the variance estimator is in `kod/analiz.py`.

```
pip install -r requirements.txt
python download.py
python reproduce.py
```

`download.py` fetches 71 public files (0.9 GB) from the website of the US Centers for Disease Control and Prevention and checks that they are identical to the files used in the paper. `reproduce.py` runs all analyses (one to two minutes on a desktop computer), compares the new output with the stored output, and looks up 116 numbers and intervals from the paper in the new output. It ends with "everything agrees" if there is no difference.

Versions used: Python 3.12.10, numpy 2.4.3, pandas 2.3.3, scipy 1.17.1, matplotlib 3.10.8 (figures only), Windows 11.

## What is in the package

| Path | Content |
|---|---|
| `onkayit_nhanes3/` | The registered package for NHANES III, as uploaded to https://osf.io/r6q28: plan (English), code, hashes, simulation output |
| `plans/original_tr/` | The earlier plans, in Turkish, unchanged. These were not publicly registered |
| `plans/PLANS_ENGLISH.md` | Full English translation of these plans |
| `plans/SHA256.txt` | Hashes of the plan files, with a note on when each was recorded |
| `SAGLIK_plan.md`, `SAGLIK_plan.sha256` | Plan for the check on illness and frailty (Turkish), with hashes of the plan and the code. The code refuses to run if they do not match, so the files stay in the package root |
| `kod/` | Analysis code |
| `outputs/` | Stored output of every analysis |
| `reports_tr/` | Short reports written after each analysis, in Turkish |
| `denetim_nhanes3/` | Independent recalculation of the NHANES III result with separately written code |
| `literature/` | Search protocol (Turkish) and the list of records found |
| `figures/` | Figures 1 and 2 |
| `data_files.csv` | Address, size and SHA-256 hash of every data file |
| `paper_numbers.csv` | Where each number in the paper comes from |

File names and the comments in the code are partly in Turkish. They were not translated because the plans and the registered package refer to them by name and by hash.

## Which script gives which result

| Part of the paper | Script | Output |
|---|---|---|
| Table 1 | `kod/tablo1.py` | `sonuc_tablo1.txt` |
| Table 2, 2017–2018 | `kod/analiz.py veri kesif` | `sonuc_kesif.txt` |
| Table 2, 2003–2006 | `kod/analiz.py veri tekrar` | `sonuc_tekrar.txt` |
| Table 3, diet; supplement users | `kod/analiz_h3.py` | `sonuc_h3.txt` |
| Table 3, glycaemia | `kod/analiz_h4.py` | `sonuc_h4.txt` |
| Table 3, oxidant load | `kod/analiz_h5.py` | `sonuc_h5.txt` |
| Nine artifact checks, Figure 1 | `kod/analiz_artefakt.py` | `sonuc_artefakt.txt`, `dilimler.csv` |
| Supplement dose | `kod/analiz_h6.py`, `kod/takviye_doz.py` | `sonuc_h6.txt` |
| Table 4, Figure 2 (registered) | `kod/analiz_nhanes3.py gercek` | `sonuc_nhanes3_gercek.txt`, `dilimler_nhanes3.csv` |
| S5 in the two later samples (post hoc) | `kod/esnek_yas_bmi.py` | `sonuc_esnek_yas_bmi.txt` |
| Comparison of the three samples (post hoc) | `kod/compare_three_samples.py` | `three_samples.txt` |
| Table 5 | `kod/analiz_saglik.py gercek` | `sonuc_saglik_gercek.txt` |
| Health by vitamin C group | `kod/analiz_saglik.py ornek` | `sonuc_saglik_ornek.txt` |
| Coefficients of the illness markers (post hoc) | `kod/saglik_katsayi.py` | `sonuc_saglik_katsayi.txt` |
| Second program for Table 5 | `kod/saglik_bagimsiz.py` | `sonuc_saglik_bagimsiz.txt` |
| Power of the NHANES III test | `kod/analiz_nhanes3.py sahte` (made-up urate) | `onkayit_nhanes3/simulation_output.txt` |

Two simulation runs are not part of `reproduce.py`: `kod/analiz_nhanes3.py sahte` and `kod/analiz_saglik.py sahte`. Both use made-up urate values to test the code.

## Turkish words in the outputs

| Turkish | English |
|---|---|
| keşif / tekrar | discovery (2017–2018) / replication (2003–2006) |
| birleşik | pooled or combined |
| düşük, orta, yüksek bölge | low, middle, high vitamin C region (below 0.4, 0.4 to 1.2, above 1.2 mg/dL) |
| eğim | slope |
| %95 GA | 95% confidence interval |
| fark | difference |
| küçülme | shrinkage of the low slope after adjustment, in % |
| etkileşim | interaction |
| takviye kullanan / kullanmayan | supplement user / non-user |
| meyve+suyu şekeri | sugar from fruit and juice |
| sigara içen | smoker |
| dilim | band of vitamin C |
| dayanıklı | robust |
| sağlıklı | healthy |
| hastane yatışı | hospital stay |
| örneklem | sample |
| ürik asit | uric acid (urate) |

## Notes

- **Registration.** Only the NHANES III test was registered publicly before the analysis. The other plans were local files; a reader cannot verify that they came first. The paper says the same.
- **One script was rewritten.** The code of the first run of the S5 check in the two later samples (11 December 2026) was not kept. `kod/esnek_yas_bmi.py` was written again on 15 December 2026 and gives the same output, digit for digit.
- **Comparison of the three samples.** The first version of this calculation used rounded slopes. `kod/compare_three_samples.py` fits the models again. The p-values in the paper (0.60 and 0.01) are the same in both.
- **Rounding.** Numbers in the paper were rounded from the unrounded estimates and not from the three-decimal output. When the last printed digit is 5, the two can differ by one unit.
- **Missing values coded as zero.** The SAS transport reader of pandas returns zero as about 5.4e-79. `oku()` in `kod/analiz.py` sets such values to 0.
- **Literature search.** The list in `literature/` has identifiers and titles only. The numbers of records reflect the databases on 11 December 2026 and will grow over time.

## Use of artificial intelligence

The hypotheses, plans, code, reports and translations in this package were produced by an AI assistant (Claude, Anthropic) working with the author. The author initiated the project and gave the go-ahead for the analyses, usually from a short summary and not from the full plan. Details are in the Declarations of the paper.

## Licence

Code: MIT. Plans, reports, outputs and figures: CC BY 4.0. See `LICENSE`. The NHANES data are public and are not included here.
