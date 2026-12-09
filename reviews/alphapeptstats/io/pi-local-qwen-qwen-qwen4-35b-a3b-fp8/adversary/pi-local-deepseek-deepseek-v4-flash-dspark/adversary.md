---
title: "alphapeptstats — IO: adversary review"
author: "qpda unattended run (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: alphapeptstats
  part: io
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: IO-STD-INPUT
      outcome: "confirmed"
      reason: "The ✗ is supported: feature-identifier (index-column) uniqueness is not enforced in the import path and length checks are limited to an empty-frame test. The report overstates 'never', however, by missing the GUI sample-name uniqueness check. See 1."
    - criterion: IO-STD-OUTPUT
      outcome: "confirmed"
      reason: "The returned structures are documented in the DataSet docstring and import_data.md, and types/dimensions/dtypes are asserted in test_loaders and test_dataset; G4.0 is not applicable because the library writes no result files. See 2."
    - criterion: IO-PRV-SOURCE
      outcome: "confirmed"
      reason: "Only the source software name is recorded; no loader stores a software version or the input file path. See 3."
  feature_checks:
    - label: reads DIA-NN output
      outcome: "confirmed"
      reason: "DIANNLoader exists at the pinned commit with the documented signature and is documented in import_data.md. See 4."
    - label: reads MaxQuant output
      outcome: "confirmed"
      reason: "MaxQuantLoader exists at the pinned commit with the documented signature and is documented in import_data.md. See 5."
    - label: reads FragPipe output
      outcome: "confirmed"
      reason: "FragPipeLoader exists at the pinned commit with the documented signature and is documented in import_data.md. See 6."
    - label: reads Spectronaut output
      outcome: "confirmed"
      reason: "SpectronautLoader exists at the pinned commit with the documented signature and is documented in import_data.md. See 7."
    - label: reads AlphaPept output
      outcome: "confirmed"
      reason: "AlphaPeptLoader exists at the pinned commit, reads csv/hdf/DataFrame, is documented, the label is neutral, and no existing row covers it. See 8."
    - label: reads mzTab files
      outcome: "confirmed"
      reason: "mzTabLoader exists at the pinned commit via pyteomics, is documented, the label is neutral, and no existing row covers it. See 9."
  not_run:
    - "No code was run or installed; inspection was read-only (git clone, ls, find, grep, nl, sed, wc)."
    - "The loaders' runtime behaviour against the bundled testfiles was not verified; only the loader code and the test assertions that exercise it were read."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: alphapeptstats
> Part: io
> Components, each to be cloned at the given version:
> - alphapeptstats: https://github.com/MannLabs/alphapeptstats at cfcaf9092a3b45b701d24519ac5be031032f5b06
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: alphapeptstats at cfcaf9092a3b45b701d24519ac5be031032f5b06 (verified with `git rev-parse HEAD`)
- Session read: the reviewer opened `skill/SKILL.md`, `references/partlist.yaml`, `references/report-template.md`, `references/standards/general.md`, `references/standards/eda.md`, and then the loader files (base_loader, __init__, diann, maxquant, fragpipe, spectronaut, generic, alphapept, mztab), `docs/import_data.md`, `alphastats/dataset/dataset.py`, `alphastats/dataset/harmonizer.py`, `alphastats/dataset/factory.py` (via `nl`), `alphastats/__init__.py`, `tests/test_loaders.py`, `tests/test_dataset.py`, and `alphastats/gui/utils/analysis_helper.py` (via `nl`). Bash commands were read-only (`ls`, `find`, `wc`, `grep`, `rg`, `nl`, `sed`, `head`, `git status`) plus Python/Ruby YAML validation of the finished report. Nothing of the tool was installed or executed.
- Prompt check: passed (quoted from input/prompt_check.txt: "passed: the session's first user message equals the rendered prompt")

# Headline

All three verdicts are confirmed: IO-STD-INPUT ✗, IO-STD-OUTPUT ✓ and IO-PRV-SOURCE ✗. The reviewed report's substantive conclusions hold at the pinned commit. Two of the four "found" features and both proposed new features (AlphaPept, mzTab) are confirmed as implemented and documented. The one weakness is an overstatement in IO-STD-INPUT: the report says feature/sample identifier uniqueness is "never enforced", but the GUI import page (`02_Import Data.py` L157-160) does enforce sample-name uniqueness; the reviewer never opened that file. This does not overturn the ✗ because the feature/index-column uniqueness that EA2.1 requires is still not enforced and length checks remain minimal.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| IO-STD-INPUT | ✗ | confirmed | Uniqueness of the feature index column is not enforced (dead `_check_if_indexcolumn_is_unique`), length checks are minimal, and G2.9 diagnostics for silent renames are absent; the ✗ stands despite the report missing the GUI sample-name uniqueness check. |
| IO-STD-OUTPUT | ✓ | confirmed | Returned structures documented in the DataSet docstring and import_data.md; types/dimensions/dtypes asserted in tests; G4.0 not applicable. |
| IO-PRV-SOURCE | ✗ | confirmed | Only the software name is stored; no version or input-file path is recorded. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| reads DIA-NN output | confirmed | DIANNLoader exists at the pinned commit and is documented. |
| reads MaxQuant output | confirmed | MaxQuantLoader exists at the pinned commit and is documented. |
| reads FragPipe output | confirmed | FragPipeLoader exists at the pinned commit and is documented. |
| reads Spectronaut output | confirmed | SpectronautLoader exists at the pinned commit and is documented. |
| reads AlphaPept output | confirmed | AlphaPeptLoader exists at the pinned commit; label neutral; no existing row covers it. |
| reads mzTab files | confirmed | mzTabLoader exists at the pinned commit; label neutral; no existing row covers it. |

# Details

## 1. IO-STD-INPUT: the ✗ is supported, but the "never" claim is overstated

I confirmed the checks that the report credits: `DataSet._check_loader` (`dataset.py` L137-158) raises `LoaderError` for a non-`BaseLoader` and `ValueError` for a non-`DataFrame`/empty `rawinput` and for a non-`str` `index_column`, each with a message; these are exercised by `tests/test_dataset.py` L42-62. `BaseLoader._check_if_columns_are_present` (`base_loader.py` L45-57) raises a `KeyError` naming missing columns, tested at `tests/test_loaders.py` L29-43. The `DataHarmonizer` raises when a renamed column would collide (`harmonizer.py` L45-59).

The verdict is confirmed because the criterion's uniqueness requirement is not met for the feature index column. `BaseLoader._check_if_indexcolumn_is_unique` (`base_loader.py` L62-72) is marked `# TODO unused`, is never called from the import path, and only logs a warning; the repository-wide search shows it is invoked only from `tests/test_loaders.py` L45-50. This means EA2.1 ("All values in an index column must be unique... affirmed as a pre-processing step") is not satisfied. Length checks are indeed limited to the `rawinput.empty` test (`dataset.py` L150), and G2.9 diagnostics for the silent harmonizer rename (`harmonizer.py` L56-59) and the silent path-stripping by `DIANNLoader._remove_filepath_from_name` (`diann_loader.py` L79-87) are absent.

However, the report's reason says uniqueness is "never enforced in the pipeline", which is too strong. The GUI import page enforces sample-name uniqueness: `alphastats/gui/pages_/02_Import Data.py` L157-160 compares the length of the metadata sample column with its unique values and raises `ValueError("Sample names have to be unique.")` on the "Create DataSet with metadata" path. The reviewer's session never opened this file (its GUI reads were limited to `import_helper.py`, `options.py`, `analysis_helper.py` and `analysis.py`), so the reviewer missed this counter-example. It does not overturn the ✗ because (a) the check only covers sample names in the metadata and only via the GUI, not the feature/index column that EA2.1 targets, (b) length checks remain minimal, and (c) G2.9 diagnostics are still absent. The verdict is confirmed; the "never" wording should be read as "not enforced in the loader/DataSet library path".

- [dataset.py _check_loader](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L137-L158)
- [base_loader.py _check_if_indexcolumn_is_unique](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/base_loader.py#L62-L72)
- [test_dataset.py test_check_loader](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L42-L62)
- [02_Import Data.py sample-name uniqueness](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/pages_/02_Import%20Data.py#L157-L160)

## 2. IO-STD-OUTPUT: the ✓ is supported

The `DataSet` docstring (`dataset.py` L57-68) declares the attributes users receive — `rawinput`, `mat`, `metadata` — and `docs/import_data.md` L1-28 describes the import flow into a `DataSet`. The loader docstrings document the expected inputs (`diann_loader.py` L9-28, `maxquant_loader.py` L13-38). Tests assert the types and structure: `test_loaders.py` L25-27 asserts `rawinput` is a `pd.DataFrame` and L59-67 asserts the added `contamination_library` column is bool and the shape matches; `test_dataset.py` L76-83 asserts the `mat` shape and that all dtypes are numeric; L64-67 asserts `metadata` is a non-empty `pd.DataFrame`; L85-95 asserts a warning for infinite values, which `DataSetFactory._check_matrix_values` (`factory.py` L53-57) raises.

The report's statement that G4.0 is not applicable is correct: the library exposes no result-file writing API (a search for `to_csv`/`to_excel`/`to_parquet` finds only GUI helpers), and the GUI download paths use explicitly named files (`analysis_helper.py` L154-166, `_show_buttons_download_results` with `{name}_raw_results.csv` and `{name}_anotated_results.csv`). So EA4.0 and EA6.0 are covered for the part's returned structures and G4.0 is out of scope.

- [dataset.py DataSet docstring](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L57-L68)
- [test_dataset.py test_create_matrix](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L76-L83)
- [analysis_helper.py downloads](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis_helper.py#L154-L166)

## 3. IO-PRV-SOURCE: the ✗ is supported

Each loader stores only a hard-coded software name: `"DIANN"` (`diann_loader.py` L29), `"MaxQuant"` (`maxquant_loader.py` L47), `"MSFragger_Philosopher"` (`fragpipe_loader.py` L31), `"Spectronaut"` (`spectronaut_loader.py` L38), `"AlphaPept"` (`alphapept_loader.py` L42); `mzTabLoader` reads the engine name from the mzTab metadata (`mztab_loader.py` L30-34). This is surfaced as `DataSet.software` (`dataset.py` L80-81). No loader records a software version: a search of the loader and dataset modules finds no `version` capture. No input file is stored: `BaseLoader.__init__` reads the `file` argument but never assigns it to an attribute (`base_loader.py` L29-32), and `DIANNLoader` strips directory paths from the column names that would otherwise hint at the inputs (`diann_loader.py` L79-87). `preprocessing_info` records only `num_samples`, `num_protein_groups`, `intensity_column` and `filter_columns`, not version or input files. The criterion requires the source software, its version and the input files to be recorded; only the name is. The ✗ is confirmed.

- [base_loader.py __init__](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/base_loader.py#L29-L32)
- [diann_loader.py software](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/diann_loader.py#L29)
- [dataset.py software](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L80-L81)

## 4. reads DIA-NN output: confirmed

`DIANNLoader` is defined at `diann_loader.py` L4-46 with the signature `(file, intensity_column="[sample]", index_column="Protein.Group", gene_names_column="Genes", sep="\t")`, reads the DIA-NN `report.pg_matrix.tsv`, and is documented at `docs/import_data.md` L63-72. The implementation and documentation links in the report point to the correct ranges and describe what the loader does.

- [diann_loader.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/diann_loader.py#L4-L46)
- [import_data.md DIA-NN](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L63-L72)

## 5. reads MaxQuant output: confirmed

`MaxQuantLoader` is defined at `maxquant_loader.py` L10-67 with the signature `(file, intensity_column="LFQ intensity [sample]", index_column="Protein IDs", gene_names_column="Gene names", filter_columns, confidence_column, evidence_file, sep)`, reads `proteinGroups.txt`, and is documented at `docs/import_data.md` L50-61.

- [maxquant_loader.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/maxquant_loader.py#L10-L67)
- [import_data.md MaxQuant](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L50-L61)

## 6. reads FragPipe output: confirmed

`FragPipeLoader` is defined at `fragpipe_loader.py` L10-31 with the signature `(file, intensity_column="[sample] MaxLFQ Intensity", index_column="Protein", gene_names_column="Gene Names", confidence_column="Protein Probability", sep)`, reads `combined_proteins.tsv`, and is documented at `docs/import_data.md` L74-81.

- [fragpipe_loader.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/fragpipe_loader.py#L10-L31)
- [import_data.md FragPipe](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L74-L81)

## 7. reads Spectronaut output: confirmed

`SpectronautLoader` is defined at `spectronaut_loader.py` L13-84 with the signature `(file, intensity_column="PG.Quantity", index_column="PG.ProteinGroups", sample_column="R.FileName", gene_names_column="PG.Genes", sep)`, reads Spectronaut output (including long-to-wide reshape and deduplication), and is documented at `docs/import_data.md` L83-97.

- [spectronaut_loader.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L13-L84)
- [import_data.md Spectronaut](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L83-L97)

## 8. reads AlphaPept output (proposed new feature): confirmed

`AlphaPeptLoader` is defined at `alphapept_loader.py` L9-53 and accepts a `results_proteins.csv`, a `results.hdf` (via `_load_hdf_protein_table`, L55-56) or a pandas `DataFrame`, builds a `ProteinGroup` column, and is documented at `docs/import_data.md` L35-48. The label "reads AlphaPept output" is neutral and none of the part's existing rows (DIA-NN, MaxQuant, FragPipe, Spectronaut, AlphaDIA, generic long/wide, writes container) covers it, so it is not a duplicate.

- [alphapept_loader.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/alphapept_loader.py#L9-L53)
- [import_data.md AlphaPept](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L35-L48)

## 9. reads mzTab files (proposed new feature): confirmed

`mzTabLoader` is defined at `mztab_loader.py` L6-34 and reads the protein table via `pyteomics.mztab` (`_load_protein_table`, L30-34), setting the software name from the mzTab metadata; it is documented at `docs/import_data.md` L99-108. The label "reads mzTab files" is neutral and no existing part row covers it, so it is not a duplicate.

- [mztab_loader.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/mztab_loader.py#L6-L34)
- [import_data.md mzTab](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L99-L108)

# Not run

- No code was installed or executed; the review was read-only inspection of the cloned repository (git, ls, find, grep, rg, nl, sed, head, wc). Loaders were not run against the bundled `testfiles/`.
- I did not run the tool's tests or scripts, so I did not verify runtime behaviour, only the source and the test assertions that exercise the documented entry points.
- The `session.jsonl` was read to determine what the reviewer opened and ran; I did not attempt to reproduce the reviewer's environment.
