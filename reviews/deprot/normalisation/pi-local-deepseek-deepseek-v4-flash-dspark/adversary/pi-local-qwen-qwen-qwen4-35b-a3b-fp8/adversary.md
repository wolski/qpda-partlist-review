---
title: "DEprot — Normalisation: adversary review"
author: "wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: deprot
  part: normalisation
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: NRM-STD-DOC
      outcome: "confirmed"
      reason: "Both the MBQN reference and the prolfqua robust-scaling documentation are present at the cited lines. See 1."
    - criterion: NRM-UNB-LABELS
      outcome: "confirmed"
      reason: "normalize.counts reads only the count matrix and the prolfqua consequence is documented in the roxygen details and the vignette. See 2."
    - criterion: NRM-PRV-RAW
      outcome: "confirmed"
      reason: "raw.counts and norm.counts are separate slots and a test asserts raw.counts is unchanged. See 3."
    - criterion: NRM-STD-TEST
      outcome: "confirmed"
      reason: "No test in the repository compares normalised values with a reference; the cited tests assert structure only. See 4."
  feature_checks:
    - label: median or mean centring
      outcome: "confirmed"
      reason: "Median centring is applied and documented; the cited range is a comment block and the stronger evidence is the balancing.function parameter. See 5."
    - label: quantile normalisation
      outcome: "confirmed"
      reason: "normalize.counts calls MBQN::mbqnNRI and the overview vignette describes the method. See 6."
    - label: robust scaling (e.g. z-score with robust estimators)
      outcome: "confirmed"
      reason: "transformer$robscale() is applied when robust.scaling = TRUE and documented as median centring plus MAD scaling. See 7."
  not_run:
    - "DEprot, MBQN and prolfqua were not installed or executed, so no normalised value was reproduced; all findings are source-traced, as in the reviewed report."
    - "prolfqua is not part of the cloned components, so that transformer$robscale() really subtracts the sample median and divides by the MAD could not be verified in its own source; the claim rests on DEprot's own roxygen text and vignette."
    - "The pkgdown website and the generated docs/reference HTML outside the repository were not opened."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: deprot
> Part: normalisation
> Components, each to be cloned at the given version:
> - DEprot: https://github.com/sebastian-gregoricchio/DEprot at aadef39325590ac0bb627adf658de331054ec857
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: DEprot at `aadef39325590ac0bb627adf658de331054ec857` (`git -C src/DEprot rev-parse HEAD` returns that SHA; `git status --porcelain` is empty).
- Session read: the session shows the reviewer cloned the repository at the pinned SHA, then read `R/normalize.counts.R` (full file and `nl`), `R/run.diff.analyses.prolfqua.R` (lines 1-100, 1-50, 360-405 with `nl`), `R/classes.and.methods.R` (lines 1-50), `R/generate.mm.R` (lines 105-120, 400-470), `R/harmonize.batches.R`, `tests/testthat/test-normalizations.R` (full and lines 1-75), `tests/testthat/test-run.diff.analyses.prolfqua.R` (head and lines 20-29), `man/normalize.counts.Rd` (in ranges), `vignettes/DEprot.Rmd` (full), `vignettes/articles/DEprot.overview.vignette.Rmd` (lines 278-312, 1386-1402), plus greps for `normal`, `vsn|quantile`, `robust.scaling` and slot names across `R/`, `vignettes/`, `inst/`, `tests/` and `NAMESPACE`. Nothing of the tool was installed or executed; the tests were read, not run.
- Prompt check: `passed: the session's first user message equals the rendered prompt`; the prompt quoted in the report matches the session's first user message.

# Headline

All four verdicts are confirmed and all three found features are confirmed: every cited line range shows what the report says it shows, and the session opened every file it cites. The only weakness I found is evidential rather than substantive — the "median or mean centring" feature cites a six-line comment block in `run.diff.analyses.prolfqua.R` instead of the code that applies the transformation or the `balancing.function` parameter, and the actual centring arithmetic lives in `prolfqua`, outside the cloned components. No false feature claims, no unopened evidence, no defect claims in the report.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| NRM-STD-DOC | ✓ | confirmed | MBQN reference in `@description`/`@seealso` and prolfqua reference with assumptions at the cited lines. See 1. |
| NRM-UNB-LABELS | ✓ | confirmed | `normalize.counts` takes only the count matrix; the per-sample robust scaling and its consequence are documented. See 2. |
| NRM-PRV-RAW | ✓ | confirmed | Separate `raw.counts`/`norm.counts` slots, untouched raw counts, and an asserting test. See 3. |
| NRM-STD-TEST | ✗ | confirmed | No correctness test anywhere in `tests/testthat/`; the cited tests assert shape and bookkeeping only. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| median or mean centring | confirmed | Median centring of each sample is documented and applied; `balancing.function` also offers `"median"`/`"mean"`. See 5. |
| quantile normalisation | confirmed | `MBQN::mbqnNRI` is called on the raw count matrix; the vignette documents the method. See 6. |
| robust scaling (e.g. z-score with robust estimators) | confirmed | `robust.scaling = TRUE` triggers `transformer$robscale()`, documented as median centring plus MAD scaling. See 7. |

# Details

## 1. NRM-STD-DOC: references and assumptions are present at the cited lines

`R/normalize.counts.R` lines 3 and 10 carry the Brombacher *et al.* (Proteomics 2020) DOI twice — once in the `@description` ("tail-robust quantile normalization … using the MBQN package") and once in `@seealso` — and lines 6-8 define `balancing.function` and `NRI.RI.ratio.threshold` with the RI/NRI terms spelled out. The rendered man page repeats this at the exact cited range (`man/normalize.counts.Rd#L26-L28` is the `\description` block, `#L34-L36` the `\seealso`). The overview vignette at lines 288-296 states the method, the RI/NRI balancing and its purpose ("prevents an over-correction … supports the reduction of systematics"), which is an assumptions statement. For the second method, `run.diff.analyses.prolfqua.R#L3` links the prolfqua publication (J Proteome Research 2023) and lines 29-38 state the assumptions and consequences (fold change estimated on the rescaled space, second normalisation on already-normalised counts, `robust.scaling = FALSE`). Both criteria G1.0 and G1.3 are therefore met as claimed. I found no counter-evidence: the `@return` block and the vignette add nothing that contradicts this.

- [normalize.counts roxygen: description, parameters, seealso](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/normalize.counts.R#L3-L10)
- [man page description](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/normalize.counts.Rd#L26-L28)
- [prolfqua reference and robust-scaling assumptions](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.prolfqua.R#L3-L38)
- [overview vignette: MBQN description and assumptions](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L288-L296)

## 2. NRM-UNB-LABELS: no group labels in either normalisation path

`normalize.counts()` has a four-argument signature (`DEprot.object`, `balancing.function`, `NRI.RI.ratio.threshold`, `overwrite.normalization`) and at lines 60-63 passes only `as.matrix(DEprot.object@raw.counts)` to `MBQN::mbqnNRI`; nothing in the function body reads `@metadata` or any condition column. The report's cited range `#L59-L63` is exactly this call. In `run.diff.analyses.prolfqua`, the group column is registered as a model factor (`config$factors[["Group"]]`, lines 343/354) but the scaling factor at line 387 is `robscales$mads / mean(robscales$mads)` — a function of each sample's own MAD only, with no group term — and the application at lines 400-404 is a single per-sample transformation. The consequence is documented at lines 29-38 and again at vignette lines 1388-1400, including the `robust.scaling = FALSE` escape and the stored `scaling.factors`. The criterion's second clause ("documents the consequence for the test") is satisfied.

- [normalize.counts signature and mbqnNRI call](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/normalize.counts.R#L29-L63)
- [per-sample scaling factor, no group term](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.prolfqua.R#L382-L387)
- [documented consequence for the test](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L1388-L1400)

## 3. NRM-PRV-RAW: raw and normalised counts coexist

`R/classes.and.methods.R#L8-L15` documents `raw.counts` (line 8), `norm.counts` (line 9) and `normalized` (line 14) as distinct slots, and the `setClass` call at lines 27-40 registers them separately. `normalize.counts()` assigns only `@norm.counts`, `@normalized` and `@normalization.method` (lines 66-73) and returns the object; it never writes `@raw.counts`. The test at `tests/testthat/test-normalizations.R#L15-L16` asserts exactly the claimed property with a comment ("the raw counts must be left untouched"). One point the report could have added but does not need to: `normalize.counts()` also refuses to run when a normalised table already exists unless `overwrite.normalization = TRUE` (lines 47-56), which further protects `raw.counts`.

- [class slots raw.counts, norm.counts, normalized](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/classes.and.methods.R#L8-L15)
- [only norm.counts is written](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/normalize.counts.R#L65-L73)
- [test asserting raw.counts is unchanged](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-normalizations.R#L7-L17)

## 4. NRM-STD-TEST: no correctness test against known results

I searched all 48 files in `tests/testthat/` for normalisation correctness assertions, not just the file the report cites. `grep -rn "norm.counts" tests` returns only dimension, row/column-name and subsetting assertions (in `test-load.counts.R`, `test-samples.filter.R`, `test-import.*.R`, `test-impute.counts.R`, `test-plots-arguments.R`, `test-missingness-diagnostic.R`, `test-compare.ranking.R`, `test-proDA`, `test-classes-methods-extra.R`); `MBQN` appears in tests only as the string recorded in `normalization.method` (`test-normalizations.R#L24`). In `test-normalizations.R` the assertions at lines 7-77 are indeed type, dimension, name, parameter-storage, ggplot-class and error checks; line 37 only asserts that mean-balanced and unbalanced results *differ* (`expect_false(isTRUE(all.equal(...)))`) and lines 41-47 only check that the thresholds are recorded. `test-run.diff.analyses.prolfqua.R#L20-L26` is a `skip_if_not_installed("prolfqua")` no-error test. So G5.4 is unmet and the ✗ stands. The report's aside on G5.5 (MBQN is deterministic, so no seed requirement) is an inference the reviewer could not execute, but it is consistent with the code: `normalize.counts` sets no seed and takes no RNG argument.

- [structure and parameter assertions](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-normalizations.R#L7-L47)
- [boxplot, overwrite, raw-required and class checks](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-normalizations.R#L50-L77)
- [prolfqua test is a no-error test only](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-run.diff.analyses.prolfqua.R#L20-L26)

## 5. Feature "median or mean centring": confirmed, but the cited range is a comment block

The cited range `run.diff.analyses.prolfqua.R#L369-L374` does contain the words "the median of the sample is subtracted", but lines 369-373 are an inline comment and line 374 is `transformer = …lfqdata$get_Transformer()`; the centring itself happens at line 401 (`transformer$robscale()`), inside `prolfqua`. The documentation link `#L29-L38` does describe the median subtraction, and the session shows the reviewer read lines 360-405 of this file, so the evidence was opened and is not misattributed. I confirm the feature on a stronger basis the report did not use: `normalize.counts()` exposes `balancing.function`, which MBQN applies to balance "the median (or mean) intensity of features (rows)" (vignette line 288), and the recorded parameter can be `"median"`, `"mean"` or `NULL` (`normalize.counts.R#L6`, `#L61`, `#L69-L73`; `generate.mm.R#L409-L423`). The label is satisfied — median centring is offered, mean centring is offered through the balancing function, and the sample-level median centring of the prolfqua step is documented — but a reader following only the cited lines would find a comment rather than an implementation.

- [cited range: comment plus get_Transformer()](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.prolfqua.R#L369-L374)
- [where the transformation is actually applied](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.prolfqua.R#L400-L404)
- [median/mean balancing function offered by normalize.counts](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/normalize.counts.R#L59-L73)

## 6. Feature "quantile normalisation": confirmed

`R/normalize.counts.R#L59-L73` contains the `MBQN::mbqnNRI()` call with `FUN = balancing.function` and `low_thr = NRI.RI.ratio.threshold` (lines 60-63) and the recording of `"Quantile normalization"` in `@normalization.method` (lines 68-73). `@importFrom MBQN mbqnNRI` is declared at line 16, so this is the documented entry point rather than an internal helper. The documentation link is accurate: overview vignette lines 288-296 name the Modified Balanced Quantile Normalization, link the MBQN package and Brombacher *et al.*, and show `normalize.counts()` in use at lines 290-296. The quick-start vignette (lines 60-71) shows the same call.

- [mbqnNRI call and method record](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/normalize.counts.R#L59-L73)
- [vignette: MBQN quantile normalisation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L288-L296)

## 7. Feature "robust scaling (e.g. z-score with robust estimators)": confirmed

`R/run.diff.analyses.prolfqua.R#L400-L401` is exactly the cited code: `if (isTRUE(robust.scaling)) lfqpro = … transformer$robscale()$lfq`, with `lfqpro = … transformer$lfq` in the else branch. The default is `TRUE` (line 13 documents `Default: \code{TRUE}`) and the parameter description names the estimator explicitly ("median centering and MAD scaling of each sample"), matching the label. The surrounding code at lines 379-398 reads `robscales$mads` and `robscales$medians`, stores per-sample `scaling.factor` values and warns when a factor deviates more than 15% from unity, which is more instrumentation than the label requires. As for the median or mean centring check, the arithmetic lives in `prolfqua`'s transformer, which is not among the cloned components, so the claim that `robscale()` is a median/MAD rescaling rests on DEprot's own documentation; that documentation is unambiguous and internally consistent across the roxygen block, the vignette and the stored scaling factors.

- [robscale() applied under robust.scaling](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.prolfqua.R#L400-L404)
- [parameter documentation naming median centering and MAD scaling](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.prolfqua.R#L13-L13)
- [scaling factors recorded and warned about](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.prolfqua.R#L382-L395)

# Not run

- DEprot, MBQN and prolfqua were not installed or executed, so no normalised value was reproduced; all findings are source-traced, as in the reviewed report.
- `prolfqua` is not among the cloned components, so that `transformer$robscale()` really subtracts the sample median and divides by the MAD could not be verified in its own source; the claim rests on DEprot's roxygen text and vignette.
- The pkgdown website and any generated `docs/reference/*.html` outside the repository were not opened.
- The `harmonize.batches()` (HarmonizR) path was not re-judged: the reviewed report defers it to the technical-effect-correction part, and I did not re-open that argument.