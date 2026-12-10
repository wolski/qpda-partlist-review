---
title: "alphapepttools — Transparency: adversary review"
author: "Codex (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: alphapepttools
  part: transparency
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: "Codex (version unavailable)"
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: TRN-PRV-VALUE
      outcome: "confirmed"
      reason: "Filtering flags features and imputation writes values without recording their individual history. See 1."
    - criterion: TRN-PRV-STEP
      outcome: "disputed"
      reason: "The reviewer cited a PCA storage block that the session shows only as isolated grep hits. See 2."
    - criterion: TRN-STD-REPRO
      outcome: "disputed"
      reason: "The cited workflows and dataset entries do not establish code coverage for all publication performance claims under G1.5. See 3."
  feature_checks:
    - label: "quality-control metrics recorded with the data"
      outcome: "confirmed"
      reason: "The documented public function adds intensity, detection count and completeness columns to the same AnnData object. See 4."
  not_run:
    - "Tool, tests and notebooks were inspected as source only, so runtime results were not reproduced."
    - "Dataset URLs and the external preprint were outside the local inspection, so dataset availability and coverage of the preprint's claims were not verified."
    - "The Codex harness version was unavailable in the session context."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: alphapepttools
> Part: transparency
> Components, each to be cloned at the given version:
> - alphapepttools: https://github.com/MannLabs/alphapepttools at v0.5.1
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: `alphapepttools` at `a72c02b051954b2bc63b8b3abf89d58c2fad7445`.
- Session read:
  - The pi session shows the tagged clone, `git rev-parse HEAD`, and a final `git status --short`. It read the review skill, criteria, template and G1.5, plus the repository README, changelog, API, tutorials, references and data helper documentation.
  - Direct source reads covered package exports, the decorator and AnnData factory, preprocessing data, imputation and transformation, the metrics module and QC implementation, the plotting exports and figure helper, the dataset loader and registry, and the data preprocessing test. Shell searches and excerpts also inspected plot definitions, imputation tests, pooled feature metrics, AnnData metadata references and notebook source.
  - The reviewer used `ls`, `find`, `grep`, `wc`, `nl`, `sed`, `cat`, `head`, `sort` and `awk` for inspection. Python parsed notebook JSON and attempted to parse the report YAML. The latter returned `NO_PYYAML`. The other commands queried environment metadata, pi's version and the date, and the session shows the report being written, edited and reread.
- Prompt check: “passed: the session's first user message equals the rendered prompt”

# Headline

One verdict is confirmed, two are disputed, and the one proposed feature is confirmed with zero false feature claims. The session shows source inspection and notebook JSON parsing, with no tool installation or execution. No reviewer-directed instructions surfaced in the repository material inspected.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TRN-PRV-VALUE | not claimed | confirmed | Filtering flags features and imputation writes values without recording their individual history. See 1. |
| TRN-PRV-STEP | not claimed | disputed | The reviewer cited a PCA storage block that the session shows only as isolated grep hits. See 2. |
| TRN-STD-REPRO | ✓ | disputed | The cited workflows and dataset entries do not establish code coverage for all publication performance claims under G1.5. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| quality-control metrics recorded with the data | confirmed | The documented public function adds intensity, detection count and completeness columns to the same AnnData object. See 4. |

# Details

## 1. TRN-PRV-VALUE: value history is outside the documented outputs

Completeness filtering writes a Boolean per feature to `adata.var` or returns a feature subset. Gaussian imputation uses missing positions during computation, then stores the resulting matrix in `X` or a layer. The special-value helper returns a temporary Boolean mask. The other imputation entry points likewise store processed values, and the documented option to copy a layer requires the caller to create the copy. The reviewer opened all three cited files.

- [Completeness filter output](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1215-L1228)
- [Gaussian imputation replaces missing positions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L65-L71)
- [Public imputation function stores its result](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L157-L184)
- [Special-value helper returns its mask](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/transform.py#L70-L88)

## 2. TRN-PRV-STEP: PCA citation was only partially inspected

The pinned source stores pooled CV and PCA variance in `adata.uns`. The skin study explicitly copies a matrix into a layer after calling the filter. A search of output metadata writes and preprocessing entry points did not reveal a documented step-and-parameter record. The reviewer opened the pooled CV source and both skin-study excerpts. For the cited PCA block, the session shows a recursive grep matching lines 174 and 184, with no opening of the block itself. The citation rule warrants a dispute even though the pinned code supports the design conclusion.

- [Pooled CV storage](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/metrics/feature_level.py#L380-L388)
- [PCA storage block](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/embeddings.py#L174-L188)
- [Skin notebook explains the layer copies](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_03_biomarker_skin.ipynb#L340-L342)
- [Skin notebook applies the filter and copies the matrix](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_03_biomarker_skin.ipynb#L373-L374)

## 3. TRN-STD-REPRO: publication claim coverage is unverified

The tutorial index lists five study workflows and two supplementary notebooks. The CSF notebook requests its report and metadata and begins constructing AnnData. The scalability notebook requests the PCA-N dataset and includes timed import and analysis code. The dataset registry identifies the cited CSF, PELSA and PCA-N inputs. The reviewer inspected these cited files. G1.5 calls for all code needed to reproduce the results underlying publication performance claims. The report expressly says it did not inspect the preprint or establish coverage, and its citations establish availability of particular workflows without mapping the publication's claims to code. The affirmative verdict exceeds that evidence.

- [Tutorial and supplementary notebook index](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/tutorials.md#L5-L35)
- [CSF data retrieval and import](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_01_biomarker_csf.ipynb#L222-L226)
- [Scalability dataset retrieval](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/supplementary/supplementary_02_scalability-demo_PCAn.ipynb#L55-L56)
- [Scalability import timing](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/supplementary/supplementary_02_scalability-demo_PCAn.ipynb#L82-L95)
- [CSF dataset entry](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/data/datasets.yaml#L48-L55), [PELSA dataset entry](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/data/datasets.yaml#L94-L99), [PCA-N dataset entry](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/data/datasets.yaml#L140-L147)

## 4. quality-control metrics recorded with the data: metrics stored in AnnData

The API index exposes `metrics.calculate_qc_metrics`, and its generated documentation uses the docstring that enumerates the sample and feature columns. The cited implementation range contains that docstring. The immediately following executable lines call the metric functions for both axes and add their results to `adata.obs` and `adata.var` in place. The neutral label describes numeric QC annotations, which have distinct scope from the existing per-value provenance, visual QC and analysis report rows.

- [Public API listing](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L56-L66)
- [QC documentation and implementation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/metrics/sample_and_feature_level.py#L212-L249)

# Not run

- Tool, tests and notebooks were inspected as source only, so runtime results were not reproduced.
- Dataset URLs and the external preprint were outside the local inspection, so dataset availability and coverage of the preprint's claims were not verified.
- The Codex harness version was unavailable in the session context.
