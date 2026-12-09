---
title: "proteobridge — Normalisation: AI-assisted part review"
author: "Reviewer (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: proteobridge
  part: normalisation
  components:
    - name: apb2
      repository: https://github.com/anndata-omics-bridge/apb2
      version: 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17
      commit: 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17
    - name: apb-fasta
      repository: https://github.com/anndata-omics-bridge/apb-fasta
      version: 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca
      commit: 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca
    - name: apb-catalog
      repository: https://github.com/anndata-omics-bridge/apb-catalog
      version: 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
      commit: 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: NRM-STD-DOC
      verdict: "not claimed"
      reason: "The tool offers no normalisation method to document. See 1."
    - criterion: NRM-UNB-LABELS
      verdict: "not claimed"
      reason: "There is no normalisation step that could use group labels. See 2."
    - criterion: NRM-PRV-RAW
      verdict: "not claimed"
      reason: "No normalised output is produced, so there is no raw/normalised pair. See 3."
    - criterion: NRM-STD-TEST
      verdict: "not claimed"
      reason: "There is no normalisation method for which correctness would be tested. See 4."
  features:
    - label: choice among several normalisation methods
      status: "not found"
    - label: median or mean centring
      status: "not found"
    - label: quantile normalisation
      status: "not found"
    - label: variance-stabilising normalisation
      status: "not found"
    - label: robust scaling (e.g. z-score with robust estimators)
      status: "not found"
  new_features: []
  defects: []
  not_run:
    - "The tool identifier \"proteobridge\" does not appear in any cloned component; I treated the three anndata-omics-bridge components (apb2, apb-fasta, apb-catalog) given in the prompt as the tool, since they are the components named in the prompt."
    - "No normalisation behaviour could be checked by execution because the tool states that normalisation is out of scope; per the skill's ground rules nothing was installed or executed, and all evidence is source-traced."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteobridge
> Part: normalisation
> Components, each to be cloned at the given version:
> - apb2: https://github.com/anndata-omics-bridge/apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17
> - apb-fasta: https://github.com/anndata-omics-bridge/apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca
> - apb-catalog: https://github.com/anndata-omics-bridge/apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from the local plugin repository at commit `7341e1d8a615b5ce498bbdbc6b1340d7739532ad`.

# Method

- Components cloned (each `git init -q`, `git fetch -q --depth 1 <repo> <sha>`, `git checkout -q --detach FETCH_HEAD`), all exit status 0:
  - `apb2` at `5d66eaa34d14fdcaf41c24f6d0b52debf821dd17`
  - `apb-fasta` at `2581d05ed7ca405c5a1bdfb0ea76614c36b63fca`
  - `apb-catalog` at `3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc`
- `git -C src/<name> rev-parse HEAD` returned the pinned SHA for each component (all exit status 0).
- Read-only inspection commands run (all exit status 0): `grep -rniE "normaliz|normalis" src --include=...`, `grep -rniE "quantile|variance.?stabil|zscore|z-score|standardiz|centering" src/*/src`, `grep -rniE "log2|log1p|TMM|median.?center|mean.?center|rank.?normal" src/*/src`, `grep -rniE "\.scale|normalize\(|standardscale|def .*normal" src/*/src`, plus `nl -ba` on the cited files.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

The proteobridge suite (apb2, apb-fasta, apb-catalog) is a conversion, annotation and cataloguing toolkit: apb2 converts vendor quantification tables into AnnData/MuData, apb-fasta verifies peptides and annotates proteins, and apb-catalog maps result fields by meaning. It explicitly states that it "only converts" and that normalisation, aggregation and statistics belong to downstream packages. No normalisation method is implemented or documented anywhere in the three components, so every criterion is `not claimed` and every feature row is `not found`.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| NRM-STD-DOC | not claimed | The tool offers no normalisation method to document; apb2 states normalisation stays with downstream packages. See 1. |
| NRM-UNB-LABELS | not claimed | There is no normalisation step, so no group labels can enter one. See 2. |
| NRM-PRV-RAW | not claimed | No normalised output is produced, so no raw/normalised pair exists. See 3. |
| NRM-STD-TEST | not claimed | There is no normalisation method for which correctness would be tested. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| choice among several normalisation methods | not found | |
| median or mean centring | not found | |
| quantile normalisation | not found | |
| variance-stabilising normalisation | not found | |
| robust scaling (e.g. z-score with robust estimators) | not found | |

New features (no row yet): none.

# Details

## 1. NRM-STD-DOC: no normalisation method is documented

The part's scope is "making intensities comparable across samples". apb2's README is explicit that this is out of scope: "It only converts, so normalization, aggregation and statistics stay with the packages above". The converter documentation repeats the same boundary, listing what conversion does not perform (sample annotation, FASTA annotation, protein inference, ProteoBench scoring) — normalisation is not among the operations performed. A search of all three components' source and documentation found no normalisation function, only string/key/sequence normalisation for annotation matching and vendor identifier handling, and a field that records what a vendor's own software reported about its own normalisation setting.

- [apb2 README, "It only converts, so normalization, aggregation and statistics stay with the packages above"](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L69)
- [apb2 docs index, "Conversion does not perform sample annotation, FASTA annotation, protein inference, or ProteoBench scoring"](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/index.md#L181)

## 2. NRM-UNB-LABELS: no normalisation step exists

Because the tool has no normalisation step, there is no operation in this part in which group labels could be used (or documented as such). The only place the word "normalisation" appears near abundance is a metadata field that records the vendor's own cross-run normalisation setting as text (e.g. PEAKS "Normalization Method", Spectronaut "Cross-Run Normalization"); apb2 stores that setting, it does not apply it. The tool therefore makes no within-group or group-aware scaling claim that would need accounting for.

- [apb2 search-parameter model, `abundance_normalization_ions` records the software's own setting](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/search_parameters/model.py#L186-L188)

## 3. NRM-PRV-RAW: no normalised output is produced

There is no normalisation transformation in the pipeline, so there is no normalised matrix and consequently no requirement to keep unnormalised values alongside it. apb-fasta only verifies peptides and merges protein annotations, and apb-catalog only describes fields by meaning. The apb-catalog `abundance_alpha` set classifies each abundance layer by whether the *source software* normalised it (qualifier `normalization` = `none`/`run_setting`/`unknown`); this is descriptive metadata about a vendor column, not a normalisation performed by the tool.

- [apb-catalog sets.md, `normalization` qualifier describes the source column, not a tool operation](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/docs/sets.md#L57-L59)

## 4. NRM-STD-TEST: no normalisation method to test

Since no normalisation method is implemented, there is no method whose correctness against known results or fixed seed could be tested. Searches of the source trees for normalisation, quantile, variance-stabilising, z-score/standardisation, log2, TMM and median/mean centring returned only string/key/sequence normalisation (annotation matching, sequence contracts) and quantile computations that describe layer values in the scientific representation (a six-number summary and bounded layer summaries) — none of which is an intensity normalisation.

- [apb2 layer representation, quantiles are summary statistics of a layer, not a normalisation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/layer_representation.py#L25-L27)

# Defects noticed

- none

# Not run

- The tool identifier "proteobridge" does not appear in any cloned component; I treated the three anndata-omics-bridge components (apb2, apb-fasta, apb-catalog) named in the prompt as the tool.
- No normalisation behaviour could be checked by execution because the tool states that normalisation is out of scope; per the skill's ground rules nothing was installed or executed, and all evidence is source-traced.
