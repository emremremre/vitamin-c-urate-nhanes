# Preregistration: confirmatory test of an inverted U-shaped association between serum vitamin C and serum urate in NHANES III (1988–1994)

Author: Emre Öktem, independent researcher, Bursa, Türkiye.
Document written on 11 December 2026 and last edited on 12 December 2026, before any analysis of urate in NHANES III. The registration date is the date this document was made public.

## 1. Background and purpose

In earlier analyses of US adults (NHANES 2017–2018 as the discovery set, NHANES 2003–2006 as the replication set), we modelled serum urate on serum vitamin C with a piecewise linear spline that had knots at 0.4 and 1.2 mg/dL. The plan for those analyses, including the knots, was written before the data were analysed, but it was not publicly registered. The association had an inverted U shape:

| Segment of serum vitamin C | NHANES 2017–2018 (n = 3,844) | NHANES 2003–2006 (n = 7,462) |
|---|---|---|
| Slope below 0.4 mg/dL | +0.60 mg/dL per mg/dL (95% CI −0.30 to +1.50) | +1.03 (+0.48 to +1.58) |
| Slope above 1.2 mg/dL | −0.24 (−0.39 to −0.09) | −0.27 (−0.38 to −0.16) |

The falling arm agrees with published trials and cohort studies. The rising arm at low vitamin C has not, to our knowledge, been reported before. It was not a prediction made in advance: it appeared while we tested a different hypothesis. It was also not statistically significant in the discovery set. The rising arm therefore needs an independent test, in data its authors have not seen, with the analysis fixed in advance. This document is that plan.

NHANES III (1988–1994) is suitable for the test. It measured serum vitamin C (HPLC with electrochemical detection) and serum urate in a separate national probability sample of the US population, collected 10 to 30 years before the samples used so far.

## 2. Hypotheses

- **H-rise (main, new claim).** In US adults, the adjusted slope of serum urate on serum vitamin C below 0.4 mg/dL is positive.
- **H-fall.** The adjusted slope above 1.2 mg/dL is negative.

Taken together, the two hypotheses describe the inverted U.

## 3. Data

NHANES III public-use files from the National Center for Health Statistics (Series 11, No. 1A and No. 2A). They were downloaded on 11 December 2026 from https://wwwn.cdc.gov/nchs/nhanes/nhanes3/datafiles.aspx.

| Quantity | File | Variable | Coding used |
|---|---|---|---|
| Serum vitamin C, mg/dL | lab.dat | VCP | 8888 = missing |
| Serum urate, mg/dL | lab.dat | UAP | 8888 = missing |
| Serum creatinine, mg/dL | lab.dat | CEP | 8888 = missing; calibrated as 0.960 × CEP − 0.184 (Selvin et al., Am J Kidney Dis 2007; equation given in the NHANES III laboratory file notes) |
| Age, years | lab.dat | HSAGEIR | top-coded at 90 |
| Sex | lab.dat | HSSEX | 1 male, 2 female |
| Race and ethnicity | lab.dat | DMARETHN | 1 non-Hispanic white (reference), 2 non-Hispanic black, 3 Mexican American, 4 other |
| Poverty income ratio | lab.dat | DMPPIR | 888888 = missing; used as recorded (maximum 11.9 in this sample), whereas the later NHANES cycles cap this ratio at 5 |
| Survey phase | lab.dat | SDPPHASE | 1 = 1988–1991, 2 = 1991–1994 |
| Design | lab.dat | WTPFEX6, SDPSTRA6, SDPPSU6 | MEC-examined weight, 49 strata, 98 PSUs |
| Serum cotinine, ng/mL | lab2.dat | COP | 88888 = missing; 0.035 is the file's lower floor |
| Body mass index | exam.dat | BMPBMI | 8888 = missing |
| Pregnancy | exam.dat | MAPF12R | 1 = pregnant (pregnancy test and self-report) |
| Alcohol, g/day (24-hour recall) | examdr.dat | DRPNALCO | 8888 = missing (recall not reliable or not complete) |
| Vitamin or mineral supplement in past month | adultx.dat | HAX1A | 1 yes, 2 no, 8 and 9 = missing |

Estimated glomerular filtration rate (eGFR) is computed with the CKD-EPI 2021 creatinine equation without race, from the calibrated creatinine.

## 4. What was done with these data before registration

- The file layouts were read and each variable's missing codes and range were checked against the codebooks. For urate, this meant counting missing values and confirming the range of 0.2 to 15.9 mg/dL.
- The sample flow was counted (section 5). The distribution of vitamin C and the weighted means of the covariates were summarized.
- The whole analysis program was run with **simulated** urate values, both with and without a planted inverted U, to check the code and to estimate power (section 9).
- In a separate exploratory scan of earlier NHANES cycles, the rising arm looked smaller when age and body mass index were modelled flexibly. We therefore re-ran the primary model in the earlier cycles with age and body mass index as splines (the S5 specification). The slope below 0.4 mg/dL changed from +0.60 to +0.60 in 2017–2018, and from +1.03 to +0.88 (95% CI +0.34 to +1.43) in 2003–2006. On this basis S5 was added to this plan. No NHANES III urate data were involved.
- Real urate values have not entered any model, plot, correlation or summary beyond the missing-value count and the range check. The author and the AI assistant know the results of the earlier NHANES cycles, but not of NHANES III.

## 5. Sample

The steps below are applied in this order, the same order as in the earlier analyses:

1. Age 20 years or older: 17,030 persons.
2. Not pregnant (MAPF12R ≠ 1): 16,742.
3. MEC examination weight greater than zero: 16,285.
4. Serum vitamin C and serum urate both measured: 14,861.
5. All covariates present (creatinine, body mass index, cotinine, alcohol, poverty income ratio): **12,920**.

The final sample is expected to be 12,920 adults. It will differ only if a coding error is found, and any such change will be reported.

In this sample, 3,664 persons have vitamin C below 0.4 mg/dL (25.8% weighted) and 1,546 have vitamin C above 1.2 mg/dL (14.0% weighted).

## 6. Primary analysis

- **Model.** Survey-weighted linear regression of serum urate (mg/dL) on serum vitamin C (mg/dL). Vitamin C enters as a piecewise linear spline with knots at 0.4 and 1.2 mg/dL: the terms are x, max(x − 0.4, 0) and max(x − 1.2, 0).
- **Covariates.**
  - age (linear)
  - sex
  - race and ethnicity (three indicators)
  - poverty income ratio
  - body mass index
  - eGFR
  - natural log of cotinine (values below 0.011 ng/mL set to 0.011)
  - alcohol in grams per day
  - survey phase
- **Weights and variance.** Weight WTPFEX6. Variance is estimated by Taylor linearization with strata SDPSTRA6 and PSUs SDPPSU6. Degrees of freedom are 98 PSUs − 49 strata = 49. Confidence intervals are two-sided 95% intervals from the t distribution with 49 degrees of freedom.
- **Quantities tested.**
  - The slope below 0.4 mg/dL, which is the coefficient of x.
  - The slope above 1.2 mg/dL, which is the sum of the three spline coefficients.

## 7. Decision rule

- **REPLICATED.** Both of the following hold:
  - the lower 95% limit of the slope below 0.4 mg/dL is above zero, and
  - the upper 95% limit of the slope above 1.2 mg/dL is below zero.
- **PARTLY REPLICATED.** Exactly one of these two conditions holds, and the point estimate of the other slope is in the predicted direction.
- **NOT REPLICATED.** Every other result.

The rising arm is the new claim, so it is also judged on its own. **The rising arm is replicated if, and only if, the lower 95% limit of the slope below 0.4 mg/dL is above zero.**

We checked how this rule behaves using simulated urate on the real NHANES III design and covariates (400 simulated data sets per scenario; output in `simulation_output.txt`).

| Simulated scenario | REPLICATED | PARTLY REPLICATED | NOT REPLICATED |
|---|---|---|---|
| No true effect of vitamin C | 0.3% | 3.7% | 96.0% |
| True slopes of +0.40 below 0.4 and −0.25 above 1.2 | 55.5% | 38.5% | 6.0% |
| True slopes of +0.60 below 0.4 and −0.25 above 1.2 | 77.5% | 21.5% | 1.0% |

## 8. Secondary and sensitivity analyses

These analyses describe the shape and its robustness. They do not change the decision in section 7.

- **S1.** The primary model restricted to eGFR ≥ 60 mL/min/1.73 m².
- **S2.** Restricted cubic spline with 5 knots, placed at the unweighted 5th, 27.5th, 50th, 72.5th and 95th percentiles of vitamin C in this sample. These are 0.08, 0.38, 0.69, 0.95 and 1.44 mg/dL. We report:
  - the contrast f(0.7) − f(0.2), expected to be above zero;
  - the contrast f(1.4) − f(0.7), expected to be below zero;
  - the vitamin C value at which the fitted curve peaks, expected to lie between 0.4 and 1.2 mg/dL.
- **S3.** Indicator model with vitamin C bands, all compared with the 0.4–0.6 mg/dL band. The band limits are 0.1, 0.2, 0.3, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4, 1.7 and 2.0 mg/dL. These are the same bands as in the figure of the manuscript, and the results will be plotted the same way.
- **S4.** The primary model in adults who reported no vitamin or mineral supplement in the past month (HAX1A = 2). The rising arm is expected to be present in this group as well.
- **S5.** The primary model with age and body mass index entered as restricted cubic splines instead of straight lines. Each spline has 4 knots, at the unweighted 5th, 35th, 65th and 95th percentiles. The slopes below 0.4 and above 1.2 mg/dL are reported. This analysis was added because a shape scan of other NHANES cycles suggested that linear adjustment for age and body mass index might inflate the rising arm (section 4).
- The difference between the slope below 0.4 and the slope from 0.4 to 1.2 mg/dL is also reported.

## 9. Power

Power was estimated by simulation, with 400 simulated data sets per scenario:

- The real NHANES III design and covariates were used, with normal noise for urate.
- The residual standard deviation was 1.10 mg/dL, taken from the primary model in the earlier cycles (1.13 and 1.06).
- Without clustering of urate within PSUs, the standard error of the slope below 0.4 mg/dL was 0.18. In NHANES 2003–2006, clustering made the real standard error about 11% larger than in the same simulation, so we expect a standard error near 0.20 here.

| True slope below 0.4 mg/dL | Power for the rising arm (two-sided α = 0.05) |
|---|---|
| +0.40 | 0.62 |
| +0.60 | 0.90 |
| +0.87 (pooled estimate of the earlier cycles) | 0.99 |

For the falling arm, power is 0.87 to 0.89 if the true slope is −0.25, and 0.46 if it is −0.15.

The earlier estimate of the rising arm was chosen after seeing the data, so the true slope may be smaller than estimated. A non-significant result would therefore not, by itself, show that the rising arm is absent. We will report the estimate and its confidence interval in every case.

## 10. Known limitations

- **Vitamin C method and era.** Vitamin C was measured by HPLC with electrochemical detection, the same principle as in 2003–2006, but in a different laboratory and period. Absolute concentrations may not be exactly comparable across surveys, so the knots may not correspond to exactly the same physiological levels.
- **Missing blocks.** The NHANES III laboratory notes report blocks of missing vitamin C values caused by a dilution error. We assume these blocks are unrelated to urate.
- **Higher prevalence of low vitamin C.** Low vitamin C was more common in 1988–1994 (25.8% weighted below 0.4 mg/dL) than in 2003–2006 and 2017–2018 (16% to 19%).
- **Design.** The data are cross-sectional, so a causal direction cannot be inferred from this test.

## 11. Deviations, reporting and code

- Any change made after registration will be reported as a deviation, with its reason.
- The result will be added to the manuscript and to the public repository whatever its direction.
- The analysis program (`code/analiz_nhanes3.py`) has a mode that runs the real analysis. That mode refuses to run unless the SHA-256 of this file matches the value registered with it (`PREREGISTRATION.sha256`).
- The SHA-256 values of the code files at registration are listed in `CODE_SHA256.txt`. The output of the simulation runs is in `simulation_output.txt`.

## 12. Use of artificial intelligence

The author initiated and directed the study. An AI assistant (Claude, Anthropic) proposed the hypotheses, wrote the analysis code, ran the simulations and drafted this document. The author approved the plan before registration and takes responsibility for it.
