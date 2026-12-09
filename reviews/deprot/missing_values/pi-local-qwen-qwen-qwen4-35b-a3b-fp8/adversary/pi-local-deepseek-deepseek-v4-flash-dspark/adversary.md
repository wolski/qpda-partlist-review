---
title: "deprot — Missing values: adversary review"
author: "qpda adversary reviewer (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: deprot
  part: missing_values
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: MIS-STD-CHECKS
      outcome: "confirmed"
      reason: "Import and imputation entry points do check missing/undefined values (NaN to NA, all-NA row removal, class/data/method preconditions, missForest >=3 observed guard); all key evidence links were opened and verified. See 1."
    - criterion: MIS-STD-OPTIONS
      outcome: "confirmed"
      reason: "No na.action-style error-on-missing or ignore-with-warning option exists in impute.counts or randomize.missing.values; only the impute route (G2.14c) is offered. See 2."
    - criterion: MIS-UNB-LABELS
      outcome: "confirmed"
      reason: "randomize.missing.values is group-aware but the imputed matrix is consumed by the differential functions as an ordinary complete matrix with no flagging/down-weighting/uncertainty propagation; imputation.map is only in the separate DEprot.missingness object. See 3."
    - criterion: MIS-PRV-MARK
      outcome: "confirmed"
      reason: "impute.counts writes @imputed.counts while leaving @norm.counts/@random.counts (with NAs) untouched, and missingness.diagnostic builds the per-value imputation.map; each value is thus traceable as observed or imputed. See 4."
    - criterion: MIS-STD-TEST
      outcome: "confirmed"
      reason: "test-impute.counts.R checks fill-all-NAs, seed reproducibility and error branches only; no known-value correctness test and no all-NA row/group edge test for the imputation functions. See 5."
  feature_checks:
    - label: matrix imputation
      outcome: "confirmed"
      reason: "impute.counts exists at the pinned commit and implements the 9 listed methods; the cited signature, branches and vignette documentation match. See 6."
    - label: left-censored imputation (e.g. down-shifted normal, minimum)
      outcome: "confirmed"
      reason: "randomize.missing.values samples from the bottom tail.percentage% of the distribution for group-missing proteins; signature, sampling loop and man page match. See 7."
    - label: kNN or random-forest imputation
      outcome: "confirmed"
      reason: "impute.counts exposes 'kNN' (VIM), 'tkNN', 'corkNN' and 'missForest' branches at the cited lines. See 8."
    - label: missingness-mechanism-specific imputation, chosen per value or per protein
      outcome: "confirmed"
      reason: "The double-imputation strategy is documented and implemented: .missingness.cell.classes classifies each cell (detected/MNAR/MCAR) and the imputation.map slot records it. See 9."
    - label: model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout)
      outcome: "confirmed"
      reason: "run.diff.analyses.proDA reads missing values as left-censored observations, requires non-imputed counts and propagates uncertainty; cited lines match. See 10."
    - label: missingness-mechanism diagnostics (MNAR/MCAR classification, dropout curve, LOD50)
      outcome: "confirmed"
      reason: "missingness.diagnostic computes MNAR/MCAR cell classes, a dropout model and LOD50, and is not covered by any existing missing_values row. See 11."
    - label: simulation-based imputation benchmarking (RMSE on masked known values)
      outcome: "confirmed"
      reason: "compare.imp.methods masks measured values (optionally along a dropout curve) and scores the methods by RMSE; not covered by an existing row. See 12."
  not_run:
    - "The tool, its tests and its dependencies were not installed or executed; all behaviour was read from source, per the ground rules. Whether the test files pass was not checked."
    - "Binary data fixtures (test.toolbox.rda, dpo.imputed.counts.rda, unimputed.counts.rda) were not inspected."
    - "The internal algorithms of the wrapped packages (missForest, VIM, pcaMethods, glmnet, the copied imputomics/DreamAI code) were not audited; only the delegation and the copied code as read."
    - "The qpda-partlist-review skill repository at commit 2c63b1af1b4dad75cfd023c2ca8f2d67ddba5f95 was not available locally; the report's skill-commit claim is taken from the session and not re-verified."
    - "The 'hierarchical or within-batch imputation' row is marked 'not found' in the report and, per the skill, 'not found' entries are not checked."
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

- Components cloned: DEprot at aadef39325590ac0bb627adf658de331054ec857 (`git rev-parse HEAD` returned the pinned SHA).
- Session read: the reviewer ran only read-only inspection (`git init/fetch/checkout`, `find`, `nl`, `grep`, `sed`, `head`, `wc`, `read`, `python3`, `node`, `ruby`, `pi --version`). It opened `impute.counts.R` (full), `man/impute.counts.Rd` (full), `internal_functions.dropout.R` (1-120), `missingness.diagnostic.R` (1-100, 440-530), `randomize.missing.values.R` (full), `run.diff.analyses.proDA.R` (1-130, 296-345), `load.counts2.R` (90-130), `compare.imp.methods.R` (1-120), `test-impute.counts.R` (full), `test-missingness-diagnostic.R` (1-60 plus grep), `test-data.manipulation.R` (40-60), `test-compare.imp.methods.R` (head), `man/randomize.missing.values.Rd` (1-40), `man/run.diff.analyses.proDA.Rd` (1-80), and several vignette ranges (370-420, 460-500, 510-520, 565-575), plus the standards `general.md` grep.
- Nothing of the tool was installed or executed; tests were read, not run. No evidence that the reviewer ran the tool or its tests.
- Prompt check: passed (quoted from `input/prompt_check.txt`: "passed: the session's first user message equals the rendered prompt").

# Headline

All five verdicts are confirmed by the code at the pinned commit: MIS-STD-CHECKS ✓, MIS-STD-OPTIONS ✗, MIS-UNB-LABELS ✗, MIS-PRV-MARK ✓, MIS-STD-TEST ✗. All five "found" features and both proposed new features are confirmed; there are no false feature claims. The report is accurate and its evidence links are pinned to the correct commit; the only minor weakness is that one supporting citation (the "only imputed counts" rejection test) was verified via a grep of the test name rather than a direct line-numbered read, but the verdict does not rest on it.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| MIS-STD-CHECKS | ✓ | confirmed | Import and imputation entry points do check missing/undefined values; key evidence opened and verified. See 1. |
| MIS-STD-OPTIONS | ✗ | confirmed | Only the impute route is offered; no error/ignore-with-warning option. See 2. |
| MIS-UNB-LABELS | ✗ | confirmed | Group-aware randomization is not accounted for in the test step. See 3. |
| MIS-PRV-MARK | ✓ | confirmed | Imputed values kept separate and mapped per value. See 4. |
| MIS-STD-TEST | ✗ | confirmed | No known-value correctness test and no all-NA edge test for imputation. See 5. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| matrix imputation | confirmed | impute.counts implements the 9 methods at the cited lines. See 6. |
| left-censored imputation (e.g. down-shifted normal, minimum) | confirmed | randomize.missing.values samples from the bottom tail. See 7. |
| kNN or random-forest imputation | confirmed | kNN/tkNN/corkNN/missForest branches present. See 8. |
| missingness-mechanism-specific imputation, chosen per value or per protein | confirmed | Double-imputation strategy with per-value cell classes. See 9. |
| model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout) | confirmed | run.diff.analyses.proDA is dropout/censoring-aware. See 10. |
| missingness-mechanism diagnostics (MNAR/MCAR classification, dropout curve, LOD50) | confirmed | missingness.diagnostic computes all three; not a duplicate. See 11. |
| simulation-based imputation benchmarking (RMSE on masked known values) | confirmed | compare.imp.methods masks and scores by RMSE; not a duplicate. See 12. |

# Details

## 1. MIS-STD-CHECKS: missing and undefined values are checked

`load.counts2` converts `NaN` to `NA` (load.counts2.R L104), drops rows whose absolute values sum to zero (all-NA rows) with an explicit message (L106-L112), and warns that log2 of negative linear counts is undefined (L119-L121). `impute.counts` checks the object class, the availability of the requested counts level and the method name (L77-L119), and the missForest branch checks that every protein has at least 3 observed values, naming the offenders (L546-L552). `randomize.missing.values` checks class, data availability, group column and `tail.percentage` range (L49-L95) and excludes `NA` from its random pool (L90-L91). `missingness.diagnostic` classifies never-detected proteins as `all.missing` (the fixture at test-missingness-diagnostic.R L19 and the `missing.class` column) and rejects an object containing only imputed counts (test-missingness-diagnostic.R L136-L141; the reviewer saw the test name via grep, and the behaviour matches the code). The copied tkNN/corkNN routine handles non-finite distances and values explicitly (impute.counts.R L353-L390). These satisfy G2.13, G2.15 and G2.16 for the documented entry points.

- [load.counts2.R NaN/all-NA handling](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/load.counts2.R#L103-L121)
- [impute.counts.R precondition checks](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L76-L119)
- [impute.counts.R missForest minimum-observed check](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L546-L552)
- [randomize.missing.values.R checks](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/randomize.missing.values.R#L49-L95)

## 2. MIS-STD-OPTIONS: only the impute option is offered

G2.14 asks, where possible, for options minimally including error on missing data, ignore with default warnings, and imputation. `impute.counts` has no `na.action`-style argument and no branch that errors on or ignores-with-warning missing values: it imputes, or stops because the requested counts table is unavailable (impute.counts.R L54-L68, L93-L112). `randomize.missing.values` likewise has no error/ignore option (randomize.missing.values.R L34-L41). The rich imputation set covers G2.14c only. The ✗ verdict is correct.

- [impute.counts.R signature and data checks](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L53-L112)
- [randomize.missing.values.R signature](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/randomize.missing.values.R#L34-L41)

## 3. MIS-UNB-LABELS: group-aware imputation is not accounted for in the test

`randomize.missing.values` is group-aware: it requires a `group.column` and applies bottom-tail replacement per group of replicates (randomize.missing.values.R L34-L41, L107-L131). The vignette documents the consequence in prose (vignette L392-L393, L410). The per-value `imputation.map` exists (missingness.diagnostic.R L455, L491-L518) but lives in the `DEprot.missingness` object, not the `DEprot` object passed to the test. The differential functions consume `@imputed.counts` as an ordinary complete matrix (run.diff.analyses.R L224-L226, run.diff.analyses.limma.R L215-L216) and do not flag, down-weight or propagate the imputation; `imputation.map` is not a test input. `run.diff.analyses.proDA` propagates censoring uncertainty but is a separate, non-imputing route. The ✗ verdict is correct.

- [randomize.missing.values.R group-wise loop](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/randomize.missing.values.R#L107-L131)
- [vignette rationale for group-aware randomization](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L392-L393)
- [imputation.map construction](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/missingness.diagnostic.R#L491-L518)
- [proDA censoring-aware model documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L34-L43)

## 4. MIS-PRV-MARK: observed and imputed values are kept distinguishable

`impute.counts` writes the complete matrix to `@imputed.counts` and leaves `@norm.counts`/`@random.counts` (with their `NA`s) untouched (impute.counts.R L838-L846), so every value in the imputed matrix traces back to an observed cell or an imputed one. The randomization records its full parameter set in `@randomization.method` (randomize.missing.values.R L140-L146) and each imputation branch records method, parameters, data used and seed in `@imputation.method` (e.g. L598-L608). `missingness.diagnostic` builds `imputation.map`, a character matrix marking each value `detected`, `MNAR` or `MCAR` (missingness.diagnostic.R L455, L491-L518; vignette L495). The ✓ verdict is correct.

- [impute.counts.R object update](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L838-L846)
- [randomize.missing.values.R recorded parameters](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/randomize.missing.values.R#L140-L146)
- [imputation.map slot and cell classes](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/missingness.diagnostic.R#L449-L466)
- [vignette description of imputation.map](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L463-L466)

## 5. MIS-STD-TEST: imputation tests cover properties and errors, not correctness or all-missing edges

`test-impute.counts.R` loops the methods over a synthetic matrix and asserts that every missing value is filled, that dimensions and method labels are stored, and that imputation is reproducible with a fixed seed (L11-L136), plus the error branches (L144-L177). There is no test comparing imputed values against known/reference results (G5.4) and no all-`NA` row or all-missing group test for the imputation functions (G5.8c): the missForest `<3 observed values` guard (impute.counts.R L546-L552) is not exercised, and the all-missing protein in the missingness-diagnostic fixture (test-missingness-diagnostic.R L14-L30, L198) tests the diagnostic, not the imputation. `randomize.missing.values` has a smoke test only (test-data.manipulation.R L53-L55). `compare.imp.methods` scores masked known values by RMSE (compare.imp.methods.R L642-L679) but is an analysis tool, not a package test, and its own test file has only an error branch and a no-error smoke run (test-compare.imp.methods.R L1-L10). The ✗ verdict is correct.

- [test-impute.counts.R property and reproducibility tests](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-impute.counts.R#L11-L136)
- [test-impute.counts.R error branches](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-impute.counts.R#L144-L177)
- [randomize.missing.values smoke test](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-data.manipulation.R#L53-L55)
- [compare.imp.methods RMSE computation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/compare.imp.methods.R#L642-L679)

## 6. Feature: matrix imputation

`impute.counts` (signature L53-L68) accepts 9 methods — missForest, kNN/VIM, tkNN, corkNN, LLS, SVD, BPCA, PPCA, RegImpute — dispatched in the L542-L764 branch block. The vignette documents 9 methods (L375-L388). Confirmed.

- [impute.counts.R signature and branches](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L53-L68)
- [vignette imputation documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L375-L388)

## 7. Feature: left-censored imputation (e.g. down-shifted normal, minimum)

`randomize.missing.values` samples replacement values from the bottom `tail.percentage%` of the distribution for proteins missing above a group threshold (signature L34-L41, sampling pool L88-L95, per-group replacement L107-L131). The man page describes the bottom-X percent substitution (man/randomize.missing.values.Rd L35-L37). Confirmed.

- [randomize.missing.values.R sampling](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/randomize.missing.values.R#L88-L127)
- [man/randomize.missing.values.Rd description](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/randomize.missing.values.Rd#L35-L37)

## 8. Feature: kNN or random-forest imputation

`impute.counts` exposes the `kNN`/`kNN-VIM` branch (L614-L629), `tkNN` (L670-L684), `corkNN` (L749-L763) and `missForest` (L542-L610). The vignette lists missForest, kNN, corkNN, tkNN (L380-L383). Confirmed.

- [impute.counts.R kNN/random-forest branches](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L614-L629)
- [vignette kNN/random-forest documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L380-L383)

## 9. Feature: missingness-mechanism-specific imputation, chosen per value or per protein

The double-imputation strategy is documented (vignette L409-L414) and implemented: `.missingness.cell.classes` classifies each cell as `detected`/`MNAR`/`MCAR` following the group-wise missingness threshold (missingness.diagnostic.R L491-L518), and the `imputation.map` slot records it (L455; vignette L463-L466). `randomize.missing.values` handles MNAR-like cells and `impute.counts` the remaining MCAR-like cells. Confirmed.

- [.missingness.cell.classes](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/missingness.diagnostic.R#L491-L518)
- [vignette double-imputation documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L409-L414)

## 10. Feature: model-based handling without an imputed matrix

`run.diff.analyses.proDA` reads missing values as left-censored observations in a dropout-aware model and requires non-imputed counts (run.diff.analyses.proDA.R L34-L43, L303-L312); the vignette describes it as the alternative to imputation (L570). Confirmed.

- [run.diff.analyses.proDA.R dropout-aware model](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L34-L43)
- [run.diff.analyses.proDA.R censored-counts check](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L298-L312)

## 11. New feature: missingness-mechanism diagnostics (MNAR/MCAR classification, dropout curve, LOD50)

`missingness.diagnostic` returns a `DEprot.missingness` object containing the MNAR/MCAR cell classification (`imputation.map`, missingness.diagnostic.R L455, L491-L518), the dropout model (`dropout.model`, L461) and `LOD50` in `global.stats` (L355). The vignette documents the classification, dropout curve and LOD50 (L409-L466). No existing missing_values row covers diagnostics of the missingness mechanism, so it is not a duplicate. Confirmed.

- [missingness.diagnostic.R object construction](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/missingness.diagnostic.R#L449-L466)
- [vignette missingness diagnostics documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L409-L466)

## 12. New feature: simulation-based imputation benchmarking (RMSE on masked known values)

`compare.imp.methods` masks measured values (optionally along an intensity-dependent dropout curve) and scores each method by RMSE on the masked cells (compare.imp.methods.R L1-L14, L225-L317, L642-L679). The vignette documents the masking and the RMSE ranking (L512-L570). No existing missing_values row covers imputation benchmarking, so it is not a duplicate. Confirmed.

- [compare.imp.methods.R RMSE scoring](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/compare.imp.methods.R#L642-L679)
- [vignette imputation benchmarking documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L511-L570)

# Not run

- The tool, its tests and its dependencies were not installed or executed; all behaviour was read from source, per the ground rules. Whether the test files pass was not checked.
- Binary data fixtures (test.toolbox.rda, dpo.imputed.counts.rda, unimputed.counts.rda) were not inspected.
- The internal algorithms of the wrapped packages (missForest, VIM, pcaMethods, glmnet, the copied imputomics/DreamAI code) were not audited; only the delegation and the copied code as read.
- The qpda-partlist-review skill repository at commit 2c63b1af1b4dad75cfd023c2ca8f2d67ddba5f95 was not available locally; the report's skill-commit claim is taken from the session and not re-verified.
- The 'hierarchical or within-batch imputation' row is marked 'not found' in the report and, per the skill, 'not found' entries are not checked.
