---
title: "normalyzerde — Normalisation: adversary review"
author: "qpda adversary review run (unattended) (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: "2026-12-09"
qpda:
  schema: 1
  kind: adversary
  tool: normalyzerde
  part: normalisation
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: NRM-STD-DOC
      outcome: "confirmed"
      reason: "No method page carries a \\references section and the vignette cites no per-method literature; the README list (L72-L90) holds primary references but is not tied to methods, so the ✗ is supported. See 1."
    - criterion: NRM-UNB-LABELS
      outcome: "confirmed"
      reason: "performNormalizations (R/NormalyzerResults.R L93-L208) uses only filterrawdata(nds), retentionTimes(nds) and isTinyRun(nds); every normMethods function takes only rawMatrix (plus noLogTransform/retentionTimes). Group labels enter only normalyzerDE. See 2."
    - criterion: NRM-PRV-RAW
      outcome: "confirmed"
      reason: "The NormalyzerResults class keeps an nds slot (R/NormalyzerResults.R L15-L19) and writeNormalizedDatasets (R/outputUtils.R L21-L91) writes submitted_rawdata.txt (default rawdataName L14) beside each <Method>-normalized.txt. See 3."
    - criterion: NRM-STD-TEST
      outcome: "confirmed"
      reason: "test_normMethods.R asserts hardcoded expected column sums and dims for all nine methods on a fixed subset, test_higherOrderNormMethods.R tests the RT functions and helpers, and grep for set.seed/runif/rnorm/sample( in the normalisation R files returns nothing. See 4."
  feature_checks:
    - label: choice among several normalisation methods
      outcome: "confirmed"
      reason: "normMethods (R/normMethods.R L23-L42) calls performNormalizations (R/NormalyzerResults.R L93-L208), which runs the full method set; README L23-L25 documents method selection. See 5."
    - label: median or mean centring
      outcome: "confirmed"
      reason: "medianNormalization (L88-L108) and meanNormalization (L122-L141) ratio-scale to a common median/mean and return log2; man/medianNormalization.Rd describes it. The 'centring in log space' reading of divide-then-log2 is fair. See 6."
    - label: quantile normalisation
      outcome: "confirmed"
      reason: "performQuantileNormalization (L177-L189) delegates to preprocessCore::normalize.quantiles; man/performQuantileNormalization.Rd describes it and states the identical-distribution assumption. See 7."
    - label: variance-stabilising normalisation
      outcome: "confirmed"
      reason: "performVSNNormalization (L156-L161) delegates to vsn::justvsn; man/performVSNNormalization.Rd describes the VSN goal. See 8."
    - label: robust scaling (e.g. z-score with robust estimators)
      outcome: "confirmed"
      reason: "performSMADNormalization (L202-L219) subtracts the column median and divides by column MAD; it is exported (NAMESPACE L23), documented and tested (test_normMethods.R L148), and the report correctly notes it is commented out of the default pipeline at R/NormalyzerResults.R L130. See 9."
    - label: retention-time-segmented normalisation
      outcome: "confirmed"
      reason: "getRTNormalizedMatrix (L33-L122) and getSmoothedRTNormalizedMatrix (L245-L277) exist; the pipeline emits RT-median/RT-mean/RT-Loess/RT-VSN (R/NormalyzerResults.R L144-L192); vignette L132-L224 documents it. Label neutral, not covered by an existing row. See 10."
    - label: global intensity (total-sum) normalisation
      outcome: "confirmed"
      reason: "globalIntensityNormalization (L56-L74) exists, is exported and documented; label neutral, no existing row covers it. See 11."
    - label: cyclic loess normalisation
      outcome: "confirmed"
      reason: "performCyclicLoessNormalization (L234-L251) delegates to limma::normalizeCyclicLoess; documented in man/performCyclicLoessNormalization.Rd; label neutral, no existing row covers it. See 12."
    - label: global robust-linear-regression normalisation
      outcome: "confirmed"
      reason: "performGlobalRLRNormalization (L265-L297) fits MASS::rlm against the row medians; documented in man/performGlobalRLRNormalization.Rd; label neutral, no existing row covers it. See 13."
  not_run:
    - "The tool and its tests were not installed or executed (read-only ground rule), so the hardcoded expected column sums in the test files were not re-executed; they were inspected only."
    - "The online server at quantitativeproteomics.org (README L21) was not inspected; no component for it was provided."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: normalyzerde
> Part: normalisation
> Components, each to be cloned at the given version:
> - NormalyzerDE: https://github.com/ComputationalProteomics/NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d (`git rev-parse HEAD` returned the same SHA).
- Session read: the reviewer read the qpda-review SKILL, partlist.yaml, report-template, standards/general.md; cloned the repo; then inspected R/normMethods.R, R/NormalyzerResults.R, R/NormalyzerDE.R, R/outputUtils.R, R/higherOrderNormMethods.R, README.md, vignettes/vignette.Rmd, tests/testthat/test_normMethods.R, tests/testthat/test_higherOrderNormMethods.R, man/performQuantileNormalization.Rd, man/performVSNNormalization.Rd, man/performSMADNormalization.Rd, man/medianNormalization.Rd, man/globalIntensityNormalization.Rd, man/NormalyzerResults.Rd, man/writeNormalizedDatasets.Rd; ran grep/nl/sed/wc/cat (NAMESPACE) commands and a `grep -ln "references" man/*.Rd` check; it did not install or execute the tool. All tool calls were read-only inspection.
- Prompt check: passed (input/prompt_check.txt: "passed: the session's first user message equals the rendered prompt").

# Headline

All four verdicts and all nine feature checks (five found, four new) are confirmed against the code at the pinned commit; no false claim and no dispute. The reviewer did not install or run the tool (read-only), and every cited evidence link corresponds to code that exists at the pinned commit; the two documentation/code contradictions it lists under Defects noticed are real.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| NRM-STD-DOC | ✗ | confirmed | No `\references` in any man page, no per-method citation in the vignette; README list untied to methods. |
| NRM-UNB-LABELS | ✓ | confirmed | performNormalizations and every norm method consume only the raw matrix/retention times; group labels enter only normalyzerDE. |
| NRM-PRV-RAW | ✓ | confirmed | nds slot retained; submitted_rawdata.txt written beside each `<Method>-normalized.txt`. |
| NRM-STD-TEST | ✓ | confirmed | All nine methods tested against hardcoded expected column sums/dims; no random component in the normalisation code. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| choice among several normalisation methods | confirmed | normMethods → performNormalizations runs the full set; README documents selection. |
| median or mean centring | confirmed | medianNormalization/meanNormalization ratio-scale to a common median/mean and log2; documented. |
| quantile normalisation | confirmed | performQuantileNormalization delegates to preprocessCore; documented. |
| variance-stabilising normalisation | confirmed | performVSNNormalization delegates to vsn::justvsn; documented. |
| robust scaling (e.g. z-score with robust estimators) | confirmed | performSMADNormalization (median/MAD) exported, documented, tested; excluded from the default pipeline as noted. |
| retention-time-segmented normalisation | confirmed | getRTNormalizedMatrix/getSmoothedRTNormalizedMatrix exist and run as RT-median/mean/Loess/VSN; documented. |
| global intensity (total-sum) normalisation | confirmed | globalIntensityNormalization exists, exported, documented. |
| cyclic loess normalisation | confirmed | performCyclicLoessNormalization delegates to limma; documented. |
| global robust-linear-regression normalisation | confirmed | performGlobalRLRNormalization fits MASS::rlm against row medians; documented. |

# Details

## 1. NRM-STD-DOC: no per-method primary reference

I verified the report's claim. `grep -rln '\\references' man/` returns nothing, so no man page carries a reference section. The vignette has no `\cite`, `references`, `Huber`, `Bolstad`, `Ritchie` or `Lyutvinskiy` strings. The README's reference list ([README.md L72-L90](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L72-L90)) does contain primary references (Bolstad/preprocessCore L74, Huber/VSN L78-L80, Ritchie/limma L86, Lyutvinskiy L84), but it is a single untied list. The reviewer acknowledged these references yet judged them not tied to methods; under "Each method is documented with a primary reference and its assumptions", the ✗ is supported. The quantile method does state its assumption ([man/performQuantileNormalization.Rd L18-L22](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/performQuantileNormalization.Rd#L18-L22)), and VSN states its goal ([man/performVSNNormalization.Rd L16-L20](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/performVSNNormalization.Rd#L16-L20)), matching the report's description.

## 2. NRM-UNB-LABELS: group labels do not enter normalisation

`performNormalizations` ([R/NormalyzerResults.R L93-L208](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L93-L208)) only calls `filterrawdata(nds)`, `retentionTimes(nds)` and `isTinyRun(nds)`; none carries group labels. Every method in [R/normMethods.R](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L56) takes `rawMatrix` (plus `noLogTransform`), and the RT functions take `rawMatrix`/`retentionTimes` ([R/higherOrderNormMethods.R L33-L38](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/higherOrderNormMethods.R#L33-L38)). Group labels (`groupColName`, `condCol`) appear only in the separate differential-expression entry point `normalyzerDE` ([R/NormalyzerDE.R L268](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L268)). Verdict ✓ confirmed.

## 3. NRM-PRV-RAW: unnormalised values are kept

The `NormalyzerResults` class holds an `nds` slot ([R/NormalyzerResults.R L15-L19](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L15-L19)); `writeNormalizedDatasets` writes each normalised matrix as `<Method>-normalized.txt` and the raw matrix as `submitted_rawdata.txt` ([R/outputUtils.R L81-L90](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/outputUtils.R#L81-L90), default `rawdataName` at [L14](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/outputUtils.R#L14)). It is called by `normalyzer()` at [R/NormalyzerDE.R L180](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L180), and the default file name is documented in [man/writeNormalizedDatasets.Rd L13-L14](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/writeNormalizedDatasets.Rd#L13-L14). Verdict ✓ confirmed.

## 4. NRM-STD-TEST: correctness tests exist for every method

[test_normMethods.R](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_normMethods.R#L13-L254) has a `test_that` for globalIntensity, median, mean, VSN, quantile, SMAD, cyclic loess, global RLR and no-normalisation, each asserting dimensions and hardcoded expected column sums on a fixed subset of example data (L3-L11). [test_higherOrderNormMethods.R](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_higherOrderNormMethods.R#L18-L155) tests the RT functions and helpers. `grep -rn "set.seed\|runif\|rnorm\|sample(" R/normMethods.R R/higherOrderNormMethods.R R/NormalyzerResults.R` returns nothing, so there is no random component to seed. The report's caveats (stored-output expectations rather than an independent reference; dimension/column-sum assertions) are correctly framed as notes, not verdict-changing. Verdict ✓ confirmed.

## 5. choice among several normalisation methods

`normMethods` ([R/normMethods.R L23-L42](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L23-L42)) calls `performNormalizations` ([R/NormalyzerResults.R L93-L208](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L93-L208)), which runs the full method set; the chosen matrix is passed to `normalyzerDE` via `dataPath` ([R/NormalyzerDE.R L268](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L268)). README [L23-L25](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L23-L25) documents the selection workflow. Confirmed.

## 6. median or mean centring

`medianNormalization` ([R/normMethods.R L88-L108](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L88-L108)) and `meanNormalization` ([L122-L141](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L122-L141)) ratio-scale each column to a common median/mean and log2-transform; in log space this is centring on the column median/mean. Documented in [man/medianNormalization.Rd](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/medianNormalization.Rd#L1-L29). Confirmed.

## 7. quantile normalisation

`performQuantileNormalization` ([R/normMethods.R L177-L189](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L177-L189)) delegates to `preprocessCore::normalize.quantiles`; documented in [man/performQuantileNormalization.Rd](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/performQuantileNormalization.Rd#L1-L26). Confirmed.

## 8. variance-stabilising normalisation

`performVSNNormalization` ([R/normMethods.R L156-L161](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L156-L161)) delegates to `vsn::justvsn`; documented in [man/performVSNNormalization.Rd](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/performVSNNormalization.Rd#L1-L24). Confirmed.

## 9. robust scaling (z-score with robust estimators)

`performSMADNormalization` ([R/normMethods.R L202-L219](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L202-L219)) subtracts the column median and divides by column MAD (a robust z-score); it is exported (NAMESPACE L23), documented in [man/performSMADNormalization.Rd](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/performSMADNormalization.Rd#L1-L27), tested ([test_normMethods.R L148-L173](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_normMethods.R#L148-L173)), and correctly noted as commented out of the default pipeline at [R/NormalyzerResults.R L130](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L130). Confirmed.

## 10. retention-time-segmented normalisation

`getRTNormalizedMatrix` ([R/higherOrderNormMethods.R L33-L122](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/higherOrderNormMethods.R#L33-L122)) and `getSmoothedRTNormalizedMatrix` ([L245-L277](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/higherOrderNormMethods.R#L245-L277)) exist; the pipeline emits RT-median, RT-mean, RT-Loess and RT-VSN ([R/NormalyzerResults.R L144-L192](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L144-L192)); documented in [vignettes/vignette.Rmd L132-L224](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L132-L224). Label is neutral and no existing normalisation row covers it. Confirmed.

## 11. global intensity (total-sum) normalisation

`globalIntensityNormalization` ([R/normMethods.R L56-L74](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L56-L74)) exists, is exported and documented in [man/globalIntensityNormalization.Rd](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/globalIntensityNormalization.Rd#L1-L29). Label is neutral and not covered by an existing row. Confirmed.

## 12. cyclic loess normalisation

`performCyclicLoessNormalization` ([R/normMethods.R L234-L251](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L234-L251)) delegates to `limma::normalizeCyclicLoess`; documented in [man/performCyclicLoessNormalization.Rd](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/performCyclicLoessNormalization.Rd#L1-L25). Label neutral, not covered by an existing row. Confirmed.

## 13. global robust-linear-regression normalisation

`performGlobalRLRNormalization` ([R/normMethods.R L265-L297](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L265-L297)) fits `MASS::rlm` against the row medians; documented in [man/performGlobalRLRNormalization.Rd](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/performGlobalRLRNormalization.Rd#L1-L24). Label neutral, not covered by an existing row. Confirmed.

# Not run

- The tool and its tests were not installed or executed (read-only ground rule), so the hardcoded expected column sums in the test files were not re-executed; they were inspected only.
- The online server at quantitativeproteomics.org (README L21) was not inspected; no component for it was provided.
