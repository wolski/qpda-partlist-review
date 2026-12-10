---
title: "msmu — IO: AI-assisted part review"
author: "qpda-review (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: msmu
  part: io
  components:
    - name: msmu
      repository: https://github.com/bertis-informatics/msmu
      version: v0.4.5
      commit: fafd424cfe6f96e45f34524878d6983b5c4d4d82
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: IO-STD-INPUT
      verdict: "✗"
      reason: "Type and value checks with diagnostic messages are present, but feature/sample identifier uniqueness is not checked on the reader path and the h5-safe/duplicate column renames happen without a diagnostic message. See 1."
    - criterion: IO-STD-OUTPUT
      verdict: "✗"
      reason: "Types and structure of returned/written results are documented and tested, but written outputs do not auto-generate file suffixes. See 2."
    - criterion: IO-PRV-SOURCE
      verdict: "✗"
      reason: "Source software name and input file paths/hashes are recorded, but the version of the source search tool is not. See 3."
  features:
    - label: reads DIA-NN output
      status: "found"
      implementation: "mm.read_diann → DiannReader"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_diann.py#L12-L158"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L64-L71"
    - label: reads MaxQuant output
      status: "found"
      implementation: "mm.read_maxquant → MaxTmtReader / MaxLfqReader"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_maxquant.py#L116-L195"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L64-L71"
    - label: reads FragPipe output
      status: "found"
      implementation: "mm.read_fragpipe → TmtFragPipeReader / LfqFragPipeReader"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_fragpipe.py#L172-L260"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L64-L71"
    - label: reads Spectronaut output
      status: "not found"
    - label: reads AlphaDIA output
      status: "not found"
    - label: reads a generic long or wide table
      status: "found"
      implementation: "mm.io.add_quant (FlashLFQ-format wide peptide quantification table)"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_import.py#L38-L119"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L73-L76"
    - label: writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)
      status: "found"
      implementation: "read_* functions return a MuData (AnnData modalities) via SearchResultReader._build_mudata"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_base_reader.py#L442-L537"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L25-L35"
  new_features:
    - label: reads Sage output
      implementation: "mm.read_sage → TmtSageReader / LfqSageReader"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L20-L95"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L64-L71"
    - label: reads DELPI output
      implementation: "mm.read_delpi → DelpiReader"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L266-L296"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L64-L71"
    - label: writes result tables (CSV/TSV/Percolator PIN)
      implementation: "mm.io.write_csv, mm.io.write_flashlfq_input, mm.io.write_pin, mm.io.to_readable"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_export.py#L38-L142"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_export.py#L47-L57"
  defects: []
  not_run:
    - "No code was executed or installed (per the ground rules); all evidence is source-traced from read files."
    - "The generated API reference pages under docs/reference/ (referenced in docs/how-it-works/data.md as ../reference/...) are produced by mkdocstrings at build time and are not present in the repository, so documentation evidence uses the in-repo docs/how-it-works/data.md and the function docstrings."
    - "Tests were read but not run; the parity golden .h5mu files in tests/goldens/ were not regenerated or executed."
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

# Skill

qpda-review, from local plugin (the skill repository URL is not exposed to the review environment).

# Method

- Components cloned: msmu at `fafd424cfe6f96e45f34524878d6983b5c4d4d82`.
- Commands run, verbatim, with their exit status:
  - `git clone --depth 1 --branch v0.4.5 https://github.com/bertis-informatics/msmu src/msmu` — exit 0. The annotated tag `v0.4.5` points to commit `fafd424cfe6f96e45f34524878d6983b5c4d4d82`, which was checked out (detached HEAD).
  - `git -C src/msmu rev-parse HEAD` — exit 0, printed `fafd424cfe6f96e45f34524878d6983b5c4d4d82`.
  - Read-only inspection only (`ls`, `find`, `nl -ba`, `grep`, `rg`).
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repository were modified.

# Headline

`msmu` is a Python toolkit whose IO layer reads quantification tables from several DB search tools (Sage, DIA-NN, MaxQuant, FragPipe, DELPI) and writes results as `MuData`/`AnnData` containers and CSV/TSV/Percolator files. The feature table is largely filled, but two of the three criteria are judged ✗: the reader path does not check identifier uniqueness and does not emit diagnostics for column renames, written outputs do not auto-generate file suffixes, and the source search-tool version is not recorded.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| IO-STD-INPUT | ✗ | Type and value checks with diagnostic messages are present (G2.1), but identifier uniqueness is not checked on the reader path (EA2.1) and column renames happen without a diagnostic message (G2.9). See 1. |
| IO-STD-OUTPUT | ✗ | Returned/written types and structure are documented and tested (EA4.0, EA6.0), but written outputs do not auto-generate file suffixes (G4.0). See 2. |
| IO-PRV-SOURCE | ✗ | Source software name and input file paths/hashes are recorded, but the version of the source search tool is not. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| reads DIA-NN output | found | [`mm.read_diann` → DiannReader](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_diann.py#L12-L158), [`documentation`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L64-L71) |
| reads MaxQuant output | found | [`mm.read_maxquant` → MaxTmtReader/MaxLfqReader](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_maxquant.py#L116-L195), [`documentation`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L64-L71) |
| reads FragPipe output | found | [`mm.read_fragpipe` → TmtFragPipeReader/LfqFragPipeReader](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_fragpipe.py#L172-L260), [`documentation`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L64-L71) |
| reads Spectronaut output | not found | |
| reads AlphaDIA output | not found | |
| reads a generic long or wide table | found | [`mm.io.add_quant` (FlashLFQ-format wide table)](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_import.py#L38-L119), [`documentation`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L73-L76) |
| writes an analysis-ready container (e.g. SummarizedExperiment, AnnData) | found | [`SearchResultReader._build_mudata`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_base_reader.py#L442-L537), [`documentation`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L25-L35) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| reads Sage output | [`mm.read_sage`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L20-L95), [`documentation`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L64-L71) |
| reads DELPI output | [`mm.read_delpi`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L266-L296), [`documentation`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L64-L71) |
| writes result tables (CSV/TSV/Percolator PIN) | [`mm.io.write_csv` / `write_flashlfq_input` / `write_pin`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_export.py#L38-L142), [`documentation`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_export.py#L47-L57) |

# Details

## 1. IO-STD-INPUT: type/length checks yes, identifier uniqueness and conversion diagnostics no

The public readers validate their arguments: `read_sage`, `read_diann`, `read_maxquant`, `read_fragpipe` and `read_delpi` all assert that `identification_file`/`quantification_file` are `str`, `Path` or `list`, and raise `ValueError` with a descriptive message otherwise; the `label`/`acquisition` literals are validated the same way. This satisfies the type-check part (G2.1).

What is missing is the uniqueness check. The reader path builds its feature index with `SearchResultReader._make_unique_index`, which simply concatenates `filename` and `scan_num` and calls `set_index`; it never verifies that the resulting index is unique, and no diagnostic is raised for duplicate feature or sample identifiers. The reader transforms deduplicate only the protein-accession lookup tables, not the identifier index. The tool does check identifier uniqueness elsewhere (`msmu/_preprocessing/_meta.py` raises for a non-unique `set_index`), but that is in the SDRF/metadata path, not in the IO readers that import quantification tables.

In addition, G2.9 is not met on this path: when a raw column name contains `/` (e.g. MaxQuant `MS/MS Scan Number`) it is silently rewritten to `_` by `_make_h5_safe_varm_columns`, and duplicate column headers are suffixed by `_pandas_column_names`, but no diagnostic message is issued for either conversion.

- [`read_diann` argument validation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L121-L138)
- [`read_maxquant` argument validation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L163-L195)
- [`_make_unique_index` builds the index without a uniqueness check](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_base_reader.py#L215-L223)
- [`_make_h5_safe_varm_columns` renames `/` to `_` without a diagnostic](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_base_reader.py#L240-L277)
- [`read_delimited` duplicate-column suffixing without a diagnostic](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_tabular.py#L24-L37)
- [The only uniqueness assertion is in the SDRF metadata path, not the readers](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_read_write_sdrf.py#L527-L530)

## 2. IO-STD-OUTPUT: structure documented and tested, but no automatic file suffixes

The readers return a documented, consistent container: a `MuData` of `AnnData` modalities whose `.X` is consistently `float32`, `.var` carries feature metadata, `.obs` carries sample names and `.uns` records the search engine, quantification, label and acquisition. The structure is described in `docs/how-it-works/data.md` and exercised by reader parity tests that assert modality sets, `obs_names`/`var_names`, `.X` shape and values, and `var` columns, as well as by export tests asserting the written schemas. This satisfies EA4.0 (consistent result types) and EA6.0 (return values tested).

The gap is G4.0. The file-writing entry points `write_csv`, `write_flashlfq_input` and `write_pin` take an explicit `filename` and call `to_csv` directly; none parse the filename to auto-generate an appropriate suffix when one is not provided.

- [`_build_mudata` builds the analysis-ready container](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_base_reader.py#L442-L537)
- [`_update_default_adata_uns` records container metadata](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_base_reader.py#L430-L440)
- [`write_csv` writes directly with no suffix handling](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_export.py#L38-L66)
- [`write_pin` writes directly with no suffix handling](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_export.py#L69-L142)
- [Reader parity test asserts the output structure](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/_parity_helpers.py#L92-L123)

## 3. IO-PRV-SOURCE: source name and input files recorded, source version not

The source software name is recorded on the returned container by `_update_default_adata_uns`, which writes `search_engine`, `quantification`, `label` and `acquisition` into `.uns`. The input files are recorded by the `log_provenance` decorator used on every `read_*` entry point: the `file_inputs` arguments become entities that carry the file `path` and a content hash, and are stored in `mdata.uns["_log"]`.

What is not recorded is the version of the source search tool. The `SearchResultSettings` carries the search-engine name but no version field, and a repository-wide search found no code that reads or stores a DIA-NN/MaxQuant/FragPipe/Sage version. The recorded environment in `_log` covers the `msmu` package and its Python dependencies, not the external search tool that produced the input.

- [`_update_default_adata_uns` records the source software name](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_base_reader.py#L430-L440)
- [`log_provenance(file_inputs=...)` is used on the readers](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L20-L26)
- [`_entity` records the input file path and hash](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L476-L493)
- [`SearchResultSettings` carries no source-version field](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_base_reader.py#L33-L57)

# Defects noticed

none

# Not run

- No code was executed or installed (per the ground rules); all evidence is source-traced from read files.
- The generated API reference pages under `docs/reference/` (referenced in `docs/how-it-works/data.md` as `../reference/...`) are produced by mkdocstrings at build time and are not present in the repository, so documentation evidence uses the in-repo `docs/how-it-works/data.md` and the function docstrings.
- Tests were read but not run; the parity golden `.h5mu` files under `tests/goldens/` were not regenerated or executed.
