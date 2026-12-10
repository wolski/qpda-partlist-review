---
title: "proteopy — IO: AI-assisted part review"
author: "AI-assisted review (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: proteopy
  part: io
  components:
    - name: proteopy
      repository: https://github.com/UKHD-NP/proteopy
      version: v0.1.1
      commit: 75b031b20837be74f75e3f2be47acb2148a52be7
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: IO-STD-INPUT
      verdict: "✗"
      reason: "Inputs are type-checked and identifiers checked for uniqueness, but no diagnostic messages are issued for type conversion or column-name standardisation (G2.9). See 1."
    - criterion: IO-STD-OUTPUT
      verdict: "✗"
      reason: "Return types and structure are documented, but the read functions have no tests for return values (EA6.0); G4.0 is not applicable as the part writes no local files. See 2."
    - criterion: IO-PRV-SOURCE
      verdict: "✗"
      reason: "The read functions build AnnData without recording source software, its version, or the input file path. See 3."
  features:
    - label: reads DIA-NN output
      status: "found"
      implementation: "pr.read.diann(diann_output_path, aggr_level, version, **kwargs)"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L613-L729"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/read.rst#L10-L22"
    - label: reads MaxQuant output
      status: "unclear"
      note: "README.md and docs/sphinx/source/index.rst claim flexible data import from MaxQuant, but proteopy/read/ exposes only diann and long; no MaxQuant reader code was found, and the API doc (read.rst) lists only DIA-NN and long format."
    - label: reads FragPipe output
      status: "not found"
    - label: reads Spectronaut output
      status: "not found"
    - label: reads AlphaDIA output
      status: "not found"
    - label: reads a generic long or wide table
      status: "unclear"
      note: "pr.read.long reads generic long-format tables (one row per sample/feature measurement) but no dedicated wide-table entry point exists; the long() signature and validation require sample_id, peptide_id/protein_id and intensity columns."
    - label: writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)
      status: "found"
      implementation: "pr.read.diann and pr.read.long return an AnnData container with .X (measurements), .obs (sample metadata) and .var (feature metadata)"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L373-L377"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L19-L23"
  new_features: []
  defects:
    - summary: "README.md and docs/sphinx/source/index.rst claim MaxQuant data import, but no MaxQuant reader exists in proteopy/read/ (only diann and long are exposed)."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L54"
    - summary: "The v1.0.0 DIA-NN handler uses assert statements for its data-validation checks (proteotypicity, peptide-to-protein mapping), which raise AssertionError and are disabled under python -O, whereas the rest of the handler raises ValueError for invalid input."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L300-L305"
    - summary: "The diann() docstring documents .obs as containing sample_id, but the v1.0.0 handler builds .obs with a run_id column instead (and does not call check_proteodata, unlike the v1.9.1 handler)."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L326-L329"
  not_run:
    - "No code was executed: proteopy was neither installed nor its tests, scripts or build run. All evidence is source-traced."
    - "Could not verify the runtime parsing of real DIA-NN TSV/parquet reports (e.g. column presence, pivot behaviour) without running the tool; the code was read only."
    - "Could not confirm whether a MaxQuant table can be imported generically via pr.read.long without running it; the inspection shows long() expects long-format columns, not a wide MaxQuant matrix."
    - "Could not verify whether tests for the read functions exist under another path beyond tests/read/ (which contains only __init__.py); a repository-wide search found no references to read.diann/read.long in tests."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteopy
> Part: io
> Components, each to be cloned at the given version:
> - proteopy: https://github.com/UKHD-NP/proteopy at v0.1.1
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from https://github.com/wolski/qpda-partlist-review.git at 6aea1008b820ad496bed458029f7cac4f8bb2316.

# Method

- Components cloned: proteopy at 75b031b20837be74f75e3f2be47acb2148a52be7.
- Commands run, verbatim, with their exit status:
  - `git clone --depth 1 --branch v0.1.1 https://github.com/UKHD-NP/proteopy.git src/proteopy` → exit 0 (the tag resolved to annotated tag object cb12c680c17f933f0e5540ee15ce5deca3cc5ac6, checkout to commit 75b031b20837be74f75e3f2be47acb2148a52be7).
  - `git -C src/proteopy rev-parse HEAD` → exit 0, printed 75b031b20837be74f75e3f2be47acb2148a52be7.
  - Read-only inspection only: `find`, `rg`, `nl -ba`, `sed -n`, `cat`, `env | grep`. All were exit 0.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

The IO part of proteopy reads DIA-NN reports (`pr.read.diann`) and generic long-format tables (`pr.read.long`), both returning an AnnData container with measurements, sample and feature metadata. It does not provide dedicated readers for MaxQuant, FragPipe, Spectronaut or AlphaDIA (the MaxQuant claim in the README is not backed by code), does not record the source software/version/input file with the imported data, and the read functions have no tests for their return values; the criteria verdicts are therefore largely negative.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| IO-STD-INPUT | ✗ | Inputs are type-checked and identifiers checked for uniqueness (G2.1, EA2.1), but no diagnostic messages are issued for type conversion or column-name standardisation (G2.9). See 1. |
| IO-STD-OUTPUT | ✗ | Return types and structure are documented, but the read functions have no tests for return values (EA6.0); G4.0 is not applicable as the part writes no local files. See 2. |
| IO-PRV-SOURCE | ✗ | The read functions build AnnData without recording the source software, its version or the input file path. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| reads DIA-NN output | found | [pr.read.diann](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L613-L729), [documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/read.rst#L10-L22) |
| reads MaxQuant output | unclear | README/index.rst claim it; no reader code in proteopy/read/ |
| reads FragPipe output | not found | |
| reads Spectronaut output | not found | |
| reads AlphaDIA output | not found | |
| reads a generic long or wide table | unclear | [pr.read.long](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L644-L891) reads long format only; no wide reader |
| writes an analysis-ready container (e.g. SummarizedExperiment, AnnData) | found | [pr.read.diann / pr.read.long return AnnData](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L373-L377), [documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L19-L23) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| (none) | |

# Details

## 1. IO-STD-INPUT: Inputs checked for length/type with diagnostics; identifiers checked for uniqueness

The read entry points validate their inputs and emit diagnostic messages. `pr.read.long` validates `level`, rejects an empty intensities table, checks for required columns, requires non-null ID columns, requires a numeric `intensity` dtype, and rejects duplicate `(sample, feature)` rows with a `ValueError` naming the offending rows; it also warns (and keeps the first) on duplicate entries in annotation files. `pr.read.diann` validates `version`, `aggr_level` and the `run_parser` callable, checks for required DIA-NN columns, raises on empty post-filtering data, and makes repeated obs/var names unique with a warning. Identifier uniqueness is additionally affirmed by `check_proteodata`, which raises on duplicate obs/var indices.

What is met: type assertions (G2.1: numeric `intensity`, callable `run_parser`), length/emptiness checks (G2.0: empty table, required columns), uniqueness affirmations (EA2.1: duplicate-row checks and obs/var index uniqueness), and diagnostic messages for invalid input. The gap is G2.9: the functions standardise column names (`column_map` → canonical names, `rename(columns=rename_map)`) and coerce types (`astype(float)`, `strings_to_categoricals()`) silently, without issuing any diagnostic about the conversion or renaming. There is no warning for a type conversion that could lose information or for insertion/renaming of column names.

- [pr.read.long validation (`_validate_intensities_df`)](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L38-L101)
- [pr.read.long annotation duplicate warnings (`_merge_sample_annotations`)](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L208-L222)
- [pr.read.diann obs/var uniqueness warnings](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L381-L393)
- [check_proteodata uniqueness check](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/utils/anndata.py#L130-L160)

## 2. IO-STD-OUTPUT: Types and structure of returned/written results documented and tested

The structure of the returned AnnData is documented: the `pr.read.diann` and `pr.read.long` docstrings state the return type and the `obs`/`var` contents, and `docs/sphinx/source/api/read.rst` documents the supported formats and functions. The returned container is consistent with the input: numeric intensities become a float `X` matrix inside the AnnData (EA4.0). However, the read functions are not tested: a `find` of `tests/read/` shows it contains only an empty `__init__.py` (0 lines), and a repository-wide search found no test references to `read.diann` or `read.long`. EA6.0 requires return values to be tested (classes/types, dimensions, column names, column types, values); this is not met. G4.0 (automatic file-suffix generation for outputs written to local files) does not apply here, because the read entry points do not write results to local files (the `to_csv` calls are in the data-download module, not this part).

- [pr.read.diann documented return structure](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L674-L679)
- [pr.read.diann AnnData construction](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L589-L590)
- [pr.read.long AnnData construction (`_finalize_adata`)](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L368-L392)

## 3. IO-PRV-SOURCE: Source software, version and input files recorded with imported data

Neither read entry point records provenance. The DIA-NN handlers build `ad.AnnData(X=X, var=var, obs=obs)` without an `uns` block and never store the source software, the DIA-NN version argument, or the input file path. The generic `read.long` path likewise builds the AnnData from the matrix and annotations without recording the input file path or source. A search of the read module found no `.uns[...]` assignment and no provenance-related metadata. Consequently the source software, its version and the input files are not recorded with the imported data.

- [pr.read.diann v1.0.0 AnnData construction (no uns)](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L373-L377)
- [pr.read.diann v1.9.1 AnnData construction (no uns)](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L589-L590)
- [pr.read.long AnnData construction (no uns)](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L368-L392)

# Defects noticed

- README.md and docs/sphinx/source/index.rst claim flexible data import from MaxQuant, but `proteopy/read/` exposes only `diann` and `long`; no MaxQuant reader code was found, and the API doc (`docs/sphinx/source/api/read.rst`) lists only DIA-NN and long format. [README.md#L54](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L54), [read.rst#L10-L22](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/read.rst#L10-L22)
- The v1.0.0 DIA-NN handler uses `assert` statements for its data-validation checks (proteotypicity at [diann.py#L300-L305](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L300-L305), peptide-to-protein mapping at [diann.py#L352-L359](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L352-L359)). These raise `AssertionError` and are disabled under `python -O`, whereas the rest of the handler raises `ValueError` for invalid input.
- The `diann()` docstring documents `.obs` as containing `sample_id` ([diann.py#L677-L678](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L677-L678)), but the v1.0.0 handler builds `.obs` with a `run_id` column ([diann.py#L326-L329](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L326-L329)) and, unlike the v1.9.1 handler, does not call `check_proteodata`.

# Not run

- No code was executed: proteopy was neither installed nor its tests, scripts or build run. All evidence is source-traced.
- Could not verify the runtime parsing of real DIA-NN TSV/parquet reports (column presence, pivot behaviour) without running the tool; the code was read only.
- Could not confirm whether a MaxQuant table can be imported generically via `pr.read.long` without running it; the inspection shows `long()` expects long-format columns (`sample_id`, `peptide_id`/`protein_id`, `intensity`), not a wide MaxQuant matrix.
- Could not verify whether tests for the read functions exist elsewhere in the repository; a repository-wide search found no references to `read.diann`/`read.long` in the `tests/` tree, and `tests/read/` contains only `__init__.py`.
