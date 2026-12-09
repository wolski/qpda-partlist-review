---
title: "proteobridge — Summarisation: AI-assisted part review"
author: "Witold Wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: proteobridge
  part: summarisation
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
    - criterion: SUM-STD-DOC
      verdict: "not claimed"
      reason: "The tool offers no summarisation method to document with a primary reference. See 1."
    - criterion: SUM-UNB-LABELS
      verdict: "not claimed"
      reason: "There is no summarisation step in which group labels could enter. See 2."
    - criterion: SUM-PRV-LINK
      verdict: "not claimed"
      reason: "Protein values are read from the vendor, not derived from precursors/peptides, so no precursor-to-protein link is created here. See 3."
    - criterion: SUM-STD-TEST
      verdict: "not claimed"
      reason: "No summarisation methods exist to test against known results or edge cases. See 4."
  features:
    - label: sum or top-N
      status: "not found"
    - label: median polish or Tukey's median polish
      status: "not found"
    - label: MaxLFQ
      status: "not found"
    - label: robust linear model per protein
      status: "not found"
    - label: peptide-level model without summarisation
      status: "not found"
  new_features: []
  defects: []
  not_run:
    - "No tool code was installed or executed: no dependencies were installed, and no tests, scripts, examples or build were run. All evidence is source-traced (read, not run)."
    - "The downstream package apb-aggregate, which the documentation names as performing protein rollups (apb2 CHANGES.md L266, apb2 metadata_specification.md L55), is not one of the three pinned components and was not inspected; it is out of scope for this review of proteobridge."
    - "The rendered online documentation (anndata-omics-bridge.github.io) was not fetched; only the in-repository documentation at the checked-out commits was used."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteobridge
> Part: summarisation
> Components, each to be cloned at the given version:
> - apb2: https://github.com/anndata-omics-bridge/apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17
> - apb-fasta: https://github.com/anndata-omics-bridge/apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca
> - apb-catalog: https://github.com/anndata-omics-bridge/apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from the local plugin `<repository>` (no repository URL or commit known to the harness).

# Method

- Components cloned, each checked out at the pinned commit:
  - apb2 at `5d66eaa34d14fdcaf41c24f6d0b52debf821dd17`
  - apb-fasta at `2581d05ed7ca405c5a1bdfb0ea76614c36b63fca`
  - apb-catalog at `3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc`
- Commands run, verbatim (each exited 0):
  - `git init -q src/apb2 && git -C src/apb2 fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb2 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17 && git -C src/apb2 checkout -q --detach FETCH_HEAD && git -C src/apb2 rev-parse HEAD` → `5d66eaa34d14fdcaf41c24f6d0b52debf821dd17`
  - `git init -q src/apb-fasta && git -C src/apb-fasta fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-fasta 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca && git -C src/apb-fasta checkout -q --detach FETCH_HEAD && git -C src/apb-fasta rev-parse HEAD` → `2581d05ed7ca405c5a1bdfb0ea76614c36b63fca`
  - `git init -q src/apb-catalog && git -C src/apb-catalog fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-catalog 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc && git -C src/apb-catalog checkout -q --detach FETCH_HEAD && git -C src/apb-catalog rev-parse HEAD` → `3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc`
  - Read-only inspection only: `find`, `rg`, `cat`, `nl -ba`, `git rev-parse`.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

The summarisation part — rolling precursor or peptide values up to protein abundances — is not offered by proteobridge. apb2 converts each quantification level the vendor reports (peptide, protein, gene, and others) into AnnData/MuData but explicitly never derives one level from another; apb-fasta adds FASTA verification, protein-group annotation and sequence-derived peptide properties; apb-catalog is a meaning lookup over the converted fields. The `aggregation` qualifiers apb-catalog documents (`sum`, `top_n`, `maxlfq`) describe the producing software's aggregation, and the package that performs protein rollups, apb-aggregate, is not among the reviewed components. All four criteria are "not claimed" and all five feature rows are "not found".

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| SUM-STD-DOC | not claimed | The tool offers no summarisation method to document with a primary reference. See 1. |
| SUM-UNB-LABELS | not claimed | There is no summarisation step in which group labels could enter. See 2. |
| SUM-PRV-LINK | not claimed | Protein values are read from the vendor, not derived from precursors/peptides, so no precursor-to-protein link is created here. See 3. |
| SUM-STD-TEST | not claimed | No summarisation methods exist to test against known results or edge cases. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| sum or top-N | not found | |
| median polish or Tukey's median polish | not found | |
| MaxLFQ | not found | |
| robust linear model per protein | not found | |
| peptide-level model without summarisation | not found | |

New features (no row yet):

_None._

# Details

## 1. SUM-STD-DOC: no summarisation method to document

I searched the documentation and source of all three components for any method that rolls precursor or peptide values up to protein abundances. apb2's README is explicit that it converts every level a vendor's tables report but "never derives one level from another", and that "normalization, aggregation and statistics stay with the packages above". There is therefore no summarisation method whose assumptions a primary reference could document. apb-fasta's operations are FASTA verification, protein-group annotation and sequence-derived peptide properties; protein inference (protein grouping) is only a "planned fourth operation". apb-catalog is a meaning lookup over the converted fields, not an aggregator.

- [apb2 README, L69](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L69)
- [apb-fasta README, L10-L16](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/README.md#L10-L16)
- [apb-fasta api.py, L41-L137](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/src/apb_fasta/api.py#L41-L137)

## 2. SUM-UNB-LABELS: no summarisation step

Because no level is derived from another, no group labels can enter a summarisation step in this tool. The only numeric aggregation in apb2's source is duplicate-cell resolution within a single level (`AggregateNumericDuplicates`), which collapses repeated rows of one measurement cell and uses no group labels; it is not peptide-to-protein summarisation.

- [apb2 README, L69](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L69)
- [apb2 duplicates.py, L111-L133](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/duplicates.py#L111-L133)

## 3. SUM-PRV-LINK: protein values read, not derived

Protein-level values are read directly from the vendor's protein table (for example MaxQuant `proteinGroups.txt` or DIA-NN's `PG.*` columns); apb2 does not compute them from precursors or peptides. The test that mentions a "rollup" asserts only that ion and protein levels share a protein identity column, so that a downstream rollup — performed by apb-aggregate, a separate package — needs no name mapping. apb-aggregate is recorded as a distinct writer in the result-metadata table, not as a component of proteobridge.

- [apb2 README, L120](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L120)
- [apb2 CHANGES.md, L266](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/CHANGES.md#L266)
- [apb2 metadata_specification.md, L55](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/metadata_specification.md#L55)
- [apb2 test_alphadia_protein_level.py, L50-L51](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_alphadia_protein_level.py#L50-L51)

## 4. SUM-STD-TEST: no summarisation methods to test

There is no summarisation algorithm to test against known results or the edge cases the criterion names (single peptide, all missing). The occurrences of `MaxLFQ` and `top_n` in the tests are about field resolution: apb-catalog tests confirm that the aggregation qualifiers identify the vendor-provided layers (`PG_MaxLFQ`, `PG_Normalised`), and apb2 tests confirm that `PG.MaxLFQ` appears in the protein level as read from the vendor and not in the ion level. apb-catalog documents these qualifiers as describing the producing software's aggregation.

- [apb-catalog sets.md, L60-L64](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/docs/sets.md#L60-L64)
- [apb-catalog anndata_catalog.py, L124-L134](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/src/apb_catalog/anndata_catalog.py#L124-L134)
- [apb2 test_rule_package.py, L95-L96](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_rule_package.py#L95-L96)

# Defects noticed

none

# Not run

- No tool code was installed or executed: no dependencies were installed, and no tests, scripts, examples or build were run. All evidence is source-traced (read, not run).
- The downstream package `apb-aggregate`, which the documentation names as performing protein rollups (apb2 CHANGES.md L266, apb2 metadata_specification.md L55), is not one of the three pinned components and was not inspected; it is out of scope for this review of proteobridge.
- The rendered online documentation (anndata-omics-bridge.github.io) was not fetched; only the in-repository documentation at the checked-out commits was used.
