---
title: "alphapeptstats — IO: AI-assisted part review"
author: "qpda unattended run (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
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
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: IO-STD-INPUT
      verdict: "✗"
      reason: "Type and empty-input checks with diagnostic messages exist, but feature/sample identifier uniqueness is never enforced in the pipeline and length checks are limited to an empty-frame test. See 1."
    - criterion: IO-STD-OUTPUT
      verdict: "✓"
      reason: "The returned structures (rawinput, mat, metadata) are documented in docstrings and their types, dimensions and column dtypes are tested. See 2."
    - criterion: IO-PRV-SOURCE
      verdict: "✗"
      reason: "Only the source software name is recorded as a constant; the software version and the input file paths are not stored with the imported data. See 3."
  features:
    - label: reads DIA-NN output
      status: "found"
      implementation: "DIANNLoader (file, intensity_column, index_column, sep)"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/diann_loader.py#L4-L46"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L63-L72"
    - label: reads MaxQuant output
      status: "found"
      implementation: "MaxQuantLoader (file, intensity_column, index_column, gene_names_column, filter_columns, confidence_column, evidence_file, sep)"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/maxquant_loader.py#L10-L67"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L50-L61"
    - label: reads FragPipe output
      status: "found"
      implementation: "FragPipeLoader (file, intensity_column, index_column, gene_names_column, confidence_column, sep)"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/fragpipe_loader.py#L10-L31"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L74-L81"
    - label: reads Spectronaut output
      status: "found"
      implementation: "SpectronautLoader (file, intensity_column, index_column, sample_column, gene_names_column, sep)"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L13-L84"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L83-L97"
    - label: reads AlphaDIA output
      status: "not found"
    - label: reads a generic long or wide table
      status: "unclear"
      implementation: "GenericLoader (file, intensity_column, index_column, gene_names_column, sep); GUI 'Other' software option"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/generic_loader.py#L8-L69"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/api_reference/loader.rst#L28-L32"
      note: "GenericLoader reads generic wide tables (csv/tsv/xlsx/DataFrame with an explicit list of intensity columns), but no generic long-format reader exists; the only long-to-wide reshape is SpectronautLoader._reshape_long_to_wide, which is bound to Spectronaut column names. The row only partially matches."
    - label: writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)
      status: "not found"
  new_features:
    - label: "reads AlphaPept output"
      implementation: "AlphaPeptLoader (results_proteins.csv, results.hdf, or pandas DataFrame)"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/alphapept_loader.py#L9-L53"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L35-L48"
    - label: "reads mzTab files"
      implementation: "mzTabLoader (via pyteomics.mztab protein_table)"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/mztab_loader.py#L6-L34"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L99-L108"
  defects:
    - summary: "macOS installation instructions in the README tell users to unblock 'alphadia.pkg', but this tool builds 'alphastats-*.pkg' installers; the message refers to a different tool's package."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/README.md#L52-L58"
    - summary: "DataSet.__init__ guards the GenericLoader branch with 'if loader == \"Generic\"', comparing a BaseLoader instance to a string, so the documented GenericLoader integration path (loader._extract_sample_names) can never execute; the code carries a TODO admitting the comparison is wrong."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L82-L89"
  not_run:
    - "No tests, scripts or examples were executed; all evidence is source-traced (tests were read, not run)."
    - "Loader runtime behaviour against the bundled testfiles (e.g. actual DIA-NN/MaxQuant/Spectronaut outputs in testfiles/) was not verified, only the loader code and the test assertions that exercise it."
    - "GUI pages beyond import_helper.py, options.py and analysis_helper.py (e.g. the full Results page interaction) were not traced line by line."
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

qpda-review, from https://github.com/wolski/qpda-partlist-review.git at 2c63b1af1b4dad75cfd023c2ca8f2d67ddba5f95.

# Method

- Components cloned: alphapeptstats at cfcaf9092a3b45b701d24519ac5be031032f5b06 (full commit SHA verified with `git rev-parse HEAD`)
- Commands run (all exit 0): `git init -q src/alphapeptstats`; `git -C src/alphapeptstats fetch -q --depth 1 https://github.com/MannLabs/alphapeptstats cfcaf9092a3b45b701d24519ac5be031032f5b06`; `git -C src/alphapeptstats checkout -q --detach FETCH_HEAD`; `git -C src/alphapeptstats rev-parse HEAD`; read-only inspection with `ls`, `find`, `wc`, `grep -rn`, `rg`, and `nl -ba` / `sed -n` reads of the loader, dataset, factory, harmonizer, GUI import/analysis helper modules, docs, and test files.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

alphapeptstats (Python package `alphastats`) reads protein-level quantification tables through dedicated loader classes — DIA-NN, MaxQuant, FragPipe, Spectronaut, AlphaPept, mzTab and a generic wide-table loader — and feeds them into a `DataSet` object that holds the harmonised matrix, metadata and preprocessing info. Input handling has real type checks with diagnostic messages and the returned structures are documented and tested, but identifier uniqueness is never enforced in the pipeline and the source software version and input files are not recorded with the data. There is no AlphaDIA reader and no writing of analysis-ready containers; results leave the tool only as GUI downloads (CSV and figures).

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| IO-STD-INPUT | ✗ | Type/empty checks with diagnostics exist, but identifier uniqueness is unenforced and no length/type-conversion diagnostics. See 1. |
| IO-STD-OUTPUT | ✓ | Returned structures documented in docstrings; types, dimensions and dtypes tested. See 2. |
| IO-PRV-SOURCE | ✗ | Software name recorded; version and input files not recorded. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| reads DIA-NN output | found | [DIANNLoader](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/diann_loader.py#L4-L46), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L63-L72) |
| reads MaxQuant output | found | [MaxQuantLoader](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/maxquant_loader.py#L10-L67), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L50-L61) |
| reads FragPipe output | found | [FragPipeLoader](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/fragpipe_loader.py#L10-L31), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L74-L81) |
| reads Spectronaut output | found | [SpectronautLoader](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L13-L84), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L83-L97) |
| reads AlphaDIA output | not found | |
| reads a generic long or wide table | unclear | [GenericLoader](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/generic_loader.py#L8-L69) reads generic wide tables only (explicit intensity-column list; csv/tsv/xlsx/DataFrame); no generic long-format reader exists — the only long-to-wide reshape is Spectronaut-specific ([_reshape_long_to_wide](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L86-L107)). Documented via [api_reference/loader.rst](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/api_reference/loader.rst#L28-L32) and the GUI "Other" option. |
| writes an analysis-ready container (e.g. SummarizedExperiment, AnnData) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| reads AlphaPept output | [AlphaPeptLoader](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/alphapept_loader.py#L9-L53) |
| reads mzTab files | [mzTabLoader](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/mztab_loader.py#L6-L34) |

# Details

## 1. IO-STD-INPUT: input length/type checks and identifier uniqueness

What is met: `DataSet._check_loader` asserts the loader is a `BaseLoader` subclass, that `loader.rawinput` is a non-empty `pandas.DataFrame`, and that `index_column` is a `str`, each with a diagnostic message ([dataset.py L144-158](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L144-L158)); these are exercised by tests ([test_dataset.py L42-62](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L42-L62)). `BaseLoader._check_if_columns_are_present` raises a `KeyError` naming the missing columns and linking to the expected output formats ([base_loader.py L45-57](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/base_loader.py#L45-L57), tested at [test_loaders.py L29-43](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_loaders.py#L29-L43)), and the `DataHarmonizer` raises when a renamed column would collide ([harmonizer.py L45-59](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/harmonizer.py#L45-L59)).

What is not met: (a) Feature/sample identifier uniqueness is not enforced anywhere in the import pipeline. `BaseLoader._check_if_indexcolumn_is_unique` exists but is marked `# TODO unused` and is never called outside its test; it would only log a warning anyway ([base_loader.py L62-72](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/base_loader.py#L62-L72), [test_loaders.py L45-52](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_loaders.py#L45-L52)). The only duplicate handling is `SpectronautLoader._deduplicate_data`, which silently drops duplicated rows rather than diagnosing them ([spectronaut_loader.py L109-126](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L109-L126)). (b) Length checking is limited to the `rawinput.empty` test above; no length assertions on column inputs exist. (c) G2.9: information-losing transformations are silent — the harmonizer renames the index and gene-name columns to internal names without a message ([harmonizer.py L56-59](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/harmonizer.py#L56-L59)) and `DIANNLoader` strips directory paths from column names without announcing it ([diann_loader.py L79-87](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/diann_loader.py#L79-L87)). Because uniqueness — an explicit part of the criterion — is not enforced, the verdict is ✗ despite the met parts.

## 2. IO-STD-OUTPUT: documented and tested types/structure of results

The main returned structures are documented and tested. The `DataSet` docstring declares the attributes users receive — `rawinput` (raw protein data), `mat` (processed matrix, proteins as columns, samples as rows) and `metadata` ([dataset.py L57-68](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L57-L68)) — and `docs/import_data.md` describes the import flow into a `DataSet` ([import_data.md L1-28](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L1-L28)). The loader docstrings document the expected columns of each rawinput ([diann_loader.py L9-28](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/diann_loader.py#L9-L28), [maxquant_loader.py L13-38](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/maxquant_loader.py#L13-L38)).

Tests cover the types and structure of these returns: `rawinput` is asserted to be a non-empty `pd.DataFrame` with expected shape and added boolean contamination columns ([test_loaders.py L25-27](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_loaders.py#L25-L27), [L59-67](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_loaders.py#L59-L67)); `mat` is asserted for shape and that all columns are numeric ([test_dataset.py L76-84](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L76-L84)); `metadata` is asserted to be a non-empty DataFrame ([test_dataset.py L64-68](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L64-L68)); infinite values in the matrix trigger a warning that is itself tested ([factory.py L53-57](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/factory.py#L53-L57), [test_dataset.py L86-95](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L86-L95)). This covers EA4.0 and EA6.0 for the part's returned results. G4.0 (file-suffix generation) is not applicable: the library writes no result files; the GUI only offers downloads with explicitly named files ([analysis_helper.py L154-166](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis_helper.py#L154-L166)).

## 3. IO-PRV-SOURCE: provenance of the imported data

Each loader records only the *name* of the source software as a hard-coded string: `"DIANN"` ([diann_loader.py L29](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/diann_loader.py#L29)), `"MaxQuant"` ([maxquant_loader.py L47](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/maxquant_loader.py#L47)), `"MSFragger_Philosopher"` ([fragpipe_loader.py L31](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/fragpipe_loader.py#L31)), `"Spectronaut"` ([spectronaut_loader.py L38](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L38)), `"AlphaPept"` ([alphapept_loader.py L42](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/alphapept_loader.py#L42)); `mzTabLoader` reads the search engine name from the mzTab metadata ([mztab_loader.py L30-34](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/mztab_loader.py#L30-L34)). This is exposed as `DataSet.software` ([dataset.py L80-81](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L80-L81)).

No version is recorded: no loader captures a software version, and a repository-wide search finds no version capture in the import path. No input file is recorded either: `BaseLoader.__init__` reads the `file` argument and never stores it ([base_loader.py L29-32](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/base_loader.py#L29-L32)), and `DIANNLoader` actively strips file paths from the column names that would otherwise hint at the inputs ([diann_loader.py L79-87](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/diann_loader.py#L79-L87)). Since the criterion requires source software, its version, and the input files to be recorded with the imported data, and only the software name is recorded, the verdict is ✗.

# Defects noticed

- The macOS installation section of the README instructs users to unblock "alphadia.pkg was blocked to protect your Mac", but this tool's installer is `alphastats-X.Y.Z-macos-darwin-*.pkg`; the text refers to a different tool's package ([README.md L52-58](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/README.md#L52-L58)).
- `DataSet.__init__` routes the GenericLoader-specific sample-name extraction behind `if loader == "Generic"`, comparing a `BaseLoader` instance to a string, so the branch is dead code and the documented GenericLoader integration never uses `loader._extract_sample_names`; the line carries a `TODO` questioning the comparison ([dataset.py L82-89](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L82-L89)).

# Not run

- No tests, scripts or examples were executed; all evidence is source-traced (tests were read, not run), per the skill's ground rules.
- Loader runtime behaviour against the bundled `testfiles/` (actual DIA-NN, MaxQuant, FragPipe, Spectronaut, mzTab, AlphaPept outputs) was not verified, only the loader code and the test assertions that exercise it.
- GUI pages beyond `alphastats/gui/utils/import_helper.py`, `options.py` and `analysis_helper.py` (e.g. the full interaction of the Results page) were not traced line by line.