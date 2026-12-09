---
title: "deprot — Missing values: AI-assisted part review"
author: "Codex (AI-assisted, Codex / GPT-6)"
date: 2026-12-08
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
  harness: Codex
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: MIS-STD-CHECKS
      verdict: "✗"
      reason: "Several paths check missing counts, but handling of infinities is incomplete. See 1."
    - criterion: MIS-STD-OPTIONS
      verdict: "✗"
      reason: "Imputation and censoring are selectable, but the entry points lack a user-selectable error or warned-ignore policy for missing cells. See 2."
    - criterion: MIS-UNB-LABELS
      verdict: "✗"
      reason: "Group-aware replacements can enter the differential test as ordinary measurements. See 3."
    - criterion: MIS-PRV-MARK
      verdict: "✗"
      reason: "The completed output retains counts and method metadata but lacks per-cell replacement flags. See 4."
    - criterion: MIS-STD-TEST
      verdict: "✗"
      reason: "Tests check completion and repeatability, but lack expected replacement values and targeted all-missing imputation assertions. See 5."
  features:
    - label: "matrix imputation"
      status: "found"
      implementation: "impute.counts(), randomize.missing.values()"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L838-L846"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L375-L393"
    - label: "left-censored imputation (e.g. down-shifted normal, minimum)"
      status: "found"
      implementation: "randomize.missing.values()"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/randomize.missing.values.R#L87-L128"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L392-L405"
    - label: "kNN or random-forest imputation"
      status: "found"
      implementation: "impute.counts(method = \"kNN\" or \"missForest\"; also \"tKNN\" and \"corkNN\")"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L542-L629"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/impute.counts.Rd#L25-L30"
    - label: "missingness-mechanism-specific imputation, chosen per value or per protein"
      status: "found"
      implementation: "randomize.missing.values() followed by impute.counts(which.data = \"randomized\")"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/randomize.missing.values.R#L113-L146"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L409-L414"
    - label: "hierarchical or within-batch imputation"
      status: "unclear"
      implementation: "randomize.missing.values(group.column = ...)"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/randomize.missing.values.R#L74-L128"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L392-L399"
      note: "A metadata column can define the groups used to select cells, but replacement values come from a single dataset-wide pool. The workflow only partly matches within-batch imputation."
    - label: "model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout)"
      status: "found"
      implementation: "run.diff.analyses.proDA()"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L475-L486"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L34-L43"
  new_features: []
  defects:
    - summary: "The percentage threshold is rounded down before comparison, so some group sizes can qualify with less than the documented minimum fraction."
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/randomize.missing.values.R#L118-L127"
    - summary: "The imputation benchmark reports the square root of mean absolute residuals as RMSE."
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/compare.imp.methods.R#L673-L680"
    - summary: "The proDA which.data help lists randomized and imputed counts, but the function rejects both."
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L299-L307"
  not_run:
    - "Package installation, tests, vignettes and examples were not run under the skill's source-only rules. Numerical behavior and execution with optional dependencies were not verified."
    - "The exact Codex build and model ID were not exposed. The report uses the available harness and model family names."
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

qpda-review, from local plugin.

# Method

- Components cloned: DEprot at `aadef39325590ac0bb627adf658de331054ec857`.
- Commands run, verbatim, with their exit status. Exit 1 on a search indicates no matches.
  - `/bin/zsh -lc 'cat .agents/skills/qpda-review/SKILL.md; ls -a'` (exit 0)
  - `/bin/zsh -lc 'cat .agents/skills/qpda-review/references/report-template.md'` (exit 0)
  - `/bin/zsh -lc "rg -n -A 100 'id: missing_values' .agents/skills/qpda-review/references/partlist.yaml"` (exit 0)
  - `/bin/zsh -lc 'git init -q src/DEprot'` (exit 0)
  - `/bin/zsh -lc 'head -40 harness.log'` (exit 0)
  - `/bin/zsh -lc "rg -n 'G2\\.1[3-6]|G5\\.4|G5\\.8' .agents/skills/qpda-review/references/standards/general.md"` (exit 0)
  - `/bin/zsh -lc 'git -C src/DEprot fetch -q --depth 1 https://github.com/sebastian-gregoricchio/DEprot aadef39325590ac0bb627adf658de331054ec857'` (exit 0)
  - `/bin/zsh -lc "sed -n '374,395p;484,487p;526,534p' .agents/skills/qpda-review/references/standards/general.md"` (exit 0)
  - `/bin/zsh -lc 'git -C src/DEprot checkout -q --detach FETCH_HEAD'` (exit 0)
  - `/bin/zsh -lc 'rg --files src/DEprot'` (exit 0)
  - `/bin/zsh -lc "rg -in 'imput|missing|dropout|hurdle|is\\.finite|anyNA' src/DEprot -g '"'!*.html'"' -g '"'!*.svg'"' -g '"'!*.csv'"'"` (exit 0)
  - `/bin/zsh -lc 'git -C src/DEprot rev-parse HEAD'` (exit 0)
  - `/bin/zsh -lc 'nl -ba src/DEprot/R/randomize.missing.values.R'` (exit 0)
  - `/bin/zsh -lc 'nl -ba src/DEprot/tests/testthat/test-impute.counts.R'` (exit 0)
  - `/bin/zsh -lc 'nl -ba src/DEprot/R/impute.counts.R'` (exit 0)
  - `/bin/zsh -lc "rg -n -i 'proDA::|hurdle|weights|imputed|is.finite' src/DEprot/R/run.diff.analyses.proDA.R src/DEprot/R/run.diff.analyses.prolfqua.R src/DEprot/R/run.diff.analyses.R"` (exit 0)
  - `/bin/zsh -lc "rg -n -i 'imput|dropout|hurdle' src/DEprot/NAMESPACE src/DEprot/README.md"` (exit 0)
  - `/bin/zsh -lc "rg -n -i 'cell.class|recommend|impute|dropout' src/DEprot/R/missingness.diagnostic.R -m 35"` (exit 0)
  - `/bin/zsh -lc "rg -n -i 'expect_|test_that' src/DEprot/tests/testthat/test-compare.imp.methods.R src/DEprot/tests/testthat/test-data.manipulation.R"` (exit 0)
  - `/bin/zsh -lc "rg -n -i 'imput|randomiz|dropout' src/DEprot/vignettes/articles/DEprot.overview.vignette.Rmd -m 60"` (exit 0)
  - `/bin/zsh -lc "rg -n 'lmFit|eBayes|mat.fit|rowSums|is.na' src/DEprot/R/run.diff.analyses.R src/DEprot/R/run.diff.analyses.proDA.R"` (exit 0)
  - `/bin/zsh -lc "rg -n 'is\\.na|is\\.finite|Inf|NaN' src/DEprot/R/load.counts2.R src/DEprot/R/impute.counts.R"` (exit 0)
  - `/bin/zsh -lc "rg -n 'impute.counts\\(|randomize.missing.values\\(' src/DEprot/tests/testthat -l"` (exit 0)
  - `/bin/zsh -lc "rg -n '"'^(Version|Package):'"' src/DEprot/DESCRIPTION"` (exit 0)
  - `/bin/zsh -lc "rg -n 'randomize.missing|missingness.diagnostic|compare.imp|run.diff.analyses.proDA' src/DEprot/NAMESPACE"` (exit 0)
  - `/bin/zsh -lc "grep -n -E 'expected|residual|impute.counts|RMSE.tables' src/DEprot/R/compare.imp.methods.R"` (exit 0)
  - `/bin/zsh -lc "grep -n -E '"'^'"' src/DEprot/man/impute.counts.Rd -m 45"` (exit 0)
  - `/bin/zsh -lc "rg -n -i 'all.missing|all.na|completely missing' src/DEprot/tests/testthat/test-missingness-diagnostic.R src/DEprot/tests/testthat/test-run.diff.analyses.proDA.R"` (exit 0)
  - `/bin/zsh -lc "rg -n -C 9 'n.present.values|VIM::kNN' src/DEprot/R/impute.counts.R"` (exit 0)
  - `/bin/zsh -lc "grep -n -E 'lmFit|weights|eBayes|mat.log2|is.nan' src/DEprot/R/run.diff.analyses.limma.R"` (exit 0)
  - `/bin/zsh -lc "rg -n -C 6 'mat.log2\\[is.nan|proDA::proDA' src/DEprot/R/run.diff.analyses.proDA.R"` (exit 0)
  - `/bin/zsh -lc "rg -n -C 5 'method = \"limma\"|which.data.*imputed|fit = limma::lmFit' src/DEprot/R/run.diff.analyses.limma.R -m 8"` (exit 0)
  - `/bin/zsh -lc "rg -n -i 'RMSE|impute.counts\\(' src/DEprot/vignettes/articles/DEprot.overview.vignette.Rmd -m 22"` (exit 0)
  - `/bin/zsh -lc "rg -n -C 5 'which.data.*randomized|DEprot.object@random.counts' src/DEprot/R/impute.counts.R -m 5"` (exit 0)
  - `/bin/zsh -lc "rg -n -C 4 'still contain the missing values|n.detected.1 =|data.used %in% c\\(\"imputed\"' src/DEprot/R/run.diff.analyses.proDA.R"` (exit 0)
  - `/bin/zsh -lc "rg -n -i 'proDA|missing' src/DEprot/tests/testthat/test-run.diff.analyses.proDA.R -m 22"` (exit 0)
  - `/bin/zsh -lc "rg -n -C 5 'imputation.map = cell.class' src/DEprot/R/missingness.diagnostic.R"` (exit 0)
  - `/bin/zsh -lc "rg -n -C 3 'dpo <- impute.counts' src/DEprot/vignettes/articles/DEprot.overview.vignette.Rmd"` (exit 0)
  - `/bin/zsh -lc "rg -n -C 3 'RMSE scores|root mean|root-mean|RMSE is' src/DEprot/man/compare.imp.methods.Rd src/DEprot/R/compare.imp.methods.R"` (exit 0)
  - `/bin/zsh -lc "rg -n -C 5 'a warning is raised, the analyses are performed anyway|If both|no missing value' src/DEprot/R/run.diff.analyses.proDA.R -m 8"` (exit 0)
  - `/bin/zsh -lc "rg '\"type\":\"command_execution\".*\"exit_code\":[0-9]' harness.log"` (exit 0)
  - `/bin/zsh -lc "rg -n -C 7 'if \\("'!'"\\(TRUE %in% is.na\\(mat.log2\\)\\)\\)' src/DEprot/R/run.diff.analyses.proDA.R"` (exit 0)
  - `/bin/zsh -lc "rg -n '"'^'"' src/DEprot/R/run.diff.analyses.proDA.R -m 43"` (exit 0)
  - `/bin/zsh -lc "rg -n -C 4 'expect_equal\\(unname\\(cls\\[\"P4\"\\]' src/DEprot/tests/testthat/test-missingness-diagnostic.R"` (exit 0)
  - `/bin/zsh -lc "rg -n -C 6 'imputation.map.*character matrix' src/DEprot/vignettes/articles/DEprot.overview.vignette.Rmd"` (exit 0)
  - `/bin/zsh -lc "rg -n -C 5 'MSE_mean.sq.residuals =' src/DEprot/R/compare.imp.methods.R"` (exit 0)
  - `/bin/zsh -lc "rg -n -C 5 'imputeKNN\\(as.matrix\\(cnt\\)' src/DEprot/R/impute.counts.R"` (exit 0)
  - `/bin/zsh -lc "rg '\"type\":\"command_execution\".*\"exit_code\":[0-9]' harness.log"` (exit 0)
  - `/bin/zsh -lc "rg '\"type\":\"command_execution\".*\"exit_code\":[0-9]' harness.log"` (exit 0)
  - `rg -o '^\{"type":"item.completed","item":\{"id":"[^"]+","type":"command_execution","command":"(?:[^"\\]|\\.)*"|"exit_code":[0-9]+,"status":"completed"\}\}$' harness.log` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

DEprot supports two-stage matrix imputation, with low-tail replacement for proteins that meet a within-group missingness threshold and a choice of methods for filling remaining gaps. It also exposes a proDA model that fits unimputed counts. The review found gaps in missing-value policies and checks, handling of group-aware replacements in differential testing, cell-level provenance, and imputation test assertions.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| MIS-STD-CHECKS | ✗ | Several paths check missing counts, but handling of infinities is incomplete. See 1. |
| MIS-STD-OPTIONS | ✗ | Imputation and censoring are selectable, but the entry points lack a user-selectable error or warned-ignore policy for missing cells. See 2. |
| MIS-UNB-LABELS | ✗ | Group-aware replacements can enter the differential test as ordinary measurements. See 3. |
| MIS-PRV-MARK | ✗ | The completed output retains counts and method metadata but lacks per-cell replacement flags. See 4. |
| MIS-STD-TEST | ✗ | Tests check completion and repeatability, but lack expected replacement values and targeted all-missing imputation assertions. See 5. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| matrix imputation | found | [`impute.counts(), randomize.missing.values()`](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L838-L846), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L375-L393) |
| left-censored imputation (e.g. down-shifted normal, minimum) | found | [`randomize.missing.values()`](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/randomize.missing.values.R#L87-L128), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L392-L405) |
| kNN or random-forest imputation | found | [`impute.counts(method = "kNN" or "missForest"; also "tKNN" and "corkNN")`](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L542-L629), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/impute.counts.Rd#L25-L30) |
| missingness-mechanism-specific imputation, chosen per value or per protein | found | [`randomize.missing.values() followed by impute.counts(which.data = "randomized")`](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/randomize.missing.values.R#L113-L146), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L409-L414) |
| hierarchical or within-batch imputation | unclear | [`randomize.missing.values(group.column = ...)`](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/randomize.missing.values.R#L74-L128), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L392-L399). A metadata column can define the groups used to select cells, but replacement values come from a single dataset-wide pool. The workflow only partly matches within-batch imputation. |
| model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout) | found | [`run.diff.analyses.proDA()`](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L475-L486), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L34-L43) |

New features (no row yet):

none

# Details

## 1. MIS-STD-CHECKS: Input checks and undefined values

The randomization step excludes missing values from its quantile and sampling pool and counts missing cells within groups. The missForest branch rejects protein rows with fewer than three observed entries. The proDA wrapper turns NaN into NA and checks detection counts before fitting. These checks address parts of G2.13 and G2.15. The randomization pool screens with `is.na()`, and the truncated and correlation kNN branches fix `rm.inf = FALSE`. The entry points expose no consistent way to handle positive and negative infinity, leaving G2.16 unmet.

- [Randomization quantile and pool](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/randomize.missing.values.R#L87-L95)
- [missForest input check](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L542-L552)
- [Truncated kNN dispatch](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L670-L675)
- [Correlation kNN dispatch](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L749-L754)
- [proDA NaN conversion and input checks](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L287-L312)
- [proDA eligibility checks](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L439-L447)

## 2. MIS-STD-OPTIONS: User choices for missing data

Users select the imputation algorithm and source counts with `impute.counts()`, satisfying G2.14c. Selecting `run.diff.analyses.proDA()` fits a censoring model on raw or normalized counts. The proDA errors for imputed input and missForest errors for sparse rows are fixed input rules. The documented interfaces provide neither a general error-on-missing policy nor an ignore-with-warning option for the same operation, leaving G2.14a and G2.14b unmet.

- [Imputation options](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/impute.counts.Rd#L6-L32)
- [proDA input options and model](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L23-L43)
- [proDA input errors and warnings](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L299-L312)
- [missForest minimum observations](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L542-L552)

## 3. MIS-UNB-LABELS: Group labels in imputation and testing

The ordinary matrix imputation step selects a count matrix. It can receive the randomized counts produced by `randomize.missing.values()`, which reads condition labels from `group.column` and uses within-condition missingness to determine which cells receive low-tail draws. Limma selects the completed matrix and fits it without cell weights or propagated imputation uncertainty. The separate proDA path preserves censoring uncertainty on unimputed data.

- [Group-aware selection and replacement](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/randomize.missing.values.R#L107-L131)
- [Randomized input to matrix imputation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L94-L112)
- [Imputed input to limma](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.limma.R#L214-L221)
- [Limma fitting calls](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.limma.R#L285-L293)
- [proDA censoring and uncertainty](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L34-L43)

## 4. MIS-PRV-MARK: Observed or imputed status in the output

The randomization and imputation stages retain separate count matrices and method metadata. A comparison with the source matrix can identify replacement locations. The separately returned missingness diagnostic provides a per-cell map of intended treatment for the selected input. Neither imputation step attaches an observed-or-imputed status to each output cell.

- [Randomization output slots](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/randomize.missing.values.R#L134-L146)
- [Imputation output slots](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L838-L846)
- [Diagnostic per-cell map](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/missingness.diagnostic.R#L450-L455)
- [Documented diagnostic map](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L490-L495)

## 5. MIS-STD-TEST: Known values and all-missing cases

The imputation tests assert completion, dimensions, method metadata and repeatability. The group-aware randomization test asserts that the call returns without error. The diagnostic suite asserts an all-missing classification, which exercises diagnosis. The benchmark compares masked measurements with reconstructed values, but its repository test asserts only successful execution. The reviewed imputation tests do not assert expected numerical replacements (G5.4) or behavior on an explicitly all-missing protein row or group (G5.8c).

- [missForest completion and structure assertions](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-impute.counts.R#L8-L28)
- [Fixed-seed assertion](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-impute.counts.R#L127-L136)
- [Randomization smoke test](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-data.manipulation.R#L53-L54)
- [Diagnostic edge-case assertion](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-missingness-diagnostic.R#L194-L200)
- [Benchmark comparison test](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-compare.imp.methods.R#L8-L9)
- [Comparison of measured and reconstructed values](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/compare.imp.methods.R#L651-L676)

# Defects noticed

- The percentage threshold is rounded down before comparison, so some group sizes can qualify with less than the documented minimum fraction. [Implementation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/randomize.missing.values.R#L118-L127), [Documented minimum fraction](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/randomize.missing.values.R#L5-L9).
- The imputation benchmark reports the square root of mean absolute residuals as RMSE. [Implementation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/compare.imp.methods.R#L673-L680), [Documented RMSE](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/compare.imp.methods.Rd#L54-L58).
- The proDA which.data help lists randomized and imputed counts, but the function rejects both. [Implementation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L299-L307), [Listed input types](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L25-L32).

# Not run

- Package installation, tests, vignettes and examples were not run under the skill's source-only rules. Numerical behavior and execution with optional dependencies were not verified.
- The exact Codex build and model ID were not exposed. The report uses the available harness and model family names.
