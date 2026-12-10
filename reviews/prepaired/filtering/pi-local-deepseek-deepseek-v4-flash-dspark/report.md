---
title: "prepaired — Filtering: AI-assisted part review"
author: "wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: prepaired
  part: filtering
  components:
    - name: PrePAIReD
      repository: https://github.com/Ralser-lab/PrePAIReD
      version: 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
      commit: 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: FLT-STD-DOC
      verdict: "✓"
      reason: "Each filter's rule is documented (manual 5.3/5.4, Parameter_Overview.tsv, Method_description.tsv) and the DIA-NN score filters cite a primary reference (DIA-NN paper). See 1."
    - criterion: FLT-UNB-LABELS
      verdict: "✓"
      reason: "The detection filters compute missingness across all samples (or protein-wise), and no experimental group/condition label enters the filtering step. See 2."
    - criterion: FLT-PRV-RECORD
      verdict: "✓"
      reason: "Removed values/features/samples are recorded with the rule that removed them in the mask (mask_df + mask_description_df), id_mapping.tsv and filtered_samples.tsv. See 3."
    - criterion: FLT-STD-TEST
      verdict: "✗"
      reason: "The repository contains no tests: no test framework or test files exercise the filters against known results or edge cases (empty input, all-missing rows). See 4."
  features:
    - label: filter by q-value or score
      status: "found"
      implementation: "FILTERING_LONG module (modules_python/module_filtering_long.py) — `select_filtering_columns()` / `filtering()`, driven by flags `filter_by_qvalue`, `filter_by_global_qvalue`, `filter_by_gg_qvalue`, `filter_by_pg_qvalue`, `filter_by_global_pg_qvalue`, `filter_by_p_qvalue`, `filter_by_lib_qvalue`, `filter_by_lib_pg_qvalue`, `filter_by_PEP`, `filter_by_MScorr`, `filter_by_evidence`, `filter_by_MScorr_evidence_combined`, `filter_by_zero_values`; plus arbitrary custom column filters via `ms_filter_columns`/`ms_filter_operators`/`ms_filter_values`/`ms_filter_dtypes`"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L133-L203, https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L367-L420, https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L1151-L1156"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L12, https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L17-L29"
    - label: filter by number of peptides per protein
      status: "found"
      implementation: "FILTERING_WIDE module (modules_python/module_filtering_wide.py) — `filter_proteins_by_peptide_count`, dispatched to `filter_proteins_by_id_count(id_col=peptide_col)` with `min_peptides`"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L368-L444, https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L1100-L1132"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L16, https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L110"
    - label: filter by detection count across all samples
      status: "found"
      implementation: "FILTERING_WIDE module (modules_python/module_filtering_wide.py) — `filter_precursors_by_detection_proportion()` (and, for samples, `filter_samples_by_detection_proportion()`), with user-set or automatically estimated missingness thresholds"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L216-L322, https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L151-L210"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L15, https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L99-L102"
    - label: filter by detection count per group
      status: "not found"
  new_features:
    - label: "filter by number of precursors per protein"
      implementation: "FILTERING_WIDE module (modules_python/module_filtering_wide.py) — `filter_proteins_by_precursor_count`, dispatched to `filter_proteins_by_id_count(id_col=precursor_col)` with `min_precursors`"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L1137-L1147"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L17, https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L111"
    - label: "filter samples by detection proportion"
      implementation: "FILTERING_WIDE module (modules_python/module_filtering_wide.py) — `filter_samples_by_detection_proportion()`"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L151-L210"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L14, https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L97-L98"
    - label: "filter samples by metadata"
      implementation: "FILTERING_WIDE module (modules_python/module_filtering_wide.py) — `filter_samples_based_on_metadata()`"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L38"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L13, https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L94-L96"
    - label: "filter precursors by metadata"
      implementation: "FILTERING_WIDE module (modules_python/module_filtering_wide.py) — `filter_precursors_by_metadata()` (e.g. Proteotypic == 1)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L545"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L18, https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L103-L105"
    - label: "filter by exclusion list"
      implementation: "FILTERING_WIDE module (modules_python/module_filtering_wide.py) — `filter_precursors_by_exclusionlist()`"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L325"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L19, https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L106-L107"
    - label: "filter by precursor label"
      implementation: "FILTERING_WIDE module (modules_python/module_filtering_wide.py) — `filter_precursors_by_peptide_labels()`"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L647"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L20, https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L108-L109"
  defects:
    - summary: "Error-check strings in filter_precursors_by_exclusionlist and filter_proteins_by_id_count never match the error messages they are meant to catch (###ERRROR### vs ###ERROR###, and ##ERROR###)."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L353-L360, https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L402-L412"
  not_run:
    - "Nothing of the tool was installed or executed; no tests, scripts or examples were run (per the read-only ground rules)."
    - "The manual PDF (docs/Manual_PrePAIReD.pdf) is documentation in the repository but is a binary; its text was extracted to /tmp for reading, but it cannot be cited with GitHub line anchors. Text documentation (Method_description.tsv, Parameter_Overview.tsv) was used for pinned documentation links instead."
    - "The repository contains no test suite, so filter correctness/edge-case behaviour could not be observed from tests (only from reading the code)."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: prepaired
> Part: filtering
> Components, each to be cloned at the given version:
> - PrePAIReD: https://github.com/Ralser-lab/PrePAIReD at 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin at `<repository>/skills/qpda-review`.

# Method

- Components cloned: PrePAIReD at `5269d1639d8ce5c39d3073b47224da1f4b5d1df4`.
- Commands run, verbatim, with their exit status:
  - `cd <workdir> && git init -q src/prepaired` → exit 0
  - `git -C src/prepaired fetch -q --depth 1 https://github.com/Ralser-lab/PrePAIReD 5269d1639d8ce5c39d3073b47224da1f4b5d1df4` → exit 0
  - `git -C src/prepaired checkout -q --detach FETCH_HEAD` → exit 0
  - `git -C src/prepaired rev-parse HEAD` → exit 0 (`5269d1639d8ce5c39d3073b47224da1f4b5d1df4`)
  - read-only inspection: `ls`, `nl -ba`, `grep`, `find`, `pdftotext` (the latter used only to read the bundled manual PDF).
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

PrePAIReD performs filtering in two Nextflow-driven steps: `FILTERING_LONG` (per-run score filters on DIA-NN output, e.g. q-values, PEP, MS correlation) and `FILTERING_WIDE` (dense wide-format filters: detection/missingness proportion for precursors and samples, protein peptide/precursor counts, metadata/exclusion-list/label filters). The detection-count filters are computed globally across all samples (or protein-wise), never per experimental group, and every removal is recorded in a per-value filter mask plus `id_mapping.tsv`/`filtered_samples.tsv`. The documentation of the filters and their rules is solid, and provenance is well recorded, but the repository ships no tests, so the filtering criterion for tested correctness is not met.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| FLT-STD-DOC | ✓ | Each filter's rule is documented (manual 5.3/5.4, Parameter_Overview.tsv, Method_description.tsv) and the DIA-NN score filters cite a primary reference (DIA-NN paper). See 1. |
| FLT-UNB-LABELS | ✓ | The detection filters compute missingness across all samples (or protein-wise), and no experimental group/condition label enters the filtering step. See 2. |
| FLT-PRV-RECORD | ✓ | Removed values/features/samples are recorded with the rule that removed them in the mask (mask_df + mask_description_df), id_mapping.tsv and filtered_samples.tsv. See 3. |
| FLT-STD-TEST | ✗ | The repository contains no tests: no test framework or test files exercise the filters against known results or edge cases (empty input, all-missing rows). See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| filter by q-value or score | found | [FILTERING_LONG `select_filtering_columns`/`filtering`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L133-L203), [custom column filters](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L367-L420), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L12) |
| filter by number of peptides per protein | found | [FILTERING_WIDE `filter_proteins_by_id_count`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L368-L444), [dispatch](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L1100-L1132), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L16) |
| filter by detection count across all samples | found | [FILTERING_WIDE `filter_precursors_by_detection_proportion`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L216-L322), [sample variant](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L151-L210), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L15) |
| filter by detection count per group | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| filter by number of precursors per protein | [FILTERING_WIDE `filter_proteins_by_precursor_count` dispatch](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L1137-L1147) |
| filter samples by detection proportion | [FILTERING_WIDE `filter_samples_by_detection_proportion`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L151-L210) |
| filter samples by metadata | [FILTERING_WIDE `filter_samples_based_on_metadata`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L38) |
| filter precursors by metadata | [FILTERING_WIDE `filter_precursors_by_metadata`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L545) |
| filter by exclusion list | [FILTERING_WIDE `filter_precursors_by_exclusionlist`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L325) |
| filter by precursor label | [FILTERING_WIDE `filter_precursors_by_peptide_labels`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L647) |

# Details

## 1. FLT-STD-DOC: documentation of each filter's rule and primary references

The two filtering steps are documented as separate modules. `FILTERING_LONG` lists the preset score filters in order (proteotypicity, q-value, global q-value, gene-group/protein-group/protein/global-protein-group q-values, library q-value, PEP, MS1–MS2 correlation, MS2 mass evidence, MS correlation + mass evidence combined, identified-but-not-quantified), each with its rule and the reference to the DIA-NN paper. `FILTERING_WIDE` documents the dense-format filters (samples/metadata, samples/precursors by detection proportion, proteins by peptide/precursor count, precursors by metadata/exclusion-list/label).

- [Method_description.tsv FILTERING_LONG row with the DIA-NN reference](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L12)
- [Parameter_Overview.tsv filter_by_qvalue, filter_by_PEP, filter_by_MScorr, filter_by_evidence rules](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L17-L29)
- [Method_description.tsv FILTERING_WIDE method rows](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L13-L21)
- [Parameter_Overview.tsv FILTERING_WIDE parameters](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L93-L113)

The manual (`docs/Manual_PrePAIReD.pdf`) section 5.3 and 5.4 also documents the rules (read via `pdftotext`); it is in the repository but is a binary, so it cannot be linked with line anchors. The detection-proportion automatic thresholding is described only briefly ("threshold can be estimated automatically"; "parametric"/"non-parametric" in Method_description.tsv) and carries no primary reference; this is a minor gap in the documentation but the core filter rules and the DIA-NN primary reference satisfy G1.0/G1.3.

## 2. FLT-UNB-LABELS: do group labels enter the filtering step

The detection filters compute missingness as a fraction across all columns (samples) or, for precursors, optionally protein-wise. The protein-wise mode uses the protein group (`Protein.Group`) to decide which samples count, not an experimental group/condition label. No condition/group/contrast factor from the metadata is read by the filtering functions.

- [filter_precursors_by_detection_proportion computes global missingness and, when filter_per_protein, groups by Protein.Group](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L216-L322)
- [filter_samples_by_detection_proportion computes per-sample missingness across all precursors](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L151-L210)
- [Parameter_Overview.tsv notes the peptide/precursor-count filters are "not applied sample-specific" and the missingness threshold is relative to all samples](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L99-L102)

The sample-by-metadata filter can use an arbitrary metadata column, but its documented purpose is to exclude e.g. corrupted samples, and it is a deliberate sample-level exclusion rather than a group-aware detection filter. Because the detection decisions never use group labels, there is no group-based bias to document or account for.

## 3. FLT-PRV-RECORD: recording of removed values/features/samples with the rule

`FILTERING_LONG` builds a per-precursor-per-run mask (`mask_arr` indexed by precursor and file codes) and a `mask_description_df` mapping mask values to filter names; the mask and its description are written to disk. `FILTERING_WIDE` carries the mask forward (`get_mask=True`), and `update_mask` flags removed samples (axis='samples') and removed precursors (axis='precursors') with the filter's mask value; excluded samples are written to `filtered_samples.tsv` and excluded precursors flagged in `id_mapping.tsv`.

- [filtering() fills mask_arr with the filter's mask value per removed value](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L424-L511)
- [create_mask() builds the mask_df (precursors × runs) with the filter values](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L514-L556)
- [update_mask() records removed samples/precursors with the method's mask value](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L821-L888)
- [FILTERING_WIDE writes filtered_samples.tsv and id_mapping.tsv for removed samples/precursors](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L1304-L1310)
- [close_module saves the mask and mask description to disk](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_helper.py#L1464-L1490)

This records every removed value/feature/sample together with the rule that removed it, and the recorded mask/description allow the removals to be recovered.

## 4. FLT-STD-TEST: tests of the filters

A repository-wide search (`find`, `grep` for `pytest`, `unittest`, `testthat`, `def test_`, `assert*`) found no test suite: no test files, no test directories, and no assertions exercising the filtering functions. The `example/` folder contains a notebook and example data tables, not tests. Therefore the filters are not tested against known results (G5.4) or edge cases such as zero-length input (G5.8a) and all-missing rows/columns (G5.8c).

- [No test framework/assertions found across the repository (search command shown in Method; the only "test" match in the tree is `.gitignore`'s `.pytest_cache/` line)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/.gitignore#L31-L32)
- [example/README.md describes a "small test data set processed in a Jupyter Notebook", not a test suite](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/example/README.md#L1)

# Defects noticed

- In `filter_precursors_by_exclusionlist` and `filter_proteins_by_id_count`, the guard that should return early on a missing column checks for the string `###ERRROR###` (four R's) while the error messages appended are `###ERROR###` (three R's) or `##ERROR###` (two hashes); the guard never matches, so the code proceeds to use a missing column and would raise a KeyError downstream rather than returning "unfiltered data". Evidence: [filter_precursors_by_exclusionlist L353-L360](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L353-L360), [filter_proteins_by_id_count L402-L412](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L402-L412).

# Not run

- Nothing of the tool was installed or executed; no tests, scripts, examples or builds were run (per the read-only ground rules).
- The manual PDF (`docs/Manual_PrePAIReD.pdf`) is documentation in the repository but is a binary; its text was extracted to `/tmp/manual.txt` for reading, but it cannot be cited with GitHub line anchors. Pinned documentation links therefore point to the text documentation files (`Method_description.tsv`, `Parameter_Overview.tsv`).
- The repository has no test suite, so the correctness/edge-case behaviour of the filters could only be assessed from reading the code, not from tests.
