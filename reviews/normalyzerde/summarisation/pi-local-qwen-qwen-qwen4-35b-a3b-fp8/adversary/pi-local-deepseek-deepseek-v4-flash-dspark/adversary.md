---
title: "normalyzerde — Summarisation: adversary review"
author: "QPDA adversary reviewer (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-08
qpda:
  schema: 1
  kind: adversary
  tool: normalyzerde
  part: summarisation
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: SUM-STD-DOC
      outcome: "confirmed"
      reason: "The package has no summarisation method; NAMESPACE exports, the README workflow and the `normalyzer` steps show no roll-up. See 1."
    - criterion: SUM-UNB-LABELS
      outcome: "confirmed"
      reason: "No summarisation step exists, and `reduceTechnicalReplicates` aggregates columns (samples), never rows. See 2."
    - criterion: SUM-PRV-LINK
      outcome: "confirmed"
      reason: "No roll-up is performed so no precursor/peptide-to-protein link is created; the MaxQuant parser keeps the input rows and annotation columns as they are. See 3."
    - criterion: SUM-STD-TEST
      outcome: "confirmed"
      reason: "No summarisation methods exist to test; `test_preparsers.R` is empty (0 lines) and no aggregation test exists. See 4."
  feature_checks: []
  not_run:
    - "No R code was executed: the tool's package, its dependencies and its tests were not installed or run, so runtime behaviour of the input parsers and of the pipeline was not observed."
    - "The web front end (https://quantitativeproteomics.org/normalyzerde) was not contacted; only the repository at the pinned commit was inspected."
    - "`inst/extdata/mq_peptides_100.txt` was not exercised through the parser, so the peptide-input path was assessed from source only."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: normalyzerde
> Part: summarisation
> Components, each to be cloned at the given version:
> - NormalyzerDE: https://github.com/ComputationalProteomics/NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: NormalyzerDE at `172959e0bd190b656dd78f94e7cf3799df61f06d` (`git -C src/NormalyzerDE rev-parse HEAD` returned the same SHA).
- Session read: the reviewer's session shows it opened `R/preparsers.R`, `R/inputVerification.R` (lines 1-80), `R/NormalyzerDE.R` (lines 1-95 and 95-165), `R/calculateStatistics.R` (lines 1-60), `R/normMethods.R` (lines 245-300), `NAMESPACE`, `README.md` (first 120 lines), `vignettes/vignette.Rmd` (first 140 lines), `man/loadData.Rd`, `tests/testthat/test_preparsers.R`, and ran keyword sweeps over `R/`, `vignettes/`, `README.md`, `man/` and `tests/` for summarisation, peptide/protein, aggregation and roll-up terms. Every evidence link cited in the report was opened in that session. No R, test, build or example execution is shown; the only commands run were `git`, `ls`, `grep`, `nl`, `head`, `sed`, `wc`, `cat -A`, `find` and YAML-parsing `python`/`ruby` one-liners.
- Prompt check: passed (from `input/prompt_check.txt`: "passed: the session's first user message equals the rendered prompt").

# Headline

All four verdicts in the reviewed report are `"not claimed"`, and each is confirmed against the code at the pinned commit: NormalyzerDE performs no peptide/precursor-to-protein roll-up anywhere in its normalisation or differential-expression pipelines, so there is nothing to document, no group-label question, no provenance link and no test to assess. The report found no features and proposed no new features, so there are no feature checks to dispute; the one `"unclear"` feature (peptide-level input) is out of scope for feature checking per the skill and does not constitute a found feature or a false claim.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| SUM-STD-DOC | not claimed | confirmed | No summarisation method exists to document; NAMESPACE, README and `normalyzer` show no roll-up. |
| SUM-UNB-LABELS | not claimed | confirmed | No summarisation step; `reduceTechnicalReplicates` collapses samples (columns), not rows. |
| SUM-PRV-LINK | not claimed | confirmed | No roll-up, so no precursor/peptide-to-protein link; parser keeps input rows and annotation as columns. |
| SUM-STD-TEST | not claimed | confirmed | No summarisation methods, hence nothing tested; `test_preparsers.R` is empty. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| (none found / none proposed) | — | The report contains no feature with status `"found"` and an empty `new_features`, so there are no feature checks. |

# Details

## 1. SUM-STD-DOC: no summarisation method exists to document

The criterion asks that each summarisation method be documented with a primary reference and assumptions. I searched the pinned commit for any function that rolls precursor/peptide values up to proteins. The export list (`NAMESPACE`, lines 3-30) contains normalisation methods, statistics/evaluation helpers, plotting and output writers, plus `reduceTechnicalReplicates`; nothing aggregates the rows of the matrix. The `normalyzer` roxygen block (`R/NormalyzerDE.R` lines 7-20) lists steps 1-6 (load, verify, normalise, analyse, write matrices, plots) with no roll-up, and the README workflow (`README.md` lines 100-115) likewise goes from input verification straight to normalisation. Keyword sweeps for "summaris/summariz", "peptide", "precursor", "LFQ", "polish", "aggregate", "roll-up", "top-N" and "maxlfq" returned only the MaxQuant format names and unrelated identifiers (`calculateSummarizedCorrelationVector`, `paste(..., collapse=)`). With no method present, the criterion has nothing to judge, so `"not claimed"` is the correct verdict. All three cited links were opened by the reviewer and show the claimed content.

- [NAMESPACE — full export list, no summarisation function](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/NAMESPACE#L1-L35)
- [README.md — documented workflow of the package](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L100-L115)
- [R/NormalyzerDE.R — `normalyzer` documented steps 1-6](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L1-L21)

## 2. SUM-UNB-LABELS: no summarisation step in which group labels could be used

The criterion asks whether summarisation uses group labels. Because no summarisation exists, the question does not arise, and `"not claimed"` is correct. The pipeline reads the data, verifies it against the design matrix (sample/group columns) and goes directly to normalisation; group labels are consumed later in the statistics, not in any row aggregation. The one aggregation-like exported function, `reduceTechnicalReplicates` (`R/calculateStatistics.R` lines 32-60), collapses *columns* (technical-replicate samples) into per-replicate means via `rowMeans(dataMat[, inds, drop=FALSE])` and never touches rows; its documented arguments are a technical-replicate column and a sample column, with no group column. Both cited links were opened by the reviewer and show the claimed content.

- [R/NormalyzerDE.R — Step 1 load/verify, Step 2 normalisations](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L123-L165)
- [R/calculateStatistics.R — `reduceTechnicalReplicates` documented signature and body](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L1-L60)

## 3. SUM-PRV-LINK: no protein value is produced from precursors or peptides

The criterion asks whether each summarised protein value keeps its link to the contributing precursors/peptides. Since there is no roll-up, no such link is created, and `"not claimed"` is correct. `maxQuantToNormalyzer` (`R/preparsers.R` lines 14-49) selects the `Intensity.*` columns and a fixed set of annotation columns and returns the rows as they were in the input; it builds no mapping from precursors/peptides to a summarised protein. For `inputFormat="maxquantpep"` it is invoked with `protLevel=FALSE` (`R/inputVerification.R` lines 20-21), keeping peptide rows as ordinary matrix features. The only aggregation in the package (`reduceTechnicalReplicates`) reduces over samples, not features. Both cited links were opened by the reviewer and show the claimed content. (One minor inaccuracy in the report's wording: the annotation column it names, `Leading.razor.protein`, is the code's expected column; the bundled `mq_peptides_100.txt` uses the space-separated header `Leading razor protein`. This does not affect the verdict, which rests on the absence of a roll-up.)

- [R/preparsers.R — `maxQuantToNormalyzer` keeps input rows and annotation columns as they are](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/preparsers.R#L14-L49)
- [R/calculateStatistics.R — `reduceTechnicalReplicates` aggregates over samples, not features](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L32-L60)

## 4. SUM-STD-TEST: no summarisation method to test

The criterion asks that summarisation methods be tested against known results and edge cases (single peptide, all-missing). There is no such method, and no test for one, so `"not claimed"` is correct. The test suite covers `analyzeResults`, `calculateStatistics`, `higherOrderNormMethods`, `inputVerification`, `normMethods` and `utils`; `test_preparsers.R` is present but empty (0 lines). The only robust-linear-regression code is `performGlobalRLRNormalization` (`R/normMethods.R` lines 253-297), a per-sample normalisation that regresses each sample column against row medians — not a per-protein summarisation. Both cited links were opened by the reviewer and show the claimed content.

- [R/normMethods.R — the only robust-linear-regression code is a per-sample normalisation, not a per-protein summarisation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L253-L297)
- [R/preparsers.R — the parsers whose test file is empty](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/preparsers.R#L2-L49)

# Not run

- No R code was executed: the tool's package, its dependencies and its tests were not installed or run, so the runtime behaviour of the input parsers and of the pipeline steps was not observed. All findings are from reading source, documentation and test files.
- The web front end referenced in `README.md` was not contacted; only the repository at the pinned commit was reviewed.
- `inst/extdata/mq_peptides_100.txt` was not exercised through the parser, so the peptide-input path was assessed from source only.
