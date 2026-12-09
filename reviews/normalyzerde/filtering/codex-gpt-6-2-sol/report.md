---
title: "normalyzerde — Filtering: AI-assisted part review"
author: "Codex (AI-assisted, codex-cli 0.174.0 / GPT-6)"
date: 2026-12-08
qpda:
  schema: 1
  kind: review
  tool: normalyzerde
  part: filtering
  components:
    - name: NormalyzerDE
      repository: https://github.com/ComputationalProteomics/NormalyzerDE
      version: 172959e0bd190b656dd78f94e7cf3799df61f06d
      commit: 172959e0bd190b656dd78f94e7cf3799df61f06d
  harness: codex-cli 0.174.0
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: FLT-STD-DOC
      verdict: "✗"
      reason: "The help describes the primary count rules but leaves the ANOVA cutoff and batch-specific grouping unspecified. See 1."
    - criterion: FLT-UNB-LABELS
      verdict: "✗"
      reason: "Both testing paths use group-dependent eligibility without documenting and accounting for its inferential consequences. See 2."
    - criterion: FLT-PRV-RECORD
      verdict: "✗"
      reason: "The outputs do not provide a recoverable record of every removal and its rule. See 3."
    - criterion: FLT-STD-TEST
      verdict: "✗"
      reason: "Tests assert expected group-filter results but omit empty input, all-missing rows and normalization input filtering. See 4."
  features:
    - label: "filter by q-value or score"
      status: "not found"
    - label: "filter by number of peptides per protein"
      status: "not found"
    - label: "filter by detection count across all samples"
      status: "found"
      implementation: "normalyzer(); getVerifiedNormalyzerObject() via filterOnlyNARows()"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L256-L267"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/NEWS#L175-L177"
    - label: "filter by detection count per group"
      status: "found"
      implementation: "normalyzerDE(leastRepCount); calculateContrasts(leastRepCount)"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L218-L238"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/calculateContrasts.Rd#L33-L55"
  new_features:
    - label: "filter samples by number of detected features"
      implementation: "normalyzer(omitLowAbundSamples, sampleAbundThres); getVerifiedNormalyzerObject(omitSamples, threshold)"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L479-L533"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzer.Rd#L51-L56"
  defects:
    - summary: "The sample-abundance help states a default of 15, while normalyzer() defaults to 5."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzer.Rd#L51-L56"
    - summary: "The ANOVA filter helper help describes a half-present rule, while the implementation checks a minimum count in every group."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/getRowNAFilterContrast.Rd#L5-L16"
    - summary: "NormalyzerStatistics help advertises filteredDataMat and filteringContrast slots that the class does not declare."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/NormalyzerStatistics.Rd#L28-L38"
    - summary: "NormalyzerDataset describes filterrawdata as removing low-abundance rows, while the constructor creates it by selecting sample columns."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDataset.R#L7-L17"
  not_run:
    - "Runtime behavior, examples, tests and generated outputs were not checked because qpda-review requires source inspection only."
    - "The hosted web interface was outside the pinned component scope and was not checked."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: normalyzerde
> Part: filtering
> Components, each to be cloned at the given version:
> - NormalyzerDE: https://github.com/ComputationalProteomics/NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin.

# Method

- Components cloned: NormalyzerDE at `172959e0bd190b656dd78f94e7cf3799df61f06d`.
- Commands run, verbatim, with their exit status
  - `cat .agents/skills/qpda-review/SKILL.md; ls -a` (exit 0)
  - `git init -q src/NormalyzerDE` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -n -A 48 'id: filtering' .agents/skills/qpda-review/references/partlist.yaml` (exit 0)
  - `git -C src/NormalyzerDE fetch -q --depth 1 https://github.com/ComputationalProteomics/NormalyzerDE 172959e0bd190b656dd78f94e7cf3799df61f06d` (exit 0)
  - `rg -n 'G1\.0|G1\.3|G5\.4|G5\.8[ac]' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `cat harness.log` (exit 0)
  - `codex --version` (exit 0)
  - `sed -n '60,68p;110,116p;484,504p;523,537p' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `git -C src/NormalyzerDE checkout -q --detach FETCH_HEAD` (exit 0)
  - `rg --files src/NormalyzerDE` (exit 0)
  - `git -C src/NormalyzerDE rev-parse HEAD` (exit 0)
  - `rg -in 'filter|complete.cases|rowSums|na.omit|q.value|minimum|all.missing' src/NormalyzerDE -g '!*.svg' -g '!*.txt' -g '!*.csv'` (exit 0)
  - `nl -ba src/NormalyzerDE/R/NormalyzerDE.R` (exit 0)
  - `nl -ba src/NormalyzerDE/R/utils.R` (exit 0)
  - `nl -ba src/NormalyzerDE/R/inputVerification.R` (exit 0)
  - `nl -ba src/NormalyzerDE/R/NormalyzerStatistics.R` (exit 0)
  - `rg -n '^' src/NormalyzerDE/R/inputVerification.R -m 0` (exit 1)
  - `rg -n '^' src/NormalyzerDE/R/inputVerification.R | sed -n '160,276p;471,529p'` (exit 0)
  - `rg -n '^' src/NormalyzerDE/R/outputUtils.R | sed -n '1,120p'` (exit 0)
  - `rg -n '^' src/NormalyzerDE/R/utils.R | sed -n '99,127p;178,205p'` (exit 0)
  - `rg -n '^' src/NormalyzerDE/R/analyzeResults.R | sed -n '270,340p'` (exit 0)
  - `rg -in 'test_that|threshold|missing|leastRep|omitSamples' src/NormalyzerDE/tests` (exit 0)
  - `nl -ba src/NormalyzerDE/inst/CITATION` (exit 0)
  - `rg -in 'reverse|contaminant|peptide|qvalue|q-value|score' src/NormalyzerDE/R/preparsers.R src/NormalyzerDE/R/inputVerification.R src/NormalyzerDE/vignettes/vignette.Rmd` (exit 0)
  - `rg -n 'omitLow|sampleAbund|leastRep|NA|citation|filter|sigThres|inputFormat' src/NormalyzerDE/README.md src/NormalyzerDE/vignettes/vignette.Rmd src/NormalyzerDE/NEWS src/NormalyzerDE/man/normalyzer.Rd src/NormalyzerDE/man/normalyzerDE.Rd` (exit 0)
  - `nl -ba src/NormalyzerDE/man/calculateContrasts.Rd` (exit 0)
  - `rg -n -A 45 '^generateAnnotatedMatrix' src/NormalyzerDE/R/NormalyzerStatistics.R` (exit 1)
  - `nl -ba src/NormalyzerDE/tests/testthat/test_utils.R` (exit 0)
  - `nl -ba src/NormalyzerDE/tests/testthat/test_inputVerification.R` (exit 0)
  - `nl -ba src/NormalyzerDE/man/getRowNAFilterContrast.Rd` (exit 0)
  - `rg -n '^' src/NormalyzerDE/tests/testthat/test_calculateStatistics.R | sed -n '1,45p'` (exit 0)
  - `rg -n '^' src/NormalyzerDE/R/NormalyzerDataset.R | sed -n '1,105p'` (exit 0)
  - `nl -ba src/NormalyzerDE/R/preparsers.R` (exit 0)
  - `rg -n '^' src/NormalyzerDE/man/normalyzer.Rd | sed -n '10,17p;48,59p'` (exit 0)
  - `rg -n 'export\((normalyzer|normalyzerDE|getVerifiedNormalyzerObject|calculateContrasts)\)' src/NormalyzerDE/NAMESPACE` (exit 0)
  - `rg -n '^(Package|Version|Authors@R)|Creator|Maintainer' src/NormalyzerDE/DESCRIPTION` (exit 0)
  - `rg -n 'name="generateAnnotatedMatrix"|generateAnnotatedMatrix|filteringContrast|filteredDataMat' src/NormalyzerDE/R` (exit 0)
  - `rg -n '^' src/NormalyzerDE/README.md | sed -n '1,32p;71,87p'` (exit 0)
  - `rg -n 'ANOVA|calculateANOVA' src/NormalyzerDE/R/analyzeResults.R src/NormalyzerDE/tests src/NormalyzerDE/man/calculateANOVAPValues.Rd` (exit 0)
  - `rg -n -A 38 'setMethod\(.*generateAnnotatedMatrix|f="generateAnnotatedMatrix"' src/NormalyzerDE/R` (exit 1)
  - `git -C src/NormalyzerDE --no-optional-locks status --short` (exit 0)
  - `rg -n '^' src/NormalyzerDE/R/calculateStatistics.R | sed -n '79,159p'` (exit 0)
  - `rg -n '^' src/NormalyzerDE/tests/testthat/test_calculateStatistics.R | sed -n '175,230p'` (exit 0)
  - `rg -n '^' src/NormalyzerDE/R/NormalyzerStatistics.R | sed -n '1,67p'` (exit 0)
  - `rg -n '^' src/NormalyzerDE/R/inputVerification.R | sed -n '527,538p'` (exit 0)
  - `rg -in 'calculateANOVAPValues|q[.-]?value|peptide count|independent filter' src/NormalyzerDE/R src/NormalyzerDE/man src/NormalyzerDE/vignettes src/NormalyzerDE/README.md` (exit 0)
  - `nl -ba src/NormalyzerDE/man/calculateANOVAPValues.Rd` (exit 0)
  - `rg -n '^' src/NormalyzerDE/man/NormalyzerStatistics.Rd | sed -n '28,43p'` (exit 0)
  - `rg -n '^' src/NormalyzerDE/vignettes/vignette.Rmd | sed -n '287,310p'` (exit 0)
  - `rg -n -i 'filter|score|peptide|threshold' src/NormalyzerDE/man/setupRawDataObject.Rd src/NormalyzerDE/man/analyzeNormalizations.Rd` (exit 1)
  - `rg -n '^' src/NormalyzerDE/R/NormalyzerEvaluationResults.R | sed -n '69,94p'` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

NormalyzerDE drops rows with zero detections before normalization, can omit samples below a configurable detection count, and applies per-group detection thresholds before differential expression and ANOVA. The main thresholds are documented, with gaps in the batch and ANOVA rules, the treatment of group-dependent selection, removal records, and edge-case tests.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| FLT-STD-DOC | ✗ | The help describes the primary count rules but leaves the ANOVA cutoff and batch-specific grouping unspecified. See 1. |
| FLT-UNB-LABELS | ✗ | Both testing paths use group-dependent eligibility without documenting and accounting for its inferential consequences. See 2. |
| FLT-PRV-RECORD | ✗ | The outputs do not provide a recoverable record of every removal and its rule. See 3. |
| FLT-STD-TEST | ✗ | Tests assert expected group-filter results but omit empty input, all-missing rows and normalization input filtering. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| filter by q-value or score | not found |  |
| filter by number of peptides per protein | not found |  |
| filter by detection count across all samples | found | [normalyzer(); getVerifiedNormalyzerObject() via filterOnlyNARows()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L256-L267), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/NEWS#L175-L177) |
| filter by detection count per group | found | [normalyzerDE(leastRepCount); calculateContrasts(leastRepCount)](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L218-L238), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/calculateContrasts.Rd#L33-L55) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| filter samples by number of detected features | [normalyzer(omitLowAbundSamples, sampleAbundThres); getVerifiedNormalyzerObject(omitSamples, threshold)](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L479-L533) |

# Details

## 1. FLT-STD-DOC: Filter rules and terminology

The release notes describe the all-missing row rule. The normalization help defines sample removal by a count of non-missing values, and the contrast help states a minimum number of replicates in each group. The contrast help describes batch as a model covariate but does not say that enabling it changes the filter to count within every observed condition-by-batch combination. The ANOVA help does not specify the fixed cutoff of two non-missing values per group. These are gaps under G1.3. The repository cites the primary NormalyzerDE paper under G1.0, and the filters are presented as count rules without attribution to a separate published method.

The reviewed MaxQuant parser selects columns, carrying PEP as peptide annotation. The differential-expression help describes significance cutoffs for diagnostic plots. I found no documented pre-analysis filter by score or peptide count per protein in the package documentation or source.

- [All-missing row rule](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/NEWS#L175-L177)
- [Sample detection count](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzer.Rd#L51-L56)
- [Contrast and batch help](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/calculateContrasts.Rd#L33-L55)
- [Condition-by-batch grouping](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L218-L238)
- [ANOVA help](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/calculateANOVAPValues.Rd#L23-L28)
- [ANOVA cutoff](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/analyzeResults.R#L302-L309)
- [Package citation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/inst/CITATION#L1-L12)
- [MaxQuant parser](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/preparsers.R#L14-L48)
- [Diagnostic thresholds](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzerDE.Rd#L61-L72)

## 2. FLT-UNB-LABELS: Use of group labels

The all-missing row filter uses the assay alone. Sample eligibility uses column counts of non-missing values. The sample-filter helper takes a group vector for positional indices, and the group values do not determine which counts pass.

Differential expression applies a shared row filter before fitting models or iterating through the requested contrasts. For a positive cutoff, every condition, or every observed condition-by-batch combination when batch is supplied, must meet the non-missing count. A cutoff of zero disables this rule. Normalization evaluation likewise applies a per-group rule before ANOVA. The help describes eligibility and the missing ANOVA results for excluded rows. The testing code then fits or tests on the retained rows and applies its usual adjustment to the test results. The documentation and code provide no rationale or method that accounts for group-dependent selection in the inference.

- [Whole-matrix row filter](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L256-L267)
- [Sample count rule](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L479-L493)
- [Contrast grouping and model fit](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L218-L261)
- [Per-group filter and zero bypass](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L178-L203)
- [Contrast tests and adjustments](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L388-L433)
- [ANOVA gate and p-values](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/analyzeResults.R#L302-L328)
- [ANOVA adjustment](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerEvaluationResults.R#L83-L90)
- [Contrast documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/calculateContrasts.Rd#L33-L55)

## 3. FLT-PRV-RECORD: Removal records and recovery

The normalization workflow reports a count of all-missing rows and drops those rows before building its dataset. Low-count samples can generate a warning with positions, counts and threshold. The intermediate dataset keeps the processed matrix before sample omission alongside the retained subset, so the omitted sample values for retained rows can be recovered from that object. The workflow writes the retained subset as its raw-data table and does not persist an exclusion record or the dropped rows' annotations.

Differential expression keeps the expression matrix and uses a local row mask to place results back at retained positions. The annotated output combines the matrix with statistic columns and contains no explicit filter decision or rule field. Missing statistics alone cannot identify exclusions because Welch can also return missing p-values for rows it receives. These partial traces do not cover every removal with its rule and recoverable data.

- [All-missing row message and subset](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L256-L267)
- [Sample warnings](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L507-L524)
- [Dataset inputs after filtering](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L217-L250)
- [Retained sample subset and dataset slots](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDataset.R#L64-L99)
- [Written raw-data table](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/outputUtils.R#L77-L90)
- [Local mask and result placement](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L322-L334)
- [Annotated table fields](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L94-L109)
- [Missing Welch results from test eligibility or errors](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L388-L406)

## 4. FLT-STD-TEST: Correctness and edge cases

For G5.4, the group-filter test compares the retained data with a fixed expected table and checks that zero disables the threshold. The ANOVA filtering helper test checks an exact logical mask. The first fixture includes a row missing throughout one group but observed in the other.

I found no filter assertions for zero-length input (G5.8a) or a feature missing across every sample (G5.8c). The input-verification test checks parsing, column totals, names and annotations, and does not exercise automatic all-missing row removal or low-count sample omission.

- [Expected filtered rows and zero bypass test](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_calculateStatistics.R#L6-L44)
- [Expected group-filter mask test](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_utils.R#L12-L23)
- [Input parsing assertions](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_inputVerification.R#L22-L41)

# Defects noticed

- The sample-abundance help states a default of 15, while normalyzer() defaults to 5. [Evidence](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzer.Rd#L51-L56), [Entry-point default](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L86-L95).
- The ANOVA filter helper help describes a half-present rule, while the implementation checks a minimum count in every group. [Evidence](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/getRowNAFilterContrast.Rd#L5-L16), [Actual count rule](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L107-L125).
- NormalyzerStatistics help advertises filteredDataMat and filteringContrast slots that the class does not declare. [Evidence](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/NormalyzerStatistics.Rd#L28-L38), [Class declaration](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L22-L37).
- NormalyzerDataset describes filterrawdata as removing low-abundance rows, while the constructor creates it by selecting sample columns. [Evidence](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDataset.R#L7-L17), [Constructor subset](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDataset.R#L61-L72).

# Not run

- Runtime behavior, examples, tests and generated outputs were not checked because qpda-review requires source inspection only.
- The hosted web interface was outside the pinned component scope and was not checked.
