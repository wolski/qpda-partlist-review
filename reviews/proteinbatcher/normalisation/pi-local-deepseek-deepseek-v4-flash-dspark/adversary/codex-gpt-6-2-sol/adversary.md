---
title: "proteinbatcher — Normalisation: adversary review"
author: "QPDA adversary reviewer (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteinbatcher
  part: normalisation
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: Codex version unavailable
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: NRM-STD-DOC
      outcome: "confirmed"
      reason: "The documented pipeline and exported API offer no cross-sample intensity normalisation. See 1."
    - criterion: NRM-UNB-LABELS
      outcome: "disputed"
      reason: "The cited group-aware source range shows filtering alone and cannot establish the broader claim about imputation or exclusivity. See 2."
    - criterion: NRM-PRV-RAW
      outcome: "confirmed"
      reason: "The cited before-and-after outputs track imputation, and the workflow produces no normalised assay. See 3."
    - criterion: NRM-STD-TEST
      outcome: "disputed"
      reason: "The cited ranges show one imputation validation test and header trimming, without supporting the suite-wide and repository-wide claims. See 4."
  feature_checks: []
  not_run:
    - "ProteinBatcher installation and runtime checks, including tests, examples, vignettes and builds, were excluded by the read-only review protocol."
    - "The exact Codex harness version and model variant were unavailable in the supplied run metadata."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteinbatcher
> Part: normalisation
> Components, each to be cloned at the given version:
> - ProteinBatcher: https://github.com/bioc/ProteinBatcher at ffbf19397bf870f036fd6920889c236a320c6e35
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: ProteinBatcher at `ffbf19397bf870f036fd6920889c236a320c6e35`.
- Session read:
  - Read the qpda-review skill, part list, report template and general and EDA standards. Listed the reference directories.
  - Ran Git init, shallow fetch, detached checkout and HEAD verification. Listed the repository root, `R/`, `man/`, `vignettes/` and test paths. The report records the root listing as `ls -la src/ProteinBatcher`. The session shows the equivalent `ls -la` from within the clone.
  - Opened `README.md`, `DESCRIPTION`, `NEWS.md`, `NAMESPACE`, `R/Step1_Filter_Imputation.R`, `R/Step6_Wrapper_Workflow.R`, `R/Wrapper_Imputation_helpers.R`, `man/impute_se.Rd`, `vignettes/Vignette.Rmd` and the start of `tests/testthat/test-impute_se.R`. All cited files were opened. The session records numbered excerpts and grep hits in addition to direct file reads.
  - Ran recursive source and documentation searches, a test-directory keyword search, a repository-wide filename search, and searches of the bundled DIA-NN matrix and its header. The header search returned no match. The test-directory search returned no text, and the log shows direct test source inspection for the imputation test excerpt only.
  - Checked pi environment metadata, version and date. Wrote and edited the report, attempted Python YAML validation, then reread the report. YAML validation in the original session failed because PyYAML was unavailable. The session records no package installation or execution.
- Prompt check: `passed: the session's first user message equals the rendered prompt`

# Headline

Two verdicts are confirmed and two are disputed on citation coverage. There are zero false feature claims among the entries eligible for checking. The session shows no ProteinBatcher installation, build or execution.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| NRM-STD-DOC | not claimed | confirmed | The documented pipeline and exported API offer no cross-sample intensity normalisation. See 1. |
| NRM-UNB-LABELS | not claimed | disputed | The cited group-aware source range shows filtering alone and cannot establish the broader claim about imputation or exclusivity. See 2. |
| NRM-PRV-RAW | not claimed | confirmed | The cited before-and-after outputs track imputation, and the workflow produces no normalised assay. See 3. |
| NRM-STD-TEST | not claimed | disputed | The cited ranges show one imputation validation test and header trimming, without supporting the suite-wide and repository-wide claims. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |

The report has no found or proposed new features.

# Details

## 1. NRM-STD-DOC: Documented workflow

The session opened all four cited ranges. NAMESPACE lists the exported functions, the README and vignette describe the same downstream sequence, and the wrapper calls import, filtering, imputation, limma, output organisation and optional plotting. I checked the import helper as well. Its pointwise log transformation changes the intensity scale without estimating or aligning sample-specific distributions. The documented design offers no cross-sample intensity normalisation method to which G1.0 and G1.3 would apply.

- [Exported functions](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/NAMESPACE#L3-L9)
- [Wrapper sequence](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L283-L350)
- [Vignette overview](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L21-L27)
- [README pipeline summary](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/README.md#L24-L31)
- [Pointwise log transformation during import](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L458-L463)

## 2. NRM-UNB-LABELS: Group-aware preprocessing citation

Both citations were opened. The first range computes a per-condition proportion of observed values and combines the resulting row-retention flags. The second calls filtering and imputation, without showing how imputation uses labels. The first link is labelled as evidence that filtering and imputation are the only group-aware preprocessing, a claim that the range does not establish. Independent inspection supports the underlying absence of group-aware normalisation. The imputation path uses condition labels to fill missing cells, with a global or per-condition LDV source.

- [Reported per-condition filtering range](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L130-L142)
- [Reported wrapper calls](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L291-L301)
- [Imputation implementation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L249-L266)
- [Global and per-condition LDV options](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L59-L70)

## 3. NRM-PRV-RAW: Imputation snapshots

The session opened both cited ranges. The helper writes the before and after assays to the two imputation CSVs described in the vignette, and the wrapper passes the filtered and imputed objects to that helper. The wrapper returns the imported, filtered and imputed objects and the model effects. That design provides no normalised counterpart for the criterion to assess.

- [Imputation CSV writer](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L253-L268)
- [Vignette description of the CSVs](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L302-L304)
- [Wrapper return objects](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L361-L370)

## 4. NRM-STD-TEST: Test coverage citation

The reviewer opened the imputation test excerpt and the helper file containing the header-trimming lines. The cited test excerpt validates imputation inputs. It does not list the suite or show absence of normalisation tests. The helper excerpt trims annotation column names and does not substantiate the cited repository-wide search summary. The session separately shows a keyword search of the tests with no output. My own source and test searches found no cross-sample normalisation method or associated tests, so the underlying inapplicability of G5.4 and G5.5 is consistent with the design. The linked ranges do not establish the claims made for them.

- [Imputation input-validation test](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-impute_se.R#L1-L10)
- [Annotation header whitespace trimming](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L178-L180)

# Not run

- ProteinBatcher installation and runtime checks, including tests, examples, vignettes and builds, were excluded by the read-only review protocol.
- The exact Codex harness version and model variant were unavailable in the supplied run metadata.
