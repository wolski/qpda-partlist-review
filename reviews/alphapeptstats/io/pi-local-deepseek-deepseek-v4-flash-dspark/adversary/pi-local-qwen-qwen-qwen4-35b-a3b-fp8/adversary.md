---
title: "alphapeptstats — IO: adversary review"
author: "wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: alphapeptstats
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
      reason: "The only index-uniqueness method carries '# TODO unused' and is called only by a test; no length assertions exist on the import path. See 1."
    - criterion: IO-STD-OUTPUT
      outcome: "confirmed"
      reason: "The DataSet docstring documents rawinput/mat/metadata and tests assert class, dimensions and numeric dtypes; one evidence link is imprecise but the claim holds. See 2."
    - criterion: IO-PRV-SOURCE
      outcome: "confirmed"
      reason: "Every loader stores only a software-name string; the file argument and any software version are never stored. See 3."
  feature_checks:
    - label: "reads DIA-NN output"
      outcome: "confirmed"
      reason: "DIANNLoader exists at the cited range and the DIA-NN docs section describes it. See 4."
    - label: "reads MaxQuant output"
      outcome: "confirmed"
      reason: "MaxQuantLoader exists at the cited range and the MaxQuant docs section describes it. See 4."
    - label: "reads FragPipe output"
      outcome: "confirmed"
      reason: "FragPipeLoader exists at the cited range and the FragPipe docs section describes it. See 4."
    - label: "reads Spectronaut output"
      outcome: "confirmed"
      reason: "SpectronautLoader exists at the cited range and the Spectronaut docs section describes it. See 4."
    - label: "reads a generic long or wide table"
      outcome: "confirmed"
      reason: "GenericLoader reads any tabular table with user-specified intensity columns; the documentation link is the class docstring rather than a docs file, but it describes the feature. See 4."
    - label: "reads AlphaPept output"
      outcome: "confirmed"
      reason: "AlphaPeptLoader exists at the cited range, is documented, and no existing part row covers it. See 5."
    - label: "reads mzTab output"
      outcome: "confirmed"
      reason: "mzTabLoader exists at the cited range, is documented, and no existing part row covers it. See 5."
  not_run:
    - "Report entries with status 'not found' (reads AlphaDIA output, writes an analysis-ready container) were not checked, per the skill."
    - "No code was installed, imported or executed, per the ground rules; all behaviour claims were verified by source reading only."
    - "My pi version was read from the installed package.json rather than by running 'pi --version', which the ground rules do not permit."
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

# Method

- Components cloned: alphapeptstats at `cfcaf9092a3b45b701d24519ac5be031032f5b06` (shallow fetch of the pinned SHA, `rev-parse HEAD` matches).
- Session read: the reviewed session (pi, DeepSeek-V4-Flash-DSpark) read the qpda-review skill and its references, cloned the repository, then read or line-printed: README.md; all loader modules (base, diann, maxquant, fragpipe, spectronaut, alphapept, generic, mztab) and `loader/__init__.py`; dataset modules (dataset, keys, harmonizer, factory, utils, preprocessing); cli.py; GUI files (import_helper, options, 02_Import Data.py, 07_Results.py, ui_helper, analysis_helper, session_manager); tests/test_loaders.py, tests/test_dataset.py, tests/gui/test_02_import_data.py; docs/import_data.md, docs/api_reference/loader.rst; `alphastats/__init__.py`; plus greps for write/export functions, "alphadia", uniqueness helpers, check-method call sites, and software/file provenance. It ran no installation, import or execution of the tool, matching the report's Not run. Every file cited as evidence in the report was opened by the session. No instruction-like or untrusted text was found in the repository; the only "alphadia" hit is a README typo referring to its own installer package.
- Prompt check: passed, quoted from input/prompt_check.txt: "passed: the session's first user message equals the rendered prompt".

# Headline

All three verdicts are confirmed and all seven checked features (five found, two proposed new) are confirmed; no false claims and no disputes were found. The evidence links are accurate at the pinned commit, with one minor imprecision: the IO-STD-OUTPUT evidence link to test_loaders.py#L25-L27 shows only `test_dataformat`, while the companion `test_df_dimensions` it names sits at L64-L67 of the same file the session read. The session was strictly read-only; nothing of the tool was installed or executed.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| IO-STD-INPUT | ✗ | confirmed | `_check_if_indexcolumn_is_unique` is marked `# TODO unused` (base_loader.py L62) and grep shows its only call sites are in tests/test_loaders.py L45-L51; no length assertions on inputs exist on the import path. See 1. |
| IO-STD-OUTPUT | ✓ | confirmed | DataSet docstring (dataset.py L57-L67) documents rawinput/mat/metadata; tests assert DataFrame class, dimensions, matrix shape and numeric dtypes, and metadata non-emptiness. See 2. |
| IO-PRV-SOURCE | ✗ | confirmed | Each loader stores only `self.software` (a name string); `file` is consumed by the readers and never stored, and no software version is captured anywhere. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| reads DIA-NN output | confirmed | DIANNLoader at the cited lines; documented in docs/import_data.md L63-L72. See 4. |
| reads MaxQuant output | confirmed | MaxQuantLoader at the cited lines; documented in docs/import_data.md L50-L61. See 4. |
| reads FragPipe output | confirmed | FragPipeLoader at the cited lines; documented in docs/import_data.md L74-L81. See 4. |
| reads Spectronaut output | confirmed | SpectronautLoader at the cited lines; documented in docs/import_data.md L83-L97. See 4. |
| reads a generic long or wide table | confirmed | GenericLoader reads any tabular table with user-specified intensity/index columns; documentation link is the class docstring (generic_loader.py L17-L24), which describes it, though it is code rather than a docs page. See 4. |
| reads AlphaPept output (new) | confirmed | AlphaPeptLoader exists and works as labelled; docs/import_data.md L35-L48 documents it; no existing row (DIA-NN/MaxQuant/FragPipe/Spectronaut/AlphaDIA/generic/container) covers AlphaPept; label is neutral. See 5. |
| reads mzTab output (new) | confirmed | mzTabLoader exists and works as labelled; docs/import_data.md L99-L108 documents it; no existing row covers mzTab; label is neutral. See 5. |

# Details

## 1. IO-STD-INPUT: uniqueness and length checks are not wired in

I re-verified every cited link at the pinned commit. `base_loader.py` L45-L57 shows `_check_if_columns_are_present` raising a `KeyError` with a documentation pointer, exactly as claimed. L62-L72 shows `_check_if_indexcolumn_is_unique` preceded by `# TODO unused`; my own grep for its name across the repository finds call sites only in `tests/test_loaders.py` L45-L51 (where it is invoked directly on a deepcopy), never in any loader or in `DataSet`. `dataset.py` L138-L158 shows `_check_loader` asserting `BaseLoader` instance, non-empty `rawinput` DataFrame and string `index_column`. `factory.py` L53-L57 shows the infinite-value warning. The GUI uniqueness check is at `02_Import Data.py` L157-L160 (`ValueError("Sample names have to be unique.")`). The Spectronaut per-column conversion diagnostics are at `spectronaut_loader.py` L160-L167. No length assertions (G2.0) exist on the import path, and EA2.1 feature-identifier uniqueness is not affirmed at load time. The ✗ verdict stands, and the session opened every one of these files.

- [base_loader.py `_check_if_columns_are_present`](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/base_loader.py#L45-L57)
- [base_loader.py `_check_if_indexcolumn_is_unique` (# TODO unused)](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/base_loader.py#L62-L72)
- [dataset.py `_check_loader`](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L138-L158)
- [factory.py `_check_matrix_values`](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/factory.py#L53-L57)
- [02_Import Data.py sample-name uniqueness](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/pages_/02_Import%20Data.py#L157-L160)
- [spectronaut_loader.py conversion diagnostics](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L160-L167)
- [test_loaders.py direct call of the unused uniqueness method](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_loaders.py#L44-L51)

## 2. IO-STD-OUTPUT: documented and tested returned structure

The `DataSet` docstring at dataset.py L57-L67 lists the `rawinput`, `mat` and `metadata` attributes as the report claims. The tests back the ✓: `test_loaders.py` L25-L27 asserts `rawinput` is a `pd.DataFrame`, and L64-L67 (`test_df_dimensions`) asserts the expected shape; `test_dataset.py` L76-L83 (`test_create_matrix`) asserts matrix shape and all-numeric dtypes, and L64-L67 (`test_load_metadata`) asserts metadata is a non-empty DataFrame. `ui_helper.py` L92-L100 appends `.csv` to the download file name, matching the G4.0 suffix intent. One imprecision: the report's evidence link labelled "test_dataformat / test_df_dimensions" points only to L25-L27, which contains `test_dataformat`; `test_df_dimensions` is at L64-L67 of the same file. The session read the whole file, the cited range shows the claimed class test, and the criterion is satisfied, so the verdict stands despite the imprecise anchor.

- [dataset.py DataSet docstring](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L57-L67)
- [test_loaders.py test_dataformat](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_loaders.py#L25-L27)
- [test_loaders.py test_df_dimensions](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_loaders.py#L64-L67)
- [test_dataset.py test_create_matrix](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L76-L83)
- [test_dataset.py test_load_metadata](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L64-L67)
- [ui_helper.py CSV download with suffix](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/ui_helper.py#L92-L100)

## 3. IO-PRV-SOURCE: only the software name is recorded

`base_loader.py` L29-L32 shows `file` being consumed by `pd.read_csv` (or taken as a DataFrame) without being stored; `dataset.py` L80-L81 copies only `loader.software` into the DataSet. I verified each cited software-name line: maxquant_loader.py L47 (`"MaxQuant"`), alphapept_loader.py L42 (`"AlphaPept"`), diann_loader.py L29 (`"DIANN"`), fragpipe_loader.py L31 (`"MSFragger_Philosopher"`), spectronaut_loader.py L38 (`"Spectronaut"`), generic_loader.py L35 (`"Generic"`), mztab_loader.py L34 (`tables.protein_table.search_engine[0]`). No version of the source software and no input file path is stored on any loader or on the DataSet. The ✗ verdict stands.

- [base_loader.py reads file without storing it](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/base_loader.py#L29-L32)
- [dataset.py stores software only](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L80-L81)
- [mztab_loader.py software from search engine](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/mztab_loader.py#L34)

## 4. Found features: DIA-NN, MaxQuant, FragPipe, Spectronaut, generic

Each loader class exists at the cited line ranges and each does what its label says: `DIANNLoader` (diann_loader.py L9-L46) defaults to `Protein.Group`/`[sample]` intensity columns for `report.pg_matrix.tsv`; `MaxQuantLoader` (maxquant_loader.py L13-L67) for `proteinGroups.txt`; `FragPipeLoader` (fragpipe_loader.py L15-L31) for MSFragger/Philosopher output; `SpectronautLoader` (spectronaut_loader.py L16-L84) for Spectronaut exports including long-to-wide reshaping; `GenericLoader` (generic_loader.py L9-L45) reads any tabular file or DataFrame with user-specified intensity and index columns. The documentation links docs/import_data.md L63-L72 (DIA-NN), L50-L61 (MaxQuant), L74-L81 (FragPipe) and L83-L97 (Spectronaut) each contain a section with a usage example for the respective loader. For the generic feature the report's documentation link points to the class docstring (generic_loader.py L17-L24) rather than a docs page; the docstring does describe the feature, and `docs/api_reference/loader.rst` lists GenericLoader, so the label is supported, though the citation is code rather than documentation.

- [diann_loader.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/diann_loader.py#L9-L46)
- [maxquant_loader.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/maxquant_loader.py#L13-L67)
- [fragpipe_loader.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/fragpipe_loader.py#L15-L31)
- [spectronaut_loader.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L16-L84)
- [generic_loader.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/generic_loader.py#L9-L45)
- [docs/import_data.md](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L50-L97)

## 5. New features: AlphaPept and mzTab

`AlphaPeptLoader` (alphapept_loader.py L14-L53) loads `results_proteins.csv` or an `.hdf` protein table, adds Reverse/contamination columns and standardises ProteinGroup ids; docs/import_data.md L35-L48 documents it with an example. `mzTabLoader` (mztab_loader.py L6-L34) parses an mzTab file via pyteomics and takes the search engine as software name; docs/import_data.md L99-L108 documents it with an example. Neither label duplicates an existing part row: the io rows cover DIA-NN, MaxQuant, FragPipe, Spectronaut, AlphaDIA (not found), generic tables and container writing — AlphaPept and mzTab are none of these (the README's lone "alphadia" hit is a typo in macOS install instructions for the alphastats installer, not a loader). Both labels are neutral. Confirmed as genuinely new.

- [alphapept_loader.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/alphapept_loader.py#L14-L53)
- [mztab_loader.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/mztab_loader.py#L6-L34)
- [docs/import_data.md AlphaPept section](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L35-L48)
- [docs/import_data.md mzTab section](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L99-L108)

# Not run

- Report entries with status "not found" (reads AlphaDIA output, writes an analysis-ready container) were not checked, per the skill.
- No code was installed, imported or executed, per the ground rules; all behaviour claims were verified by source reading only.
- My pi version (1.8.0) was read from the installed package.json rather than by running `pi --version`, which the ground rules do not permit.