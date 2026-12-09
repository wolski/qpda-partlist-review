---
title: "alphapeptstats — Summarisation: adversary review"
author: "qpda-adversary operator (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: alphapeptstats
  part: summarisation
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: SUM-STD-DOC
      outcome: "confirmed"
      reason: "The tool ingests protein-group-level tables already aggregated upstream and implements no summarisation method, so there is nothing to document. See 1."
    - criterion: SUM-UNB-LABELS
      outcome: "confirmed"
      reason: "No summarisation step exists in which group labels could enter; labels enter only the downstream differential-expression constructor. See 2."
    - criterion: SUM-PRV-LINK
      outcome: "confirmed"
      reason: "No protein value is produced from peptides, so no peptide-to-protein link is created; IdHolder maps protein-group features to proteins/genes only. See 3."
    - criterion: SUM-STD-TEST
      outcome: "confirmed"
      reason: "No summarisation method exists to test; the loader tests exercise protein-group-level files only. See 4."
  feature_checks: []
  not_run:
    - "No 'found' feature or new feature exists in the report to check; the four 'not found' features and the one 'unclear' feature are deliberately not checked per the skill."
    - "The GUI peptide-level import path was not traced end-to-end (only options.py and the loaders were read), so the end-to-end behaviour of a peptide index column through preprocessing and testing is not verified."
    - "The archived test file testfiles/spectronaut/results.tsv.zip was not inspected, so it is not recorded whether the test data contain peptide-level columns."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: alphapeptstats
> Part: summarisation
> Components, each to be cloned at the given version:
> - alphapeptstats: https://github.com/MannLabs/alphapeptstats at cfcaf9092a3b45b701d24519ac5be031032f5b06
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: alphapeptstats at cfcaf9092a3b45b701d24519ac5be031032f5b06
- Session read: 37 assistant messages, with 54 `bash` calls, 7 `read` calls and 1 `write` call. The reviewer cloned the repo, then searched and line-read `docs/`, `alphastats/loader/`, `alphastats/dataset/`, `alphastats/statistics/`, `alphastats/multicova/`, `tests/`, `nbs/`, `README.md`, `HISTORY.md` and the GUI `options.py`, then wrote `report.md` and validated its YAML front matter with `python3`/`ruby`. No tool code was installed or executed; the tool's tests were read, not run.
- Prompt check: passed — quoted from `input/prompt_check.txt`: "passed: the session's first user message equals the rendered prompt"

# Headline

All four "not claimed" verdicts are confirmed. AlphaPeptStats ingests protein-group-level tables already aggregated by upstream quantification software and implements no peptide-to-protein summarisation, so there is nothing to document, label, link or test; the four "not found" features and the single "unclear" feature are not checked, and there are no "found" features and no proposed new features, so no feature claim in the report is false. No evidence link cited for a verdict is missing from the session.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| SUM-STD-DOC | not claimed | confirmed | Tool ingests upstream-aggregated protein-group tables and has no summarisation method. See 1. |
| SUM-UNB-LABELS | not claimed | confirmed | No summarisation step; group labels enter only the DEA constructor. See 2. |
| SUM-PRV-LINK | not claimed | confirmed | No peptide-to-protein link is produced; IdHolder maps protein-group features. See 3. |
| SUM-STD-TEST | not claimed | confirmed | No summarisation method to test; loader tests use protein-group files. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| (none) | — | The report contains no feature with status "found" and no entry in `new_features`; the four "not found" features and the "unclear" peptide-level-model row are not checked per the skill. |

# Details

## 1. SUM-STD-DOC: no summarisation method is documented or implemented

The criterion asks that each summarisation method be documented with a primary reference and its assumptions. I re-searched the whole repository (code, docs, notebooks, tests) for any peptide-to-protein rollup, aggregation or quantitation method (sum/top-N, median polish, MaxLFQ, robust per-protein model, groupby/aggregate) and found none implemented in `alphastats/`. Every loader ingests a protein-group-level table that upstream software has already aggregated: MaxQuant `proteinGroups.txt` (documented as "containing the aggregated protein intensities", `import_data.md:51`), DIA-NN `report_final.pg_matrix.tsv` (`import_data.md:64`), FragPipe `combined_protein.tsv` (`import_data.md:80`), Spectronaut `PG.ProteinGroups`/`PG.Quantity` defaults, mzTab's `protein_table` (`mztab_loader.py:32`). The `DataSet` docstring confirms all computations are on a matrix with "ProteinIDs/ProteinGroups as columns" (`dataset.py:64-67`). The only "MaxLFQ" occurrences in code are default column names being read from upstream files (`options.py:35`, `fragpipe_loader.py:18`), not a MaxLFQ computation. The report's "not claimed" verdict is supported.

- [docs/import_data.md, MaxQuant section](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L50-L51)
- [docs/import_data.md, DIA-NN and FragPipe sections](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L63-L81)
- [alphastats/dataset/dataset.py, DataSet docstring](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L64-L67)
- [alphastats/gui/utils/options.py, GUI import options](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/options.py#L9-L56)

## 2. SUM-UNB-LABELS: no summarisation step in which group labels could enter

The criterion asks whether summarisation uses group labels. There is no summarisation step: the imported protein-group matrix flows through `Preprocess` (contamination removal, normalisation, imputation, sample removal) and into the statistics, all operating on rows of that matrix. Group labels (`group1`, `group2`, `column`) appear only in the `DifferentialExpressionAnalysis` constructor (`differential_expression_analysis.py:16-48`), which is the differential-expression part. The report's "not claimed" verdict is supported.

- [alphastats/dataset/dataset.py, DataSet docstring](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L64-L67)
- [alphastats/statistics/differential_expression_analysis.py, group labels enter the test constructor](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L16-L48)

## 3. SUM-PRV-LINK: no peptide-to-protein link is produced

The criterion asks that each protein value keep the link to the precursors/peptides that produced it. Because the tool never computes protein values from peptides, no such link is created. The only identifier mapping is `IdHolder`, built from the matrix columns (features) and the raw input index (`dataset.py:112-118`), which maps protein-group features to proteins and genes; its docstring describes features as "usually protein groups" and says peptides "Could be peptides in the future" (`id_holder.py:49-55`). The Spectronaut loader only deduplicates rows when peptide-level columns are present (`spectronaut_loader.py:109-126`); it does not aggregate peptides to proteins. The report's "not claimed" verdict is supported.

- [alphastats/dataset/id_holder.py, IdHolder docstring](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/id_holder.py#L49-L55)
- [alphastats/dataset/dataset.py, IdHolder initialised from the matrix columns and index](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L112-L118)

## 4. SUM-STD-TEST: no summarisation method to test

The criterion asks that summarisation methods be tested against known results and edge cases (single peptide, all missing). No summarisation method exists, so there is nothing to test. The test suite loads protein-group-level files (`tests/test_dataset.py` uses `proteinGroups.txt`, `report_final.pg_matrix.tsv`, `results_proteins.csv`); `TestSpectronautLoader` instantiates the loader with defaults (`PG.Quantity`/`PG.ProteinGroups`) and does not exercise peptide-level loading (`test_loaders.py:188-220`). A repository-wide search for `F.PeakArea`/`PEP.StrippedSequence` in `tests/` returned nothing. The report's "not claimed" verdict is supported.

- [tests/test_loaders.py, TestSpectronautLoader](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_loaders.py#L188-L220)
- [docs/import_data.md, Spectronaut defaults](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L83-L95)

# Not run

- No "found" feature or new feature exists in the report to check; the four "not found" features and the "unclear" peptide-level-model row are deliberately not checked per the skill.
- The GUI peptide-level import path was not traced end-to-end (only `options.py` and the loaders were read), so the end-to-end behaviour of a peptide index column through preprocessing and testing is not verified.
- The archived test file `testfiles/spectronaut/results.tsv.zip` was not inspected, so it is not recorded whether the test data contain peptide-level columns.
