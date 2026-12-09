---
title: "normalyzerde — Technical-effect correction: AI-assisted part review"
author: "Accountable reviewer unspecified (AI-assisted, Codex version unspecified / GPT-6)"
date: 2026-12-08
qpda:
  schema: 1
  kind: review
  tool: normalyzerde
  part: technical_effects
  components:
    - name: NormalyzerDE
      repository: https://github.com/ComputationalProteomics/NormalyzerDE
      version: 172959e0bd190b656dd78f94e7cf3799df61f06d
      commit: 172959e0bd190b656dd78f94e7cf3799df61f06d
  harness: "Codex version unspecified"
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: TEC-STD-DOC
      verdict: "✗"
      reason: "References and usage are documented, but the assumptions for batch adjustment and retention-time normalization are incomplete. See 1."
    - criterion: TEC-UNB-BIOLOGY
      verdict: "✗"
      reason: "Limma models batch with condition, but the retention-time workflow does not explicitly protect condition effects or account for the normalization fit in testing. See 2."
    - criterion: TEC-PRV-RAW
      verdict: "✓"
      reason: "The normalization workflow writes pre-correction intensities alongside corrected matrices, and the batch model retains its input intensities in the statistics table. See 3."
    - criterion: TEC-STD-TEST
      verdict: "✗"
      reason: "Tests check fixed outputs for retention-time normalization and a batch-model contrast, but neither fixture establishes a known technical effect to recover or remove. See 4."
  features:
    - label: technical effects handled as a corrected matrix
      status: "found"
      implementation: "normalyzer(normalizeRetentionTime = TRUE), normMethods(), getRTNormalizedMatrix(), getSmoothedRTNormalizedMatrix()"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L142-L187"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L132-L138"
    - label: technical effects handled as a model term
      status: "found"
      implementation: "normalyzerDE(batchCol = ...), calculateContrasts(batchCol = ...)"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L368-L385"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/calculateContrasts.Rd#L37-L61"
    - label: run-order drift correction
      status: "not found"
  new_features: []
  defects:
    - summary: "The retention-time example uses designMatrix and retentionTimeWindow, while the function signature accepts designPath and rtStepSizeMinutes."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzer.Rd#L130-L136"
    - summary: "The getRTNormalizedMatrix() help describes offset as a half-window switch, while the function uses it as a numeric fraction of the window width."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/getRTNormalizedMatrix.Rd#L25-L29"
  not_run:
    - "Package installation, runtime behavior, examples, builds and test outcomes were not checked because qpda-review prescribes source inspection only."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: normalyzerde
> Part: technical_effects
> Components, each to be cloned at the given version:
> - NormalyzerDE: https://github.com/ComputationalProteomics/NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin.

# Method

- Components cloned: NormalyzerDE at `172959e0bd190b656dd78f94e7cf3799df61f06d`.
- Commands run, verbatim, with their exit status

  - `cat .agents/skills/qpda-review/SKILL.md && ls -la` (exit 0)
  - `git init -q src/NormalyzerDE` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -n -A 105 'id: technical_effects' .agents/skills/qpda-review/references/partlist.yaml` (exit 0)
  - `git -C src/NormalyzerDE fetch -q --depth 1 https://github.com/ComputationalProteomics/NormalyzerDE 172959e0bd190b656dd78f94e7cf3799df61f06d` (exit 0)
  - `rg -n -A 5 'G1\.0|G1\.3|G5\.4|G5\.6' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `cat harness.log` (exit 0)
  - `git -C src/NormalyzerDE checkout -q --detach FETCH_HEAD` (exit 0)
  - `git -C src/NormalyzerDE rev-parse HEAD` (exit 0)
  - `rg --files src/NormalyzerDE` (exit 0)
  - `rg -in 'batch|drift|run.order|covariat|technical effect|surrogate|block|removebatcheffect|combat' src/NormalyzerDE -g '*.R' -g '*.Rd' -g '*.Rmd' -g '*.md'` (exit 0)
  - `nl -ba src/NormalyzerDE/R/NormalyzerStatistics.R` (exit 0)
  - `nl -ba src/NormalyzerDE/R/NormalyzerDE.R` (exit 0)
  - `nl -ba src/NormalyzerDE/R/higherOrderNormMethods.R` (exit 0)
  - `nl -ba src/NormalyzerDE/R/calculateStatistics.R` (exit 0)
  - `nl -ba src/NormalyzerDE/tests/testthat/test_calculateStatistics.R` (exit 0)
  - `nl -ba src/NormalyzerDE/tests/testthat/test_higherOrderNormMethods.R` (exit 0)
  - `nl -ba src/NormalyzerDE/man/calculateContrasts.Rd` (exit 0)
  - `nl -ba src/NormalyzerDE/man/getSmoothedRTNormalizedMatrix.Rd` (exit 0)
  - `nl -ba src/NormalyzerDE/man/getRTNormalizedMatrix.Rd` (exit 0)
  - `nl -ba src/NormalyzerDE/README.md` (exit 0)
  - `nl -ba src/NormalyzerDE/vignettes/vignette.Rmd` (exit 0)
  - `nl -ba src/NormalyzerDE/NAMESPACE` (exit 0)
  - `nl -ba src/NormalyzerDE/inst/CITATION` (exit 0)
  - `rg -n -A 26 -B 3 'rtStepSize|normMethods\(|calculateContrasts\(nst' src/NormalyzerDE/R/NormalyzerDE.R` (exit 0)
  - `rg -n -A 18 -B 6 'RTNormalized|NormalyzerResults\(' src/NormalyzerDE/R/normMethods.R` (exit 0)
  - `nl -ba src/NormalyzerDE/tests/testthat/test_higherOrderNormMethods.R` (exit 0)
  - `rg -n -A 68 'data_batch_test' src/NormalyzerDE/tests/testthat/test_calculateStatistics.R` (exit 0)
  - `rg -n -A 23 'setupModel <-' src/NormalyzerDE/R/NormalyzerStatistics.R` (exit 0)
  - `rg -n -A 76 'calculateLimmaContrast <-' src/NormalyzerDE/R/calculateStatistics.R` (exit 1)
  - `rg -n -A 36 'writeNormalizedDatasets <-' src/NormalyzerDE/R/outputUtils.R` (exit 0)
  - `rg -n -A 10 -B 4 'rawdataName|generateAnnotatedMatrix' src/NormalyzerDE/R/outputUtils.R` (exit 0)
  - `rg -n -A 48 -B 5 'getSmoothedRTNormalizedMatrix\(' src/NormalyzerDE/R/NormalyzerResults.R` (exit 0)
  - `rg -n -A 56 '^calculateLimmaContrast <-' src/NormalyzerDE/R/NormalyzerStatistics.R` (exit 0)
  - `rg -n 'Smyth|Willforss|retention|normalizeRetentionTime|retentionTimeWindow' src/NormalyzerDE/README.md src/NormalyzerDE/man/normalyzer.Rd src/NormalyzerDE/inst/NEWS src/NormalyzerDE/R/higherOrderNormMethods.R` (exit 2)
  - `git --no-optional-locks -C src/NormalyzerDE status --porcelain` (exit 0)
  - `rg -n -A 32 -B 3 '^generateAnnotatedMatrix|^NormalyzerResults <-' src/NormalyzerDE/R/NormalyzerStatistics.R src/NormalyzerDE/R/NormalyzerResults.R` (exit 0)
  - `rg -n -A 39 'getSmoothedRTNormalizedMatrix <-' src/NormalyzerDE/R/higherOrderNormMethods.R` (exit 0)
  - `rg -n -A 15 '## References|^\(6\)|^Willforss' src/NormalyzerDE/README.md` (exit 0)
  - `rg -n -A 24 'normalyzer <- function' src/NormalyzerDE/R/NormalyzerDE.R` (exit 0)
  - `rg -in 'injection|acquisition order|run[- _]?order|drift|duplicateCorrelation' src/NormalyzerDE -g '*.R' -g '*.Rd' -g '*.Rmd' -g '*.md'` (exit 1)
  - `rg -n 'ref|size|window|details' src/NormalyzerDE/man/getRTNormalizedMatrix.Rd src/NormalyzerDE/man/getSmoothedRTNormalizedMatrix.Rd` (exit 0)
  - `git -C src/NormalyzerDE ls-files` (exit 0)
  - `rg -n -A 91 '^getRTNormalizedMatrix <-' src/NormalyzerDE/R/higherOrderNormMethods.R` (exit 0)
  - `rg -n -A 33 '^generateAnnotatedMatrix' src/NormalyzerDE/R` (exit 0)
  - `rg -n 'RT|batch|replicat' src/NormalyzerDE/NEWS` (exit 0)
  - `rg -n -A 12 'normalizeRetentionTime=TRUE' src/NormalyzerDE/man/normalyzer.Rd` (exit 0)
  - `rg -n 'known|simulat|spike|batch|retention|RT-' src/NormalyzerDE/tests src/NormalyzerDE/R/data.R` (exit 0)

  - `ruby -rdate -ryaml -e 's=File.read("report.md"); y=YAML.safe_load(s.split(/^---\s*$/)[1], permitted_classes: [Date]).fetch("qpda"); p=YAML.load_file(".agents/skills/qpda-review/references/partlist.yaml"); t=p.fetch("parts").find { |x| x["id"]==y["part"] }; abort "feature mismatch" unless y["features"].map { |f| f["label"] }==t["features"].map { |f| f["label"] }; abort "missing feature fields" unless y["features"].all? { |f| f["status"]!="found" || %w[implementation evidence documentation].all? { |k| f[k] } }; abort "verdict mismatch" unless y["verdicts"].map { |v| v["criterion"] }==t["criteria"].map { |v| v["id"] }; y["verdicts"].each_with_index { |v,i| abort "bad verdict or details" unless ["✓","✗","not claimed"].include?(v["verdict"]) && s.match?(/^## #{i+1}\. #{v["criterion"]}:.*?^\- \[.*?\]\(https:\/\/github\.com\//m) }; x=y["components"].first; urls=s.scan(%r{https://github\.com/[^\s"\)]+/blob/[^\s"\)]+}); urls.each { |u| m=u.match(%r{\A#{Regexp.escape(x["repository"])}/blob/#{x["commit"]}/(.+)#L(\d+)-L(\d+)\z}); abort u unless m && m[2].to_i.between?(1,m[3].to_i) && m[3].to_i <= File.readlines("src/NormalyzerDE/#{m[1]}").length }; puts "Validated YAML, feature and verdict rows, details and #{urls.uniq.size} pinned ranges"'` (exit 0)

- Nothing of the tool was installed or executed. Tests were read only. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

NormalyzerDE adjusts intensities in chromatographic retention-time windows and can include a categorical batch term in limma differential-expression models. The reviewed paths preserve input intensities, with gaps in assumption documentation, protection of biological differences in retention-time correction, and testing against known technical effects. The search of exported entry points, source and documentation found no correction based on the order of sample acquisitions.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TEC-STD-DOC | ✗ | References and usage are documented, but the assumptions for batch adjustment and retention-time normalization are incomplete. See 1. |
| TEC-UNB-BIOLOGY | ✗ | Limma models batch with condition, but the retention-time workflow does not explicitly protect condition effects or account for the normalization fit in testing. See 2. |
| TEC-PRV-RAW | ✓ | The normalization workflow writes pre-correction intensities alongside corrected matrices, and the batch model retains its input intensities in the statistics table. See 3. |
| TEC-STD-TEST | ✗ | Tests check fixed outputs for retention-time normalization and a batch-model contrast, but neither fixture establishes a known technical effect to recover or remove. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| technical effects handled as a corrected matrix | found | [normalyzer(normalizeRetentionTime = TRUE), normMethods(), getRTNormalizedMatrix(), getSmoothedRTNormalizedMatrix()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L142-L187), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L132-L138) |
| technical effects handled as a model term | found | [normalyzerDE(batchCol = ...), calculateContrasts(batchCol = ...)](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L368-L385), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/calculateContrasts.Rd#L37-L61) |
| run-order drift correction | not found | |

New features (no row yet):

none

# Details

## 1. TEC-STD-DOC: Method references and assumptions

The README cites the NormalyzerDE paper for the package and Ritchie et al. for limma. The batch help identifies the condition and batch columns and limits batch adjustment to limma. The implementation fits an additive categorical batch term. The help does not explain additivity or the need for enough overlap between conditions and batches to estimate the contrast separately from batch.

The retention-time help describes how windows are defined and widened and how overlapping windows can be combined. It leaves the assumptions for using the within-window normalizer to distinguish intensity bias from biological shifts unspecified.

- [NormalyzerDE citation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L25-L32)
- [Limma reference](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L86-L86)
- [Batch help](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/calculateContrasts.Rd#L37-L61)
- [Additive model](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L368-L385)
- [Retention-time window help](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/getRTNormalizedMatrix.Rd#L19-L43)

## 2. TEC-UNB-BIOLOGY: Biological contrasts and degrees of freedom

With `batchCol`, `calculateContrasts()` uses condition-by-batch combinations for the minimum-replicate filter. It passes both factors to the same limma fit and constructs contrasts between condition coefficients. This accounts for batch in the model used for inference, provided the contrast is estimable.

The built-in retention-time path passes the intensity matrix, feature retention times and a normalizer to the windowed correction. The fit has no condition terms or other mechanism to protect a biological shift within a window. The vignette feeds the resulting RT-Loess matrix into differential expression, where the model is constructed from the supplied design and has no adjustment for the preceding normalization fit.

- [Condition-by-batch filter and limma fit](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L215-L261)
- [Model formula](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L368-L385)
- [Condition contrast](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L418-L432)
- [Retention-time normalization inputs](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L142-L187)
- [Vignette workflow from RT-Loess matrix to contrasts](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L282-L305)

## 3. TEC-PRV-RAW: Retention of pre-correction intensities

The integrated retention-time workflow keeps the input dataset in the results object and writes the corrected matrices and `submitted_rawdata.txt` to the same job directory. The latter contains the filtered input to correction. The standalone retention-time helpers return a corrected matrix and the vignette keeps the input in a separate variable.

The batch model fits the input intensities directly after the applicable transformation and filtering. The annotated output combines the statistics with the stored input-to-model intensities.

- [Results object](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L15-L34)
- [Corrected matrix filenames](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/outputUtils.R#L21-L40)
- [Output writes](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/outputUtils.R#L77-L90)
- [Standalone helper inputs and output](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L156-L162)
- [Standalone correction example](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L188-L205)
- [Statistical input and optional log transformation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L49-L63)
- [Annotated output columns](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L94-L109)

## 4. TEC-STD-TEST: Tests against known technical effects

The retention-time tests take bundled intensities and retention times and compare matrix dimensions and rounded column sums with fixed values. The batch test adds alternating batch labels to a subset of bundled data, constructs and fits the limma design directly and checks log fold changes and mean expression against fixed values. The p-value and FDR assertions are commented out.

These are fixed-output checks of the kind covered by G5.4. The fixtures do not specify a known intensity distortion or batch shift whose removal or recovery is asserted, as required here and reflected in G5.6.

- [Retention-time fixture and assertions](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_higherOrderNormMethods.R#L3-L82)
- [Layered retention-time assertions](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_higherOrderNormMethods.R#L84-L154)
- [Batch contrast fixture and assertions](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_calculateStatistics.R#L274-L316)

# Defects noticed

- The retention-time example uses designMatrix and retentionTimeWindow, while the function signature accepts designPath and rtStepSizeMinutes. [Help page](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzer.Rd#L130-L136), [implementation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L86-L112).
- The getRTNormalizedMatrix() help describes offset as a half-window switch, while the function uses it as a numeric fraction of the window width. [Help page](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/getRTNormalizedMatrix.Rd#L25-L29), [implementation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/higherOrderNormMethods.R#L53-L61).

# Not run

- Package installation, runtime behavior, examples, builds and test outcomes were not checked because qpda-review prescribes source inspection only.
