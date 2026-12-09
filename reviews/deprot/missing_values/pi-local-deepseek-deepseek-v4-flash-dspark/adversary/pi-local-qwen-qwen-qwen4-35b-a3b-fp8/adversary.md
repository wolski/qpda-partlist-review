---
title: "DEprot — Missing values: adversary review"
author: "Wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: deprot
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
      reason: "No user-facing NaN/Inf handling option exists in any part entry point; tKNN/corkNN handle non-finite values only internally with rm.nan/rm.inf fixed to FALSE. See 1."
    - criterion: MIS-STD-OPTIONS
      outcome: "confirmed"
      reason: "Imputation exists but no function offers an error-on-missing or ignore-with-warning option; only the which.data choice is offered. See 2."
    - criterion: MIS-UNB-LABELS
      outcome: "confirmed"
      reason: "randomize.missing.values() is group-aware and limma treats the filled values as observed; a documentation note on variance compression is not accounting for it in the test. See 3."
    - criterion: MIS-PRV-MARK
      outcome: "confirmed"
      reason: "The DEprot class stores imputed.counts as a full matrix with one logical flag; the only per-cell map lives in the separate DEprot.missingness diagnostic object. See 4."
    - criterion: MIS-STD-TEST
      outcome: "confirmed"
      reason: "Imputation tests assert only completeness, dimensions and reproducibility; no ground-truth comparison and no all-missing row in the imputation fixtures. See 5."
  feature_checks:
    - label: matrix imputation
      outcome: "confirmed"
      reason: "impute.counts() implements nine methods at the pinned commit and the roxygen block documents them. See 6."
    - label: left-censored imputation (e.g. down-shifted normal, minimum)
      outcome: "confirmed"
      reason: "randomize.missing.values() fills group-level missing values with draws from the bottom tail.percentage% of the distribution. See 7."
    - label: kNN or random-forest imputation
      outcome: "confirmed"
      reason: "VIM::kNN and missForest::missForest branches exist in impute.counts(); the cited lines show kNN and the missForest call is a few lines above. See 8."
    - label: missingness-mechanism-specific imputation, chosen per value or per protein
      outcome: "confirmed"
      reason: "Per-cell MNAR/MCAR classification follows the double-imputation logic documented in the vignette. See 9."
    - label: model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout)
      outcome: "confirmed"
      reason: "run.diff.analyses.proDA() fits proDA on counts that still contain the censored missing values. See 10."
    - label: missingness-mechanism diagnostics (MNAR vs MCAR classification, LOD50 estimation)
      outcome: "confirmed"
      reason: "Exported missingness.diagnostic() returns imputation.map, dropout.model and LOD50 global stats; no existing part row covers a diagnostic. See 11."
    - label: imputation-method benchmarking by RMSE with masking
      outcome: "confirmed"
      reason: "Exported compare.imp.methods() masks measured values and scores imputations by RMSE; no existing part row covers it. See 12."
  not_run:
    - "The tool, its dependencies and its tests were not executed; all findings rest on reading the source, documentation and test files at the pinned commit."
    - "The R test suite's stochastic fixture make.counts() could not be executed to verify that no all-missing row arises for seed 7; the claim was assessed from the sampling code and the test assertions only."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: deprot
> Part: missing_values
> Components, each to be cloned at the given version:
> - DEprot: https://github.com/sebastian-gregoricchio/DEprot at aadef39325590ac0bb627adf658de331054ec857
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: DEprot at `aadef39325590ac0bb627adf658de331054ec857`
- Session read: the session shows a `git` clone of DEprot, then read-only inspection only — `ls`, `nl -ba`/`sed -n` over R/impute.counts.R, R/randomize.missing.values.R, R/missingness.diagnostic.R, R/run.diff.analyses.proDA.R, R/run.diff.analyses.limma.R, R/classes.and.methods.R, R/compare.imp.methods.R, vignettes/articles/DEprot.overview.vignette.Rmd, tests/testthat/test-impute.counts.R, tests/testthat/test-compare.imp.methods.R, tests/testthat/test-missingness-diagnostic.R, plus `grep` sweeps; the report was written with `write`/`edit`. Every evidence link cited in the report was opened by the session except vignette lines 410–412, which surface in two recorded `grep` sweeps over the vignette for "MNAR|MCAR|missing|double-imputation". Nothing of the tool was installed or executed; no prompt-injection text was found in the repository.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

All five verdicts (five ✗) are confirmed against the code at the pinned commit, and all seven found/new feature claims are confirmed with no false claims and no duplicates. The reviewer's source tracing holds up under re-verification: every cited range says what the report claims it says.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| MIS-STD-CHECKS | ✗ | confirmed | No user-facing NaN/Inf option in any entry point. See 1. |
| MIS-STD-OPTIONS | ✗ | confirmed | No per-function error/ignore-with-warning option; only imputation. See 2. |
| MIS-UNB-LABELS | ✗ | confirmed | Group-aware fill flows into limma unflagged; doc note is not accounting in the test. See 3. |
| MIS-PRV-MARK | ✗ | confirmed | No per-value observed/imputed mark in the imputed-counts output. See 4. |
| MIS-STD-TEST | ✗ | confirmed | Tests assert completeness/dimensions/reproducibility only, no all-missing fixture. See 5. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| matrix imputation | confirmed | Nine methods in impute.counts(). See 6. |
| left-censored imputation (e.g. down-shifted normal, minimum) | confirmed | Bottom-distribution random fills. See 7. |
| kNN or random-forest imputation | confirmed | VIM::kNN and missForest branches. See 8. |
| missingness-mechanism-specific imputation, chosen per value or per protein | confirmed | Per-cell MNAR/MCAR classification with double-imputation strategy. See 9. |
| model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout) | confirmed | proDA on un-imputed, censored counts. See 10. |
| missingness-mechanism diagnostics (MNAR vs MCAR classification, LOD50 estimation) — new | confirmed | Exported diagnostic returns map, dropout model, LOD50. See 11. |
| imputation-method benchmarking by RMSE with masking — new | confirmed | Exported masking/RMSE comparison function. See 12. |

# Details

## 1. MIS-STD-CHECKS: no undefined-value option

I re-verified each cited range. `impute.counts()` (L76–L132) checks the object class, the availability of the requested counts and the method name; the `missForest` branch counts known values per protein and stops below three (L546–L552). `randomize.missing.values()` checks the class, counts, `group.column`, and the `tail.percentage`/`percentage.missing` ranges (L49–L101). `run.diff.analyses.proDA()` converts NaN to NA (L293) and stops on imputed/randomized counts (L303–L307). The tKNN and corkNN branches call `imputeKNN(..., rm.na = TRUE, rm.nan = FALSE, rm.inf = FALSE)` at L674 and L753; the non-finite handling lives inside `imputeKNN` (L381–L389), not in a user option. A grep over the part's five files finds no user-facing parameter for `NaN`/`Inf`. G2.16 requires an option to handle undefined values; none is exposed, so the ✗ verdict holds.

- [impute.counts signature and checks](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L76-L132)
- [tKNN call with rm.nan/rm.inf = FALSE](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L674)
- [corkNN call with rm.nan/rm.inf = FALSE](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L753)

## 2. MIS-STD-OPTIONS: no error/ignore choice

The cited evidence matches: `missingness.diagnostic()` warns when randomized or imputed counts are used (L174–L177), `impute.counts()` only chooses which counts level to consume via `which.data` (L93–L112), and `run.diff.analyses.proDA()` warns when nothing is left to censor (L309–L312). I looked for a missed capability: no function in the part has an argument to error on, or ignore with a warning, missing values — the functions exist to replace them. G2.14a is not met, so the ✗ verdict holds.

- [missingness.diagnostic warning on already-filled counts](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/missingness.diagnostic.R#L174-L177)
- [proDA warning when nothing to censor](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L309-L312)

## 3. MIS-UNB-LABELS: group-aware fill is not accounted for in the test

`randomize.missing.values()` is indeed group-aware: it counts NAs per group and fills rows missing in at least `percentage.missing`% of a group's replicates with draws from the bottom `tail.percentage`% pool (L107–L131). The filled values land in `random.counts` and flow into the default differential route. `run.diff.analyses.limma()` has no flag, weight or uncertainty term for them; its documentation at L36–L37 only notes that imputation compresses variance and under-estimates `sd`/`sem`/`lfcSE`. I considered whether a documented note counts as "accounting for it in the test"; the criterion's examples (flagged, down-weighted, uncertainty propagated) are all treatment-side measures, and none is present, so the ✗ verdict holds. proDA does propagate uncertainty (L655–L660) but explicitly refuses imputed/randomized counts (L303–L307), so it does not cover the group-aware fill.

- [randomize.missing.values group-aware sampling](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/randomize.missing.values.R#L107-L131)
- [limma documentation of the variance compression](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.limma.R#L36-L37)

## 4. MIS-PRV-MARK: no per-value mark

The `DEprot` class slots (classes.and.methods.R L27–L45) are `raw.counts`, `norm.counts`, `random.counts`, `imputed.counts`, the logical flags `randomized`/`normalized`/`imputed`, method lists and boxplots — no per-cell indicator. `impute.counts()` updates the object with the full matrix at L838–L842. The only per-value matrix, `imputation.map` (L474–L477), is documented as the *strategy the double-imputation would apply* and lives in the `DEprot.missingness` object returned by the separate diagnostic; it is not attached to the imputed counts. The ✗ verdict holds.

- [DEprot class slots (no per-value mark)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/classes.and.methods.R#L27-L45)
- [impute.counts updates the object with a full matrix only](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L838-L842)
- [imputation.map slot description](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/classes.and.methods.R#L474-L477)

## 5. MIS-STD-TEST: no correctness or all-missing tests

Every `expect_*` in test-impute.counts.R is a class check, `expect_false(any(is.na(...)))`, a dimension/rownames check, a method-label `grepl`, an error check, or the seed-reproducibility equality at L135 — no assertion compares an imputed value with a known value (G5.4). test-compare.imp.methods.R asserts `expect_no_error` only (L8–L9). The all-missing edge case (G5.8c) appears only in test-missingness-diagnostic.R (`P4` → `all.missing`, L193–L199), not in the imputation tests; the shared fixture `make.counts` samples NAs from index `length(m) %/% 4` onwards "so that at least a few proteins stay complete" (helper-DEprot.R L49–L54). The ✗ verdict holds.

- [imputation tests check completeness, not correctness](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-impute.counts.R#L15-L25)
- [fixture keeps missing values away from the first rows](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/helper-DEprot.R#L49-L54)
- [compare.imp.methods test asserts no error only](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-compare.imp.methods.R#L8-L9)

## 6. matrix imputation: nine methods in impute.counts()

The signature at L53–L68 and the method check at L116–L119 accept missForest, KNN, kNN-VIM, tKNN, corkNN, SVD/svdImpute, LLS, BPCA, PPCA and RegImpute; each has a run branch (e.g. missForest at L542+, kNN at L614, tKNN at L670, corkNN at L749). The roxygen block (L1–L23) documents all of them, including the per-method parameters. The report's defect claim that `@description` (L3) still says "4 possible algorithms" is also true at the pinned commit. Confirmed.

- [impute.counts signature](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L53-L68)
- [method-name check listing nine methods](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L116-L119)

## 7. left-censored imputation: bottom-distribution fills

The cited range L107–L131 shows the group loop and the fill `counts.subset[prot.missing,][is.na(...)] <- sample(x = random.pool, ...)` where `random.pool` is the pool below the `tail.percentage`% quantile (L88–L95). The vignette range L392–L405 documents exactly this motivation (biologically missing proteins) and usage. The part-list label's examples ("down-shifted normal, minimum") do not match DEprot's implementation (random draws from the empirical bottom tail), but the label is the part's generic example list and the implementation is a left-censored fill. Confirmed.

- [group-wise bottom-tail sampling](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/randomize.missing.values.R#L107-L131)
- [vignette: randomization for biologically missing proteins](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L392-L405)

## 8. kNN or random-forest imputation

The cited range L614–L618 shows the `kNN`/`kNN-VIM` branch calling `VIM::kNN`; the missForest call `missForest::missForest(xmis = t(cnt), ...)` is at L580/L583, three sections above the cited range, so the cited lines alone show only half the claim — but the missForest branch is in the same function and the session opened L460–L620, which covers it. Vignette L378–L380 lists missForest and kNN among the nine methods. Confirmed.

- [kNN branch](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L614-L618)
- [missForest call](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L580)

## 9. missingness-mechanism-specific imputation

`.missingness.cell.classes()` (L491–L518) labels every cell `detected`/`MNAR`/`MCAR` using the same group-wise threshold rule as `randomize.missing.values()`, and the diagnostic's `@description` (L3–L9) states the double-imputation strategy: MNAR-like cells go to `randomize.missing.values`, MCAR to `impute.counts`. Vignette L410–L412 documents the same. The classification is per value (cell), driven by a per-protein group threshold, matching the label. Confirmed.

- [per-cell MNAR/MCAR classification](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/missingness.diagnostic.R#L491-L518)
- [vignette: missingness diagnostics section](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L410-L412)

## 10. model-based handling without an imputed matrix

The cited range L478–L488 shows the `proDA::proDA()` fit with retries; the surrounding code (L293–L312) confirms the model requires counts that still contain the missing values and reads them as left-censored observations. Vignette L1448–L1453 documents this as the imputation-free route with per-sample dropout curves and uncertainty propagated into `lfcSE`. This is a probabilistic-dropout handling of missing values without an imputed matrix. Confirmed.

- [proDA fit](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L478-L488)
- [vignette: dropout-aware analyses without imputation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L1448-L1453)

## 11. New feature: missingness-mechanism diagnostics

`missingness.diagnostic()` is exported (NAMESPACE L57) and the cited result construction (L449–L466) stores `imputation.map`, `dropout.model` and `global.stats` (documented at L484–L485 to include the estimated `LOD50`). The roxygen block L1–L48 describes the MNAR/MCAR discrimination and LOD50. The label is neutral and no existing part row covers a diagnostic function — the nearest row, "missingness-mechanism-specific imputation", covers the imputation itself, not the classification/benchmarking diagnostic. Not a duplicate. Confirmed.

- [result construction with imputation.map, dropout.model, global.stats](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/missingness.diagnostic.R#L449-L466)
- [roxygen description of the diagnostic](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/missingness.diagnostic.R#L1-L48)

## 12. New feature: RMSE benchmarking with masking

`compare.imp.methods()` is exported (NAMESPACE L24). The cited roxygen block (L1–L20) and the implementation build a test set by masking measured values and comparing imputations against them by RMSE, with MCAR or intensity-based (logistic dropout) masking (`masking`, `max.NA.per.row`, `max.NA.fraction`, `dropout.by` parameters, L11–L14). Vignette L511–L526 documents the mechanism. No existing part row covers imputation-method benchmarking. The label is neutral. Confirmed.

- [compare.imp.methods roxygen: RMSE over masked values](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/compare.imp.methods.R#L1-L20)
- [vignette: choice of the imputation method](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L511-L526)

# Not run

- The tool, its dependencies and its tests were not executed; all findings rest on reading the source, documentation and test files at the pinned commit.
- The R test suite's stochastic fixture `make.counts()` could not be executed to verify that no all-missing row arises for seed 7; the claim was assessed from the sampling code and the test assertions only.