---
title: "normalyzerde — Technical-effect correction: AI-assisted part review"
author: "Wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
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
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: TEC-STD-DOC
      verdict: "✗"
      reason: "Neither technical-effect method carries a primary reference or documented assumptions; the RT approach is only called 'inspired by previously outlined approaches'. See 1."
    - criterion: TEC-UNB-BIOLOGY
      verdict: "✗"
      reason: "Batch is a model term (accounted for by limma), but the RT-segmented corrected matrix feeds testing with no accounting for the correction's degrees of freedom. See 2."
    - criterion: TEC-PRV-RAW
      verdict: "✓"
      reason: "The pipeline writes the uncorrected matrix (submitted_rawdata.txt) alongside every corrected matrix. See 3."
    - criterion: TEC-STD-TEST
      verdict: "✗"
      reason: "Fixed-value correctness tests exist, but no test uses data with a known technical effect or recovers injected parameters. See 4."
  features:
    - label: technical effects handled as a corrected matrix
      status: "found"
      implementation: "getRTNormalizedMatrix / getSmoothedRTNormalizedMatrix; the normalyzer pipeline produces RT-median, RT-mean, RT-Loess and RT-VSN corrected matrices"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/higherOrderNormMethods.R#L33-L122 and https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L134-L194"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L132-L224"
    - label: technical effects handled as a model term
      status: "found"
      implementation: "batchCol argument of calculateContrasts and normalyzerDE, entering the limma design as ~0+Variable+Batch via setupModel"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L368-L386"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/calculateContrasts.Rd#L52-L61"
    - label: run-order drift correction
      status: "not found"
  new_features:
    - label: "technical replicate aggregation"
      implementation: "reduceTechnicalReplicates, used by normalyzerDE via the techRepCol argument"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L32-L61"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/reduceTechnicalReplicates.Rd#L20-L29"
  defects:
    - summary: "Vignette claims differential expression via 'the empirical Bayes Limma approach or ANOVA', but the DE entry point implements only limma and welch t-test types; ANOVA appears only in the normalization evaluation"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L7 and https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/calculateContrasts.Rd#L44"
    - summary: "The batch-model test's p-value and FDR assertions are commented out ('vary slightly with versions'), so only Fold and Ave are asserted"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_calculateStatistics.R#L310-L315"
  not_run:
    - "Nothing was installed or executed; all tests were read, not run, so whether they pass at this commit was not verified."
    - "The online server (normalyzerde.serve.scilifelab.se) referenced in the README was not inspected; network access was limited to cloning the given repository."
    - "Whether limma's eBayes correctly consumes the Batch-term degrees of freedom at runtime was not executed or verified; only the model construction in the source was read."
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

qpda-review, local plugin at <repository>/skills/qpda-review.

# Method

- Components cloned: NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d
- Commands run, verbatim, with their exit status:
  - `git init -q src/NormalyzerDE && git -C src/NormalyzerDE fetch -q --depth 1 https://github.com/ComputationalProteomics/NormalyzerDE 172959e0bd190b656dd78f94e7cf3799df61f06d && git -C src/NormalyzerDE checkout -q --detach FETCH_HEAD` (0)
  - `git -C src/NormalyzerDE rev-parse HEAD` (0)
  - `ls src/NormalyzerDE`, `ls src/NormalyzerDE/R`, `ls src/NormalyzerDE/inst` (0)
  - `grep -rn -i "batch\|run order\|run-order\|drift\|sva\|combat\|empiR" --include="*.R" --include="*.Rmd" --include="*.md" -l .` (0)
  - `grep -rn -i "batch" ...`, `grep -rn -i "drift" -r .`, `grep -rn -i "combat\|sva\|empir\|correction" ...` (0)
  - `grep -rn -i "injection\|run order\|run-order\|runorder" R man README.md vignettes inst` (no matches)
  - `nl -ba` reads of R/NormalyzerDE.R, R/NormalyzerStatistics.R, R/higherOrderNormMethods.R, R/NormalyzerResults.R, R/outputUtils.R, R/calculateStatistics.R, README.md, vignettes/vignette.Rmd, man/calculateContrasts.Rd, man/normalyzerDE.Rd, man/getRTNormalizedMatrix.Rd, man/reduceTechnicalReplicates.Rd, tests/testthat/test_calculateStatistics.R, tests/testthat/test_higherOrderNormMethods.R, DESCRIPTION, inst/CITATION (all 0)
  - `grep -n "batchCol" man/normalyzerDE.Rd man/calculateContrasts.Rd`, `grep -rn "reduceTechnicalReplicates" R tests man`, `grep -rn -i "anova" R/ man/ README.md vignettes/`, `ls tests/testthat` (0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

NormalyzerDE addresses technical effects in two ways: batch can be included as a term (`~0+Variable+Batch`) in the limma design behind `calculateContrasts`/`normalyzerDE`, and a retention-time-segmented normalization produces corrected matrices (RT-median/mean/Loess/VSN) that the tool's own documentation frames as countering retention-time-based technical biases. Run-order drift correction is not offered. The model-term path is the sound one (batch never enters a corrected matrix, so limma accounts for its degrees of freedom), but the documentation lacks primary references and assumptions for both methods, no test exercises a known technical effect, and the RT-corrected matrix feeds testing without any accounting for the correction.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TEC-STD-DOC | ✗ | No primary reference or assumptions documented for either method. See 1. |
| TEC-UNB-BIOLOGY | ✗ | Batch as model term is accounted for; RT-corrected matrix is not. See 2. |
| TEC-PRV-RAW | ✓ | Uncorrected matrix is written alongside every corrected one. See 3. |
| TEC-STD-TEST | ✗ | Fixed-value tests exist; no known-technical-effect or recovery tests. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| technical effects handled as a corrected matrix | found | [getRTNormalizedMatrix / getSmoothedRTNormalizedMatrix](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/higherOrderNormMethods.R#L33-L122), pipeline matrices in [normMethods](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L134-L194), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L132-L224) |
| technical effects handled as a model term | found | [batchCol → setupModel ~0+Variable+Batch](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L368-L386), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/calculateContrasts.Rd#L52-L61) |
| run-order drift correction | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| technical replicate aggregation | [reduceTechnicalReplicates](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L32-L61), used via [techRepCol in normalyzerDE](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L296-L299) |

# Details

## 1. TEC-STD-DOC: methods lack primary references and documented assumptions

The criterion (standards G1.0, G1.3) requires each method to be documented with a primary reference and its assumptions.

The batch path is documented only functionally: `calculateContrasts`'s description says "Optionally, a batch column can be specified allowing compensation for covariate variation in the statistical model. This is only compatible with a Limma-based statistical analysis" ([man/calculateContrasts.Rd L52-L56](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/calculateContrasts.Rd#L52-L61)), with no reference to the batch-in-limma literature and no statement of assumptions. The README's reference list ([README.md L72-L90](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L72-L90)) cites limma generally (Ritchie 2015) but nothing ties a reference to batch handling.

The retention-time-segmented approach is described as "inspired by previously outlined approaches" ([README.md L25](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L25)) with no citation identifying which approach; the vignette's "Retention time normalization" section ([vignette.Rmd L132-L224](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L132-L224)) and [man/getRTNormalizedMatrix.Rd](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/getRTNormalizedMatrix.Rd#L36-L40) describe the mechanics (windows, widening, offsets) but name no primary reference and state no assumptions about the technical effect being corrected. G1.0 and G1.3 are therefore not met for either method.

- [man/calculateContrasts.Rd — batchCol documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/calculateContrasts.Rd#L52-L61)
- [README.md — "inspired by previously outlined approaches"](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L25)
- [README.md — References list without an RT-method citation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L72-L90)
- [vignette.Rmd — Retention time normalization section](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L132-L224)

## 2. TEC-UNB-BIOLOGY: model-term batch is accounted for; the RT-corrected matrix is not

The batch path satisfies the criterion's alternative: batch enters only as a design term. `setupModel` builds `~0+Variable+Batch` when `batchCol` is given and refuses non-limma types ([R/NormalyzerStatistics.R L368-L386](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L368-L386)); `calculateContrasts` fits `limma::lmFit` on that design and contrasts only `Variable` levels ([R/NormalyzerStatistics.R L256-L260](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L256-L260), [L418-L426](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L418-L426)), so the Batch term's degrees of freedom are consumed inside the limma fit rather than by a pre-corrected matrix. No batch-corrected matrix is produced anywhere.

The RT path does not use group labels: `getRTNormalizedMatrix` windows the matrix by retention time alone and applies the supplied normalization method per window ([R/higherOrderNormMethods.R L33-L122](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/higherOrderNormMethods.R#L33-L122)), so biological differences are not consumed by the correction. However, the resulting corrected matrices (RT-median/RT-mean/RT-Loess/RT-VSN, [R/NormalyzerResults.R L142-L194](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L134-L194)) are written for the user to feed into `normalyzerDE` ([R/NormalyzerDE.R L268-L307](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L268-L307)), and neither code nor documentation accounts for the degrees of freedom or variance consumed by the windowed correction in that downstream test, nor documents how the correction interacts with biological differences. The criterion is met only for the model-term path; per the no-partial rule the verdict is ✗.

- [setupModel — batch as a model term](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L368-L386)
- [calculateContrasts — batchCol handling and limma fit](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L208-L260)
- [getRTNormalizedMatrix — label-blind RT windows](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/higherOrderNormMethods.R#L33-L122)
- [normMethods — RT-corrected matrices produced for downstream use](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L134-L194)

## 3. TEC-PRV-RAW: uncorrected values are kept alongside corrected ones

`writeNormalizedDatasets`, called at step 4 of the `normalyzer` pipeline ([R/NormalyzerDE.R L179-L181](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L179-L181)), writes each normalization (including every RT-corrected matrix, which are members of the same `normalizations` list) to its own file and additionally writes the uncorrected data as `submitted_rawdata.txt` ([R/outputUtils.R L21-L91](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/outputUtils.R#L21-L91), especially [L81-L90](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/outputUtils.R#L81-L90)). The raw values are held in the `NormalyzerDataset` (`filterrawdata` slot) to which the results object stays linked ([R/NormalyzerResults.R L1-L20](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L1-L20)). For the batch path no matrix is corrected at all, so uncorrected values are trivially retained. The criterion is met.

- [writeNormalizedDatasets — raw file written next to normalized matrices](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/outputUtils.R#L21-L91)
- [NormalyzerResults — link to the raw-data NormalyzerDataset](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L1-L20)

## 4. TEC-STD-TEST: no tests against data with a known technical effect

Standards G5.4 and G5.6 are cited. Correctness-style tests exist: `test_calculateStatistics.R` contains a batch-model test that fits `~0+Variable+Batch` on real example data and asserts expected Fold and Ave values ([tests/testthat/test_calculateStatistics.R L274-L316](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_calculateStatistics.R#L274-L316)), and `test_higherOrderNormMethods.R` asserts fixed dimensions and column sums for `getRTNormalizedMatrix`/`getSmoothedRTNormalizedMatrix` on real example data with two normalization methods ([tests/testthat/test_higherOrderNormMethods.R L18-L154](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_higherOrderNormMethods.R#L18-L154)).

However, no test constructs data with a known technical effect (e.g. a simulated batch shift or injected RT drift) and checks that the correction recovers or removes it — the G5.6 parameter-recovery case. The batch test uses unmodified example data with no injected batch effect, and its p-value/FDR assertions are commented out as version-dependent ([L310-L315](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_calculateStatistics.R#L310-L315)). The criterion's core requirement — testing against data with a known technical effect — is not met.

- [test_calculateStatistics.R — batch-model test on real data, p/FDR assertions commented out](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_calculateStatistics.R#L274-L316)
- [test_higherOrderNormMethods.R — fixed-value RT normalization tests](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_higherOrderNormMethods.R#L18-L154)

# Defects noticed

- The vignette abstract claims differential expression "using either the empirical Bayes Limma approach or ANOVA" ([vignette.Rmd L7](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L7)), while the DE entry point documents test types "Limma or welch" ([man/calculateContrasts.Rd L44](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/calculateContrasts.Rd#L44)); ANOVA is implemented only for the normalization evaluation (`calculateANOVAPValues` in R/analyzeResults.R).
- The batch-model test disables its p-value and FDR assertions ("These P-values vary slightly with versions / Commented out not to break tests with version updates"), so the test does not verify the statistical output it sets expected values for ([test_calculateStatistics.R L310-L315](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_calculateStatistics.R#L310-L315)).

# Not run

- Nothing was installed or executed; all tests were read, not run, so whether they pass at this commit was not verified.
- The online server referenced in the README (https://normalyzerde.serve.scilifelab.se) was not inspected; network access was limited to cloning the given repository.
- The runtime behaviour of limma's `eBayes` with the `~0+Variable+Batch` design (degrees-of-freedom consumption) was not executed or verified; only the model construction in the source was read.