---
title: "DEprot — Missing values: AI-assisted part review"
author: "AI-assisted (pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: deprot
  part: missing_values
  components:
    - name: DEprot
      repository: https://github.com/sebastian-gregoricchio/DEprot
      version: aadef39325590ac0bb627adf658de331054ec857
      commit: aadef39325590ac0bb627adf658de331054ec857
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: MIS-STD-CHECKS
      verdict: "✗"
      reason: "Functions check for missing values (G2.13) and use na.rm appropriately (G2.15), but no user-facing option is provided to handle undefined NaN/Inf values (G2.16). See 1."
    - criterion: MIS-STD-OPTIONS
      verdict: "✗"
      reason: "Imputation is offered (G2.14c) and the diagnostic warns on already-filled counts (partial G2.14b), but no per-function error-on-missing option (G2.14a) is available. See 2."
    - criterion: MIS-UNB-LABELS
      verdict: "✗"
      reason: "impute.counts does not use group labels, but randomize.missing.values is group-aware and the downstream test treats those filled values as observed without flagging, down-weighting or propagating uncertainty. See 3."
    - criterion: MIS-PRV-MARK
      verdict: "✗"
      reason: "The imputed-counts output carries no per-value observed/imputed mark; the imputation.map only lives in the separate missingness diagnostic. See 4."
    - criterion: MIS-STD-TEST
      verdict: "✗"
      reason: "Imputation tests check completeness, dimensions and reproducibility but not correctness against known values; all-missing rows/groups are not tested for the imputation functions. See 5."
  features:
    - label: matrix imputation
      status: "found"
      implementation: "impute.counts() with methods missForest, kNN/kNN-VIM, tKNN, corkNN, LLS, SVD, BPCA, PPCA, RegImpute"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L53-L68"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L1-L23"
    - label: left-censored imputation (e.g. down-shifted normal, minimum)
      status: "found"
      implementation: "randomize.missing.values() (samples random values from the bottom tail.percentage% of the distribution for MNAR-like values)"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/randomize.missing.values.R#L107-L131"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L392-L405"
    - label: kNN or random-forest imputation
      status: "found"
      implementation: "impute.counts() with method=\"kNN\"/\"kNN-VIM\" (VIM::kNN) and method=\"missForest\" (missForest::missForest)"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L614-L618"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L378-L380"
    - label: missingness-mechanism-specific imputation, chosen per value or per protein
      status: "found"
      implementation: "DEprot 'double-imputation' strategy: missingness.diagnostic() classifies each cell as MNAR/MCAR (imputation.map), then randomize.missing.values() fills MNAR and impute.counts() fills MCAR"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/missingness.diagnostic.R#L491-L518"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L410-L412"
    - label: hierarchical or within-batch imputation
      status: "not found"
    - label: model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout)
      status: "found"
      implementation: "run.diff.analyses.proDA() (proDA dropout-aware model, missing values read as left-censored observations)"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L478-L488"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L1451-L1453"
  new_features:
    - label: missingness-mechanism diagnostics (MNAR vs MCAR classification, LOD50 estimation)
      implementation: "missingness.diagnostic()"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/missingness.diagnostic.R#L449-L466"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/missingness.diagnostic.R#L1-L48"
    - label: imputation-method benchmarking by RMSE with masking
      implementation: "compare.imp.methods()"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/compare.imp.methods.R#L1-L20"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L511-L526"
  defects:
    - summary: "impute.counts() documents and runs nine imputation methods, but its roxygen @description still says it imputes 'using 4 possible algorithms' (missForest, kNN, LLS, SVD); compare.imp.methods() repeats the same '4 possible' wording in its @description while running up to nine."
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L3"
  not_run:
    - "The tool and its dependencies were not installed, and no test, example or script was executed; behaviour is assessed from source, documentation and test files only."
    - "The vignettes DEprot.overview.vignette and DEprot.timecourse.vignette are present as .Rmd in vignettes/articles but are only rendered on the pkgdown website; the rendered HTML in docs/articles was not re-run."
    - "Tests requiring third-party packages (missForest, VIM, pcaMethods, proDA, etc.) could not be run; their coverage is inferred by reading the test files."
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

# Skill

qpda-review, from local plugin at `<repository>/skills/qpda-review`.

# Method

- Components cloned: DEprot at `aadef39325590ac0bb627adf658de331054ec857`.
- Commands run, verbatim, with their exit status:
  - `git init -q src/DEprot && git -C src/DEprot fetch -q --depth 1 https://github.com/sebastian-gregoricchio/DEprot aadef39325590ac0bb627adf658de331054ec857 && git -C src/DEprot checkout -q --detach FETCH_HEAD && git -C src/DEprot rev-parse HEAD` → exit 0, printed `aadef39325590ac0bb627adf658de331054ec857`.
  - Read-only inspection only (`ls`, `nl -ba`, `grep`, `sed -n`). No command installed, built or executed the tool.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repository were modified.

# Headline

DEprot handles missing values through a documented two-stage "double-imputation" strategy: `randomize.missing.values()` fills left-censored (MNAR) values from the bottom of the intensity distribution, `impute.counts()` then imputes the remaining (MCAR) values with up to nine matrix methods, and `missingness.diagnostic()` classifies each cell and estimates a detection limit. A dropout-aware alternative, `run.diff.analyses.proDA()`, keeps the missing values as censored observations. The part is offered and the methods are documented, but the strict criteria on per-value provenance, on the choice of handling, and on correctness testing against known values are not met.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| MIS-STD-CHECKS | ✗ | Missing-value checks (G2.13) and na.rm usage (G2.15) are met, but there is no user-facing option to handle undefined NaN/Inf values (G2.16). See 1. |
| MIS-STD-OPTIONS | ✗ | Imputation (G2.14c) and a diagnostic warning (partial G2.14b) exist, but no per-function error-on-missing option (G2.14a). See 2. |
| MIS-UNB-LABELS | ✗ | `impute.counts()` is not group-aware, but `randomize.missing.values()` is, and the downstream test treats those filled values as observed without flagging, down-weighting or propagating uncertainty. See 3. |
| MIS-PRV-MARK | ✗ | The imputed-counts output carries no per-value observed/imputed mark. See 4. |
| MIS-STD-TEST | ✗ | Imputation tests check completeness, dimensions and reproducibility but not correctness against known values; all-missing rows/groups are not tested for the imputation functions. See 5. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| matrix imputation | found | [`impute.counts()`](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L53-L68), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L1-L23) |
| left-censored imputation (e.g. down-shifted normal, minimum) | found | [`randomize.missing.values()`](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/randomize.missing.values.R#L107-L131), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L392-L405) |
| kNN or random-forest imputation | found | [`impute.counts()` (kNN, missForest)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L614-L618), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L378-L380) |
| missingness-mechanism-specific imputation, chosen per value or per protein | found | [`missingness.diagnostic()` + double-imputation (MNAR/MCAR per cell)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/missingness.diagnostic.R#L491-L518), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L410-L412) |
| hierarchical or within-batch imputation | not found | |
| model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout) | found | [`run.diff.analyses.proDA()`](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L478-L488), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L1451-L1453) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| missingness-mechanism diagnostics (MNAR vs MCAR classification, LOD50 estimation) | [`missingness.diagnostic()`](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/missingness.diagnostic.R#L449-L466) |
| imputation-method benchmarking by RMSE with masking | [`compare.imp.methods()`](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/compare.imp.methods.R#L1-L20) |

# Details

## 1. MIS-STD-CHECKS: checks for missing and undefined values

The main entry points do check for missing values before and during processing. `impute.counts()` verifies the object class, the availability of the requested counts, the method name, and for `missForest` it counts the known values per protein and stops when any protein has fewer than three. `randomize.missing.values()` checks the object class, the available counts, the `group.column`, and the `tail.percentage`/`percentage.missing` ranges before sampling. `missingness.diagnostic()` checks the object class, the colours, the available counts, the `which.data`, the group column and the two thresholds, and builds a `missing.matrix`. `run.diff.analyses.proDA()` converts `NaN` to `NA`, requires the counts to still contain missing values, and errors when imputed/randomized counts are passed. In their own computations these functions use `na.rm = TRUE` (e.g. `quantile(..., na.rm = TRUE)`, `rowMeans(..., na.rm = TRUE)`, `apply(..., sd, na.rm = TRUE)`) and never assume non-missingness.

The gap is G2.16: no function in this part exposes an option to handle undefined values (`NaN`, `Inf`, `-Inf`). The signatures of `impute.counts`, `randomize.missing.values` and `missingness.diagnostic` contain no such option, and `impute.counts` passes the counts matrix straight to `missForest`, `VIM::kNN` and the `pcaMethods` routines without sanitising non-finite values; the `tKNN`/`corkNN` branch handles them only internally and is called with `rm.nan = FALSE`, `rm.inf = FALSE`.

- [impute.counts signature and checks](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L76-L132)
- [missForest known-value check](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L546-L552)
- [randomize.missing.values checks](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/randomize.missing.values.R#L49-L101)
- [proDA NaN handling and censoring check](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L293-L310)
- [tKNN/corkNN called with rm.nan/rm.inf = FALSE](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L674) and [corkNN call](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L753)

## 2. MIS-STD-OPTIONS: choice of how missing values are handled

The tool offers imputation (G2.14c) through `impute.counts()` and `randomize.missing.values()`, and it warns when the missingness has already been addressed: `missingness.diagnostic()` raises a warning when randomized or imputed counts are used, and `run.diff.analyses.proDA()` warns when no missing value is present. There is, however, no user-facing option to error on missing data (G2.14a) or to ignore missing data with a warning (G2.14b) inside a single function: the imputation functions take the missing values as input and replace them, and the only "choice" is which `which.data` (raw / normalized / randomized / imputed) to feed. The design therefore provides imputation and some warning behaviour, but not the minimally required per-function error/ignore/impute choice.

- [missingness.diagnostic warning on already-filled counts](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/missingness.diagnostic.R#L174-L177)
- [impute.counts which.data options](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L93-L112)
- [proDA warning when nothing to censor](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L309-L312)

## 3. MIS-UNB-LABELS: group labels before testing

`impute.counts()` does not take a group/condition argument and imputes on the whole matrix, so the imputation itself is not group-aware. But `randomize.missing.values()` is explicitly group-aware: it takes a `group.column`, counts the missing values per group, and fills the values missing in at least `percentage.missing`% of a group's replicates with random draws from the bottom `tail.percentage`% of the distribution. These group-aware filled values then flow into the differential test. `run.diff.analyses.limma()` (the default differential route on imputed counts) treats them as ordinary observations and does not flag, down-weight or propagate their uncertainty; its documentation only notes that "the imputation compresses the variance and `sd`, `sem` and `lfcSE` are consequently under-estimated." The model-based alternative `run.diff.analyses.proDA()` does propagate the uncertainty of censored values, but it operates on non-imputed counts and therefore does not account for the group-aware imputation performed by `randomize.missing.values()`.

- [randomize.missing.values group-aware sampling](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/randomize.missing.values.R#L107-L131)
- [limma documentation of the variance compression](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.limma.R#L36-L37)
- [proDA uncertainty propagation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L655-L660)

## 4. MIS-PRV-MARK: marking each value as observed or imputed

The `DEprot` class stores the imputed values as a plain `imputed.counts` matrix and keeps a single logical `imputed` flag plus an `imputation.method` list (method, seed, `data.used`, OOB error, processing time); there is no per-cell observed/imputed indicator in the output. The only per-value classification, `imputation.map` (a character matrix of `detected`/`MNAR`/`MCAR`), is produced by `missingness.diagnostic()` and lives in the separate `DEprot.missingness` object; it describes the *planned* treatment of each value, not the actual imputation recorded in the imputed-counts output.

- [DEprot class slots (no per-value mark)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/classes.and.methods.R#L27-L40)
- [impute.counts updates the object with a full matrix only](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L838-L842)
- [imputation.map slot description](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/classes.and.methods.R#L474-L477)

## 5. MIS-STD-TEST: tested against known values and edge cases

The imputation test file exercises every method branch but checks only completeness, dimensions, row names and reproducibility: each assertion is `expect_false(any(is.na(imp@imputed.counts)))`, `expect_equal(dim(...), ...)` or `expect_equal(a@imputed.counts, b@imputed.counts)`. No assertion compares an imputed value with a known ground-truth value (G5.4). `compare.imp.methods()` provides a masking/RMSE mechanism for benchmarking against measured values, but its own test only asserts `expect_no_error`, so correctness is not asserted by the test suite. The all-missing edge case is exercised in the missingness-diagnostic tests (the synthetic protein `P4`, `all.missing`), not in the imputation tests; the imputation tests build `dpo.miss` via `make.dpo`/`make.counts`, which deliberately keeps missing values away from the first rows and never creates an all-missing row (and `impute.counts` for `missForest` would error on a protein with fewer than three known values).

- [imputation tests check completeness, not correctness](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-impute.counts.R#L15-L25)
- [reproducibility test](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-impute.counts.R#L129-L136)
- [compare.imp.methods test asserts no error only](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-compare.imp.methods.R#L8-L9)
- [all-missing classification tested in the diagnostic](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-missingness-diagnostic.R#L193-L199)

# Defects noticed

- `impute.counts()` documents and runs nine imputation methods, but its roxygen `@description` still says it imputes "using 4 possible algorithms" (missForest, kNN, LLS, SVD); `compare.imp.methods()` repeats the same "4 possible" wording in its `@description` while running up to nine. See [`impute.counts.R`](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L3).

# Not run

- The tool and its dependencies were not installed, and no test, example or script was executed; behaviour is assessed from source, documentation and test files only.
- The overview and time-course vignettes exist as `.Rmd` in `vignettes/articles/` but are rendered only on the pkgdown website; the pre-rendered HTML in `docs/articles/` was read as documentation but not re-run.
- Tests requiring third-party packages (`missForest`, `VIM`, `pcaMethods`, `proDA`, `HarmonizR`, etc.) could not be executed; their coverage is inferred by reading the test files.
