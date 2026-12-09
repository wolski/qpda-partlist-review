---
title: "proteinbatcher — Missing values: AI-assisted part review"
author: "qpda-review operator (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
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
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: MIS-STD-CHECKS
      verdict: "✗"
      reason: "Missing (NA/NaN) handling is thorough, but there is no check for or option about undefined values such as Inf/-Inf (G2.16 gap). See 1."
    - criterion: MIS-STD-OPTIONS
      verdict: "✗"
      reason: "Only imputation (G2.14c) is offered; the pipeline always imputes and no option errors on or ignores missing data with a warning (G2.14a, G2.14b). See 2."
    - criterion: MIS-UNB-LABELS
      verdict: "✓"
      reason: "Imputation is group-aware (condition labels used), and the tool accounts for it in the test by excluding LDV/LDV features from BH adjustment. See 3."
    - criterion: MIS-PRV-MARK
      verdict: "✓"
      reason: "Every cell is marked none/mean/ldv in metadata(se)$imputation_map, plus a row-level imputed flag. See 4."
    - criterion: MIS-STD-TEST
      verdict: "✗"
      reason: "Tests cover validation, seed reproducibility and helper edge branches, but no test asserts imputed values against known results and no all-missing row is asserted through impute_se(). See 5."
  features:
    - label: "matrix imputation"
      status: "found"
      implementation: "impute_se() (exported), called unconditionally by run_proteomics_pipeline()"
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L249-L268"
      documentation: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/impute_se.Rd#L34-L39"
    - label: "left-censored imputation (e.g. down-shifted normal, minimum)"
      status: "found"
      implementation: "impute_se() step 2: draws from rnorm(mean = LDV, sd = per-protein SD), LDV the global or per-condition minimum"
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L89-L103"
      documentation: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/impute_se.Rd#L34-L39"
    - label: "kNN or random-forest imputation"
      status: "not found"
    - label: "missingness-mechanism-specific imputation, chosen per value or per protein"
      status: "unclear"
      implementation: "impute_se() chooses mean vs LDV per protein per condition by the missingness proportion against threshold"
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L38-L57"
      documentation: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L169-L173"
      note: "The code selects the imputation method per protein-condition using the observed missingness proportion, but no missingness mechanism (e.g. MNAR/MAR/MCAR) is inferred or claimed anywhere in the documentation; the row's 'inferred missingness mechanism' is only partially matched."
    - label: "hierarchical or within-batch imputation"
      status: "not found"
    - label: "model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout)"
      status: "not found"
  new_features:
    - label: "FDR recomputation excluding left-censored (LDV/LDV) features"
      implementation: "test_limma_customized() recomputes BH-adjusted p-values after excluding features imputed as LDV in both groups of a contrast"
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L110-L124"
      documentation: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/README.md#L33-L36"
  defects:
    - summary: "impute_se() documentation and formal default list the choice \"per_condition\", but the validator's match.arg choices are \"global\"/\"per-condition\"; as read, passing the documented value would not match the validator's choices, and all tests, the vignette and the pipeline wrapper use \"per-condition\"."
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L190 and https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L4-L12"
  not_run:
    - "No code was installed or executed (per skill rules), so the match.arg behaviour for the value \"per_condition\" could not be confirmed at runtime; the defect is stated from reading the code."
    - "Precomputed binary example outputs in inst/extdata (xlsx, pdf, png) were not opened; they are not needed to judge the missing-values design."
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

qpda-review, from local plugin (`<repository>/skills/qpda-review`).

# Method

- Components cloned: ProteinBatcher at ffbf19397bf870f036fd6920889c236a320c6e35
- Commands run, verbatim, with their exit status:
  - `git init -q src/ProteinBatcher && git -C src/ProteinBatcher fetch -q --depth 1 https://github.com/bioc/ProteinBatcher ffbf19397bf870f036fd6920889c236a320c6e35 && git -C src/ProteinBatcher checkout -q --detach FETCH_HEAD && git -C src/ProteinBatcher rev-parse HEAD` — exit 0
  - `git -C src/ProteinBatcher rev-parse HEAD` — exit 0 (printed ffbf19397bf870f036fd6920889c236a320c6e35)
  - read-only inspection only: `ls`, `grep -n`, `nl -ba`, `sed -n`, `wc -l` — all exit 0
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

ProteinBatcher handles missing values by always imputing them: a missingness filter (`filter_se_missing()`) followed by a two-step, condition-aware imputation (`impute_se()`: within-condition mean below a missingness threshold, left-censored draws otherwise), with every cell recorded as `none`/`mean`/`ldv` and the differential-testing step excluding LDV/LDV features from BH adjustment. The provenance and unbiasedness design is genuinely good (per-cell marking, group-aware imputation accounted for in the test, a dedicated test for LDV/LDV features). The weaker points are the absence of any choice about whether to impute, no handling of undefined values such as `Inf`, and tests that check structure but never assert imputed values against known results.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| MIS-STD-CHECKS | ✗ | NA/NaN handling is thorough, but undefined values (`Inf`) are neither checked nor configurable. See 1. |
| MIS-STD-OPTIONS | ✗ | Only imputation is offered; no error-on-missing or ignore-with-warning option. See 2. |
| MIS-UNB-LABELS | ✓ | Group-aware imputation is accounted for in the test via LDV/LDV exclusion from BH. See 3. |
| MIS-PRV-MARK | ✓ | Every cell is marked observed (`none`) or imputed (`mean`/`ldv`) in the output object. See 4. |
| MIS-STD-TEST | ✗ | No correctness assertions on imputed values; all-missing rows not asserted through `impute_se()`. See 5. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| matrix imputation | found | [`impute_se()`](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L249-L268), [documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/impute_se.Rd#L34-L39) |
| left-censored imputation (e.g. down-shifted normal, minimum) | found | [`impute_se()` step 2 / `.impute_ldv_fill()`](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L89-L103), [documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/impute_se.Rd#L34-L39) |
| kNN or random-forest imputation | not found | |
| missingness-mechanism-specific imputation, chosen per value or per protein | unclear | `impute_se()` picks mean vs LDV per protein-condition by missingness proportion ([code](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L38-L57)), but no missingness mechanism is inferred or claimed in the docs ([docs](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L169-L173)) |
| hierarchical or within-batch imputation | not found | |
| model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| FDR recomputation excluding left-censored (LDV/LDV) features | [`test_limma_customized()`](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L110-L124) |

# Details

## 1. MIS-STD-CHECKS: missing values checked, undefined values not

The imputation and filtering functions are explicitly built around missing data and never assume non-missingness. `filter_se_missing()` validates its inputs, excludes samples with `NA` condition with a message, and computes per-condition observed proportions with `rowMeans(!is.na(sub))` ([Step1_Filter_Imputation.R#L99-L142](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L99-L142)). `impute_se()` validates the SE and threshold via `.impute_validate_inputs()` ([Wrapper_Imputation_helpers.R#L4-L18](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L4-L18)), drops `NA`-condition samples with a message ([Wrapper_Imputation_helpers.R#L23-L33](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L23-L33)), and every reduction over possibly-missing data uses `na.rm = TRUE` (`rowMeans(sub, na.rm = TRUE)` at [L46](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L46), `min(X1, na.rm = TRUE)` at [L63-L67](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L63-L67), `sd(..., na.rm = TRUE)` at [L76](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L76)), satisfying G2.13 and G2.15. `NaN` counts as missing under `is.na()`.

What is not met is G2.16: there is no check for, or option about, undefined values such as `Inf`/`-Inf`. The validators only test `is.numeric()` ([Wrapper_Imputation_helpers.R#L15-L16](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L15-L16)), so an `Inf` in the assay would pass as "observed" (it is not `NA`), enter the within-condition means and the global LDV minimum unfiltered, and neither documentation nor code offers an option to ignore or remove such values. Half of the criterion is met (missing values), so the verdict is ✗ with the specific G2.16 gap named.

## 2. MIS-STD-OPTIONS: imputation is mandatory, not chosen

G2.14 asks that users can choose how missing data are handled, minimally error, ignore-with-warning, or impute (G2.14a/b/c). ProteinBatcher offers only imputation (G2.14c): `impute_se()` imputes all remaining `NA`s and its tunable arguments (`threshold`, `ldv_source`, `sd_fallback`, `lower_bound`) only steer *which* imputation is used ([Step1_Filter_Imputation.R#L249-L251](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L249-L251)). In the workflow, `run_proteomics_pipeline()` unconditionally calls `filter_se_missing()` then `impute_se()` — there is no parameter to skip imputation, error on missing data, or pass them through with a warning ([Step6_Wrapper_Workflow.R#L291-L301](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L291-L301)). Downstream, `test_limma_customized()` hard-requires an imputation map and stops without one ([test_limma_helpers.R#L27-L28](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L27-L28)), so the imputed-matrix route is the only documented path. Users can therefore choose the imputation strategy but not whether missing values are imputed, errored on, or ignored; G2.14a and G2.14b are absent, so the verdict is ✗.

## 3. MIS-UNB-LABELS: group-aware imputation, accounted for in the test

Imputation in this tool uses group labels: the within-condition mean step computes means per condition ([Wrapper_Imputation_helpers.R#L38-L57](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L38-L57)) and `ldv_source = "per-condition"` takes the minimum per condition ([Wrapper_Imputation_helpers.R#L62-L70](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L62-L70)). The tool accounts for this in the test rather than leaving it silent: the per-cell `imputation_map` is aggregated per condition ([test_limma_helpers.R#L34-L45](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L34-L45)), and for each contrast the BH adjustment is recomputed after excluding features marked `ldv` in both groups of the contrast — those features receive `adj.P.Val = NA` ([test_limma_helpers.R#L110-L124](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L110-L124)). This is documented as a key feature in the README ([README.md#L33-L36](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/README.md#L33-L36)) and in the `test_limma_customized()` docs ([Step2_DE_limma.R#L11-L14](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L11-L14)), and is exercised by a dedicated test that plants an LDV/LDV feature and asserts its adjusted p-value is `NA` or ≥ 0.05 ([test-test_limma_customized.R#L158-L215](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-test_limma_customized.R#L158-L215)). Imputed status is also flagged in the volcano outputs ([Volcano_helpers.R#L33-L48](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Volcano_helpers.R#L33-L48)). This meets the criterion.

## 4. MIS-PRV-MARK: every value marked observed or imputed

`.impute_write_back()` stores a full matrix `imputation_map` in `metadata(se)` with one entry per cell — `"none"` (observed), `"mean"` or `"ldv"` (imputed) — expanded back to the original column set when `NA`-condition samples were dropped, and adds a row-level boolean `imputed` flag to `rowData(se)` ([Wrapper_Imputation_helpers.R#L108-L124](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L108-L124)). The tests assert the map exists, is a matrix with values in `{none, mean, ldv}`, and that the `imputed` column is present ([test-impute_se.R#L53-L60](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-impute_se.R#L53-L60), [test-run_proteomics_pipeline.R#L76-L81](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-run_proteomics_pipeline.R#L76-L81)), and the map is expanded correctly when samples were dropped ([test-wrapper_imputation_helpers.R#L391-L409](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-wrapper_imputation_helpers.R#L391-L409)). The exported CSV pair `<experiment>_Imputation_before.csv` / `_after.csv` additionally lets users compare the matrix before and after imputation ([Wrapper_Imputation_helpers.R#L253-L269](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L253-L269), [Vignette.Rmd#L293-L343](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L293-L343)). Every value in the returned imputed object is therefore marked observed or imputed, with the method named.

## 5. MIS-STD-TEST: structure and edge branches tested, correctness not

The imputation tests cover: input validation (bad threshold range, invalid `ldv_source`, missing `condition` column, non-numeric assay; [test-impute_se.R#L1-L26](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-impute_se.R#L1-L26)), no `NA`s after imputation, valid map values and seed reproducibility ([test-impute_se.R#L28-L61](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-impute_se.R#L28-L61)), and helper edge branches: `NA`-condition samples dropped with a message, degenerate per-protein SDs replaced by a robust fallback, `lower_bound` enforced, and map expansion on write-back ([test-wrapper_imputation_helpers.R#L347-L409](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-wrapper_imputation_helpers.R#L347-L409)).

What is missing for G5.4 and G5.8c: no test asserts that imputed values equal known results — e.g. that a mean-imputed cell equals the within-condition mean, or that an LDV cell was drawn from the documented `rnorm(LDV, sd_protein)` distribution — the `impute_se()` test only checks structural properties (`anyNA`, map membership, column presence). The fixture in [test-impute_se.R#L28-L36](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-impute_se.R#L28-L36) contains an all-missing group (row 2 within condition A) but no assertion targets those cells' imputation method or values, and no all-`NA` row is passed through `impute_se()` anywhere in the test suite. Half of the criterion (edge-branch and reproducibility testing) is met; correctness testing against known values and the all-missing-row edge case are not, so the verdict is ✗.

# Defects noticed

- `impute_se()`'s roxygen documentation and formal default list the choice `"per_condition"` ([Step1_Filter_Imputation.R#L190](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L190), [Step1_Filter_Imputation.R#L250](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L250), [man/impute_se.Rd#L11](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/impute_se.Rd#L11)), but the validator that performs `match.arg()` has choices `c("global", "per-condition")` ([Wrapper_Imputation_helpers.R#L4-L12](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L4-L12)); every test, the vignette and the pipeline wrapper use `"per-condition"` instead ([test-test_limma_customized.R#L42](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-test_limma_customized.R#L42), [Vignette.Rmd#L185-L186](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L185-L186), [Step6_Wrapper_Workflow.R#L277](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L277)). As read, passing the value documented for `impute_se()` would not match the validator's choices. This does not change any verdict; the documented design (choice between global and per-condition LDV) is otherwise clear and consistently implemented.

# Not run

- No code was installed or executed (per skill rules); in particular the `match.arg` behaviour for the value `"per_condition"` was not confirmed at runtime — the defect above is stated from reading the code.
- Precomputed binary example outputs in `inst/extdata` (`.xlsx`, `.pdf`, `.png`) were not opened; they are example artifacts and not needed to judge the missing-values design.
- The mzTab reader (`R/MzTab_reader.R`) and the input-conversion path were only skimmed for missing-value handling relevant to this part (zero intensities become `NA` in `make_se_customized()`); their full behaviour was not audited, as the part's criteria concern imputation handling.