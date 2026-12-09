---
title: "proteinbatcher — Missing values: AI-assisted part review"
author: "qpda-review (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: proteinbatcher
  part: missing_values
  components:
    - name: ProteinBatcher
      repository: https://github.com/bioc/ProteinBatcher
      version: ffbf19397bf870f036fd6920889c236a320c6e35
      commit: ffbf19397bf870f036fd6920889c236a320c6e35
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: MIS-STD-CHECKS
      verdict: "✗"
      reason: "NA is checked and na.rm=TRUE is used, but undefined values (Inf/-Inf) in the assay are not handled and no option is offered. See 1."
    - criterion: MIS-STD-OPTIONS
      verdict: "✗"
      reason: "Only imputation is offered; there is no option to error on missing data or to ignore it with a warning. See 2."
    - criterion: MIS-UNB-LABELS
      verdict: "✓"
      reason: "Imputation is condition-aware and the tool accounts for it via a per-cell imputation map, a row-level imputed flag and an LDV/LDV FDR exclusion. See 3."
    - criterion: MIS-PRV-MARK
      verdict: "✓"
      reason: "Each cell is marked observed or imputed in metadata(se)$imputation_map and rowData(se)$imputed. See 4."
    - criterion: MIS-STD-TEST
      verdict: "✗"
      reason: "Imputation is tested structurally and with a seed, but not against known imputed values, and no all-missing row/group edge case is tested. See 5."
  features:
    - label: matrix imputation
      status: "found"
      implementation: "impute_se() (also driven by run_proteomics_pipeline())"
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L249-L267"
      documentation: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/impute_se.Rd#L34-L51"
    - label: left-censored imputation (e.g. down-shifted normal, minimum)
      status: "found"
      implementation: "impute_se() step 2 (LDV draws), ldv_source = c(\"global\", \"per_condition\")"
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L62-L70"
      documentation: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/impute_se.Rd#L40-L47"
    - label: kNN or random-forest imputation
      status: "not found"
    - label: missingness-mechanism-specific imputation, chosen per value or per protein
      status: "found"
      implementation: "impute_se() two-step strategy driven by threshold (mean if NA proportion < threshold, LDV otherwise)"
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L38-L57"
      documentation: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/impute_se.Rd#L34-L50"
    - label: hierarchical or within-batch imputation
      status: "not found"
    - label: model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout)
      status: "not found"
  new_features: []
  defects:
    - summary: "README says block_effect=TRUE uses colData(se)$block, but the code uses block_var (default 'donor_id'), not a 'block' column."
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/README.md#L43"
  not_run:
    - "No code was installed or executed; tests were read, not run, by design."
    - "The numerical behaviour of impute_se() on a fully all-NA matrix or a fully all-NA group was not confirmed: no test exercises such an input and the code was not run."
    - "Whether the package builds/installs under Bioconductor at this commit was not checked (build/install not run)."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteinbatcher
> Part: missing_values
> Components, each to be cloned at the given version:
> - ProteinBatcher: https://github.com/bioc/ProteinBatcher at ffbf19397bf870f036fd6920889c236a320c6e35
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from "local plugin" (no repository URL known) at the version described in the skill file.

# Method

- Components cloned: ProteinBatcher at `ffbf19397bf870f036fd6920889c236a320c6e35` (git init + fetch --depth 1 + checkout --detach FETCH_HEAD; `git rev-parse HEAD` = `ffbf19397bf870f036fd6920889c236a320c6e35`).
- Commands run, verbatim, with their exit status:
  - `git init -q src/ProteinBatcher && git -C src/ProteinBatcher fetch -q --depth 1 https://github.com/bioc/ProteinBatcher ffbf19397bf870f036fd6920889c236a320c6e35 && git -C src/ProteinBatcher checkout -q --detach FETCH_HEAD && git -C src/ProteinBatcher rev-parse HEAD` — exit 0
  - `cd src/ProteinBatcher && ls -la && echo "---" && git log --oneline -1` — exit 0
  - `cd src/ProteinBatcher && cat DESCRIPTION && echo "=====README=====" && cat README.md && echo "=====NAMESPACE=====" && cat NAMESPACE` — exit 0
  - `cd src/ProteinBatcher && nl -ba R/Step1_Filter_Imputation.R` — exit 0
  - `cd src/ProteinBatcher && nl -ba R/Wrapper_Imputation_helpers.R` — exit 0
  - `cd src/ProteinBatcher && nl -ba R/Step6_Wrapper_Workflow.R` — exit 0
  - `cd src/ProteinBatcher && nl -ba R/Step2_DE_limma.R` — exit 0
  - `cd src/ProteinBatcher && nl -ba R/test_limma_helpers.R` — exit 0
  - `cd src/ProteinBatcher && nl -ba man/impute_se.Rd && echo "=====FILTER MAN=====" && nl -ba man/filter_se_missing.Rd` — exit 0
  - `cd src/ProteinBatcher && nl -ba vignettes/Vignette.Rmd` — exit 0
  - `cd src/ProteinBatcher && nl -ba tests/testthat/test-impute_se.R` — exit 0
  - `cd src/ProteinBatcher && nl -ba tests/testthat/test-filter_se_missing.R && echo "=====WRAPPER IMPUTATION HELPER TESTS=====" && nl -ba tests/testthat/test-wrapper_imputation_helpers.R` — exit 0
  - `cd src/ProteinBatcher && nl -ba tests/testthat/test-test_limma_customized.R` — exit 0
  - `cd src/ProteinBatcher && nl -ba tests/testthat/test-run_proteomics_pipeline.R && echo "=====NEWS=====" && nl -ba NEWS.md` — exit 0
  - `cd src/ProteinBatcher && grep -rn "is.na\|is.finite\|is.infinite\|is.nan\|na.rm" R/` — exit 0
  - `cd src/ProteinBatcher && grep -rn "imputed\|imputation_map" R/ man/ tests/` — exit 0
  - `cd src/ProteinBatcher && grep -rin "knn\|k-nearest\|random forest\|randomforest\|ranger\|missForest\|hurdle\|dropout\|probabilistic\|batch" R/` — exit 0
  - `cd src/ProteinBatcher && nl -ba README.md` — exit 0
  - `env | grep -i "PI_"` — exit 0
  - `pi --version` — exit 0
  - `date +%Y-%m-%d` — exit 0
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

ProteinBatcher handles missing values by **imputing** the protein-by-sample assay in a two-step, condition-aware strategy: within-condition mean imputation below a missingness threshold and left-censored (LDV) draws above it (`impute_se()`, orchestrated by `run_proteomics_pipeline()`). The imputation is group-aware and is accounted for downstream (per-cell imputation map, row-level `imputed` flag, and BH-FDR recomputed after excluding LDV/LDV features), but the missing-value handling is not user-selectable (only impute is offered) and the tests exercise structure and reproducibility rather than known imputed values or all-missing edge cases.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| MIS-STD-CHECKS | ✗ | NA is checked and `na.rm=TRUE` is used, but undefined values (Inf/-Inf) in the assay are not handled and no option is offered. See 1. |
| MIS-STD-OPTIONS | ✗ | Only imputation is offered; there is no option to error on missing data or to ignore it with a warning. See 2. |
| MIS-UNB-LABELS | ✓ | Imputation is condition-aware and the tool accounts for it via a per-cell imputation map, a row-level imputed flag and an LDV/LDV FDR exclusion. See 3. |
| MIS-PRV-MARK | ✓ | Each cell is marked observed or imputed in `metadata(se)$imputation_map` and `rowData(se)$imputed`. See 4. |
| MIS-STD-TEST | ✗ | Imputation is tested structurally and with a seed, but not against known imputed values, and no all-missing row/group edge case is tested. See 5. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| matrix imputation | found | [impute_se()](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L249-L267), [documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/impute_se.Rd#L34-L51) |
| left-censored imputation (e.g. down-shifted normal, minimum) | found | [impute_se() step 2](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L62-L70), [documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/impute_se.Rd#L40-L47) |
| kNN or random-forest imputation | not found | |
| missingness-mechanism-specific imputation, chosen per value or per protein | found | [impute_se() two-step strategy](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L38-L57), [documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/impute_se.Rd#L34-L50) |
| hierarchical or within-batch imputation | not found | |
| model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| (none) | |

# Details

## 1. MIS-STD-CHECKS: checks for missing and undefined values

The missing-value functions do check for missing (`NA`) data and never assume its absence. `impute_se()` validates the input (`is.numeric`, `condition` present, `is.numeric(X)`) and routes through helpers that all use `na.rm = TRUE` or `is.na()`: `rowMeans(is.na(sub))`, `rowMeans(sub, na.rm = TRUE)`, `min(X1, na.rm = TRUE)`, `apply(X, 1L, stats::sd, na.rm = TRUE)` and `which(is.na(X2), arr.ind = TRUE)`. `filter_se_missing()` likewise computes per-condition non-missing proportions with `rowMeans(!is.na(sub))` and excludes `NA`-condition samples with a message. These satisfy G2.13 (pre-processing checks for missing data) and G2.15 (never pass data with missing values to `na.rm = FALSE`-type routines).

The gap is G2.16 (options to handle undefined values, e.g. `NaN`, `Inf`, `-Inf`). `NaN` is caught because `is.na(NaN)` is `TRUE`, so it is treated as missing and imputed; but `Inf`/`-Inf` are not. There is no check on the assay for infinite values and no user option to ignore or remove them; only per-protein standard deviations are guarded with `is.finite()` (and a fallback SD). Since the criterion bundles G2.13/G2.15/G2.16 and G2.16 is not met, the verdict is ✗, naming the specific gap.

- [impute_se() validation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L249-L267)
- [.impute_validate_inputs()](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L4-L18)
- [na.rm=TRUE aggregations in imputation helpers](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L38-L70)
- [is.finite() fallback for per-protein SD](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L75-L84)
- [filter_se_missing() non-missing proportion and NA-condition handling](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L99-L164)

## 2. MIS-STD-OPTIONS: user choice of how to handle missing values

The tool offers exactly one way to handle missing values: imputation. `impute_se()` (and the pipeline) replaces `NA` entries with a within-condition mean or an LDV draw, and the user can tune the imputation strategy (`threshold`, `ldv_source`, `sd_fallback`, `lower_bound`). There is no option to error on missing data (G2.14a) and no option to ignore missing data with a warning/message (G2.14b); only G2.14c (replace with imputed values) is offered. The input validators do not accept a "how to handle NA" mode, so users cannot choose among error / ignore / impute.

- [impute_se() signature: only imputation parameters](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L249-L251)
- [run_proteomics_pipeline() forwards only threshold/ldv_source to impute_se()](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L292-L301)
- [impute_se man page documents only the impute strategy](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/impute_se.Rd#L16-L31)

## 3. MIS-UNB-LABELS: group-aware imputation is accounted for in the test

Imputation is condition-aware: it uses `colData(se)$condition` to compute within-condition means and per-condition LDV means, so group labels enter the imputation step. The tool accounts for this downstream. `impute_se()` records a per-cell `metadata(se)$imputation_map` (`"none"|"mean"|"ldv"`) and a row-level `rowData(se)$imputed` flag; `test_limma_customized()` then aggregates the map per condition and recomputes BH-adjusted p-values after excluding features imputed as LDV in both groups of a tested contrast (LDV/LDV), so those features are not spuriously significant. The LDV/LDV FDR behaviour is documented in the README, the man page and the `test_limma_customized()` docstring, and is asserted by a dedicated test.

- [condition-aware LDV means](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L62-L70)
- [per-cell imputation map written to metadata](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L108-L124)
- [per-condition imputation map aggregation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L34-L45)
- [LDV/LDV exclusion before BH-FDR recomputation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L100-L124)
- [documented imputation-aware FDR](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/README.md#L33-L36)
- [test asserting LDV/LDV features are not spuriously significant](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-test_limma_customized.R#L158-L216)

## 4. MIS-PRV-MARK: each value is marked observed or imputed

The primary output of the missing-values step is the imputed `SummarizedExperiment`. `impute_se()` stores a per-cell `metadata(se)$imputation_map` matrix (one entry per value: `"none"` for observed, `"mean"` or `"ldv"` for imputed) and a row-level `rowData(se)$imputed` logical flag. When samples with `NA` condition are dropped, `.impute_write_back()` expands the map back to the original columns, so every cell retains a mark. The tests assert that `imputation_map` exists, is a matrix whose values are in `c("none","mean","ldv")`, and that `rowData` has an `imputed` column.

- [per-cell imputation map + row-level imputed flag](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L108-L124)
- [map expansion when samples were dropped](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-wrapper_imputation_helpers.R#L391-L409)
- [test asserting map values and imputed flag](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-impute_se.R#L53-L60)
- [documentation of the map and flag](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/impute_se.Rd#L49-L51)

## 5. MIS-STD-TEST: imputation tested against known values and edge cases

`impute_se()` is tested for input validation and for the structure of its output (no `NA` remains, `imputation_map` recorded, `imputed` flag present), and the reproducibility test seeds the RNG before two calls. However, the main `impute_se()` test does not assert that any imputed value equals a known expected value (G5.4): it checks `expect_false(anyNA(X1))` and object structure, and the two seeded calls are not compared with `expect_equal`. Some helper-level checks do assert known values (`.impute_sd_protein` honours an explicit fallback, `.impute_ldv_fill` enforces a lower bound and records `"ldv"`), but these are internal helpers, not the documented entry point.

For edge cases (G5.8c: all-NA rows or all-NA groups), there is no test. The `impute_se()` test matrix has no fully all-NA row or fully all-NA group (rows 2 and 3 are all-NA only within one condition but observed in the other), and the pipeline test only asserts the output has no `NA` without exercising a degenerate input. Because G5.4 and G5.8c are only partly met, the verdict is ✗.

- [impute_se structural/reproducibility test (no known values asserted)](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-impute_se.R#L26-L61)
- [helper known-value checks (SD fallback, lower bound)](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-wrapper_imputation_helpers.R#L360-L389)
- [pipeline test asserts only no-NA after imputation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-run_proteomics_pipeline.R#L71-L81)

# Defects noticed

- The README states that `block_effect = TRUE` uses `limma::duplicateCorrelation()` with `colData(se)$block`, but the implementation uses the `block_var` parameter, defaulting to `"donor_id"`, and never references a `block` column. (This is outside the missing-values part, but is a documented-design contradiction in the repository.)
  [README](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/README.md#L43) vs [.tl_fit_limma() block_var default](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L79-L94)

# Not run

- No code was installed or executed; tests were read, not run, by design.
- The numerical behaviour of `impute_se()` on a fully all-NA matrix or a fully all-NA group was not confirmed: no test exercises such an input and the code was not run.
- Whether the package builds/installs under Bioconductor at this commit was not checked (build/install not run).
