---
title: "normalyzerde — Transparency: adversary review"
author: "wolski (AI-assisted, pi 1.8.0 / Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: normalyzerde
  part: transparency
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: TRN-PRV-VALUE
      outcome: "confirmed"
      reason: "No imputation code exists and all filtering is whole-row/whole-column removal recorded only as console messages; outputs are plain matrices. See 1."
    - criterion: TRN-PRV-STEP
      outcome: "confirmed"
      reason: "The only file writes in R/ are result tables; no parameter or metadata file is written anywhere in the codebase. See 2."
    - criterion: TRN-STD-REPRO
      outcome: "confirmed"
      reason: "Outside R/ and tests the repository contains only the usage vignette on tiny example data and pre-generated example outputs; no code reproduces the publication's results. See 3."
  feature_checks:
    - label: automated per-step visual QC
      outcome: "confirmed"
      reason: "generatePlots writes a full automated QC page sequence and generateStatsReport the p-value histogram report, both documented in the vignette. See 4."
    - label: analysis report (HTML or PDF)
      outcome: "confirmed"
      reason: "setupPlotting opens a PDF device and writeReportAsPngs switches to per-page PNGs; only the PDF half of the label applies, no HTML report exists. See 5."
  not_run:
    - "The online servers (quantitativeproteomics.org / normalyzerde.serve.scilifelab.se) were not inspected, consistent with the report; any transparency features they add could not be checked."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: normalyzerde
> Part: transparency
> Components, each to be cloned at the given version:
> - NormalyzerDE: https://github.com/ComputationalProteomics/NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d
- Session read: the session (pi format, 150 lines) shows the reviewer read the qpda-review skill files, cloned the repository at the pinned SHA (rev-parse confirmed `172959e0bd190b656dd78f94e7cf3799df61f06d`), then read README.md, vignettes/vignette.Rmd, DESCRIPTION, man/generatePlots.Rd, man/generateStatsReport.Rd, and the R files outputUtils.R, NormalyzerDE.R, printPlots.R, printMeta.R, generatePlots.R, calculateStatistics.R, NormalyzerDataset.R, NormalyzerStatistics.R, inputVerification.R, utils.R, analyzeResults.R; ran grep searches ("imput", filter/remove/omit, write/sessionInfo/params, generatePlots/report/pdf in tests), a full file listing, and nl/sed range inspections of every cited evidence range; validated report.md YAML with ruby; edited report.md once; `git status --porcelain` showed the clone clean. No installation or execution of the tool appears; the commands match the report's Method section. No prompt-injection text was found in the repository.
- Prompt check: passed — "passed: the session's first user message equals the rendered prompt"

# Headline

All 3 verdicts are confirmed and both found features are confirmed; there are no false feature claims. One minor imprecision: the report's phrase "a search for 'imput' across the repository returns no matches" is not literally true (the NEWS changelog mentions "imputed values" in a bug-fix note), but no imputation code exists anywhere, so the verdict stands.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TRN-PRV-VALUE | ✗ | confirmed | No imputation exists; filtering removes whole rows/columns with only console messages; outputs carry no provenance. See 1. |
| TRN-PRV-STEP | ✗ | confirmed | The report front page records project, version, date and citation, but the only file writes in R/ are result tables; no parameters are recorded. See 2. |
| TRN-STD-REPRO | ✗ | confirmed | No reproduction code for the 2018 publication exists in the repository; only tests, a usage vignette and pre-generated artifacts. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| automated per-step visual QC | confirmed | generatePlots (L107-L173) writes the automated QC page sequence; generateStatsReport (L135-L150) the stats report; vignette documents both. See 4. |
| analysis report (HTML or PDF) | confirmed | setupPlotting opens a PDF device, writeReportAsPngs switches to PNG; the PDF side of the label holds, no HTML report exists. See 5. |

# Details

## 1. TRN-PRV-VALUE: per-value history not recorded

I verified every cited range at the pinned commit. `filterOnlyNARows` ([R/inputVerification.R#L256-L267](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L256-L267)) removes all-NA rows with only a `message()`; `getLowCountSampleFiltered` ([R/inputVerification.R#L488-L533](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L488-L533)) drops whole low-abundance columns with a `warning()`/`stop()`; `filterLowRep` ([R/utils.R#L186-L203](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L186-L203)) returns only the filtered data frame. In the DE step, `naFilterContrast` ([R/NormalyzerStatistics.R#L250](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L250)) is used once, at L324, only to place NA results, and is never stored in the object. The writers ([R/outputUtils.R#L77-L90](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/outputUtils.R#L77-L90), [R/calculateStatistics.R#L79-L110](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L79-L110)) emit plain tables. My own repo-wide grep for "imput" matches only NEWS L55, a changelog bug-fix note about input datasets containing fixed imputed values, not tool code; the report's claim that the search "returns no matches" is literally imprecise (the session's grep excluded the extension-less NEWS file), but the substantive claim — no imputation, no per-value history in any output — holds. Verdict ✗ confirmed.

## 2. TRN-PRV-STEP: processing step parameters not recorded

The report front page code matches the cited range ([R/generatePlots.R#L250-L292](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/generatePlots.R#L250-L292)): project name, "NormalyzerDE (ver ...)", creation date, citation. The cited parameter lists exist ([R/NormalyzerDE.R#L92-L107](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L92-L107), [R/NormalyzerDE.R#L268-L271](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L268-L271)). An independent grep over all of R/ for `write.table`, `write.csv`, `writeLines`, `saveRDS`, `serializeSettings`, `dput` or "config" finds only three writes, all result tables (NormalyzerDE.R L314, outputUtils.R L77 and L84); no parameter or metadata file is ever written. Verdict ✗ confirmed.

## 3. TRN-STD-REPRO: publication reproduction code absent

README L25 carries the performance claim exactly as quoted. A full file listing at the pinned commit shows that outside `R/` and `tests/testthat/` the repository contains only data files, man pages, a CITATION, the pre-generated `inst/extdata/stat_runs/` artifacts, and `vignettes/vignette.Rmd`. The vignette runs the pipeline on `inst/extdata/tiny_design.tsv` / `tiny_data.tsv` (vignette.Rmd L81-L82), a usage walkthrough, not a reproduction of the publication's results. No script or code reproducing the 2018 paper's comparisons exists. Verdict ✗ confirmed.

## 4. automated per-step visual QC: implementation and documentation verified

`generatePlots` ([R/generatePlots.R#L107-L173](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/generatePlots.R#L107-L173)) automatically writes a page sequence covering sample setup, outlier detection, replicate variation, and the normalization-evaluation plots, closing the device at L172. `generateStatsReport` ([R/calculateStatistics.R#L135-L150](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L135-L150)) sets up the stats report. The documentation links match: vignette.Rmd L270-L276 ("Step 5: Generate evaluation plots") and L307-L317 ("Step 3: Generate final matrix and output") both call the respective functions. The session shows the reviewer opened every cited range. Confirmed.

## 5. analysis report (HTML or PDF): PDF side holds, no HTML exists

The evidence ranges check out: `setupPlotting` opens a PDF device ([R/generatePlots.R#L194-L217](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/generatePlots.R#L194-L217)), `normalyzer` calls `generatePlots(..., writeAsPngs=writeReportAsPngs)` ([R/NormalyzerDE.R#L183-L186](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L183-L186)) and `normalyzerDE` calls `generateStatsReport(..., writeAsPngs=writeReportAsPngs)` ([R/NormalyzerDE.R#L313-L316](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L313-L316)); `writePage` ([R/generatePlots.R#L175-L184](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/generatePlots.R#L175-L184)) switches per-page to PNG. The documentation link (NormalyzerDE.R L18-L20) states results are written to a PDF report. One nuance: a repo-wide search finds no HTML report generation anywhere (the only "html" hit is the vignette's own output format), so the "HTML or PDF" label is satisfied only by its PDF side; since the label is an "or" category row from the part list and the report's implementation description is accurate (PDF, with a PNG option), I confirm rather than dispute.

# Not run

- The online servers (quantitativeproteomics.org / normalyzerde.serve.scilifelab.se) were not inspected; any transparency features they add could not be checked, consistent with the report's own Not run section.
- The report's two "Defects noticed" entries were not part of the verdict/feature checks required of this adversary review; I did spot-check the second one (NormalyzerDataset constructor selects only sample columns at [R/NormalyzerDataset.R#L71](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDataset.R#L71) while the slot doc at L13-L14 promises low-abundance rows removed) and found it consistent, but a full defect re-audit was not performed.