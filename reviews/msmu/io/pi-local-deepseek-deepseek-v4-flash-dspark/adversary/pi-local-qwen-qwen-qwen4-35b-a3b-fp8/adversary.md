---
title: "msmu — IO: adversary review"
author: "qpda-adversary-review (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: msmu
  part: io
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: IO-STD-INPUT
      outcome: "confirmed"
      reason: "The reader path has no identifier-uniqueness check and the h5-safe/duplicate column renames emit no diagnostic, as cited. See 1."
    - criterion: IO-STD-OUTPUT
      outcome: "confirmed"
      reason: "The write_* entry points take a required filename and no suffix generation exists anywhere in the export path, as cited. See 2."
    - criterion: IO-PRV-SOURCE
      outcome: "confirmed"
      reason: "No code at the pinned commit records the version of the external search tool; only the msmu environment is recorded. See 3."
  feature_checks:
    - label: reads DIA-NN output
      outcome: "confirmed"
      reason: "DiannReader exists at the cited lines and the docs reader table lists read_diann. See 4."
    - label: reads MaxQuant output
      outcome: "confirmed"
      reason: "MaxTmtReader and MaxLfqReader exist at the cited lines and the docs reader table lists read_maxquant. See 4."
    - label: reads FragPipe output
      outcome: "confirmed"
      reason: "TmtFragPipeReader and LfqFragPipeReader exist at the cited lines and the docs reader table lists read_fragpipe. See 4."
    - label: reads a generic long or wide table
      outcome: "confirmed"
      reason: "mm.io.add_quant imports a user-supplied wide FlashLFQ table through a documented entry point; the label's 'long or wide' is satisfied by the wide case, which the report states honestly. See 5."
    - label: writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)
      outcome: "confirmed"
      reason: "The readers build and return MuData/AnnData containers with .X/.var/.obs/.uns populated, usable for downstream analysis; note the container is returned rather than written to disk. See 5."
    - label: reads Sage output
      outcome: "confirmed"
      reason: "read_sage at the cited lines is implemented and documented in the reader table; no part-list row covers Sage. See 6."
    - label: reads DELPI output
      outcome: "confirmed"
      reason: "read_delpi at the cited lines is implemented and documented in the reader table; no part-list row covers DELPI. See 6."
    - label: writes result tables (CSV/TSV/Percolator PIN)
      outcome: "confirmed"
      reason: "write_csv, write_flashlfq_input and write_pin exist at the cited lines with docstring documentation; the label is neutral and no existing row covers file export. See 6."
  not_run:
    - "The 'not found' entries (reads Spectronaut output, reads AlphaDIA output) were not checked per the skill; an incidental grep found no Spectronaut or AlphaDIA reader in the package, only a passing Spectronaut mention in docs/how-it-works/summarization.md."
    - "Tests and golden .h5mu files were read, not executed; no tool code was installed or run (per the ground rules)."
    - "The generated API reference pages under docs/reference/ are not in the repository and could not be checked; documentation evidence was verified in docs/how-it-works/data.md and function docstrings only."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: msmu
> Part: io
> Components, each to be cloned at the given version:
> - msmu: https://github.com/bertis-informatics/msmu at v0.4.5
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: msmu at `fafd424cfe6f96e45f34524878d6983b5c4d4d82` (tag `v0.4.5`, detached HEAD; `git -C src/msmu rev-parse HEAD` matches the report's pinned commit).
- Session read: the session shows the reviewer cloned the repo at v0.4.5, then read the skill's partlist and standards, and performed read-only inspection of `README.md`, `docs/index.md`, `docs/how-it-works/data.md`, `docs/how-it-works/provenance.md`, `msmu/__init__.py`, `msmu/_read_write/__init__.py`, `_import.py`, `_reader_registry.py`, `_base_reader.py`, `_diann.py`, `_maxquant.py`, `_fragpipe.py`, `_sage.py`, `_export.py`, `_core/_tabular.py`, `_core/_provenance.py`, `tests/test_read_write_reader_registry.py`, `test_read_write_sage_parity.py`, `test_read_write_diann_parity.py`, `test_read_write_export.py`, `test_read_write_import.py`, `test_read_write_base_reader.py`, `test_read_write_sdrf.py`, `test_provenance_file_inputs.py`, `tests/_parity_helpers.py`, plus targeted `nl`/`grep`/`find` over `_read_write/`, `tests/`, `docs/`, and repo-wide greps for version, uniqueness, duplicate, suffix, Spectronaut and AlphaDIA. Nothing was installed or executed; no repository file was modified. Every file the report cites appears in the session as opened.
- Prompt check: passed — "passed: the session's first user message equals the rendered prompt".

# Headline

All three verdicts are confirmed: the cited code at the pinned commit supports each ✗ (no identifier-uniqueness check or rename diagnostics on the reader path, no automatic file suffixes on the write path, and no recording of the source search-tool version), and every cited evidence range shows the claimed code. All five found features and all three new features are confirmed, with no false claims; the session shows only read-only inspection and no untrusted instructions in the repository.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| IO-STD-INPUT | ✗ | confirmed | Type/value checks exist as claimed, but `_make_unique_index` performs no uniqueness check and the column renames emit no diagnostic. See 1. |
| IO-STD-OUTPUT | ✗ | confirmed | Container structure is documented and tested, but `write_csv`/`write_pin`/`write_flashlfq_input` take a required filename with no suffix generation. See 2. |
| IO-PRV-SOURCE | ✗ | confirmed | Source name and input file path/hash are recorded, but no version of the external search tool is stored anywhere at this commit. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| reads DIA-NN output | confirmed | `DiannReader` at `_diann.py` L12 ff.; docs table lists `read_diann`. See 4. |
| reads MaxQuant output | confirmed | `MaxTmtReader` (L116) and `MaxLfqReader` (L158) at the cited range; docs table lists `read_maxquant`. See 4. |
| reads FragPipe output | confirmed | `TmtFragPipeReader` (L172) and `LfqFragPipeReader` (L199) at the cited range; docs table lists `read_fragpipe`. See 4. |
| reads a generic long or wide table | confirmed | `mm.io.add_quant` (L38–L119) imports a wide FlashLFQ table; only the wide case exists, which the report states. See 5. |
| writes an analysis-ready container (e.g. SummarizedExperiment, AnnData) | confirmed | `_build_mudata` (L442–L537) builds MuData/AnnData with `.X`, `.var`, `.obs`, `.uns`; returned, not written to disk. See 5. |
| reads Sage output (new) | confirmed | `read_sage` (L20–L95) implemented and in the docs reader table; no existing part-list row. See 6. |
| reads DELPI output (new) | confirmed | `read_delpi` (L266–L296) implemented and in the docs reader table; no existing part-list row. See 6. |
| writes result tables (CSV/TSV/Percolator PIN) (new) | confirmed | `write_csv`, `write_flashlfq_input`, `write_pin` at `_export.py` L38–L142; neutral label, not covered by an existing row. See 6. |

# Details

## 1. IO-STD-INPUT: uniqueness and rename diagnostics absent on the reader path

Checked every cited range at the pinned commit. `read_sage` (L20–L95), `read_diann` (L98–L139), `read_maxquant` (L142–L196), `read_fragpipe` (L199–L263) and `read_delpi` (L266–L296) in `_reader_registry.py` all validate `identification_file`/`quantification_file` as `str`/`Path`/`list` and raise descriptive `ValueError`s otherwise; the `label`/`acquisition` literal validation is present as claimed (the cited ranges L121–L138 and L163–L195 show the validation code). `SearchResultReader._make_unique_index` (`_base_reader.py` L215–L223) builds `filename + "." + scan_num` and calls `set_index` with no uniqueness verification, matching the claim. `_make_h5_safe_varm_columns` (L239–L277) rewrites `/` to `_` and appends numeric suffixes on collision with no warning or log call; `_pandas_column_names` in `_core/_tabular.py` (L24–L37) suffixes duplicate headers with `.{n}` silently. The only uniqueness enforcement found is in the SDRF path (`_preprocessing/_meta.py` L462 raises "not unique"), exactly as the report describes, and the cited test `test_apply_sdrf_set_index_nonunique_raises` (`tests/test_read_write_sdrf.py` L527–L530) is there. One adversarial point considered: anndata itself rejects duplicate `var`/`obs` names when the AnnData objects are constructed, but that is an incidental downstream error, not a diagnostic on the reader path, so it does not overturn the ✗. The session opened every cited file. Verdict confirmed.

- [`_make_unique_index` without a uniqueness check](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_base_reader.py#L215-L223)
- [`_make_h5_safe_varm_columns` renames without a diagnostic](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_base_reader.py#L239-L277)
- [`read_maxquant` argument validation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L163-L195)
- [Uniqueness enforcement only in the SDRF path](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_read_write_sdrf.py#L527-L530)

## 2. IO-STD-OUTPUT: no automatic file suffixes on the write path

`_build_mudata` (`_base_reader.py` L442–L537) and `_update_default_adata_uns` (L430–L440) show exactly the claimed container construction (`.X` float32, `.var`, `.uns` with `search_engine`/`quantification`/`label`/`acquisition`/`level`). `write_csv` (`_export.py` L38–L66), `write_pin` (L69–L142) and `write_flashlfq_input` (L10–L35) take an explicit, required `filename` and call `to_csv` directly; `write_pin` even raises when `filename is None` (L80–L81), confirming no default/suffix logic. A repo-wide grep for `suffix`/`with_suffix` finds no filename-suffix generation in the export path (only column-name suffixes and input-file-type dispatch). The parity helper `assert_reader_mdata_equal` (`tests/_parity_helpers.py` L92–L123) asserts modality sets, `obs_names`, `var_names`, `.X` shape and values as claimed, supporting the EA4.0/EA6.0 half of the reason. G4.0 requires automatic suffix generation where not provided; none exists, so ✗ is supported. Verdict confirmed.

- [`write_csv` with no suffix handling](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_export.py#L38-L66)
- [`write_pin` rejects a missing filename instead of generating one](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_export.py#L69-L81)
- [Reader parity assertions on the output structure](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/_parity_helpers.py#L100-L123)

## 3. IO-PRV-SOURCE: source tool version not recorded

`_update_default_adata_uns` (`_base_reader.py` L430–L440) records `search_engine`, `quantification`, `label`, `acquisition`, `level` — a name, not a version. `SearchResultSettings` (L36–L70; the report cites L33–L57, which covers the dataclass header and first fields) carries no version field. Every `read_*` entry point is decorated with `@log_provenance(file_inputs=...)` (`_reader_registry.py` L20, L98, L142, L199, L266), and `_entity` (`_core/_provenance.py` L476–L493) records the input path and a content hash as claimed. Independent greps of the whole package for `version` near search-tool names found nothing that reads or stores a DIA-NN/MaxQuant/FragPipe/Sage/DELPI version; the recorded versions cover the msmu Python environment only (`_core/_provenance.py` L178 ff.). The criterion requires the source software, its version and the input files; the version is missing, so ✗ is supported. Verdict confirmed.

- [`SearchResultSettings` without a version field](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_base_reader.py#L36-L70)
- [`_entity` records input path and hash](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L476-L493)
- [`log_provenance(file_inputs=...)` on the readers](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L20-L26)

## 4. reads DIA-NN / MaxQuant / FragPipe output

`DiannReader` starts at `_diann.py` L12 within the cited L12–L158 (file is 164 lines) and constructs `SearchResultSettings` with `search_engine="diann"`. `MaxTmtReader` (L116) and `MaxLfqReader` (L158) sit inside the cited `_maxquant.py` L116–L195, and `TmtFragPipeReader` (L172) with `LfqFragPipeReader` (L199) inside the cited `_fragpipe.py` L172–L260. The documentation link `docs/how-it-works/data.md` L64–L71 is the reader table listing `read_sage`, `read_diann`, `read_maxquant`, `read_fragpipe`, `read_delpi` and `read_h5mu` with their inputs and created modalities. All three implementations are wired to public `mm.read_*` functions and documented. Confirmed.

- [`DiannReader`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_diann.py#L12-L18)
- [Docs reader table](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L64-L71)

## 5. reads a generic long or wide table; writes an analysis-ready container

`mm.io.add_quant` (`_import.py` L38–L119, exported in `_read_write/__init__.py` as part of `mm.io`) reads a tab-separated file path/URL or DataFrame with `Sequence` and `Intensity_<sample>` columns — a wide FlashLFQ table — and validates missing columns/samples with `ValueError`s; documentation `data.md` L73–L76 points to it for adding quantification. Only the wide format is supported (no long-table entry point exists in `_read_write/`); the part-list scope "long or wide" is satisfied by the wide case and the report's implementation note says so explicitly, so this is not a false claim. For the container feature, `_build_mudata` (L442–L537) builds `MuData` of `AnnData` modalities with `.X` (float32, dense or sparse), `.var` feature metadata and `.uns` annotations, and `data.md` L25–L35 describes that structure; the container is returned to the caller rather than written to disk, which the report states plainly ("read_* functions return a MuData"). The scope ("a container usable for downstream analysis") is met. Both confirmed.

- [`add_quant` entry point](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_import.py#L38-L66)
- [`_build_mudata`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_base_reader.py#L442-L537)

## 6. New features: reads Sage, reads DELPI, writes result tables

`read_sage` (`_reader_registry.py` L20–L95) dispatches to `TmtSageReader`/`LfqSageReader` and is listed in the docs reader table (L66); `read_delpi` (L266–L296) constructs `DelpiReader` and is listed at L70. Neither Sage nor DELPI matches any existing part-list feature row (the rows cover DIA-NN, MaxQuant, FragPipe, Spectronaut, AlphaDIA, generic tables, and container writing), so neither is a duplicate; the labels are neutral. The export feature: `write_csv`, `write_flashlfq_input` and `write_pin` (`_export.py` L38–L142, plus `to_readable`) are real, exported via `mm.io`, and the cited documentation anchor `_export.py#L47-L57` is the `write_csv` docstring "Exports `MuData` modalities to CSV/TSV files" — thin but accurate documentation of the feature. File-table export is distinct from the existing "writes an analysis-ready container" row (container in memory vs. result files on disk), so not a duplicate. All three confirmed.

- [`read_sage`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L20-L46)
- [`read_delpi`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L266-L296)
- [`write_csv` docstring used as documentation evidence](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_export.py#L47-L57)

# Not run

- The "not found" entries (reads Spectronaut output, reads AlphaDIA output) were not formally checked, per the skill's step 5; an incidental grep found no reader for either in the package, only a passing Spectronaut mention in `docs/how-it-works/summarization.md` about summarization conventions.
- No tool code, tests, scripts or examples were executed; the parity golden `.h5mu` files were not regenerated or run.
- The mkdocstrings-generated pages under `docs/reference/` are not in the repository and could not be opened; documentation evidence was verified only in `docs/how-it-works/data.md` and docstrings.