---
title: "prolfqua — Missing values: adversary review"
author: "unspecified adversary (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: prolfqua
  part: missing_values
  reviewed_report:
    harness: claude-code (version not recorded)
    model: claude-opus-5-5
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: MIS-STD-CHECKS
      outcome: "confirmed"
      reason: ".assert_model_input() raises classed errors for Inf/-Inf/NaN responses and NA keys, is called in the shared facade setup, NA is documented as a missing observation and the checks are tested. See 1."
    - criterion: MIS-STD-OPTIONS
      outcome: "confirmed"
      reason: "No option to error on missing responses exists; the authors declare G2.14a not applicable, so the ✗ verdict matches the code and the criterion. See 2."
    - criterion: MIS-UNB-LABELS
      outcome: "confirmed"
      reason: "Group labels enter LOD estimation and imputation and the tool accounts for it: observed-only df, borrowed variance, estimate_type/lod_weight_sum, documented caveats. See 3."
    - criterion: MIS-PRV-MARK
      outcome: "confirmed"
      reason: "impute_from_model() adds the per-cell imputed flag and imputation_route; contrasts carry estimate_type; prolfquapp keeps transformedData next to imputedData with per-feature counts. See 4."
    - criterion: MIS-STD-TEST
      outcome: "confirmed"
      reason: "The cited tests assert exact known values (group mean, 20+1+1), hand-computed LOD quantiles and the edge cases the report names. See 5."
  feature_checks:
    - label: matrix imputation
      outcome: "confirmed"
      reason: "impute_from_model() fills the matrix with predict() of per-feature fits and documents the imputed/imputation_route columns; the vignette documents it; prolfquapp ships imputedData. See 6."
    - label: left-censored imputation (e.g. down-shifted normal, minimum)
      outcome: "confirmed"
      reason: "The _impute path fills NAs at the LOD, clamps to the LOD, and MissingHelpers estimates the LOD from low-observation groups; the vignette describes values at the LOD. See 7."
    - label: missingness-mechanism-specific imputation, chosen per value or per protein
      outcome: "confirmed"
      reason: ".detection_probability() weights each missing cell by its censoring probability with a random-loss floor p0; the vignette documents detection/detection_p0_sample/tobit/posterior. See 8."
    - label: model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout)
      outcome: "confirmed"
      reason: "hurdle_nested combines an lm_impute intensity model with a binomial/Firth detection model in one fit; default lm/limma drop missing per fit; documented in ?prolfqua. See 9."
  not_run:
    - "No code, tests, vignettes or examples were executed (skill rule); all checks are source-traced."
    - "The report's defects (LOD wording in the vignette/glossary, the 'fitted' route label, the ContrastsLMImputeFacade doc string) were not adjudicated; adversary checks cover verdicts and features only."
    - "The report's two 'not found' features (kNN/random-forest; hierarchical/within-batch) were not exhaustively re-audited; a spot search for knn/kNN/randomForest/missForest in both R/ trees found no matches."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: prolfqua
> Part: missing_values
> Components, each to be cloned at the given version:
> - prolfqua: https://github.com/fgcz/prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038
> - prolfquapp: https://github.com/prolfqua/prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038, prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
- Session read: the session (Claude Code JSONL, 52 tool calls) shows the reviewer cloned both repos at the pinned SHAs and then only inspected: `nl`/`sed` ranges over `tidyMS_missingness_imputation.R`, `build_contrast_analysis.R`, `tidyMS_build_model.R` (ranges 25–330, 470–1145), `ContrastsFacadeBase.R`, `Contrasts.R`, `ContrastsHurdle.R`, `ContrastsLimpa.R`, `ContrastsChildToParentFacades.R`, `ContrastsFacades.R`, `tidyMS_null_split.R`, `prolfqua-package.R`, both vignettes, and the tests `test-missing-nonfinite.R`, `test-impute_from_model.R`, `test-lod_from_values.R`, `test-ImputeModel.R`, `test-lod-weight.R`; greps for `imput`, `G2.1x/G5.x` tags, `assert_model_input`, facade registry keys, `estimate_type`, `knn|randomForest|missForest`, `dpc`, and the prolfquapp files `R6_AppConfiguration.R`, `R6_DEAReportGenerator.R`, `Grp2Analysis_V2_R6.qmd`. The only write was `report.md`; nothing of the tool was installed or executed. Every evidence range the report cites was shown to the reviewer by one of these commands.
- Prompt check: passed — "passed: the session's first user message equals the rendered prompt"

# Headline

All 5 verdict checks confirmed and all 4 found-feature checks confirmed; no false claims and no disputed verdicts. Every cited evidence link was opened by the review session and shows what the report says at the pinned commit, and the session shows no execution or installation of the tool. The one report weakness found is stylistic, not factual: the ✗ on MIS-STD-OPTIONS rests on a missing "error" option the authors explicitly declare not applicable, which the report discloses.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| MIS-STD-CHECKS | ✓ | confirmed | Classed errors for non-finite responses and NA keys in `.assert_model_input()`, called by the shared facade setup; NA documented as a missing observation; tested. See 1. |
| MIS-STD-OPTIONS | ✗ | confirmed | Drop and imputation choices exist in the `method` argument, but nothing errors on missing values; G2.14a is declared not applicable in `srr-stats-standards.R` and in the assessment. See 2. |
| MIS-UNB-LABELS | ✓ | confirmed | Group labels enter LOD estimation and imputation; accounted for by observed-only df, borrowed variance, `estimate_type`/`lod_weight_sum`, and the documented caveat that the filled matrix is not for testing. See 3. |
| MIS-PRV-MARK | ✓ | confirmed | Per-cell `imputed` flag and `imputation_route` from `impute_from_model()`; `estimate_type` in contrasts; prolfquapp keeps `transformedData` next to `imputedData` with per-feature counts. See 4. |
| MIS-STD-TEST | ✓ | confirmed | Cited tests assert imputed cells against the group mean and an exact additive value 20+1+1, LOD against hand-computed quantiles, and the named edge cases. See 5. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| matrix imputation | confirmed | `impute_from_model()` exists, fills missing cells with model predictions and marks them; vignette documents it; prolfquapp ships the matrix as `imputedData`. See 6. |
| left-censored imputation (e.g. down-shifted normal, minimum) | confirmed | `_impute` methods fill at the LOD (clamped), estimated by `MissingHelpers` from low-observation groups; vignette documents the LOD and rescue. See 7. |
| missingness-mechanism-specific imputation, chosen per value or per protein | confirmed | `lod_weight` curve modes weight each missing cell by its censoring probability with a random-loss floor; vignette documents the mechanism. See 8. |
| model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout) | confirmed | `hurdle_nested` combines intensity and detection models in one fit; registry and package doc match the report. See 9. |

# Details

## 1. MIS-STD-CHECKS: missing and non-finite values are checked

`.assert_model_input()` (conditions.R L262–300) rejects zero-row input, raises `prolfqua_error_nonfinite_response` on Inf/-Inf/NaN responses naming the offending features, and `prolfqua_error_missing_key` on NA in file name, sample name, factor and hierarchy keys. The shared facade `.setup()` calls it before every fit (ContrastsFacadeBase.R L137). The package documentation (prolfqua-package.R L43–57) states NA is a missing observation and lists the error classes; `srr/standards-assessment.tsv` L38 records the stated limit that there is no option to ignore or remove non-finite values. `test-missing-nonfinite.R` L21–67 asserts each error class through `build_contrast_analysis`, direct model building and all three aggregators. All cited ranges show exactly what the report says.

## 2. MIS-STD-OPTIONS: no error option, correctly judged ✗

The `method` argument (build_contrast_analysis.R L24–43) is the documented missing-value control with drop (`lm`, `limma`, …), LOD imputation (`lm_impute`, `limma_impute`, `limma_voom_impute`, `rfit_impute`) and detection models (`firth`, `binomial_nested`, `hurdle_nested`); the impute parameters `lod`, `df_method`, `borrow_method`, `lod_weight` are documented at L54–77. No flag or method makes NA responses an error — the authors declare `@srrstatsNA {G2.14a}` in srr-stats-standards.R L26–27 ("an option to error on them is not meaningful"), matching the assessment row L34. prolfquapp exposes the model choice with default `lm_impute` (R6_AppConfiguration.R L31–35). Since the criterion lists "error" as a choice and it is absent, ✗ is the right verdict; the report discloses the G2.14a declaration rather than hiding it.

## 3. MIS-UNB-LABELS: group labels used and accounted for

`.lod_from_values()` groups by hierarchy and factor keys and collects values of groups observed at most half of their samples (tidyMS_missingness_imputation.R L96–118). In curve modes, `x` is the prediction of the observed-data fit at the cell (tidyMS_build_model.R L270–294), the group mean under `~ group_`. The rescue refit records `n_observed`, fills NAs at the LOD, clamps, takes `max(n_observed - p, 1)` residual df for `df_method = "observed"`, and borrows sigma/vcov (L1076–1130). Contrasts stamp `estimate_type` "lod_imputed"/"observed" and carry `lod_weight_sum` (Contrasts.R L256–278). The vignettes document the refit variance/df (LMImputeModels.Rmd L182–202) and the caveat that the filled matrix adds the model's group structure and carries no noise (ModelBasedImputation.Rmd L120–122). `null_split_check()` is a label-free calibration check (tidyMS_null_split.R L1–42). The criterion's "accounts for it in the test" is met by the flagged, down-weighted, borrowed-variance handling the criterion names as examples.

## 4. MIS-PRV-MARK: every value marked observed or imputed

`.fill_missing_response()` sets `rows$imputed <- missing & !is.na(rows[[response]])` and a per-feature `imputation_route` (tidyMS_build_model.R L750–771); `impute_from_model()` documents the `imputed`/`imputation_route` return columns and records the imputed features per route in the provenance (L644–646, L731–738). The refit model carries `imputed_rows` (L827–835). prolfquapp's `make_SummarizedExperiment()` keeps `transformedData` (with NA) and adds `imputedData` for `lm_impute` (R6_DEAReportGenerator.R L294–334), and `.imputed_assay()` builds the per-feature `n_observed`, `n_imputed`, `route` summary (L423–443); the vignette documents `estimate_type` (Grp2Analysis_V2_R6.qmd L413). All as claimed.

## 5. MIS-STD-TEST: known values and edge cases

`test-impute_from_model.R` L33–61 asserts a filled cell equals `mean(observed_a)` (the group mean); L63–83 builds a paired additive design from exact effects and asserts the filled cell equals `20 + 1 + 1`; L85–106 asserts a whole-group-missing feature gets finite `lod_refit` values. `test-lod_from_values.R` L13–52 checks each quantile tier against hand-computed values and NA for no observations. `test-lod-weight.R` covers P = 0 (L169–178), P = 1 against hand-computed group means (L180–199), complete data (L158) and observed-only df (L201–213). `test-ImputeModel.R` L88–124 checks the `lod_imputed` flag count and the plain path. `test-missing-nonfinite.R` L87–100 covers an all-NA protein for `lm` and `limma`. The report's summary matches the assertions.

## 6. matrix imputation: found, correctly located

`impute_from_model(model, lfqdata)` (tidyMS_build_model.R L658–741) completes data to every feature × sample and fills missing responses with `stats::predict()` of the feature's fit; the vignette section "Model-based imputation" (ModelBasedImputation.Rmd L54–68) documents it. The prolfquapp evidence link R6_DEAReportGenerator.R L423–443 is the `.imputed_assay()` builder cited in the Features table; the assay itself is added in `make_SummarizedExperiment()` (L331–334). The label matches what the code does.

## 7. left-censored imputation: found, correctly located

The rescue path fills NAs with the LOD and clamps every value to the LOD (tidyMS_build_model.R L1086–1090); `MissingHelpers$get_lod()` → `.lod_from_values()` estimates the LOD from the observed values of the groups at most half observed, falling back to 5% and 1% quantile tiers (tidyMS_missingness_imputation.R L96–119). LMImputeModels.Rmd L157–202 documents the LOD estimation and the rescue (values at the LOD, P = 1, observed values below the LOD raised). The `tobit` mode additionally enters missing values at a down-shifted normal mean below the detection threshold (build_contrast_analysis.R L69–71, vignette L212–218). The label "down-shifted normal, minimum" fits.

## 8. missingness-mechanism-specific imputation: found, correctly located

`.detection_probability()` (tidyMS_build_model.R L261–321) fits a logistic curve of missingness on intensity, estimates the random-loss rate p0 from the top quarter of values, and sets P = max(0, (π − p0)/(1 − p0)) per missing cell — the censoring-probability weighting the label describes — with per-sample variants and a probit "posterior" mode. LMImputeModels.Rmd L204–234 documents the curve, the random-loss floor and the censoring weight. Each cell is weighted by its own P, which satisfies "chosen per value".

## 9. model-based handling without an imputed matrix: found, correctly located

`ContrastsHurdleNestedFacade` (ContrastsHurdle.R L188–205) combines a `lm_impute` intensity model on median-polished protein data with a `binomial_firth_nested` detection model on peptide-level data in a single hurdle contrast, without producing a filled matrix. The registry (ContrastsFacades.R L834–856) lists `hurdle_nested`, `firth`, `binomial_nested`, `binomial_firth_nested` and the default `lm`/`limma` that drop missing responses per fit; prolfqua-package.R L43–57 documents exactly this division. The label matches.

# Not run

- No code, tests, vignettes or examples were executed (skill rule); every check is a source inspection at the pinned commits.
- The report's three defects (LOD wording in the ModelBasedImputation vignette and glossary, the `fitted`-route label, the `ContrastsLMImputeFacade` doc string) were not adjudicated: adversary checks cover verdicts and features only. (The cited vignette line L70 was seen to read "the LOD is the median of their mean intensities", consistent with the defect, but adjudicating it is out of scope.)
- The report's "not found" features (kNN or random-forest imputation; hierarchical or within-batch imputation) were not exhaustively re-audited across vignettes and docs; a targeted search for `knn|kNN|randomForest|missForest` in both `R/` trees returned no matches, consistent with the report.
- The report's claim that the reviewer's environment matched the prompt exactly relies on `input/prompt_check.txt`, which was taken as given.