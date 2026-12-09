---
title: "alphapepttools — io: AI-assisted part review"
author: "Unattended AI agent (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: alphapepttools
  part: io
  components:
    - name: alphapepttools
      repository: "https://github.com/MannLabs/alphapepttools"
      version: v0.5.1
      commit: a72c02b051954b2bc63b8b3abf89d58c2fad7445
    - name: alphabase
      repository: "https://github.com/MannLabs/alphabase"
      version: v1.8.1
      commit: 96719ee832370292b37d10b652af78deb300ffe9
  harness: "pi 1.8.0"
  model: "Qwen/Qwen4-35B-A3B-FP8"
  skill: qpda-review
  verdicts:
    - criterion: IO-STD-INPUT
      verdict: "✗"
      reason: "Presence checks and a handled feature-index uniqueness check exist, but there are no systematic length/type assertions on inputs and feature/sample identifiers are not affirmed unique (duplicates are silently aggregated). See 1."
    - criterion: IO-STD-OUTPUT
      verdict: "✓"
      reason: "The returned AnnData structure (X/obs/var) is documented in docstrings and asserted in unit tests; the file-suffix standard G4.0 is not applicable because nothing is written to disk. See 2."
    - criterion: IO-PRV-SOURCE
      verdict: "✗"
      reason: "The imported AnnData stores only X/obs/var; neither the source software and its version nor the input file path are recorded with the imported data. See 3."
  features:
    - label: "reads DIA-NN output"
      status: "found"
      implementation: "read_pg_table(search_engine=\"diann\"); read_psm_table(search_engine=\"diann\")"
      evidence: "https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/diann_pg_reader.py#L12"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L25-L31"
    - label: "reads MaxQuant output"
      status: "found"
      implementation: "read_pg_table(search_engine=\"maxquant\"); read_psm_table(search_engine=\"maxquant\")"
      evidence: "https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/maxquant_pg_reader.py#L130"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L25-L31"
    - label: "reads FragPipe output"
      status: "found"
      implementation: "read_pg_table(search_engine=\"fragpipe\")"
      evidence: "https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/fragpipe_pg_reader.py#L47"
      documentation: "https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/fragpipe_pg_reader.py#L9-L24"
    - label: "reads Spectronaut output"
      status: "found"
      implementation: "read_pg_table(search_engine=\"spectronaut\"); read_psm_table(search_engine=\"spectronaut\")"
      evidence: "https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/spectronaut_reader.py#L108"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L25-L31"
    - label: "reads AlphaDIA output"
      status: "found"
      implementation: "read_pg_table(search_engine=\"alphadia\"); read_psm_table(search_engine=\"alphadia\")"
      evidence: "https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/alphadia_pg_reader.py#L12"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L25-L31"
    - label: "reads a generic long or wide table"
      status: "unclear"
      implementation: "AnnDataFactory(psm_df=<user dataframe>)"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L17-L30"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L23-L30"
      note: "A documented generic entry point for user-supplied LONG tables exists (AnnDataFactory accepts any long PSM-format dataframe). No generic WIDE-table entry point was found: read_pg_table requires a specific search_engine and there is no reader that ingests an arbitrary wide matrix, so the 'long or wide' row is only partly matched."
    - label: "writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)"
      status: "found"
      implementation: "read_pg_table / read_psm_table return an ad.AnnData holding measurements (X) with sample (obs) and feature (var) metadata"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L129"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L60-L66"
  new_features:
    - label: "reads AlphaPept output"
      implementation: "read_pg_table(search_engine=\"alphapept\"); read_psm_table(search_engine=\"alphapept\")"
      evidence: "https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/alphapept_pg_reader.py#L294"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L28"
    - label: "cross-level feature-linkage container (MuLink)"
      implementation: "mulink_from_anndatas"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/mulink_reader.py#L96"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L112-L128"
  defects:
    - summary: "list_available_reader docstring example calls a non-existent function with a non-existent argument (at.io.available_reader(reader_type=...)); the real signature is list_available_reader(kind=...)."
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/utils.py#L9-L29"
    - summary: "read_psm_table docstring example passes a DIA-NN path (diann_path) together with search_engine=\"alphadia\", which is inconsistent and would not load as documented."
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/psm_reader.py#L101-L104"
  not_run:
    - "No code was installed or executed; all behaviour was read from source, documentation and test files (tests were read, not run)."
    - "Reader correctness against real search-engine outputs was not verified at runtime; only alphapepttools integration tests for AlphaDIA and AlphaPept PG were read, and alphabase unit tests were read for the other engines."
    - "Runtime error/warning behaviour of pandas-based file loading (_load_file) was not exercised; it was assessed only from the source."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: alphapepttools
> Part: io
> Components, each to be cloned at the given version:
> - alphapepttools: https://github.com/MannLabs/alphapepttools at v0.5.1
> - alphabase: https://github.com/MannLabs/alphabase at v1.8.1
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from https://github.com/wolski/qpda-partlist-review at 33286293ff1b6dd358ccebab5420ccd5b09c3e83.

# Method

- Components cloned: alphapepttools at a72c02b051954b2bc63b8b3abf89d58c2fad7445, alphabase at 96719ee832370292b37d10b652af78deb300ffe9.
- Commands run (each exited 0 unless noted):
  - `git clone --depth 1 --branch v0.5.1 https://github.com/MannLabs/alphapepttools src/alphapepttools`
  - `git clone --depth 1 --branch v1.8.1 https://github.com/MannLabs/alphabase src/alphabase`
  - `git -C src/alphapepttools rev-parse HEAD`
  - `git -C src/alphabase rev-parse HEAD`
  - `ls`, `nl -ba`, `grep -n`, `sed -n`, `wc -l`, `find` for read-only inspection of source, docs and tests.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

The `io` part of alphapepttools is a thin, well-documented layer (`read_pg_table`, `read_psm_table`, `AnnDataFactory`, `mulink_from_anndatas`, `list_available_reader`) that delegates format parsing to alphabase's search-engine readers and returns analysis-ready `AnnData` containers. It cleanly reads DIA-NN, MaxQuant, FragPipe (PG only), Spectronaut and AlphaDIA reports and writes an AnnData with measurements plus sample/feature metadata. Its weaknesses are input validation and provenance: inputs get presence checks but no systematic length/type assertions or uniqueness affirmation, and the imported data carries no record of the source software, its version, or the input files.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| IO-STD-INPUT | ✗ | Presence checks and a handled feature-index uniqueness check exist, but no systematic length/type assertions and identifiers are not affirmed unique. See 1. |
| IO-STD-OUTPUT | ✓ | Returned AnnData structure is documented in docstrings and asserted in unit tests; G4.0 not applicable (no disk writes). See 2. |
| IO-PRV-SOURCE | ✗ | Neither source software/version nor input files are recorded with the imported data. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| reads DIA-NN output | found | [read_pg_table / read_psm_table (search_engine="diann")](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/diann_pg_reader.py#L12), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L25-L31) |
| reads MaxQuant output | found | [read_pg_table / read_psm_table (search_engine="maxquant")](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/maxquant_pg_reader.py#L130), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L25-L31) |
| reads FragPipe output | found | [read_pg_table (search_engine="fragpipe")](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/fragpipe_pg_reader.py#L47), [documentation](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/fragpipe_pg_reader.py#L9-L24) |
| reads Spectronaut output | found | [read_pg_table / read_psm_table (search_engine="spectronaut")](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/spectronaut_reader.py#L108), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L25-L31) |
| reads AlphaDIA output | found | [read_pg_table / read_psm_table (search_engine="alphadia")](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/alphadia_pg_reader.py#L12), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L25-L31) |
| reads a generic long or wide table | unclear | Generic LONG table via [AnnDataFactory](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L17-L30); no generic WIDE entry point found |
| writes an analysis-ready container (e.g. SummarizedExperiment, AnnData) | found | [read_pg_table / read_psm_table return AnnData](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L129), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L60-L66) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| reads AlphaPept output | [read_pg_table / read_psm_table (search_engine="alphapept")](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/alphapept_pg_reader.py#L294) |
| cross-level feature-linkage container (MuLink) | [mulink_from_anndatas](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/mulink_reader.py#L96) |

# Details

## 1. IO-STD-INPUT: input checks and identifier uniqueness

The `io` entry points perform some validation with diagnostic messages, but not the systematic length/type assertions and identifier-uniqueness affirmation the criterion asks for.

What is present:
- `AnnDataFactory.create_anndata` raises a `ValueError` when the intensity, feature-id or sample-id column cannot be resolved for the requested level, with an explicit message ([anndata_factory.py#L177-L186](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L177-L186)); this is tested in [test_anndata_factory.py#L352](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/io/test_anndata_factory.py#L352).
- Unknown reader types raise a `KeyError` listing available readers ([pg_reader.py#L284-L301](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/pg_reader.py#L284-L301)), and `list_available_reader` raises a `KeyError` for an invalid `kind` ([utils.py#L32-L36](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/utils.py#L32-L36)).
- `read_pg_table` checks whether the first index level is unique and, if not, flattens the index to columns and falls back to an integer var index; this behaviour is documented ([pg_reader.py#L22-L23](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L22-L23)) and tested ([test_pg_reader.py#L86-L100](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/io/test_pg_reader.py#L86-L100)).

What is missing:
- There are no runtime assertions on input lengths or types (G2.0, G2.1). `path`, `search_engine`, `level` and the data frames are typed only by Python annotations; file parsing is delegated to `pandas.read_csv`/`read_parquet`/`read_hdf` in the alphabase base readers ([pg_reader.py#L169-L175](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/pg_reader.py#L169-L175), [psm_reader.py#L269-L279](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/psm_reader/psm_reader.py#L269-L279)). No `checkmate`/`vctrs`-style validation is applied at the `io` boundary.
- Feature and sample identifiers are not affirmed unique (EA2.1). Duplicate feature ids in a PSM table are silently aggregated with `aggfunc="first"` in the pivot ([anndata_factory.py#L188-L196](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L188-L196), tested at [test_anndata_factory.py#L188-L214](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/io/test_anndata_factory.py#L188-L214)), metadata index duplicates are dropped with `keep="first"` ([anndata_factory.py#L93-L95](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L93-L95)), and sample identifiers are never checked for uniqueness at all. Handling duplicates by silent "first" aggregation is not the same as affirming uniqueness as a pre-processing step, and no diagnostic is emitted for the aggregation.

Because the criterion bundles length/type checking, diagnostic messages and identifier uniqueness, and two of these are not met, the verdict is ✗.

- [anndata_factory.py validation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L177-L186)
- [anndata_factory.py pivot/dedup](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L188-L196)
- [pg_reader.py uniqueness handling](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L115-L126)
- [alphabase pg base _load_file](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/pg_reader.py#L169-L175)

## 2. IO-STD-OUTPUT: documented and tested result structure

The types and structure of the returned results are documented and tested, which is what this criterion requires.

- Documented: `read_pg_table`'s docstring specifies the returned `AnnData` (`adata.X` intensities, `adata.obs` sample names, `adata.var` features and metadata) ([pg_reader.py#L60-L66](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L60-L66)); `read_psm_table` does the same ([psm_reader.py#L81-L86](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/psm_reader.py#L81-L86)); `AnnDataFactory.create_anndata` documents the obs/var/X layout ([anndata_factory.py#L105-L168](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L105-L168)).
- Tested: `test_read_pg_table__multiindex_unique_first_level` and `test_read_pg_table__non_unique_first_level` assert `var_names`, `var` columns and `obs_names` ([test_pg_reader.py#L66-L100](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/io/test_pg_reader.py#L66-L100)). `test_create_anndata_with_valid_dataframe` asserts `obs`, `var` and `to_df()` equality against a reference AnnData (covering classes, dimensions and values, EA6.0) ([test_anndata_factory.py#L109-L159](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/io/test_anndata_factory.py#L109-L159)), plus shape/value checks for missing values, duplicates and empty input ([test_anndata_factory.py#L161-L231](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/io/test_anndata_factory.py#L161-L231)).

On the cited standards: EA6.0 (return values tested for class, dimensions, column names and values) is satisfied by the tests above. G4.0 (auto file suffixes when writing to local files) is not applicable — the `io` part never writes results to disk; it returns an in-memory `AnnData`. EA4.0 (output type consistent with input type) is addressed by the documented `AnnData` container, which is the deliberate, documented target type of the readers. The verdict is ✓.

- [pg_reader.py return construction](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L128-L129)
- [test_pg_reader.py structure assertions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/io/test_pg_reader.py#L80-L83)
- [test_anndata_factory.py structure assertions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/io/test_anndata_factory.py#L157-L159)

## 3. IO-PRV-SOURCE: provenance of the imported data

The criterion asks that the source software, its version and the input files be recorded with the imported data. The `io` code does not record any of these.

- `read_pg_table` builds the returned `AnnData` only from `X`, `var` and `obs` ([pg_reader.py#L129](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L129)); the `path` argument and the `search_engine` value are used to obtain a reader but are not stored on the object.
- `AnnDataFactory.create_anndata` likewise constructs the `AnnData` from the pivoted intensities and optional metadata columns only ([anndata_factory.py#L198-L207](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L198-L207)); `from_files` passes `file_paths` to the alphabase reader and discards them after loading ([anndata_factory.py#L284-L291](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L284-L291)).
- A search across the `io` modules and the alphabase `pg_reader`/`psm_reader` packages for `.uns`/`uns[...]` (the conventional AnnData place for provenance) returns no matches, so no source software, version or input-file information is attached to the output.

The tool performs the `io` part but its documented design does not carry provenance with the imported data, so the verdict is ✗.

- [pg_reader.py AnnData construction](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L128-L129)
- [anndata_factory.py AnnData construction](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L198-L207)
- [anndata_factory.py from_files discards paths](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L284-L291)

# Defects noticed

- The `list_available_reader` docstring example calls `at.io.available_reader(reader_type="pg_reader")`, but the function is named `list_available_reader` and its parameter is `kind`; the documented call would raise `AttributeError`/`TypeError`. [utils.py#L9-L29](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/utils.py#L9-L29)
- The `read_psm_table` docstring example passes `diann_path` together with `search_engine="alphadia"` ([psm_reader.py#L101-L104](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/psm_reader.py#L101-L104)), an internally inconsistent example (a DIA-NN path read with the AlphaDIA engine).
- These defects do not change any verdict.

# Not run

- No code was installed or executed; all behaviour was read from source, documentation and test files (tests were read, not run).
- Reader correctness against real search-engine outputs was not verified at runtime. Only the alphapepttools integration tests for the AlphaDIA and AlphaPept PG readers were read ([tests/integration/test_pg_reader.py#L40-L60](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/integration/test_pg_reader.py#L40-L60)); unit tests for the other engines were read in alphabase but not executed.
- Runtime error/warning behaviour of the pandas-based file loading (`_load_file`) was not exercised; it was assessed only from the source.