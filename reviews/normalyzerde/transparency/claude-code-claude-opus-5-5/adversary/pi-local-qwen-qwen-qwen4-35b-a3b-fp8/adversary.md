---
title: "normalyzerde — Transparency: adversary review"
author: "not stated in the prompt (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: normalyzerde
  part: transparency
  reviewed_report:
    harness: claude-code (version not available to the session)
    model: claude-opus-5-5
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: TRN-PRV-VALUE
      outcome: "confirmed"
      reason: "All cited filter/convert sites and output writers match the pinned source; no output column or file records which values were zero-converted or filtered. See 1."
    - criterion: TRN-PRV-STEP
      outcome: "confirmed"
      reason: "Front page, footers and plot legends carry job name, version, date and DE thresholds, but neither entry point writes its processing parameters to any output; my own grep found no sessionInfo/parameter file outside the vignette. See 2."
    - criterion: TRN-STD-REPRO
      outcome: "confirmed"
      reason: "README cites the 2018 paper and repeats a sensitivity claim, and the full file list of the repository contains no benchmark code or data. See 3."
  feature_checks:
    - label: automated per-step visual QC
      outcome: "confirmed"
      reason: "normalyzer() calls generatePlots() (NormalizationDE.R#L183-L188) and normalyzerDE() always calls generateStatsReport() (NormalyzerDE.R#L315-L316); the cited evidence lines show the plot pages. See 4."
    - label: analysis report (HTML or PDF)
      outcome: "confirmed"
      reason: "setupPlotting() opens grDevices::pdf as Norm-report-<job>.pdf and generateStatsReport() as Norm-stats-report-<job>.pdf, with writeAsPngs for PNG pages; PDF satisfies the label's 'HTML or PDF'. See 5."
  not_run:
    - "The report's four items under Defects noticed were not part of the adversary checks; the ones I incidentally opened (sampleAbundThres 15 vs 5, dataPath description, sample_setup.png suffix, 'Submitted article' in the vignette) match the source, but the others were not formally checked."
    - "Whether reproduction code for the 2018 paper is deposited outside this repository (separate repo, Zenodo, supplementary material) was not checked, as in the report's own Not run."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: normalyzerde
> Part: transparency
> Components, each to be cloned at the given version:
> - NormalyzerDE: https://github.com/ComputationalProteomics/NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d (`git init -q src/NormalyzerDE && git -C src/NormalyzerDE fetch -q --depth 1 ... 172959e0bd190b656dd78f94e7cf3799df61f06d && git -C src/NormalyzerDE checkout -q --detach FETCH_HEAD`; rev-parse HEAD matches)
- Session read: Claude Code JSONL, 201 lines. The session shows the reviewer invoking the qpda-review skill, cloning the repository, and reading only: `R/NormalyzerDE.R`, `R/printMeta.R`, `R/outputUtils.R`, `R/generatePlots.R` (lines 1-300 and 300-420), `R/calculateStatistics.R`, `R/NormalyzerStatistics.R` (180-340), `R/inputVerification.R` (250-268, 440-476, 480-530), `R/utils.R` (170-215), `README.md`, `inst/CITATION`, `vignettes/vignette.Rmd`, greps over `tests/`, `NEWS` and the whole tree. Its 20 distinct commands match the report's Method list, including the zsh glob failure and rerun. Nothing of the tool was installed or executed; every file the report cites was opened by the session.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

All three verdicts are confirmed against the pinned source, and both found features are confirmed; no false feature claims and no disputed verdicts. Every cited evidence range shows the claimed code at commit 172959e0, and the session shows the reviewer actually opened every cited file. The only gap is the same one the report itself declares: code for the paper's results may exist outside the repository, which neither session could rule in or out.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TRN-PRV-VALUE | ✗ | confirmed | Zero-to-NA, all-NA row removal, low-value sample warning and per-contrast filterLowRep all match the cited lines; the output tables (outputUtils.R#L36-L90, calculateStatistics.R#L94-L109) carry no filter/convert markers. See 1. |
| TRN-PRV-STEP | ✗ | confirmed | Front page records job name, version and date; no output records sampleAbundThres, zeroToNA, RT settings, test type, batchCol, leastRepCount or logTrans. See 2. |
| TRN-STD-REPRO | ✗ | confirmed | README repeats the sensitivity claim and cites the paper; the full file listing has no benchmark scripts or data. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| automated per-step visual QC | confirmed | generatePlots() writes a multi-page normalization QC report from normalyzer(), generateStatsReport() from normalyzerDE(); cited lines show the pages. See 4. |
| analysis report (HTML or PDF) | confirmed | grDevices::pdf in setupPlotting() produces Norm-report-<job>.pdf and Norm-stats-report-<job>.pdf; writeReportAsPngs yields PNG pages instead. See 5. |

# Details

## 1. TRN-PRV-VALUE: no per-value or per-feature record of filtering

I re-checked each cited range at the pinned commit:

- `preprocessData` replaces 0, empty and "null" fields with NA, announcing counts only via `message()` (inputVerification.R#L449-L476). Matches the cited #L451-L473.
- `filterOnlyNARows` drops all-NA rows with only a message (inputVerification.R#L256-L267). Matches.
- `getLowCountSampleFiltered` raises `warning()`/`stop()` for low-count samples (inputVerification.R#L488-L530). Matches.
- `calculateContrasts` filters rows via `filterLowRep` (utils.R#L186-L203) and writes statistics only into `naFilterContrast` positions, leaving others NA (NormalyzerStatistics.R#L233-L250, #L322-L325). Matches.
- The written outputs — normalized matrices plus `submitted_rawdata.txt` in outputUtils.R#L36-L90, and the DE table with PValue/AdjPVal/log2FoldChange/featureAvg/data in calculateStatistics.R#L94-L109 — contain no column or file marking zero-conversion or filtering. A case-insensitive grep for `imput` over `R/` returns nothing, so the imputation half of the criterion is vacuous and the ✗ rests on the unmarked filtering/NA conversion, which is what the cited code shows. The ✗ verdict is supported.

- [preprocessData](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L449-L476)
- [filterLowRep application](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L233-L250)

## 2. TRN-PRV-STEP: version and date recorded, parameters not

- The front page (`plotFrontPage`, generatePlots.R#L225-L293) shows the job name, `NormalyzerDE (ver <packageVersion>)`, "Report created on: <date>", the citation and a documentation link — no processing parameters. Both reports use it (generatePlots.R#L141, calculateStatistics.R#L168-L171).
- `printMeta` footers carry plot name, page number and project (printMeta.R#L34-L45). Matches.
- The DE significance type/threshold/fold cutoff appear in plot titles and legends (calculateStatistics.R#L318-L319, #L395-L410). Matches.
- Console version messages at NormalyzerDE.R#L115 and #L273 are console-only, as the report says.
- I re-ran my own grep for `sessionInfo|writeLines|saveRDS|parameters` over `R/` and the vignette: the only hit is `sessionInfo()` inside vignette.Rmd#L349, so no parameter or session-info file is written by either entry point. The arguments listed at NormalyzerDE.R#L86-L113 and #L268-L271 are consumed but never persisted. ✗ is supported.

- [setupPlotting](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/generatePlots.R#L194-L217)
- [normalyzerDE output steps](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L310-L316)

## 3. TRN-STD-REPRO: no code for the publication's results (G1.5)

- README.md#L25 states the empirical-Bayes statistics "has been shown to increase sensitivity over ANOVA", and README.md#L27-L32 cites Willforss et al., J. Proteome Res. 2018. Both match verbatim.
- `inst/CITATION` (L1-L12) cites the same 2018 paper.
- I listed every file in the repository at the pinned commit: only package code (`R/`), unit tests, roxygen man pages, small example/test data (`data/`, `inst/extdata`, `inst/testdata` — the largest are `*_100.txt` and tiny tsv files, plus reference outputs of unit-test runs), the vignette on that tiny data, and CI configs. No benchmark script, dataset or analysis reproducing the paper's sensitivity comparison exists in the repository. The report's grep for benchmark/paper/manuscript/jproteome finds only citations, as shown in its session. G1.5 requires the code to be included; ✗ is supported, with the caveat the report itself records: external deposits were not checked.

- [README claim and citation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L23-L32)

## 4. Feature "automated per-step visual QC": found

- `normalyzer()` calls `generatePlots()` unless `skipAnalysis` (NormalyzerDE.R#L183-L188), matching the report's claim and its hedge "with default settings".
- `generatePlots()` (generatePlots.R#L107-L173) writes pages for front page, sample setup, outlier summary, replicate variation, CV vs intensity, MA, scatter, QQ, box, RLE, density, MDS, mean-SD, correlation, dendrogram and p-value histogram, several skipped only for limited runs; the roxygen block at #L1-L92 documents each plot, so the documentation link is on point.
- `normalyzerDE()` always calls `generateStatsReport()` (NormalyzerDE.R#L316), which writes p-value histograms, MA/volcano scatter, contrast PCA pages and Venns when more than one comparison exists (calculateStatistics.R#L135-L213). Matches.
- The report's note that no test calls these functions is correct: my grep over `tests/` also returned no match. The "per-step" qualification is fair: the report itself notes the input-validation steps have no plots of their own.

- [generatePlots pages](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/generatePlots.R#L107-L173)
- [generateStatsReport pages](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L135-L213)

## 5. Feature "analysis report (HTML or PDF)": found

- `setupPlotting()` opens `grDevices::pdf(file=paste(jobDir, "/", suffix, "-", currentJob, ".pdf"))` (generatePlots.R#L194-L217); `generatePlots()` passes suffix "Norm-report" (#L131) and `generateStatsReport()` passes "Norm-stats-report" (calculateStatistics.R#L150), so `Norm-report-<job>.pdf` and `Norm-stats-report-<job>.pdf` match the report's implementation claim.
- `writeReportAsPngs=TRUE` routes pages to `png()` via `writePage` (generatePlots.R#L133-L136, #L175-L184), matching the parenthetical.
- The report honestly notes the reports are PDF-only and no HTML was found; my grep for "html" over `R/` also returned nothing. The label offers HTML *or* PDF, and the PDF report exists, so the found status holds. The documentation link (NormalyzerDE.R#L15-L20, "generate visualizations ... write them to a PDF report") describes the feature.

- [setupPlotting](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/generatePlots.R#L194-L217)
- [entry-point documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L15-L20)

# Not run

- The report's four Defects noticed entries were not formal adversary checks; the four I opened incidentally (sampleAbundThres documented as 15 vs default 5 at NormalyzerDE.R#L34-L35/#L94, dataPath documented as output directory but used as input at #L24-L25/#L126, `sample_setup.png` suffix reused for the p-value histogram page at generatePlots.R#L168-L170, "Submitted article" at vignette.Rmd#L39) match the source.
- Whether reproduction code for the 2018 paper is deposited outside this repository was not checked, matching the report's own Not run; the repository-internal finding stands on the full file listing.
- The web server (quantitativeproteomics.org/normalyzerde) was not inspected, matching the report's Not run.