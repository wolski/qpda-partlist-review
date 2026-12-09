---
title: "proteinbatcher — Filtering: AI-assisted part review"
author: "Codex (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: proteinbatcher
  part: filtering
  components:
    - name: ProteinBatcher
      repository: https://github.com/bioc/ProteinBatcher
      version: ffbf19397bf870f036fd6920889c236a320c6e35
      commit: ffbf19397bf870f036fd6920889c236a320c6e35
  harness: Codex (version unavailable)
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: FLT-STD-DOC
      verdict: "✗"
      reason: "The standalone help defines the rule, but pipeline help leaves the threshold direction ambiguous. See 1."
    - criterion: FLT-UNB-LABELS
      verdict: "✗"
      reason: "Condition labels determine retention, and the pipeline does not document or account for this selection in testing. See 2."
    - criterion: FLT-PRV-RECORD
      verdict: "✗"
      reason: "The removal table records the rule but lacks a guaranteed row key and discarded assay values. See 3."
    - criterion: FLT-STD-TEST
      verdict: "✗"
      reason: "Tests assert expected removals and cover an all-missing row, but no empty assay is tested through the filter. See 4."
  features:
    - label: filter by q-value or score
      status: "not found"
    - label: filter by number of peptides per protein
      status: "not found"
    - label: filter by detection count across all samples
      status: "not found"
    - label: filter by detection count per group
      status: "found"
      implementation: "filter_se_missing(percentage), run_proteomics_pipeline(percent_missing)"
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L113-L144"
      documentation: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/filter_se_missing.Rd#L33-L49"
  new_features: []
  defects:
    - summary: "At percentage = 0, the implementation also keeps all-missing rows whenever any valid condition exists."
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L129-L144"
    - summary: "The vignette describes filtering CSV export under plots = TRUE, but the pipeline writes the CSV before checking plots."
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L287-L299"
  not_run:
    - "Package code, examples, builds and tests were not executed, per the skill. Runtime behavior and test outcomes remain unverified."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteinbatcher
> Part: filtering
> Components, each to be cloned at the given version:
> - ProteinBatcher: https://github.com/bioc/ProteinBatcher at ffbf19397bf870f036fd6920889c236a320c6e35
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin.

# Method

- Components cloned: ProteinBatcher at `ffbf19397bf870f036fd6920889c236a320c6e35`.
- Commands run, verbatim, with their exit status
  - `cat .agents/skills/qpda-review/SKILL.md; ls -a` (0)
  - `git init -q src/ProteinBatcher` (0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (0)
  - `rg -n 'filtering|FLT' .agents/skills/qpda-review/references/partlist.md` (0)
  - `git -C src/ProteinBatcher fetch -q --depth 1 https://github.com/bioc/ProteinBatcher ffbf19397bf870f036fd6920889c236a320c6e35` (0)
  - `sed -n '34,60p' .agents/skills/qpda-review/references/partlist.md` (0)
  - `rg -n -A 4 'G1\.0|G1\.3|G5\.4|G5\.8a|G5\.8c' .agents/skills/qpda-review/references/standards/general.md` (0)
  - `head -15 harness.log` (0)
  - `git -C src/ProteinBatcher checkout -q --detach FETCH_HEAD` (0)
  - `git -C src/ProteinBatcher rev-parse HEAD` (0)
  - `rg --files src/ProteinBatcher` (0)
  - `rg -ni 'filter|q.value|contaminant|complete.cases|rowSums|rowMeans|decoy' src/ProteinBatcher -g '*.R' -g '*.Rd' -g '*.Rmd' -g 'README*'` (0)
  - `nl -ba src/ProteinBatcher/R/Step1_Filter_Imputation.R` (0)
  - `nl -ba src/ProteinBatcher/R/Step6_Wrapper_Workflow.R` (0)
  - `nl -ba src/ProteinBatcher/tests/testthat/test-filter_se_missing.R` (0)
  - `nl -ba src/ProteinBatcher/tests/testthat/test-run_proteomics_pipeline.R` (0)
  - `nl -ba src/ProteinBatcher/R/Wrapper_Imputation_helpers.R` (0)
  - `rg -n 'q.?value|peptide|decoy|contaminant|independent filter|p.adjust|readQuantTable' src/ProteinBatcher/R src/ProteinBatcher/man src/ProteinBatcher/vignettes src/ProteinBatcher/NAMESPACE` (0)
  - `git -C src/ProteinBatcher status --short` (0)
  - `nl -ba src/ProteinBatcher/man/filter_se_missing.Rd` (0)
  - `nl -ba src/ProteinBatcher/man/run_proteomics_pipeline.Rd` (0)
  - `nl -ba src/ProteinBatcher/R/MzTab_reader.R` (0)
  - `nl -ba src/ProteinBatcher/R/test_limma_helpers.R` (0)
  - `nl -ba src/ProteinBatcher/vignettes/Vignette.Rmd` (0)
  - `rg -n 'nrow\s*=\s*0|ncol\s*=\s*0|integer\(0\)|filter_se_missing|percent_missing' src/ProteinBatcher/tests` (0)
  - `nl -ba src/ProteinBatcher/NAMESPACE` (0)
  - `cat report.md` (0)
  - `git -C src/ProteinBatcher status --short` (0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

ProteinBatcher retains proteins observed in at least the specified percentage of samples in any one condition before imputation and differential testing. The pipeline help leaves the threshold direction ambiguous, the testing workflow does not account for condition-aware selection, and removal records and edge-case tests have gaps.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| FLT-STD-DOC | ✗ | The standalone help defines the rule, but pipeline help leaves the threshold direction ambiguous. See 1. |
| FLT-UNB-LABELS | ✗ | Condition labels determine retention, and the pipeline does not document or account for this selection in testing. See 2. |
| FLT-PRV-RECORD | ✗ | The removal table records the rule but lacks a guaranteed row key and discarded assay values. See 3. |
| FLT-STD-TEST | ✗ | Tests assert expected removals and cover an all-missing row, but no empty assay is tested through the filter. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| filter by q-value or score | not found | |
| filter by number of peptides per protein | not found | |
| filter by detection count across all samples | not found | |
| filter by detection count per group | found | [`filter_se_missing(percentage)`](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L113-L144), [documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/filter_se_missing.Rd#L33-L49), [`run_proteomics_pipeline(percent_missing)`](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L287-L299) |

New features (no row yet):

none

# Details

## 1. FLT-STD-DOC: Filter rule and threshold documentation

The standalone help defines detection as a non-`NA` assay value and specifies the inclusive minimum percentage of detected samples in at least one condition. This is a direct threshold rule, with no published filtering method claimed. The pipeline help calls `percent_missing` a missingness threshold without saying that it is a minimum percentage observed within any one condition. The wrapper forwards that number directly to `percentage`, so the direction matters when users set it.

- [Standalone threshold and rule](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/filter_se_missing.Rd#L19-L49)
- [Pipeline parameter description](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L127-L135)
- [Forwarding to the filter](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L274-L299)

## 2. FLT-UNB-LABELS: Condition labels in filtering and testing

`filter_se_missing()` reads `colData(se)$condition`, excludes missing labels from the calculation, and computes detection within each remaining condition. The pipeline passes the retained proteins to imputation and then to limma. The help explains the sparsity rationale but gives no account of how condition-aware selection affects testing. The contrast helper applies Benjamini–Hochberg adjustment after a separate imputation-based exclusion and does not account for the earlier missingness filter.

- [Condition-aware selection](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L110-L144)
- [Documented rationale](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/filter_se_missing.Rd#L33-L49)
- [Filter, imputation and limma sequence](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L287-L311)
- [Contrast adjustment](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L100-L124)

## 3. FLT-PRV-RECORD: Identification and recovery of removed proteins

The standalone function returns a retained object and a removal table. The table holds optional protein names and gene names plus a reason containing the threshold rounded to two decimal places as a proportion. It carries neither the original row index nor a guaranteed identifier, and the removed assay rows are discarded from the standalone return. The pipeline retains `se_raw` alongside `se_filt` and writes the removal table to CSV. The raw object preserves measurements for recovery when rows can be matched, but the removal table itself cannot always identify the excluded row.

- [Documented return and optional annotations](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/filter_se_missing.Rd#L9-L30)
- [Construction of the removed table and return value](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L143-L163)
- [Pipeline outputs](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L361-L370)
- [CSV writer](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L242-L248)

## 4. FLT-STD-TEST: Correctness and edge-case tests

The unit tests assert the number of retained proteins and check the identifiers of excluded proteins at 50% and 60%. The fixture includes a row missing in every sample. Other tests check invalid input and missing annotations. The pipeline test checks output structure and row counts. No filter assertion exercises a valid zero-row or zero-sample assay.

- [Validation, fixed expected results and missing annotations](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-filter_se_missing.R#L1-L87)
- [Pipeline filtering assertions](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-run_proteomics_pipeline.R#L56-L69)

The export list, the pipeline's import and filter sequence, and both quantification readers were checked for the other three feature rows. The TSV reader reshapes and aggregates duplicate entries by maximum intensity, and the mzTab reader extracts protein accessions and abundances. Neither reader applies an identification score or peptide-support threshold. The missingness filter computes its proportions within conditions only.

- [Exported functions](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/NAMESPACE#L3-L9)
- [TSV quantification import](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L273-L305)
- [mzTab protein and abundance import](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/MzTab_reader.R#L112-L169)
- [Per-condition selection](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L129-L144)

# Defects noticed

- At percentage = 0, the implementation also keeps all-missing rows whenever any valid condition exists. [Implementation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L129-L144), [documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/filter_se_missing.Rd#L50-L57).
- The vignette describes filtering CSV export under plots = TRUE, but the pipeline writes the CSV before checking plots. [Implementation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L287-L299), [documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L293-L301).

# Not run

- Package code, examples, builds and tests were not executed, per the skill. Runtime behavior and test outcomes remain unverified.
