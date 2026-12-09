---
title: "msdap — Missing values: AI-assisted part review"
author: "wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: "2026-12-08"
qpda:
  schema: 1
  kind: review
  tool: msdap
  part: missing_values
  components:
    - name: msdap
      repository: https://github.com/ftwkoopmans/msdap
      version: 8af39053b3b0df82601ee63d75eda275b7cedf6a
      commit: 8af39053b3b0df82601ee63d75eda275b7cedf6a
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: MIS-STD-CHECKS
      verdict: "✓"
      reason: "Normalisation and DEA entry points check for NA/NaN/Inf and never pass them to default na.rm=FALSE routines. See 1."
    - criterion: MIS-STD-OPTIONS
      verdict: "✗"
      reason: "The tool handles missing values by filtering them out and by NA-aware DEA models, but offers no user choice of error / ignore-with-warning / impute. See 2."
    - criterion: MIS-UNB-LABELS
      verdict: "not claimed"
      reason: "The analysis matrix is not imputed; the only imputation is a QC-internal missForest step that neither uses group labels nor feeds a test. See 3."
    - criterion: MIS-PRV-MARK
      verdict: "not claimed"
      reason: "No imputed values are written to an output matrix, so there is nothing to mark as observed or imputed. See 4."
    - criterion: MIS-STD-TEST
      verdict: "not claimed"
      reason: "There is no documented imputation feature to test, and the test suite contains no imputation or all-missing edge-case tests. See 5."
  features:
    - label: matrix imputation
      status: "unclear"
      implementation: "plot_variance_explained() (QC plot only)"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_variance_explained.R#L117-L124"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_variance_explained.R#L1-L10"
      note: "The only matrix imputation in the code is the QC-internal missForest imputation of the protein matrix inside plot_variance_explained(); it is not an imputation of the analysis matrix, and the README roadmap presents imputation approaches as a future feature (README.md#L274). Code only partly matches the row."
    - label: left-censored imputation (e.g. down-shifted normal, minimum)
      status: "not found"
    - label: kNN or random-forest imputation
      status: "found"
      implementation: "plot_variance_explained() — missForest::missForest() on the protein-level matrix"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_variance_explained.R#L117-L124"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/plot_variance_explained.Rd#L28-L32"
    - label: missingness-mechanism-specific imputation, chosen per value or per protein
      status: "not found"
    - label: hierarchical or within-batch imputation
      status: "not found"
    - label: model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout)
      status: "found"
      implementation: "de_limpa() (DEA algorithm 'limpa'), selectable via dea_algorithms(); other DEA models (eBayes, MSqRob) also take the NA-valued matrix"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L279-L284"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L22"
  new_features:
    - label: detection-count (presence/absence) analysis
      implementation: "differential_detect()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_detect.R#L14-L81"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/differential_detection.Rmd#L22-L60"
  defects:
    - summary: "The normalisation path allows imputation (a custom normalisation function may return values where NA were, expanding the peptide table and invalidating the cache), yet no documentation describes this imputation and imputed values are not marked as imputed, while the README roadmap presents imputation approaches as not yet implemented."
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L808-L823 ; https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/README.md#L272-L274"
  not_run:
    - "The tool was not installed and none of its code, tests, vignettes or examples were executed; all evidence is source-traced and tests were read only."
    - "I could not verify empirically whether the third-party packages used (vsn::justvsn, missForest, limpa::dpc/dpcQuant/dpcDE) impute or model missing values; I read only the MS-DAP wrapper code and the references it cites."
    - "I did not inspect the external limpa or vsn documentation beyond the references quoted in MS-DAP's own code and man pages."
    - "No tests for imputation, for limpa, or for plot_variance_explained exist in the repository; I could not confirm any edge-case behaviour (all-missing rows/groups) from tests."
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

# Skill

qpda-review, from https://github.com/wolski/qpda-partlist-review at 2c63b1af1b4dad75cfd023c2ca8f2d67ddba5f95.

# Method

- Components cloned: msdap at 8af39053b3b0df82601ee63d75eda275b7cedf6a (git rev-parse HEAD confirmed).
- Commands run, verbatim, with their exit status:
  - `git init -q src/msdap && git -C src/msdap fetch -q --depth 1 https://github.com/ftwkoopmans/msdap 8af39053b3b0df82601ee63d75eda275b7cedf6a && git -C src/msdap checkout -q --detach FETCH_HEAD` (exit 0)
  - `git -C src/msdap rev-parse HEAD` (exit 0) → `8af39053b3b0df82601ee63d75eda275b7cedf6a`
  - Read-only inspection: `ls`, `find`, `grep`, `rg`, `nl -ba`, `sed -n`, `env`, `date`.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

MS-DAP does not offer a dedicated missing-value imputation step; imputation approaches are listed on the README roadmap as future work. Missing values are handled instead by peptide filtering and, for the remaining data, by NA-aware differential-expression models — notably the `limpa` DEA algorithm, which models missing values probabilistically. The single actual imputation in the codebase is a QC-internal random-forest (missForest) imputation inside `plot_variance_explained()`. Accordingly, the criteria split into: checks for missing/undefined values are met, the user-facing "error / ignore / impute" choice is absent, and the imputation-specific criteria are not claimed.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| MIS-STD-CHECKS | ✓ | Normalisation and DEA entry points detect NA/NaN/Inf and never pass them to default na.rm=FALSE routines. See 1. |
| MIS-STD-OPTIONS | ✗ | The tool removes under-observed peptides and handles the rest within DEA models, but offers no error / ignore-with-warning / impute choice. See 2. |
| MIS-UNB-LABELS | not claimed | The analysis matrix is not imputed; the only imputation is a QC-internal missForest step that uses no group labels and feeds no test. See 3. |
| MIS-PRV-MARK | not claimed | No imputed values reach an output matrix, so there is nothing to mark as observed or imputed. See 4. |
| MIS-STD-TEST | not claimed | There is no documented imputation feature and no imputation / all-missing edge-case test in the suite. See 5. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| matrix imputation | unclear | `plot_variance_explained()` (QC-only; see note) — [code](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_variance_explained.R#L117-L124), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_variance_explained.R#L1-L10) |
| left-censored imputation (e.g. down-shifted normal, minimum) | not found | |
| kNN or random-forest imputation | found | `plot_variance_explained()` — [code](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_variance_explained.R#L117-L124), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/plot_variance_explained.Rd#L28-L32) |
| missingness-mechanism-specific imputation, chosen per value or per protein | not found | |
| hierarchical or within-batch imputation | not found | |
| model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout) | found | `de_limpa()` (limpa) — [code](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L279-L284), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L22) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| detection-count (presence/absence) analysis | [`differential_detect()`](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_detect.R#L14-L81) — [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/differential_detection.Rmd#L22-L60) |

# Details

## 1. MIS-STD-CHECKS: functions check for missing and undefined values

The missing-value-relevant entry points (filtering, normalisation, DEA) detect non-finite values and never assume their absence. `normalize_matrix()` errors when a row is all-NA and coerces any non-finite value to `NA` before normalising, so algorithms never receive `NaN`/`Inf`; the median/mean-based routines it and `normalize_vwmb()` call are used with `na.rm=TRUE`. The dataset integrity check validates that every intensity column is either `NA` or finite, rejecting `Inf`/`-Inf`. The DEA input path explicitly keeps only finite intensities and builds a wide matrix where missing peptide-sample pairs become `NA`, which the models then handle.

- [`normalize_matrix()` error on all-NA rows and coerce non-finite to NA](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L61-L65)
- [`normalize_vwmb()` coerces non-finite to NA](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/normalize_vwmb.R#L63-L66)
- [`check_valid_tibble_peptides()` requires intensity columns to be NA-or-finite](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dataset.R#L135-L146)
- [`dea()` keeps only finite intensities when building the contrast ExpressionSet](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L212-L214)

## 2. MIS-STD-OPTIONS: no user choice of error / ignore / impute

The tool's documented handling of missing values is to filter them out (peptide detection/quantification filters) and to run DEA on the NA-valued matrix; there is no option for the user to choose error on missing data, ignore-with-warning, or impute. The only imputation that exists is the QC-internal missForest step in `plot_variance_explained()`, which is not exposed as a general missing-value handling option, and the README roadmap lists imputation approaches as future work.

- [`filter_dataset()` parameters for peptide filters (the missing-value handling is filtering)](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L199-L231)
- [`plot_variance_explained()` imputes internally for QC, not as a user missing-value option](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_variance_explained.R#L117-L124)
- [README roadmap: "implement various imputation approaches"](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/README.md#L272-L274)

## 3. MIS-UNB-LABELS: no analysis-matrix imputation that uses group labels

The analysis matrix is not imputed, so this criterion is not claimed. The only imputation in the codebase is the missForest imputation inside `plot_variance_explained()`, which imputes the protein matrix for the variancePartition QC analysis. It is not group-aware and its result does not feed a downstream test; group/condition labels enter this part only through the DEA models, which is expected for the model-based handling and is not an imputation.

- [`plot_variance_explained()` missForest imputation (not group-aware, QC only)](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_variance_explained.R#L117-L124)
- [group/condition enters DEA via the model matrix, not an imputation step](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L266-L267)

## 4. MIS-PRV-MARK: no imputed values in the output to mark

The tool does not write an imputed analysis matrix to its results; the missForest imputation in `plot_variance_explained()` is a temporary internal step whose output is a plot and a variance-explained table, not a value matrix, and its imputed values are not marked. The normalisation path can impute as a side effect (see Defects noticed), but even then the resulting values are not flagged as imputed in the output.

- [`plot_variance_explained()` uses the imputed matrix only internally, does not return it as output](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_variance_explained.R#L122-L124)
- [normalisation can impute without marking values (cache invalidation only)](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L808-L823)

## 5. MIS-STD-TEST: no imputation feature or edge-case tests

There is no documented imputation feature to test, and the test suite contains no imputation tests, no limpa tests and no all-missing row/group edge-case tests. The DEA reproducibility tests run on data that include missing values, but they assert reproducibility of existing outputs rather than correctness of missing-value handling.

- [DEA reproducibility test asserts equality across runs, not missing-value handling](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_dea_reproducibility.R#L17-L29)
- [normalisation test is entirely commented out, including its missing-data (MCAR) setup](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_normalization.R#L1-L42)
- [grep across tests finds no reference to imputation, limpa or plot_variance_explained](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_dea_reproducibility.R#L1-L34)

# Defects noticed

- The normalisation path can impute: a custom normalisation function may return numeric values where `NA` were, which expands the peptide table and invalidates the cache, yet no documentation describes this and the resulting values are not marked as imputed, while the README roadmap presents imputation approaches as not yet implemented. See [`filter_peptides.R#L808-L823`](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L808-L823) and [`README.md#L272-L274`](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/README.md#L272-L274).

# Not run

- The tool was not installed and none of its code, tests, vignettes or examples were executed; all evidence is source-traced and tests were read only.
- I could not verify empirically whether the third-party packages used (`vsn::justvsn`, `missForest`, `limpa::dpc`/`dpcQuant`/`dpcDE`) impute or model missing values; I read only the MS-DAP wrapper code and the references it cites.
- I did not inspect the external limpa or vsn documentation beyond the references quoted in MS-DAP's own code and man pages.
- No tests for imputation, for limpa, or for `plot_variance_explained` exist in the repository, so I could not confirm any edge-case behaviour (all-missing rows/groups) from tests.
