# English translation of the analysis plans

The plans were written in Turkish. The originals are in `original_tr/` and in `SAGLIK_plan.md` (package root), unchanged. This file is a full translation, made on 15 December 2026 for readers of the paper. If the two differ, the Turkish original counts. The plan for NHANES III was written in English and is in `onkayit_nhanes3/PREREGISTRATION.md`; it is public at https://osf.io/r6q28.

Only the NHANES III plan was lodged in a public registry. The others were dated local files. Their dates are the author's statement and cannot be verified by a reader.

Units: vitamin C and urate in mg/dL. "Low", "middle" and "high region" mean serum vitamin C below 0.4, 0.4 to 1.2 and above 1.2 mg/dL. CI means 95% confidence interval.

---

## 1. Vitamin C and uric acid (`HIPOTEZ_onkayit.md`)

Written: 11 December 2026, before the NHANES data were downloaded and before any result was seen. This file will not be changed after the analysis. Anything added later goes into a separate file.

### Background

Two old gene losses occurred in human ancestors:
- The GULO gene broke about 60 million years ago, so we cannot make vitamin C.
- The uricase gene was switched off about 15 to 20 million years ago in our great ape ancestors, so blood uric acid is high and there is a risk of gout.

An old view (Proctor 1970, Ames 1981) is that uric acid may have risen as a blood antioxidant in place of the lost vitamin C.

What I already know, stated openly: clinical trials have shown that vitamin C supplements lower uric acid slightly. So the question "is there an inverse relation" is not new. The new part of this test is the **shape** of the relation: two different mechanisms predict two different shapes.

### Hypotheses

**H0 (no relation):** in the adjusted analysis there is no significant relation between serum vitamin C and serum uric acid.

**H1 (evolutionary compensation):** the body keeps uric acid high when vitamin C is low. Prediction: the inverse relation is concentrated in the **low vitamin C region** (below 0.4 mg/dL, that is, deficiency and borderline deficiency) and flattens above an adequate level.

**H2 (kidney effect):** vitamin C competes with the reabsorption of uric acid in the kidney and increases its excretion. This becomes marked when vitamin C passes the renal threshold and spills into urine. Prediction: the inverse relation is steepest in the **high vitamin C region** (above 1.2 mg/dL, about the renal threshold).

### Data

- Discovery: NHANES 2017–2018.
- Replication: NHANES 2003–2004 and 2005–2006 together. The discovery result is written down before these data are looked at.
- Included: age 20 or older, not pregnant, uric acid and vitamin C measured, all adjustment variables complete.

### Variables

- Outcome: serum uric acid (mg/dL).
- Exposure: serum vitamin C (mg/dL).
- Adjustments: age, sex, ethnicity, income-to-poverty ratio, body mass index, kidney function (eGFR, CKD-EPI 2021, without the race term), serum cotinine (log, a measure of smoking), alcohol (grams per day, day 1 dietary record).

### Analysis

1. Weighted linear regression (examination weights), standard errors robust to the strata and PSU clusters.
2. Overall model: uric acid ~ vitamin C + adjustments.
3. Shape model: piecewise linear model for vitamin C with knots at 0.4 and 1.2 mg/dL. The slopes of the three regions are reported separately: low (below 0.4), middle (0.4 to 1.2), high (above 1.2).
4. Sensitivity: repeated without people with eGFR below 60.

### Decision criteria (set in advance)

- If the CI of the overall slope includes zero: **H0 is accepted**; H1 and H2 are not supported.
- **H1 is supported:** the low slope is negative and its CI excludes zero, AND the low slope is clearly steeper than the middle and high slopes (difference test p < 0.05).
- **H2 is supported:** the high slope is negative and its CI excludes zero, AND the high slope is clearly steeper than the middle slope (difference test p < 0.05).
- If neither holds: "there is a relation, but its shape does not separate the two mechanisms".
- **Replication condition:** if the direction of a result supported in the discovery data is not the same in 2003–2006, the result counts as "inconsistent".

### Known limits

- Cross-sectional data: measured at the same time, does not prove cause and effect.
- Unmeasured confounders remain (people with healthy habits may have both high vitamin C and low uric acid).
- Diuretics and gout drugs were not adjusted for in this first test.
- The laboratory method may have changed between 2003–2006 and 2017–2018; the cycles are therefore analysed separately.

---

## 2. Discovery result and addendum for the replication (`SONUC_kesif.md`)

Written: 11 December 2026, before the 2003–2006 replication data were analysed. Raw output: `outputs/sonuc_kesif.txt`. The first plan was not changed.

### Sample

Of 9,254 participants, 3,844 were over 20, not pregnant and had all measurements. Weighted vitamin C distribution: 18.6% below 0.4 mg/dL, 56.9% between 0.4 and 1.2, 24.4% above 1.2.

### Findings (change in uric acid, mg/dL, per 1 mg/dL higher vitamin C)

| Model | Slope | 95% CI | p |
|---|---|---|---|
| Overall (linear) | +0.013 | −0.115 / +0.141 | 0.83 |
| Low region (< 0.4) | +0.602 | −0.296 / +1.499 | 0.17 |
| Middle region (0.4–1.2) | +0.090 | −0.172 / +0.351 | 0.48 |
| High region (> 1.2) | **−0.239** | −0.391 / −0.088 | **0.004** |
| Difference: high − middle | −0.329 | −0.638 / −0.020 | 0.039 |
| Difference: low − middle | +0.512 | −0.601 / +1.625 | 0.34 |

The picture was the same in people with normal kidney function (eGFR ≥ 60): overall +0.014; regions +0.45 / +0.09 / −0.22.

### Formal decision under the plan

- The CI of the overall slope includes zero. Under the first rule of the plan **the formal result is H0: no relation.** H1 and H2 do not count as supported by these data.
- **H1 (evolutionary compensation) also failed in direction.** The low slope had to be negative; it was positive (not significant).
- **H2 (kidney effect) met the shape criteria** (high region negative and significant, high − middle difference significant) but does not count as supported because of the first rule.

### Design error in the plan

The first rule (the overall linear slope must differ from zero) contradicted the shape hypotheses. If the effect exists only in the top 24%, a single linear slope across everyone can come out close to zero. This should have been seen before looking at the data. The rule is still not changed in retrospect. The right way is to write the pattern seen in the discovery data as a new hypothesis and test it in independent data.

Note on multiple comparisons: 3 slopes and 3 difference tests were run in the discovery data. The high slope (p = 0.004) passes the Bonferroni limit for 6 tests (0.0083); the high − middle difference (p = 0.039) does not.

### Addendum: H2′ (for the 2003–2006 replication data)

**Hypothesis H2′:** vitamin C lowers uric acid only above the renal threshold.

Model, adjustments, knots (0.4 and 1.2 mg/dL) and exclusion criteria are exactly those of the discovery analysis. The code does not change.

Decision criteria:
- **H2′ is confirmed:** the high slope is negative and its CI excludes zero, AND the high − middle difference is negative with p < 0.05.
- **Direction consistent, evidence weak:** the high slope is negative but its CI includes zero.
- **H2′ is rejected:** the high slope is zero or positive. The signal in the discovery data was most likely chance.
- **Extra check for H1:** if the low slope is not negative and significant in the replication data either, H1 is dropped for good.

---

## 3. H3: source of vitamin C (`HIPOTEZ_H3_onkayit.md`)

Written: 11 December 2026, before the detailed diet files (DR1IFF) and the supplement files were downloaded and before the literature was searched. Not changed later.

### Why this hypothesis

In the first test an inverted U was seen between serum vitamin C and uric acid in both datasets: in the very low region (< 0.4 mg/dL) uric acid **rises** with vitamin C; in the high region (> 1.2 mg/dL) it **falls**.

### Hypothesis H3

The two main sources of vitamin C carry different side loads:
- **Fruit and fruit juice** bring fructose together with vitamin C. Fructose raises uric acid. The positive slope in the low region comes from this side load.
- **Supplements** carry no fructose. The fall in the high region is the effect of vitamin C itself and is more marked in supplement users.

### Data

- NHANES 2003–2004, 2005–2006 and 2017–2018 together (weights divided by 3, cycle indicators in the model). The two sets (2017–18 and 2003–06) are also reported separately.
- Exclusions as in the first test. In addition, the day 1 dietary record must be reliable (DR1DRSTZ = 1).

### New variables

- **Fruit and juice sugar (g/day):** total sugar (DR1ISUGR) of the items whose food code starts with 6 in the day 1 food record (DR1IFF). In the USDA coding, 6 is the fruit group and includes juices.
- **Other sugar (g/day):** total sugar (DR1TSUGR) minus fruit and juice sugar.
- **Energy (kcal/day)** and **protein (g/day):** DR1TOT.
- **Supplement user:** used any dietary supplement in the past 30 days. From the DSQ1 files in 2003–2006 and from DSQTOT in 2017–2018. Secondary definition (2017–2018 only): vitamin C intake from supplements above 0.

### Models

- **M0:** the piecewise model of the first test (knots 0.4 and 1.2 mg/dL, same adjustments), refitted in the H3 sample.
- **M1:** M0 + fruit and juice sugar + other sugar + energy + protein.
- Variance: by the survey design, same method and code as the first test.

### Predictions

- **P0 (descriptive):** the share of supplement users is larger in the high region than in the low region.
- **P1 (precondition of the mechanism):** in the low region, serum vitamin C is positively related to fruit and juice sugar.
- **P2 (main prediction):** the low slope **shrinks by at least 50%** from M0 to M1, and its CI in M1 includes zero.
- **P3:** in M1, fruit and juice sugar is positively related to uric acid and the CI excludes zero.
- **P4 (supplement side):** in the high region, the vitamin C slope is more negative in supplement users than in non-users (interaction p < 0.05). If there are fewer than 200 non-users in this region, P4 is reported as "insufficient power".

### Decision criteria

- **The fruit side of H3 is supported:** P2 and P3 both hold, and the shrinkage has the same direction in both sets.
- **Partly supported:** shrinkage between 25% and 50%, or only one of P2 and P3 holds.
- **Rejected:** shrinkage below 25% or the slope grows, or the coefficient in P3 is zero or negative.
- **The supplement side** is judged separately by P4.

### Exploratory analysis (not a decision criterion)

Fruit sugar is split into juice (codes starting with 612 and 64) and whole fruit (the rest of group 6). The literature reports that juice raises uric acid more than whole fruit, but this split does not enter the decision on H3.

### Known limits

- A one-day food record measures usual diet poorly. This can make the effect of the adjustment look smaller than it is (it raises the chance that P2 fails).
- Fructose is not measured separately in the food record. Total sugar and fruit sugar are used as proxies.
- Cross-sectional data.

---

## 4. H4: blood sugar (`HIPOTEZ_H4_onkayit.md`)

Written: 11 December 2026, before the HbA1c files were downloaded. Not changed later.

### Why this hypothesis

In tests 1 and 2 the relation with uric acid was positive when serum vitamin C was very low (< 0.4 mg/dL). Diet (sugar, energy, protein) did not explain it (pooled slope +0.87, p = 0.0004).

### Hypothesis H4

Uncontrolled diabetes produces this pattern in two ways:
- When blood sugar passes the renal threshold, sugar spills into urine and the urinary excretion of uric acid rises. Uric acid is low in poorly controlled diabetes.
- High blood sugar lowers vitamin C in blood.

People with very high blood sugar therefore collect in the group with both low vitamin C and low uric acid.

Prior expectation (at the time of writing): low to medium. The share of people with uncontrolled diabetes in the low vitamin C group may not be large enough to explain the whole slope.

### Data

- NHANES 2003–2004, 2005–2006 and 2017–2018 together, with the exclusions of the first test. HbA1c must also be measured.
- HbA1c files: L10_C, GHB_D, GHB_J (variable LBXGH, %).
- The two sets (2017–18 and 2003–06) are also reported separately.

### Models

- **M0:** the piecewise model of the first test, refitted in the H4 sample.
- **M2a:** M0 + a piecewise term for HbA1c (knots at 5.7, 6.5 and 8.0%).
- **M2b:** M0 without people with HbA1c ≥ 6.5.

### Predictions

- **Q1 (precondition):** the share of people with HbA1c ≥ 6.5 is larger in the low vitamin C region than in the middle region.
- **Q2 (precondition):** in M2a, the relation between HbA1c above 8.0 and uric acid is negative (CI of the slope below zero).
- **Q3 (main prediction):** the low vitamin C slope shrinks by at least 50% from M0 to M2a.
- **Q4 (main prediction):** the low vitamin C slope shrinks by at least 50% from M0 to M2b.

### Decision criteria

- **H4 is supported:** Q3 and Q4 both hold in the pooled data, and the shrinkage has the same direction in both sets.
- **Partly supported:** shrinkage between 25% and 50%, or only one of Q3 and Q4 holds.
- **Rejected:** shrinkage below 25% in both models.
- If Q1 or Q2 fails, the mechanism proposed by H4 does not operate in these data. This is reported regardless of Q3 and Q4.

### Known limits

- HbA1c is the average of the last 2 to 3 months. Sugar in urine depends on the blood sugar of the moment.
- Diabetes drugs (especially the SGLT2 group, which causes sugar loss in urine and was in use in 2017–2018) also lower uric acid. Medication was not adjusted for in this test.
- Cross-sectional data.

---

## 5. H5: use of backup antioxidants (`HIPOTEZ_H5_onkayit.md`)

Written: 11 December 2026, before the CRP files were downloaded and before the interaction with smoking or CRP, or bilirubin, was looked at. Not changed later. Decision of the author (named in the original): a local plan, not public.

### Why this hypothesis

The positive slope with uric acid when vitamin C is very low (< 0.4 mg/dL) remains after adjustment for diet (H3) and blood sugar (H4) (pooled +0.87).

### Basis (verified)

Frei, Stocker and Ames (PNAS 1988, 85:9748–9752): when blood plasma is exposed to oxidant radicals at a constant rate, vitamin C (ascorbate) and thiol groups run out first. Then, in order, **bilirubin, uric acid** and vitamin E are consumed. Activated white blood cells first oxidise the vitamin C in plasma quickly and then consume part of the uric acid.

### Hypothesis H5

In people with a high oxidant load, vitamin C falls to very low levels. When vitamin C runs out, the backup antioxidants (bilirubin, uric acid) start to be consumed. Uric acid is therefore also low at the lowest end of vitamin C, and a positive slope appears. In the middle and high vitamin C regions this effect is absent because vitamin C has not run out.

### Data

- NHANES 2003–2004, 2005–2006 and 2017–2018 together, with the exclusions of the first test. The two sets (2017–18 and 2003–06) are also reported separately.
- **Smoker:** serum cotinine ≥ 10 ng/mL.
- **CRP:** L11_C and CRP_D (LBXCRP, mg/dL, multiplied by 10 to give mg/L), HSCRP_J (LBXHSCRP, mg/L). **High CRP:** ≥ 3 mg/L. The CRP analysis uses people with CRP measured.
- **Bilirubin:** total serum bilirubin (LBXSTB, mg/dL), from the biochemistry files.

### Models

- **Interaction model:** the piecewise model of the first test (knots 0.4 and 1.2 mg/dL, same adjustments, including log cotinine) + a group indicator (smoking or high CRP) + its products with the three vitamin C terms. The slope of each region is computed separately in the two groups.
- **Bilirubin model:** the same piecewise model with bilirubin as the outcome instead of uric acid.

### Predictions

- **R0 (descriptive precondition):** the shares of smokers and of people with high CRP are larger in the low vitamin C region than in the middle region.
- **R1 (main):** in the low region, the uric acid slope is more positive in smokers than in non-smokers (interaction > 0, p < 0.05).
- **R2 (main):** in the low region, the uric acid slope is more positive in people with high CRP than in those with low CRP (interaction > 0, p < 0.05).
- **R3 (specificity):** in the middle region, the smoking and CRP interactions are not significant (CI includes zero).
- **R4 (independent prediction):** in the bilirubin model the low slope is positive (CI above zero), because bilirubin is the antioxidant consumed right after vitamin C in Frei's order.

### Decision criteria

- **H5 is supported:** at least one of R1 and R2 holds, R4 holds, and the interaction has the same direction in both sets (point estimates positive).
- **Partly supported:** only R4 holds, or only R1 or R2 holds.
- **Rejected:** none of R1, R2 and R4 holds.
- If R3 fails (the interaction is also present in the middle region), the effect is not specific to depletion. The support is then reported as weakened.

### Known limits

- **Low power.** There are about 1,800 people in the low region. Interaction tests may be weak with this number. A non-significant interaction is not strong evidence against H5.
- Smoking can affect uric acid in other ways. The direction of the relation between smoking and uric acid is inconsistent in the literature.
- CRP was measured with a standard method in 2003–2006 and with a high-sensitivity method in 2017–2018. The threshold of 3 mg/L is within the measurable range of both.
- Bilirubin is strongly affected by the liver and by inherited conditions (such as Gilbert syndrome). This noise makes R4 harder to detect.
- Cross-sectional data.

---

## 6. Is the pattern at the low end an artifact? (`ARTEFAKT_onkayit.md`)

Written: 11 December 2026, before any of the checks below was run and before the session and fasting files were downloaded. Not changed later.

### Question

The positive slope with uric acid when vitamin C is very low (pooled +0.87, CI +0.41 / +1.32) stood up to four biological explanations. Before turning to biology, we test whether this slope is an artifact of measurement or analysis.

### Data and base model

The three NHANES cycles together (2003–2004, 2005–2006, 2017–2018), with the exclusions and the piecewise model of the first test (knots 0.4 and 1.2 mg/dL). The quantity measured is the low slope.

### Checks

**K1, extreme values**
- K1a: people with vitamin C < 0.1 mg/dL are removed (scurvy level, the most extreme group).
- K1b: the lowest and highest 1% of the weighted uric acid distribution are removed.

**K2, shape of the model**
- K2a: the lower knot is 0.3 instead of 0.4.
- K2b: the lower knot is 0.5 instead of 0.4.
- K2c: a restricted cubic spline replaces the piecewise model (5 knots, at the unweighted 5th, 27.5th, 50th, 72.5th and 95th percentiles of vitamin C). Measure: predicted uric acid at 0.1 mg/dL minus predicted uric acid at 0.4 mg/dL. If the pattern is real this difference is negative.

**K3, sample handling, place and time**
- K3a: stratum × PSU fixed effects are added. In NHANES each PSU is measured in one place and one period, so these terms absorb differences in place, period and processing batch.
- K3b: examination session (morning / afternoon / evening) and fasting time (hours) are added. Source: FASTQX files.

**K4, muscle mass and the kidney measure**
- K4a: serum creatinine (log) and arm circumference (a proxy for muscle mass, BMXARMC) replace eGFR.
- K4b: people with eGFR > 120 are removed. People whose kidney function looks artificially high because of low creatinine collect in this group.

### Decision criteria

For each check:
- **Robust:** the low slope is positive and its CI is above zero. For K2c, the difference is negative and its CI is below zero.
- **Weakened:** the slope stays positive but its CI includes zero, and the point estimate shrinks by at most 50% relative to the base model.
- **Removed:** the CI includes zero and the point estimate shrinks by more than 50% (for K2c, the difference approaches zero or becomes positive).

Overall:
- If no check "removed" the pattern: **the pattern is not an artifact**, and the search for a biological explanation continues (candidate H6: renal tubular leak).
- If one or more checks "removed" it: **the pattern is doubtful**. The check that removed it shows the type of artifact. The plan for a paper is suspended.

### Addition (outside the decision)

A figure shows adjusted mean uric acid by vitamin C band. Bands: < 0.1, 0.1–0.2, 0.2–0.3, 0.3–0.4, 0.4–0.6, 0.6–0.8, 0.8–1.0, 1.0–1.2, 1.2–1.4, 1.4–1.7, 1.7–2.0 and > 2.0 mg/dL.

---

## 7. H6: supplement dose (`HIPOTEZ_H6_onkayit.md`)

Written: 11 December 2026, before the relation between uric acid and supplement dose was looked at. Not changed later. (SHA-256 recorded before the analysis: `715713847067c0196a0b266e059dc83bc6771a09a9425238c6cfa64e2e8e9f5e`.)

### Why this hypothesis

The literature search found that SVCT1, the transporter that reabsorbs vitamin C from urine in the kidney, also carries uric acid. Vitamin C halves this transport at about 1.67 mg/dL (Toyoda and colleagues, 2023, laboratory and mouse data).

This could explain the upper arm of the inverted U (uric acid falling when vitamin C passes 1.2 mg/dL). In H3, however, the fall was seen only in supplement users. It was absent in non-users with high vitamin C (slope +0.11). If the model depended only on the concentration in blood, this difference should not exist.

### Hypothesis H6

A supplement produces peaks of vitamin C in blood and in the renal tubule in the hours after it is taken. During these peaks, vitamin C in the tubule blocks the uric acid transport of SVCT1 and more uric acid is excreted. Serum vitamin C measured in fasting blood does not show these peaks. The daily supplement dose is the best available indicator of their size.

**Prediction:** in supplement users, with serum vitamin C held fixed, uric acid falls as the daily supplement dose rises.

**Competing explanation (pure concentration model):** the whole effect passes through the average vitamin C level in blood. Then the dose has no additional effect once serum vitamin C is in the model.

The SVCT1 mechanism proposed for the lower arm of the inverted U (reabsorption capacity that differs between people) cannot be tested with these data. It would need genetic data, or uric acid and vitamin C measured in urine, which NHANES does not have.

### Data

- **Discovery:** NHANES 2017–2018.
- **Replication:** NHANES 2003–2004 + 2005–2006 (weights divided by 2, cycle indicator in the model).
- Exclusions as in the first test (`kod/analiz.py`, `hazirla`). In addition:
  - only people who took vitamin C from supplements in the past 30 days (dose > 0),
  - people whose dose cannot be computed are left out.

### Dose variable

Daily vitamin C dose from supplements (mg/day, average of the past 30 days). Computed in the same way in both datasets from product-level records (`kod/takviye_doz.py`):

    dose = sum over products[ (days used / 30) x (amount per day / serving size) x vitamin C per serving ]

- Product contents come from the NHANES supplement database (DSPI, DSII).
- **Validation of the method (done before this plan, without uric acid):** in 2017–2018 this computation agreed with the official NCHS variable DSQTVC within 2% for all 2,660 people.
- The official NCHS variable is not used directly, because it codes users of supplements without vitamin C as blank and not as 0.
- If the days, amount or unit cannot be resolved for one of a person's products that contain vitamin C, that person's dose is treated as missing.

### Seen before this plan (without uric acid)

- **Sample:** 1,287 users in the 2017–2018 analysis sample (dose missing for 104 people) and 2,939 users in 2003–2006 (dose missing for 157).
- **Dose distribution:** in 2017–2018, median 60 mg/day, 25th percentile 40, 75th percentile 206, 90th percentile 560 mg/day. In 2003–2006, median 75 mg/day, 90th percentile 655 mg/day.
- **Dose and serum vitamin C:** Spearman correlation among users 0.32 (2017–2018) and 0.32 (2003–2006).
- **Note:** the same datasets were used in H1 to H5. From H3 it is known that the slope of serum vitamin C in the high region (> 1.2) is negative in supplement users. The relation between dose and uric acid had not been looked at.

### Model

**Main model:** uric acid = log2(dose) + serum vitamin C (piecewise linear, knots 0.4 and 1.2 mg/dL) + the adjustments of the first test (age, sex, ethnicity, income ratio, BMI, eGFR, log cotinine, alcohol). Survey-weighted, design-based variance (same code as the first test).

**Main statistic:** the coefficient β of log2(dose): the change in uric acid (mg/dL) when the supplement dose doubles.

### Predictions

- **P0 (precondition, descriptive):** dose is positively related to serum vitamin C. Seen beforehand (r = 0.32).
- **P1 (main prediction):** β < 0 and its CI excludes zero.
- **P2 (dose steps, secondary):** dose categories ≤ 100, 100–500 and > 500 mg/day. Uric acid falls from category to category, and the difference between > 500 and ≤ 100 is negative.

### Decision criteria

- **H6 is supported:** P1 holds in both the discovery and the replication data.
- **Partly supported:** P1 holds in one dataset; in the other β is negative but its CI includes zero.
- **Rejected:** β is zero or positive in one of the two datasets, or the CI includes zero in both.

### Sensitivity analyses (reported, not decision criteria)

- **S1:** main model + total number of supplements (DSDCOUNT) + vitamin C from food (DR1TVC), to reduce confounding by "people who take many supplements and look after their health".
- **S2:** limited to eGFR ≥ 60.
- **S3:** a restricted cubic spline with 5 knots for serum vitamin C instead of the piecewise term (knots at the 5th, 27.5th, 50th, 72.5th and 95th percentiles among users).

### Power

With a rough calculation that assumes a standard deviation of uric acid of 1.2 to 1.4 mg/dL and a design effect of 1.5 to 2, the smallest effect detectable with 80% power is about −0.08 mg/dL per doubling in the discovery data and about −0.05 mg/dL in the replication data.

In clinical trials, 500 mg/day of vitamin C lowers uric acid by about 0.35 mg/dL. Starting from the dose of an average multivitamin (60 to 75 mg), this is about 3 doublings. Part of this effect passes through the serum level, which is held fixed in the model, so the expected β may be small. Power is limited in the discovery data and better in the replication data.

### Known limits

- Cross-sectional data. People who take high doses may differ in other ways. S1 reduces this only in part.
- The dose is a 30-day average. The time of day and the number of portions are not known.
- The dose estimate relies on the product label. The labelled amount may differ from the real content.

---

## 8. Illness and frailty (`SAGLIK_plan.md`)

Written: 14 December 2026, before the health variables were put into any model together with uric acid. This file and the code are not changed after the analysis. SHA-256 hashes of the plan and the code: `SAGLIK_plan.sha256`.

### Limit of this plan

This is a **robustness check, not a new confirmatory test.** The rise at the low end is already known in all three datasets (slopes +0.60 and +1.03; confirmed in NHANES III by the registered test). The plan was not registered on OSF; it was only sealed here with SHA-256. The paper will say so.

Looked at before the plan was written: the codes and missing values of the health variables and their distribution by vitamin C group (`outputs/sonuc_saglik_ornek.txt`). Uric acid was not read in that step. The code was tested with made-up uric acid (`outputs/sonuc_saglik_sahte.txt`). Known from earlier tests: one-day sugar, energy and protein (H3), HbA1c (H4) and CRP strata (H5) did not remove the rise. Arm circumference and creatinine were tried (K4a) and the rise remained.

### Question

A possible objection: people with low vitamin C are sicker, frailer and more poorly nourished, and this also lowers uric acid. If it is right, the rise at the low end should largely disappear when measures of illness and frailty enter the model, and it should not be seen in healthy people.

### Data

NHANES 2003–2006, 2017–2018 and NHANES III (1988–1994), with the sample rules of the earlier analyses. A person with any of the new variables missing is left out, and the old model is refitted in the same people. "Don't know" counts as missing.

### Models

The measure is the same in all: the slope of uric acid when vitamin C is below 0.4 mg/dL (piecewise linear, knots 0.4 and 1.2).

- **M0:** the old model (age, sex, ethnicity, income, BMI, eGFR, cotinine, alcohol).
- **M1 (primary):** M0 + serum albumin, log CRP, self-rated health (5 levels), hospital stay in the past year, diabetes, heart disease, stroke, cancer (except skin cancer only), chronic lung disease, liver disease (not asked in NHANES III), loss from the highest weight (5–10%, 10–20%, 20% or more).
- **M2:** M1 + energy, protein, total cholesterol, arm circumference.
- **R (healthy people only):** M0 in people whose health is good or better, with none of the diseases above, no hospital stay, albumin ≥ 3.5 g/dL, CRP ≤ 1 mg/dL, weight loss < 10% and eGFR ≥ 60.
- **M0i, M1i:** without users of diuretics, urate-lowering drugs or losartan. The medication file of NHANES III was not at hand, so people with a diagnosis of gout or on medication for hypertension are left out instead.
- **Decomposition:** albumin only; everything except albumin.

The results of the three datasets are combined with the inverse-variance weights of M0. The same weights are applied to the model being compared.

### Decision rule (combined low slope)

Shrinkage = 1 − M1 / M0.

| Decision | Condition | Effect on the paper |
|---|---|---|
| REMAINS | lower 95% limit of M1 > 0 and shrinkage < 50% | Added as a robustness check |
| PARTLY | only one of the conditions is met | Written as the main limitation |
| EXPLAINED | lower limit ≤ 0 and shrinkage ≥ 50% | The main message changes: the rise is most likely a trace of illness |

Secondary decision (R): if the lower limit is > 0, "also present in healthy people"; if not, and the slope is larger than half of M0, "same direction, not certain"; if neither, "not seen in healthy people".

The other models are for information and do not change the decision. All are reported whatever the result. The high end is also reported but does not enter the decision.

### Limits accepted in advance

- Only measured illness and frailty are tested; what was not measured remains.
- The disease questions are self-reported.
- Albumin reflects nutrition, inflammation and dilution of the blood. It may be an over-adjustment. This is a bias in favour of the objection.
