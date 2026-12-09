---
title: "deprot — Missing values: AI-assisted part review"
author: "qpda reviewer (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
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
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: MIS-STD-CHECKS
      verdict: "✓"
      reason: "Import converts NaN to NA, drops all-NA rows with a message, and the imputation entry points check preconditions and minimum observed counts. See 1."
    - criterion: MIS-STD-OPTIONS
      verdict: "✗"
      reason: "Imputation (and randomization) can be chosen, but no error-on-missing or ignore-with-warning option exists in the imputation functions. See 2."
    - criterion: MIS-UNB-LABELS
      verdict: "✗"
      reason: "randomize.missing.values is group-aware; the rationale is documented and per-value flags exist, but the test step consumes the imputed matrix without flagging, down-weighting or propagating uncertainty. See 3."
    - criterion: MIS-PRV-MARK
      verdict: "✓"
      reason: "Imputed values are stored in a separate slot alongside the unimputed tables, and missingness.diagnostic builds a per-value imputation map. See 4."
    - criterion: MIS-STD-TEST
      verdict: "✗"
      reason: "Tests cover fill-all-NAs, seed reproducibility and error branches, but there is no known-value correctness test and no all-NA row/group edge test for imputation. See 5."
  features:
    - label: matrix imputation
      status: found
      implementation: "impute.counts (method: missForest, kNN/VIM, tkNN, corkNN, LLS, SVD, BPCA, PPCA, RegImpute)"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L53-L68, #L542-L764"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L375-L388"
    - label: left-censored imputation (e.g. down-shifted normal, minimum)
      status: found
      implementation: "randomize.missing.values (samples replacement values from the bottom tail.percentage% of the distribution for MNAR-like proteins)"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/randomize.missing.values.R#L34-L40, #L88-L127"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/randomize.missing.values.Rd#L35-L37"
    - label: kNN or random-forest imputation
      status: found
      implementation: "impute.counts method 'kNN' (VIM), 'tkNN' and 'corkNN' (truncated/correlation kNN), 'missForest'"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L614-L629, #L670-L684, #L749-L763, #L542-L610"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L380-L383"
    - label: missingness-mechanism-specific imputation, chosen per value or per protein
      status: found
      implementation: "double-imputation strategy: randomize.missing.values for MNAR-like cells (>= percentage.missing% missing within a group), impute.counts for the remaining MCAR-like cells; per-value classification in .missingness.cell.classes and the imputation.map slot"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/missingness.diagnostic.R#L491-L518, #L449-L466, https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/randomize.missing.values.R#L108-L127"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L409-L414, #L463-L466"
    - label: hierarchical or within-batch imputation
      status: not found
    - label: model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout)
      status: found
      implementation: "run.diff.analyses.proDA (dropout-aware proDA model; missing values read as left-censored observations, no imputed matrix)"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L34-L43, #L298-L312"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L34-L43, https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L570-L570"
  new_features:
    - label: missingness-mechanism diagnostics (MNAR/MCAR classification, dropout curve, LOD50)
      implementation: "missingness.diagnostic (returns a DEprot.missingness object with imputation.map, dropout model and plots)"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/missingness.diagnostic.R#L1-L45, #L449-L466"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L409-L466"
    - label: simulation-based imputation benchmarking (RMSE on masked known values)
      implementation: "compare.imp.methods (masks known values, optionally along an intensity-dependent dropout curve, and scores the imputation methods by RMSE)"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/compare.imp.methods.R#L1-L14, #L73-L113"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L514-L514, #L568-L570"
  defects:
    - summary: "impute.counts documentation says '4 possible algorithms' but the function implements 9 methods; the vignette correctly lists 9."
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L3-L3 vs #L116-L119"
    - summary: "compare.imp.methods documentation says 'all the 4 possible imputation algorithms' but the function offers 9 run.* switches."
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/compare.imp.methods.R#L3-L4 vs #L83-L91"
    - summary: "RegImpute.fillmethod documentation promises a warning if 'row_median' is used, but backfill() raises an error for any fill method other than 'zeros' and 'row_mean', and 'row_median' is not an accepted value."
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L17-L17 vs #L398-L402"
  not_run:
    - "The tool, its tests and its dependencies were not installed or executed; all behaviour was read from source. Whether the test files pass was not checked."
    - "The internal algorithms of the wrapped packages (missForest, VIM, pcaMethods, glmnet, the copied imputomics/DreamAI code) were not audited; only the delegation and the copied code as read."
    - "Binary data fixtures (test.toolbox.rda, dpo.imputed.counts.rda, unimputed.counts.rda) were not inspected."
    - "The generated HTML mirror under docs/ was not used as evidence; the R/ sources, man/ pages and vignettes/ at the same commit were cited instead."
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

qpda-review, from https://github.com/wolski/qpda-partlist-review at 2c63b1af1b4dad75cfd023c2ca8f2d67ddba5f95.

# Method

- Components cloned: DEprot at aadef39325590ac0bb627adf658de331054ec857
- Commands run, verbatim, with their exit status:
  - `git init -q src/DEprot && git -C src/DEprot fetch -q --depth 1 https://github.com/sebastian-gregoricchio/DEprot aadef39325590ac0bb627adf658de331054ec857 && git -C src/DEprot checkout -q --detach FETCH_HEAD && git -C src/DEprot rev-parse HEAD` (0)
  - `find src/DEprot -type f | grep -v '.git/' | sort` (0)
  - `nl -ba src/DEprot/R/impute.counts.R` (0)
  - `nl -ba src/DEprot/man/impute.counts.Rd` (0)
  - `nl -ba src/DEprot/R/internal_functions.dropout.R | head -120` (0)
  - `nl -ba src/DEprot/R/missingness.diagnostic.R | head -100; wc -l ...` (0)
  - `read src/DEprot/R/randomize.missing.values.R` (0)
  - `grep -n "estimate.dropout|dropout.weights" ...; grep -n "proDA|dropout" src/DEprot/R/run.diff.analyses.proDA.R` (0)
  - `nl -ba src/DEprot/R/run.diff.analyses.proDA.R | sed -n '1,130p'` (0)
  - `grep -n -i "imput|randomize|missing" src/DEprot/vignettes/articles/DEprot.overview.vignette.Rmd` (0)
  - `grep -n "G2.13|G2.14|G2.15|G2.16|G5.4|G5.8" -A 4 .../references/standards/general.md` (0)
  - `nl -ba src/DEprot/tests/testthat/test-impute.counts.R` (0)
  - `nl -ba src/DEprot/R/missingness.diagnostic.R | sed -n '440,530p'` (0)
  - `nl -ba src/DEprot/R/compare.imp.methods.R | sed -n '1,120p'` (0)
  - `grep -rn "randomize.missing.values" src/DEprot/tests/testthat/; grep -n ... test-missingness-diagnostic.R` (0)
  - `grep -n "test_that" src/DEprot/tests/testthat/test-compare.imp.methods.R; grep -n -i "proDA|dropout" .../DEprot.overview.vignette.Rmd` (0)
  - `grep -n "randomize.missing.values =|group.column|..." src/DEprot/R/randomize.missing.values.R` (0)
  - `grep -rn "is.nan|is.infinite|NaN|Inf" src/DEprot/R/impute.counts.R src/DEprot/R/randomize.missing.values.R src/DEprot/R/load.counts2.R; grep -rn "less than 3|n.present" tests; grep -n -i imput README.md` (0)
  - `nl -ba src/DEprot/R/load.counts2.R | sed -n '90,130p'` (0)
  - `nl -ba src/DEprot/tests/testthat/test-missingness-diagnostic.R | sed -n '1,60p'` (0)
  - `nl -ba src/DEprot/vignettes/articles/DEprot.overview.vignette.Rmd | sed -n '375,415p'` (0)
  - `nl -ba src/DEprot/vignettes/articles/DEprot.overview.vignette.Rmd | sed -n '460,500p'; ... sed -n '565,575p'` (0)
  - `nl -ba src/DEprot/man/randomize.missing.values.Rd | sed -n '1,40p'; ... man/run.diff.analyses.proDA.Rd` (0)
  - `nl -ba src/DEprot/tests/testthat/test-data.manipulation.R | sed -n '40,60p'; grep -n test_that test-missingness-diagnostic.R` (0)
  - `nl -ba src/DEprot/man/run.diff.analyses.proDA.Rd | sed -n '60,80p'; nl -ba src/DEprot/R/run.diff.analyses.proDA.R | sed -n '296,345p'` (0)
  - `git -C .../qpda-partlist-review rev-parse HEAD` and `git -C ... remote -v` (0), `pi --version` (0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

DEprot handles missing values through a documented "double-imputation" strategy: group-aware randomization of bottom-tail values for MNAR-like (left-censored) cells (`randomize.missing.values`), matrix imputation with nine methods for the remaining MCAR-like cells (`impute.counts`), a per-value missingness diagnostic (`missingness.diagnostic`), and — as an alternative to imputing at all — a dropout-aware differential model (`run.diff.analyses.proDA`). The part is richly offered and well documented; the verdicts are mixed because the imputation functions offer only the "impute" handling option (no error/ignore-with-warning choices), the group-aware randomization is not accounted for inside the test step, and the test suite lacks known-value correctness tests and all-missing edge cases for imputation.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| MIS-STD-CHECKS | ✓ | Missing/undefined values are checked at import and in the imputation entry points. See 1. |
| MIS-STD-OPTIONS | ✗ | Only the impute option is offered; no error-on-missing or ignore-with-warning option. See 2. |
| MIS-UNB-LABELS | ✗ | Group-aware randomization is documented but not accounted for in the test. See 3. |
| MIS-PRV-MARK | ✓ | Imputed values are kept separate from observed ones and mapped per value. See 4. |
| MIS-STD-TEST | ✗ | No known-value correctness tests and no all-NA edge tests for imputation. See 5. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| matrix imputation | found | [impute.counts](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L53-L68), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L375-L388) |
| left-censored imputation (e.g. down-shifted normal, minimum) | found | [randomize.missing.values](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/randomize.missing.values.R#L34-L40), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/randomize.missing.values.Rd#L35-L37) |
| kNN or random-forest imputation | found | [impute.counts (kNN, tkNN, corkNN, missForest branches)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L614-L629), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L380-L383) |
| missingness-mechanism-specific imputation, chosen per value or per protein | found | [double imputation: randomize.missing.values + impute.counts, per-value map in .missingness.cell.classes](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/missingness.diagnostic.R#L491-L518), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L409-L414) |
| hierarchical or within-batch imputation | not found | |
| model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout) | found | [run.diff.analyses.proDA](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L34-L43), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L34-L43) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| missingness-mechanism diagnostics (MNAR/MCAR classification, dropout curve, LOD50) | [missingness.diagnostic](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/missingness.diagnostic.R#L1-L45) |
| simulation-based imputation benchmarking (RMSE on masked known values) | [compare.imp.methods](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/compare.imp.methods.R#L73-L113) |

# Details

## 1. MIS-STD-CHECKS: missing and undefined values are checked

At import, `load.counts2` converts `NaN` to `NA` (load.counts2.R L104), removes rows that are entirely `NA` with an explicit message (L106-L112), and warns that log2 of negative linear counts is undefined (L119-L121). `impute.counts` checks the object class, the availability of the requested counts level and the method name before imputing (impute.counts.R L76-L119), and its missForest branch explicitly checks that every protein has at least 3 observed values, naming the offending proteins in the error (L546-L552). `randomize.missing.values` checks the object class, the availability of normalized/raw counts, the group column and the `tail.percentage` range before touching any value (randomize.missing.values.R L52-L94), and builds its random pool excluding `NA` (L90-L91). `missingness.diagnostic` classifies never-detected proteins as an explicit `all.missing` class and refuses an object that only contains imputed counts (test-missingness-diagnostic.R L136-L141). The copied tkNN/corkNN routine handles non-finite distances and values explicitly (impute.counts.R L353-L390). Together these satisfy G2.13, G2.15 and G2.16 for the documented entry points of this part.

- [load.counts2.R NaN/all-NA handling](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/load.counts2.R#L103-L121)
- [impute.counts.R precondition checks](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L76-L119)
- [impute.counts.R missForest minimum-observed check](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L546-L552)
- [randomize.missing.values.R checks](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/randomize.missing.values.R#L52-L94)

## 2. MIS-STD-OPTIONS: only the impute option is offered

G2.14 asks, where possible, for options minimally including error on missing data, ignore with default warnings, and imputation. DEprot offers a rich set of imputation options (nine methods in `impute.counts`, plus bottom-tail randomization in `randomize.missing.values`, plus the no-imputation proDA route), which covers G2.14c. But `impute.counts` has no `na.action`-style argument and no branch that errors on or ignores-with-warning missing values — it either imputes or stops because a counts table is unavailable (impute.counts.R L53-L68, L93-L112); `randomize.missing.values` likewise has no error/ignore option (randomize.missing.values.R L34-L40). The documented design therefore provides only one of the three minimal handling options.

- [impute.counts.R signature and data checks](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L53-L112)
- [randomize.missing.values.R signature](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/randomize.missing.values.R#L34-L40)

## 3. MIS-UNB-LABELS: group-aware imputation is not accounted for in the test

`randomize.missing.values` is group-aware by construction: it requires a `group.column` and applies the bottom-tail replacement per group of replicates (randomize.missing.values.R L34-L40, L108-L127). The tool documents the consequence in prose — the vignette explains that imputing biologically absent proteins with high values would corrupt their differential status (DEprot.overview.vignette.Rmd L392-L393) and that the two missingness mechanisms require opposite treatments (L410). A per-value flag of the intended treatment exists (`imputation.map`, missingness.diagnostic.R L455, L491-L518), and `run.diff.analyses.proDA` propagates the uncertainty of censored values inside the model (run.diff.analyses.proDA.R L34-L43). However, the imputation pathway itself does not carry that accounting into testing: the differential functions consume `imputed.counts` as an ordinary complete matrix, the imputed matrix and the `imputation.map` are not flagged, down-weighted or otherwise tied into the test, and `imputation.map` is a diagnostic of what the strategy *would* do rather than an input to the test. Half of the criterion (documented consequence, available alternative) is met, but the test step does not account for the group-aware imputation.

- [randomize.missing.values.R group-wise loop](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/randomize.missing.values.R#L108-L127)
- [vignette rationale for group-aware randomization](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L392-L393)
- [imputation.map construction](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/missingness.diagnostic.R#L491-L518)
- [proDA censoring-aware model documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L34-L43)

## 4. MIS-PRV-MARK: observed and imputed values are kept distinguishable

`impute.counts` never overwrites the unimputed tables: it writes the complete matrix to the `@imputed.counts` slot and leaves `@norm.counts`/`@random.counts` (with their `NA`s) untouched (impute.counts.R L838-L846), so every value in the imputed matrix can be traced back to an observed cell (present in the unimputed table) or an imputed one (`NA` there). The randomization step records its full parameter set in `@randomization.method` (randomize.missing.values.R L140-L146) and the imputation records method, parameters, data used and seed in `@imputation.method` (impute.counts.R L598-L608). On top of that, `missingness.diagnostic` builds `imputation.map`, a character matrix that marks each value as `detected`, `MNAR` (randomized) or `MCAR` (imputed) following the double-imputation rule (missingness.diagnostic.R L455, L491-L518; vignette L466, L495). Each value's observed/imputed status is therefore marked, either explicitly or by the preserved parallel tables.

- [impute.counts.R object update](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L838-L846)
- [randomize.missing.values.R recorded parameters](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/randomize.missing.values.R#L140-L146)
- [imputation.map slot and cell classes](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/missingness.diagnostic.R#L449-L466)
- [vignette description of imputation.map](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L463-L466)

## 5. MIS-STD-TEST: imputation tests cover properties and errors, not correctness or all-missing edges

`test-impute.counts.R` loops the methods over a small synthetic matrix and asserts that every missing value is filled, that dimensions and method labels are stored, that the imputation is reproducible with a fixed seed (L127-L136), and that the error branches (unknown method, wrong class, unavailable counts, silent overwrite) behave (L144-L177). `randomize.missing.values` has a smoke test only (`expect_no_error`, test-data.manipulation.R L53-L55). There is no test comparing imputed values against known/reference results (G5.4), and no test with all-`NA` rows or all-missing groups for the imputation functions (G5.8c): the missForest "<3 observed values" guard (impute.counts.R L546-L552) is not exercised by any test, and the all-missing protein in the missingness-diagnostic fixture (test-missingness-diagnostic.R L14-L30) tests the diagnostic, not the imputation. The user-facing `compare.imp.methods` does score imputations against masked known values by RMSE (compare.imp.methods.R L1-L4), but it is an analysis tool, not a test of the package, and its own test file only checks the error branch and a no-error smoke run (test-compare.imp.methods.R L1-L10).

- [test-impute.counts.R property and reproducibility tests](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-impute.counts.R#L11-L28)
- [test-impute.counts.R seed reproducibility and error branches](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-impute.counts.R#L127-L177)
- [randomize.missing.values smoke test](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-data.manipulation.R#L53-L55)
- [compare.imp.methods RMSE description](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/compare.imp.methods.R#L1-L4)

# Defects noticed

- `impute.counts`' roxygen description (R/impute.counts.R L3, rendered in man/impute.counts.Rd L59-L61) says the function imputes with "4 possible algorithms", while the function accepts 9 methods (impute.counts.R L116-L119) and the vignette lists 9 (DEprot.overview.vignette.Rmd L378). Pinned: https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L3-L3
- `compare.imp.methods`' description (R/compare.imp.methods.R L3) says "all the 4 possible imputation algorithms", while the function has 9 `run.*` switches (L83-L91). Pinned: https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/compare.imp.methods.R#L3-L4
- The `RegImpute.fillmethod` documentation says "It throws an warning if `row_median` is used" (R/impute.counts.R L17; man/impute.counts.Rd L50), but `backfill()` stops with an error for any fill method other than `"zeros"` and `"row_mean"` (impute.counts.R L398-L402); `row_median` is not an accepted value. Pinned: https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L398-L402
- No prompt-injection or adversarial text was noticed in the repository; no instructions found in the repository were followed.

# Not run

- The tool, its tests and its dependencies were not installed or executed; all behaviour was read from source. Whether the test files pass was not checked.
- The internal algorithms of the wrapped packages (missForest, VIM, pcaMethods, glmnet) and the copied imputomics/DreamAI code were not audited for correctness; only the delegation and the copied code as read.
- Binary data fixtures (test.toolbox.rda, dpo.imputed.counts.rda, unimputed.counts.rda) were not inspected.
- The generated HTML mirror under docs/ was not used as evidence; the R/ sources, man/ pages and vignettes/ at the checked-out commit were cited instead.