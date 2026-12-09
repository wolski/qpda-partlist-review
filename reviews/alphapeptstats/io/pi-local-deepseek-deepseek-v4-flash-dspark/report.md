---
title: "alphapeptstats — IO: AI-assisted part review"
author: "wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: alphapeptstats
  part: io
  components:
    - name: alphapeptstats
      repository: https://github.com/MannLabs/alphapeptstats
      version: cfcaf9092a3b45b701d24519ac5be031032f5b06
      commit: cfcaf9092a3b45b701d24519ac5be031032f5b06
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: IO-STD-INPUT
      verdict: "✗"
      reason: "Input length assertions are absent, and feature-identifier uniqueness is not affirmed because the only index-column uniqueness method is never called. See 1."
    - criterion: IO-STD-OUTPUT
      verdict: "✓"
      reason: "The returned DataSet structure (rawinput, mat, metadata) is documented in its docstring and tested for class, dimensions and column dtype. See 2."
    - criterion: IO-PRV-SOURCE
      verdict: "✗"
      reason: "Only the source software name is recorded; its version and the input file paths are not. See 3."
  features:
    - label: reads DIA-NN output
      status: "found"
      implementation: "DIANNLoader"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/diann_loader.py#L9-L46"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L63-L72"
    - label: reads MaxQuant output
      status: "found"
      implementation: "MaxQuantLoader"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/maxquant_loader.py#L13-L67"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L50-L61"
    - label: reads FragPipe output
      status: "found"
      implementation: "FragPipeLoader"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/fragpipe_loader.py#L15-L31"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L74-L81"
    - label: reads Spectronaut output
      status: "found"
      implementation: "SpectronautLoader"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L16-L84"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L83-L97"
    - label: reads AlphaDIA output
      status: "not found"
    - label: reads a generic long or wide table
      status: "found"
      implementation: "GenericLoader (wide-format generic table with user-specified intensity columns)"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/generic_loader.py#L9-L45"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/generic_loader.py#L17-L24"
    - label: writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)
      status: "not found"
  new_features:
    - label: "reads AlphaPept output"
      implementation: "AlphaPeptLoader"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/alphapept_loader.py#L14-L53"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L35-L48"
    - label: "reads mzTab output"
      implementation: "mzTabLoader"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/mztab_loader.py#L6-L34"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L99-L108"
  defects:
    - summary: "docs/import_data.md uses top-level loaders (alphastats.MaxQuantLoader, etc.) but alphastats/__init__.py only defines __version__ and does not export them, so the documented examples would raise AttributeError."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/__init__.py#L1"
    - summary: "The only index-column uniqueness method _check_if_indexcolumn_is_unique is marked 'TODO unused' and is never called by any loader, so feature-identifier uniqueness is not affirmed during loading even though a test exercises the method directly."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/base_loader.py#L62-L72"
    - summary: "In DataSet.__init__ the branch `if loader == \"Generic\"` compares a loader object to the string \"Generic\", which is always False, leaving the GenericLoader._extract_sample_names path as dead code."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L82-L89"
  not_run:
    - "No code was installed, imported or executed; all tests were read, not run, per the ground rules."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: alphapeptstats
> Part: io
> Components, each to be cloned at the given version:
> - alphapeptstats: https://github.com/MannLabs/alphapeptstats at cfcaf9092a3b45b701d24519ac5be031032f5b06
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin (`<repository>/skills/qpda-review`) at the checked-out working tree.

# Method

- Components cloned: alphapeptstats at `cfcaf9092a3b45b701d24519ac5be031032f5b06`.
  - `git init -q src/alphapeptstats`
  - `git -C src/alphapeptstats fetch -q --depth 1 https://github.com/MannLabs/alphapeptstats cfcaf9092a3b45b701d24519ac5be031032f5b06` (exit 0)
  - `git -C src/alphapeptstats checkout -q --detach FETCH_HEAD` (exit 0)
  - `git -C src/alphapeptstats rev-parse HEAD` → `cfcaf9092a3b45b701d24519ac5be031032f5b06`
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repository were modified.

# Headline

The IO part of alphapeptstats is its data-import layer: five (plus two more, AlphaPept and mzTab) format-specific loaders read quantification tables into a `DataSet`, which is the analysis-ready in-memory container used downstream. The read side is broad and tested, but the provenance side is thin — only the software name is recorded, not its version or the input file paths — and the uniqueness/length checks required by the standards are only partly wired in (the index-column uniqueness method is never called).

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| IO-STD-INPUT | ✗ | Input length assertions are absent, and feature-identifier uniqueness is not affirmed because the only index-column uniqueness method is never called. See 1. |
| IO-STD-OUTPUT | ✓ | The returned DataSet structure (rawinput, mat, metadata) is documented in its docstring and tested for class, dimensions and column dtype. See 2. |
| IO-PRV-SOURCE | ✗ | Only the source software name is recorded; its version and the input file paths are not. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| reads DIA-NN output | found | [DIANNLoader](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/diann_loader.py#L9-L46), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L63-L72) |
| reads MaxQuant output | found | [MaxQuantLoader](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/maxquant_loader.py#L13-L67), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L50-L61) |
| reads FragPipe output | found | [FragPipeLoader](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/fragpipe_loader.py#L15-L31), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L74-L81) |
| reads Spectronaut output | found | [SpectronautLoader](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L16-L84), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L83-L97) |
| reads AlphaDIA output | not found | |
| reads a generic long or wide table | found | [GenericLoader](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/generic_loader.py#L9-L45), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/generic_loader.py#L17-L24) |
| writes an analysis-ready container (e.g. SummarizedExperiment, AnnData) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| reads AlphaPept output | [AlphaPeptLoader](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/alphapept_loader.py#L14-L53) |
| reads mzTab output | [mzTabLoader](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/mztab_loader.py#L6-L34) |

# Details

## 1. IO-STD-INPUT: input checks and identifier uniqueness

The loaders do check column presence and loader type, and warn on infinite values, but the standard's length and uniqueness requirements are not fully met. The column-presence check raises a `KeyError` listing the missing columns and pointing to the format documentation. The `DataSet` constructor asserts the loader is a `BaseLoader`, that its raw input is a non-empty `DataFrame`, and that the index column is a string. Infinite values are converted to NaN and a warning is issued. In the GUI import page, metadata sample names are checked for uniqueness with `ValueError("Sample names have to be unique.")`. The Spectronaut loader prints "converted"/"failed" per column while forcing numeric columns.

The gap is the index (feature-identifier) uniqueness required by EA2.1. A `_check_if_indexcolumn_is_unique` method exists and warns about duplicates, but it is marked `# TODO unused` and is never invoked by any loader; only a unit test calls it directly. There are no length assertions on inputs (G2.0), and no type assertions beyond column presence.

- [base_loader.py `_check_if_columns_are_present`](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/base_loader.py#L45-L57)
- [base_loader.py `_check_if_indexcolumn_is_unique` (TODO unused)](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/base_loader.py#L62-L72)
- [dataset.py `_check_loader`](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L138-L158)
- [factory.py `_check_matrix_values`](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/factory.py#L53-L57)
- [02_Import Data.py metadata sample-name uniqueness](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/pages_/02_Import%20Data.py#L157-L160)
- [spectronaut_loader.py type-conversion diagnostics](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L160-L167)
- [test_loaders.py tests the unused uniqueness method directly](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_loaders.py#L44-L51)

## 2. IO-STD-OUTPUT: documented and tested returned structure

The primary returned object of the IO entry point is the `DataSet`. Its structure — `rawinput` (raw protein data), `mat` (processed matrix, features as columns, samples as rows), `metadata` (sample metadata) — is documented in the constructor docstring. The tests assert the loaders produce a `DataFrame`, check the expected row/column dimensions of each loader's raw input, and verify the matrix has the expected shape and only numeric dtypes and that metadata is a non-empty `DataFrame`. Downloads in the GUI append explicit file suffixes (e.g. `.csv`), satisfying the suffix-handling intent of G4.0.

- [dataset.py DataSet docstring](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L57-L67)
- [test_loaders.py `test_dataformat` / `test_df_dimensions`](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_loaders.py#L25-L27)
- [test_dataset.py `test_create_matrix`](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L76-L83)
- [test_dataset.py `test_load_metadata`](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L64-L67)
- [ui_helper.py CSV download with suffix](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/ui_helper.py#L92-L100)

## 3. IO-PRV-SOURCE: provenance of source software, version and input files

Each loader sets a `self.software` string ("AlphaPept", "MaxQuant", "DIANN", "MSFragger_Philosopher", "Spectronaut", "Generic"), and the `DataSet` copies that into `self.software`. That records the source software name. However, neither the source software version nor the input file path is recorded: the `file` argument is consumed by `pd.read_csv`/`pd.read_hdf`/the mzTab reader but is not stored as an attribute, and no version of the originating software is captured anywhere on the loader or the DataSet.

- [base_loader.py reads `file` without storing it](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/base_loader.py#L29-L32)
- [dataset.py stores `self.software` only](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L80-L81)
- [maxquant_loader.py software name](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/maxquant_loader.py#L47)
- [alphapept_loader.py software name](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/alphapept_loader.py#L42)
- [diann_loader.py software name](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/diann_loader.py#L29)
- [fragpipe_loader.py software name](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/fragpipe_loader.py#L31)
- [spectronaut_loader.py software name](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L38)
- [generic_loader.py software name](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/generic_loader.py#L35)
- [mztab_loader.py software name from search engine](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/mztab_loader.py#L34)

# Defects noticed

- `docs/import_data.md` uses top-level loaders (`alphastats.MaxQuantLoader`, `alphastats.DIANNLoader`, etc.) in its examples, but `alphastats/__init__.py` defines only `__version__` and does not export the loaders; the documented examples would raise `AttributeError`. ([alphastats/__init__.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/__init__.py#L1), [docs/import_data.md](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L8-L20))
- The only index-column uniqueness method `_check_if_indexcolumn_is_unique` is marked `# TODO unused` and is never called during loading, even though a unit test exercises it directly; so feature-identifier uniqueness is never affirmed for imported data. ([base_loader.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/base_loader.py#L62-L72))
- In `DataSet.__init__`, the branch `if loader == "Generic"` compares a loader object to the string `"Generic"`, which is always `False`, leaving the `GenericLoader._extract_sample_names` path as dead code. ([dataset.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L82-L89))

# Not run

- No code was installed, imported or executed; tests, scripts, examples and builds were read but never run, per the ground rules. Behavioural claims here are source-traced only, so any runtime-only behaviour (e.g. the exact failure mode of the `loader == "Generic"` comparison) is recorded as a noticed defect, not as an executed observation.
