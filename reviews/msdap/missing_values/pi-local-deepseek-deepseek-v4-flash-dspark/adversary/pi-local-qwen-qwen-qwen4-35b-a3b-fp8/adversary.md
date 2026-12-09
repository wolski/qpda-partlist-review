---
title: "msdap — Missing values: adversary review"
author: "wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: "2026-12-08"
qpda:
  schema: 1
  kind: adversary
  tool: msdap
  part: missing_values
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: MIS-STD-CHECKS
      outcome: "confirmed"
      reason: "All four cited ranges show the claimed checks: all-NA row error and non-finite-to-NA coercion, NA-or-finite dataset validation, and finite-only intensities in the DEA path. See 1."
    - criterion: MIS-STD-OPTIONS
      outcome: "confirmed"
      reason: "Independent search of R/, man/ and docs finds no error / ignore-with-warning / impute option for missing values; the only imputation code is the QC-internal missForest step. See 2."
    - criterion: MIS-UNB-LABELS
      outcome: "confirmed"
      reason: "The analysis matrix is not imputed; the only imputation (missForest in plot_variance_explained()) uses no group labels and feeds only a QC variance-partition analysis, not a DEA test. See 3."
    - criterion: MIS-PRV-MARK
      outcome: "confirmed"
      reason: "No imputed analysis matrix is written to output; the custom-normalisation imputation side effect is a defect, correctly listed in the report's Defects noticed rather than driving the verdict. See 4."
    - criterion: MIS-STD-TEST
      outcome: "confirmed"
      reason: "My own grep across tests/ finds no reference to imputation, limpa, missForest or plot_variance_explained; the normalisation test is fully commented out. See 5."
  feature_checks:
    - label: kNN or random-forest imputation
      outcome: "confirmed"
      reason: "missForest::missForest() is called in plot_variance_explained() (random-forest imputation) and the man page documents the step; scope is QC-only, which the report notes. See 6."
    - label: model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout)
      outcome: "confirmed"
      reason: "de_limpa() runs limpa::dpc/dpcQuant/dpcDE on the NA-valued peptide matrix; dea.R documents limpa as probabilistic recovery of information from missing values. See 7."
    - label: detection-count (presence/absence) analysis
      outcome: "confirmed"
      reason: "differential_detect() is exported, implemented and documented in the differential_detection vignette; no existing missing_values row covers presence/absence count analysis. See 8."
  not_run:
    - "I did not run the tool, its tests, vignettes or examples; all checks were read-only inspection of the pinned clone."
    - "I did not verify the behaviour of third-party packages (missForest, limpa, vsn); only the MS-DAP wrapper code and its cited references were read."
    - "I did not independently audit whether filter_dataset()'s detection filters could be read as an 'ignore missing values' option under MIS-STD-OPTIONS; I followed the report's reading that filtering under-observed peptides is not a missing-value handling choice."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: msdap
> Part: missing_values
> Components, each to be cloned at the given version:
> - msdap: https://github.com/ftwkoopmans/msdap at 8af39053b3b0df82601ee63d75eda275b7cedf6a
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: msdap at 8af39053b3b0df82601ee63d75eda275b7cedf6a (git rev-parse HEAD confirmed)
- Session read: the session shows the reviewer cloned the repository, then read/grepped the qpda-review skill files and inspected `R/filter_peptides.R`, `R/util_normalization.R`, `R/normalize_vwmb.R`, `R/dataset.R`, `R/dea.R`, `R/stats_differential_abundance.R`, `R/stats_differential_detect.R`, `R/plot_variance_explained.R`, `R/util_expressionset.R`, `R/quickstart.R`, `README.Rmd`/`README.md`, `doc/differential_detection.Rmd`, `doc/intro.Rmd`, `doc/userguide.Rmd`, `doc/custom_norm_dea.Rmd`, several man pages (`dea_algorithms.Rd`, `de_limpa.Rd`, `plot_variance_explained.Rd`, `differential_detect.Rd`, `analysis_quickstart.Rd`), `NAMESPACE`, and the test files `test_normalization.R`, `test_dea_reproducibility.R` and `tests/prepare_test_datasets.R`; every file cited in the report was opened by the reviewer; nothing of the tool was installed or executed
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

All five verdict checks are confirmed and all three checked features (two found, one new) are confirmed; no false claims and no disputes were found. Every cited evidence range at the pinned commit shows the code the report describes, and my independent searches for a missing-value handling option and for imputation tests found nothing that refutes the report.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| MIS-STD-CHECKS | ✓ | confirmed | Cited ranges show all-NA row errors, non-finite-to-NA coercion, NA-or-finite dataset validation and finite-only DEA input. See 1. |
| MIS-STD-OPTIONS | ✗ | confirmed | No error / ignore / impute option exists anywhere in R/, man/ or the docs; only QC-internal imputation. See 2. |
| MIS-UNB-LABELS | not claimed | confirmed | The analysis matrix is not imputed; the sole imputation is group-label-free and QC-only. See 3. |
| MIS-PRV-MARK | not claimed | confirmed | No imputed values reach an output matrix in the documented design; the normalisation side effect is a listed defect, not a verdict basis. See 4. |
| MIS-STD-TEST | not claimed | confirmed | Independent grep of tests/ finds no imputation, limpa or edge-case tests; the normalisation test is commented out. See 5. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| kNN or random-forest imputation | confirmed | missForest() call in plot_variance_explained() plus man-page documentation; QC scope noted by the report. See 6. |
| model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout) | confirmed | de_limpa() on the NA-valued matrix; limpa documented as probabilistic recovery from missing values. See 7. |
| detection-count (presence/absence) analysis | confirmed | differential_detect() is exported, implemented and vignette-documented; no existing row covers it. See 8. |

# Details

## 1. MIS-STD-CHECKS: the cited checks exist at the pinned commit

I opened every cited range. `util_normalization.R#L61-L65` errors when a row is all-NA and coerces all non-finite values to NA (L65 `x_as_log2[!is.finite(x_as_log2)] = NA`). `normalize_vwmb.R#L63-L66` coerces non-finite to NA and uses `median(..., na.rm = T)`. `dataset.R#L135-L146` requires every intensity/rt column to be "numeric type and either NA or finite (eg; no Inf or -Inf)". `dea.R#L212-L214` filters the peptide table with `is.finite(intensity)` before building the ExpressionSet, and `stats_differential_abundance.R#L279` documents the resulting matrix as "missing values are NA". The verdict ✓ stands.

- [util_normalization.R#L61-L65](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L61-L65)
- [dataset.R#L135-L146](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dataset.R#L135-L146)
- [dea.R#L212-L214](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L212-L214)

## 2. MIS-STD-OPTIONS: no missing-value handling option exists

I independently grepped `R/`, `man/` and the docs for imputation parameters, `min_value`-style impute options and error/ignore/warning messages about missing data. The only hits were plotting `na.rm` arguments and `msdap.dea.minvalue` (a minimum-data-points threshold, not an imputation option). `filter_dataset()`'s parameters (filter_peptides.R#L199-L231) are detection/quantification filters, not an error/ignore/impute choice. The ✗ verdict stands.

- [filter_peptides.R#L199-L231](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L199-L231)
- [README.md#L272-L274](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/README.md#L272-L274)

## 3. MIS-UNB-LABELS: the only imputation is group-label-free and QC-internal

`plot_variance_explained.R#L117-L124` imputes the protein matrix with `missForest::missForest(protein_matrix)`; the call uses no group labels, and its result feeds the variancePartition QC analysis inside the same function, not a DEA test. Group/condition enters the documented path only through the DEA model matrix (`dea.R#L266-L267`). "not claimed" is the right verdict.

- [plot_variance_explained.R#L117-L124](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_variance_explained.R#L117-L124)

## 4. MIS-PRV-MARK: no imputed matrix in the documented output

The imputed `protein_matrix` is a local variable; the function's outputs are a plot and variance-explained information, not a value matrix. The custom-normalisation imputation path (filter_peptides.R#L808-L823, which the comment admits "allows normalization functions to impute" and expands the peptide table) can put unmarked values into `dataset$peptides`, but this is undocumented design drift, i.e. a defect; the report places it in Defects noticed, which is where it belongs, so the "not claimed" verdict is not disputed on defect grounds.

- [filter_peptides.R#L808-L823](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L808-L823)

## 5. MIS-STD-TEST: no imputation or edge-case tests

My own `grep -rni "imput\|missforest\|limpa\|plot_variance_explained" src/msdap/tests` returns nothing. `test_dea_reproducibility.R#L17-L29` asserts equality across repeated runs (protein_id, foldchange, qvalue), not missing-value correctness, and `test_normalization.R` is entirely commented out including its MCAR missing-data setup (L17-L18). "not claimed" stands.

- [test_dea_reproducibility.R#L17-L29](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_dea_reproducibility.R#L17-L29)
- [test_normalization.R#L1-L42](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_normalization.R#L1-L42)

## 6. Feature "kNN or random-forest imputation": exists, QC-scoped

`missForest::missForest()` at plot_variance_explained.R#L122-L123 is a random-forest imputation, and `man/plot_variance_explained.Rd#L28-L32` documents step 2 as "impute missing values using the missForest R package". The label matches the implementation; the QC-only scope (protein matrix for a variance-partition plot, not the analysis matrix) is what the report itself flags under the separate "matrix imputation" row as "unclear", so the "found" status here is fair.

- [man/plot_variance_explained.Rd#L28-L32](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/plot_variance_explained.Rd#L28-L32)

## 7. Feature "model-based handling without an imputed matrix": de_limpa confirmed

`de_limpa()` (stats_differential_abundance.R#L279-L284) runs `limpa::dpc`, `limpa::dpcQuant` and `limpa::dpcDE` directly on the NA-valued peptide matrix, selectable as `"limpa"` via `dea_algorithms()` (dea.R#L25-L26); dea.R#L22 documents limpa as "probabilistic recovery of information from missing values". The label fits: missingness is handled in the model with no imputed matrix.

- [stats_differential_abundance.R#L279-L284](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L279-L284)
- [dea.R#L22](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L22)

## 8. New feature "detection-count (presence/absence) analysis": confirmed, not a duplicate

`differential_detect()` (stats_differential_detect.R#L14-L81) is exported (NAMESPACE line 23) and documented in `doc/differential_detection.Rmd` (used at lines 110 and 162) and linked from README.md. None of the part's existing rows covers it: they are all imputation methods plus "model-based handling" exemplified by hurdle models and probabilistic dropout, i.e. modelling missingness within a test, whereas differential detection compares detection counts between groups as its own analysis. The label is neutral and the entry is confirmed.

- [stats_differential_detect.R#L14-L81](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_detect.R#L14-L81)
- [doc/differential_detection.Rmd#L22-L60](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/differential_detection.Rmd#L22-L60)

# Not run

- I did not run the tool, its tests, vignettes or examples; all checks were read-only inspection of the pinned clone.
- I did not verify the behaviour of third-party packages (missForest, limpa, vsn); only the MS-DAP wrapper code and its cited references were read.
- I did not independently audit whether filter_dataset()'s detection filters could be read as an "ignore missing values" option under MIS-STD-OPTIONS; I followed the report's reading that filtering under-observed peptides is not a missing-value handling choice.