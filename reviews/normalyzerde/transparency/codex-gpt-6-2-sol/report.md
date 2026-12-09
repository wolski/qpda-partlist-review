---
title: "normalyzerde — Transparency: AI-assisted part review"
author: "Codex (AI-assisted, Codex CLI version unavailable / GPT-6)"
date: 2026-12-08
qpda:
  schema: 1
  kind: review
  tool: normalyzerde
  part: transparency
  components:
    - name: NormalyzerDE
      repository: https://github.com/ComputationalProteomics/NormalyzerDE
      version: 172959e0bd190b656dd78f94e7cf3799df61f06d
      commit: 172959e0bd190b656dd78f94e7cf3799df61f06d
  harness: "Codex CLI (version unavailable)"
  model: "GPT-6 (exact model ID unavailable)"
  skill: qpda-review
  verdicts:
    - criterion: "TRN-PRV-VALUE"
      verdict: "✗"
      reason: "Filtering changes the matrices and statistical results without exporting a status for each input value. See 1."
    - criterion: "TRN-PRV-STEP"
      verdict: "✗"
      reason: "Outputs identify normalization methods and contrasts but omit settings such as the sample abundance and replicate thresholds. See 2."
    - criterion: "TRN-STD-REPRO"
      verdict: "✗"
      reason: "The pinned component supplies worked examples but no code identified as reproducing the published performance claim. See 3."
  features:
    - label: "per-value filtering and imputation provenance"
      status: "not found"
    - label: "automated per-step visual QC"
      status: "unclear"
      implementation: "normalyzer() and normalyzerDE()"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/generatePlots.R#L141-L169"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L100-L115"
      note: "The two analysis stages automatically generate diagnostics, but the reports do not provide dedicated QC for every processing step, such as filtering and technical replicate reduction."
    - label: "analysis report (HTML or PDF)"
      status: "found"
      implementation: "normalyzer() and normalyzerDE()"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/generatePlots.R#L194-L206"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L15-L20"
  new_features:
    - label: "export of the filtered normalization input"
      implementation: "writeNormalizedDatasets() via normalyzer()"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/outputUtils.R#L77-L90"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/writeNormalizedDatasets.Rd#L7-L30"
  defects:
    - summary: "The sampleAbundThres documentation gives a default of 15, while normalyzer() defaults to 5."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L31-L95"
    - summary: "The contrast filtering error describes leastRepCount as a minimum number of NA values, although the filter counts non-missing values."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L234-L247"
  not_run:
    - "Installation, execution, report rendering, and test results were not checked under the skill's source-only method."
    - "The journal article, supplements, and any external reproduction materials were not checked because the review was limited to the pinned component."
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

# Skill

qpda-review, from local plugin.

# Method

- Components cloned: NormalyzerDE at `172959e0bd190b656dd78f94e7cf3799df61f06d`.
- Commands run, verbatim, with their exit status:
  - `cat .agents/skills/qpda-review/SKILL.md` (exit 0)
  - `ls -a` (exit 0)
  - `git init -q src/NormalyzerDE` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -A 65 'id: transparency' .agents/skills/qpda-review/references/partlist.yaml` (exit 0)
  - `git -C src/NormalyzerDE fetch -q --depth 1 https://github.com/ComputationalProteomics/NormalyzerDE 172959e0bd190b656dd78f94e7cf3799df61f06d` (exit 0)
  - `rg -A 5 'G1.5' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `head -40 harness.log` (exit 0)
  - `git -C src/NormalyzerDE checkout -q --detach FETCH_HEAD` (exit 0)
  - `git -C src/NormalyzerDE rev-parse HEAD` (exit 0)
  - `rg --files src/NormalyzerDE` (exit 0)
  - `rg -in 'imput|provenance|sessioninfo|write.*(table|csv)|publication|supplement|benchmark|pdf\(' src/NormalyzerDE/R src/NormalyzerDE/vignettes src/NormalyzerDE/README.md src/NormalyzerDE/tests` (exit 0)
  - `nl -ba src/NormalyzerDE/R/NormalyzerDE.R` (exit 0)
  - `nl -ba src/NormalyzerDE/R/printMeta.R` (exit 0)
  - `nl -ba src/NormalyzerDE/R/outputUtils.R` (exit 0)
  - `nl -ba src/NormalyzerDE/README.md` (exit 0)
  - `nl -ba src/NormalyzerDE/inst/CITATION` (exit 0)
  - `rg -in 'report|plot|filter|parameter|reproduc|doi|data source' src/NormalyzerDE/vignettes/vignette.Rmd src/NormalyzerDE/tests/testthat` (exit 0)
  - `nl -ba src/NormalyzerDE/R/generatePlots.R` (exit 0)
  - `rg -n 'filter|generateAnnotatedMatrix|generateStatsReport|plotContrast|metadata' src/NormalyzerDE/R/calculateStatistics.R src/NormalyzerDE/R/inputVerification.R src/NormalyzerDE/R/NormalyzerDataset.R src/NormalyzerDE/R/NormalyzerStatistics.R` (exit 0)
  - `rg -in --hidden '8b00523|reproduc|spike.in|pride|pxd|supplement|benchmark' src/NormalyzerDE -g '!**/.git/**' -g '!*.txt' -g '!*.tsv'` (exit 0)
  - `rg -n '^' src/NormalyzerDE/R/NormalyzerStatistics.R -A 90 -m 1 -e '^setMethod\("calculateContrasts"'` (exit 2)
  - `rg -n -A 140 '^generateAnnotatedMatrix <-' src/NormalyzerDE/R/calculateStatistics.R` (exit 0)
  - `rg -n -A 85 'summarizedExp <- filterOnlyNARows' src/NormalyzerDE/R/inputVerification.R` (exit 0)
  - `rg -n -A 48 '^filterLowRep <-' src/NormalyzerDE/R/utils.R` (exit 0)
  - `rg -n -A 60 '^#.*Step 1' src/NormalyzerDE/vignettes/vignette.Rmd` (exit 0)
  - `rg -n -A 40 'test_that\("filterLowRep' src/NormalyzerDE/tests/testthat/test_calculateStatistics.R` (exit 0)
  - `rg -n -A 145 'dataMatNAFiltered <-' src/NormalyzerDE/R/NormalyzerStatistics.R` (exit 0)
  - `rg -n -A 45 '^getLowCountSampleFiltered <-' src/NormalyzerDE/R/inputVerification.R` (exit 0)
  - `rg -n -A 25 '^#.*Quick|^#.*Minimal|^dataFp' src/NormalyzerDE/vignettes/vignette.Rmd` (exit 0)
  - `git -C src/NormalyzerDE status --short` (exit 0)
  - `rg --files --hidden .agents/skills/qpda-review` (exit 0)
  - `rg -in 'submitted_rawdata|raw data file|per.step visual|data source' src/NormalyzerDE/man src/NormalyzerDE/vignettes .agents/skills/qpda-review/references/features.md` (exit 0)
  - `rg -n -A 32 '^#.*leastRepCount' src/NormalyzerDE/R/NormalyzerStatistics.R` (exit 0)
  - `git -C src/NormalyzerDE ls-tree -r --name-only HEAD` (exit 0)
  - `nl -ba src/NormalyzerDE/man/writeNormalizedDatasets.Rd` (exit 0)
  - `nl -ba src/NormalyzerDE/tests/testthat/test_analyzeResults.R` (exit 0)
  - `rg -n -A 20 'leastRepCount.*lower limit|sampleAbundThres Threshold' src/NormalyzerDE/R/NormalyzerStatistics.R src/NormalyzerDE/R/NormalyzerDE.R` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.
- The session identifies Codex and GPT-6. The CLI version and exact model ID were unavailable.

# Headline

NormalyzerDE generates PDF diagnostics for normalization and differential expression, and exports the matrices used for analysis. The outputs lack explicit value histories and a complete record of processing settings. The pinned component provides worked examples, with no verified code for reproducing the published performance claim.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TRN-PRV-VALUE | ✗ | Filtering changes the matrices and statistical results without exporting a status for each input value. See 1. |
| TRN-PRV-STEP | ✗ | Outputs identify normalization methods and contrasts but omit settings such as the sample abundance and replicate thresholds. See 2. |
| TRN-STD-REPRO | ✗ | The pinned component supplies worked examples but no code identified as reproducing the published performance claim. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| per-value filtering and imputation provenance | not found | |
| automated per-step visual QC | unclear | [normalyzer() and normalyzerDE()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/generatePlots.R#L141-L169), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L100-L115). The two analysis stages automatically generate diagnostics, but the reports do not provide dedicated QC for every processing step, such as filtering and technical replicate reduction. |
| analysis report (HTML or PDF) | found | [normalyzer()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L179-L186), [normalyzerDE()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L310-L316), [PDF writer](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/generatePlots.R#L194-L206), [normalization documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L15-L20), [differential expression documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L203-L220) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| export of the filtered normalization input | [writeNormalizedDatasets() via normalyzer()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/outputUtils.R#L77-L90), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/writeNormalizedDatasets.Rd#L7-L30) |

# Details

## 1. TRN-PRV-VALUE: Value histories

Normalization drops all-missing rows and can omit samples with too few observed values. The export writes the retained input values and the method-specific matrices. Differential expression uses an internal row-selection vector to place calculated statistics back into the output, which contains input values and statistics. Neither export carries a status or reason for each original value. The filtering test checks which rows survive and shows that retained missing entries remain missing. No user-facing imputation step was found in the reviewed paths.

- [All-missing row exclusion](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L256-L266)
- [Low-count sample exclusion](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L488-L533)
- [Normalization output tables](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/outputUtils.R#L29-L40), [retained input export](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/outputUtils.R#L77-L90)
- [Differential expression row selection](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L234-L250), [placement of filtered statistics](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L322-L333), [annotated output table](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L94-L109)
- [Replicate filtering assertions](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_calculateStatistics.R#L6-L44)

## 2. TRN-PRV-STEP: Run settings in outputs

Normalization names the output matrices by method and gives the project, package version, and date on the report cover. Its report includes sample setup, missingness, and normalization diagnostics. Differential expression names contrast columns and automatically plots diagnostics including p-value histograms, MA and volcano plots, and PCA. The reviewed writers provide no full record of the steps and their effective settings. For example, users can set the sample abundance cutoff and retention-time window for normalization and the minimum replicate count and model type for differential expression, but the output writers do not serialize those settings.

- [Normalization settings passed to processing steps](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L138-L166)
- [Normalization method names in output filenames](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/outputUtils.R#L29-L40)
- [Normalization report pages](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/generatePlots.R#L141-L169), [project, version and date on the cover](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/generatePlots.R#L232-L271)
- [Differential expression settings and output calls](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L296-L316), [contrast names in output columns](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L79-L108), [differential expression diagnostics](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L168-L209)

## 3. TRN-STD-REPRO: Code for published results

G1.5 calls for the code needed to reproduce results that support performance claims in associated publications. The README cites Willforss, Chawade, and Levander (DOI 10.1021/acs.jproteome.8b00523) and summarizes a sensitivity claim. The vignette gives worked examples with bundled data, and the tests check numerical behavior on example data. The tracked file inventory and documentation search found no script or instructions tied to reproducing the publication's sensitivity comparison. The verdict is limited to the material available in the pinned component.

- [Publication and performance claim](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L23-L32)
- [Worked examples using bundled input](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L82-L107)
- [Numerical regression test on example data](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_analyzeResults.R#L10-L59)

# Defects noticed

- The sampleAbundThres documentation gives a default of 15, while normalyzer() defaults to 5. [Argument documentation and function default](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L31-L95)
- The contrast filtering error describes leastRepCount as a minimum number of NA values, although the filter counts non-missing values. [Error text](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L234-L247), [non-missing replicate count](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L186-L202)

# Not run

- Installation, execution, report rendering, and test results were not checked under the skill's source-only method.
- The journal article, supplements, and any external reproduction materials were not checked because the review was limited to the pinned component.
