---
title: "alphapeptstats — Filtering: adversary review"
author: "QPDA adversary reviewer (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: alphapeptstats
  part: filtering
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: FLT-STD-DOC
      outcome: "confirmed"
      reason: "Every cited docstring, docs page, GUI help string and the Frankenfield reference are present at the cited lines. See 1."
    - criterion: FLT-UNB-LABELS
      outcome: "confirmed"
      reason: "No filter path in preprocessing.py touches a group or condition column; completeness is counted over all samples. See 2."
    - criterion: FLT-PRV-RECORD
      outcome: "confirmed"
      reason: "preprocessing_info carries only rule flags and counts, and _remove_samples writes nothing; no per-item record exists anywhere. See 3."
    - criterion: FLT-STD-TEST
      outcome: "confirmed"
      reason: "The cited tests assert known results, and no test in the repository passes empty or zero-length data to a filter. See 4."
  feature_checks:
    - label: filter by detection count across all samples
      outcome: "confirmed"
      reason: "preprocess(data_completeness=...) routes to Preprocess._remove_na_values, which drops columns by NaN count over all samples, and both the docstring and the GUI help describe it. See 5."
    - label: filter by contamination or decoy annotation
      outcome: "confirmed"
      reason: "_filter drops rows whose filter_columns are true, and those columns include Reverse/Only identified by site/Potential contaminant plus the contamination library; no existing row covers it. See 6."
  not_run:
    - "Tests, examples and the tool itself were not executed (per the ground rules); all evidence is read from the clone at the pinned commit."
    - "Runtime behaviour of the data-completeness boundary case described in the report's Defects noticed list was not exercised, only read from the comparison operator."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: alphapeptstats
> Part: filtering
> Components, each to be cloned at the given version:
> - alphapeptstats: https://github.com/MannLabs/alphapeptstats at cfcaf9092a3b45b701d24519ac5be031032f5b06
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: alphapeptstats at cfcaf9092a3b45b701d24519ac5be031032f5b06
- Session read: the session shows the reviewer read the qpda-review skill and its references, cloned the repository, then read `alphastats/dataset/preprocessing.py` (whole file plus `nl` ranges 60-95, 95-200, 370-475), all loader files (`spectronaut_loader.py`, `alphapept_loader.py`, `base_loader.py`, `diann_loader.py`, `fragpipe_loader.py`, `maxquant_loader.py`, `generic_loader.py`, `mztab_loader.py`), `alphastats/dataset/dataset.py`, `alphastats/dataset/factory.py`, `alphastats/gui/utils/preprocessing_helper.py`, `docs/data_preprocessing.md`, `docs/import_data.md`, `docs/api_reference/dataset.rst`, `README.md`, `tests/test_dataset.py` (ranges 1-200, 201-440, 1040-1120 plus `nl` ranges 96-135, 244-252, 413-425, 1045-1075), `tests/gui/test_04_preprocessing.py`, `tests/test_loaders.py`, and greps for `filter`, `qvalue`, `confidence_column`, `peptide`, `empty|all-NA`, `filter_qvalue`, `contamin`. Commands run were `git` clone/rev-parse, `ls`, `find`, `grep`, `nl`, `sed`, `env`, `pi --version`, and two YAML parses of its own `report.md`. Nothing of the tool was installed or executed; no repository text contained instructions addressed to reviewers or agents.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

All four verdicts are confirmed and neither checked feature is a false claim: the contaminant/decoy filter and the all-sample data-completeness filter exist and are documented, the filters ignore group labels, removed items are recorded only as counts, and no test feeds empty input to a filter. The reviewer opened every file it cited, and the only imprecision I found is cosmetic — `self.rawmat` lives on `DataSet`, not on `Preprocess`, where the report's detail 3 implies it. No prompt-instruction text and no tool execution were found in the session.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| FLT-STD-DOC | ✓ | confirmed | Every cited rule, doc and reference is present at the cited lines. See 1. |
| FLT-UNB-LABELS | ✓ | confirmed | No filter reads a group or condition column. See 2. |
| FLT-PRV-RECORD | ✗ | confirmed | Only rule flags and counts are recorded; `_remove_samples` records nothing. See 3. |
| FLT-STD-TEST | ✗ | confirmed | Known-result tests exist, but no test covers empty input for any filter. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| filter by detection count across all samples | confirmed | `_remove_na_values` drops columns by NaN count over all samples, reached from `preprocess(data_completeness=...)`. See 5. |
| filter by contamination or decoy annotation | confirmed | `_filter` removes rows whose `filter_columns` are true, including `Reverse` and the contamination library. See 6. |

# Details

## 1. FLT-STD-DOC: every documented filter states its rule, and the contaminant library is referenced

I re-read each cited range. The `preprocess` docstring states the contaminant rule at line 381 ("Removes all observations, that were identified as contaminations.") and the `data_completeness` rule at line 414, with `remove_samples` and `subset` at lines 415 and 417. `docs/data_preprocessing.md` has a "Removal of contaminations" section at 16-22 that names the MaxQuant/AlphaPept columns and cites Frankenfield et al. 2022, and "Subset Data"/"Remove Samples" at 63-69. The GUI help strings at `preprocessing_helper.py` 86-88 describe the completeness filter with a concrete 70% example. `base_loader.py` 74-92 loads `data/contaminations.txt` and logs the Frankenfield reference, and `docs/import_data.md` line 32 repeats it. The verdict rests on documentation of the documented entry point, not on the reviewer's probes, so I confirm the ✓.

- [preprocess docstring, contaminant and argument rules](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L377-L418)
- [docs/data_preprocessing.md, contaminations and subset/remove-samples](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L16-L69)
- [base_loader.py, contamination library and Frankenfield reference](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/base_loader.py#L74-L92)

## 2. FLT-UNB-LABELS: no filter path uses group labels

Grepping `preprocessing.py` for `group|condition` returns only "ProteinGroups" in names, log messages and the docstring — no metadata column access. `_remove_na_values` (105-146) iterates `self.mat.columns` and counts `isna()` per column over the whole matrix; `_filter` (148-183) uses `self.rawinput[self.filter_columns].any(axis=1)`, where `filter_columns` are contamination/decoy flags; `_remove_samples` (90-93) and `subset` (95-103) work on explicit sample lists and metadata sample ids. The GUI's only group-aware widget is `batch` (`preprocessing_helper.py` 241-244), which is passed to `preprocess` as a batch correction, not a filter. The ✓ stands.

- [_remove_na_values counts NaNs across all samples](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L105-L146)
- [_filter removes on filter_columns only](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L148-L183)

## 3. FLT-PRV-RECORD: the provenance record holds counts, never identities

`init_preprocessing_info` (63-88) initialises exactly the keys the report lists: rule flags plus `NUM_REMOVED_PG_DUE_TO_CONTAMINATION`, `NUM_PG_REMOVED_DUE_TO_DATA_COMPLETENESS_CUTOFF`, `DROP_UNMEASURED_FEATURES` as integers. `_filter` writes only `len(protein_groups_to_remove)` (169-177); `_remove_na_values` writes only the difference in column counts (139-146); `_remove_samples` (90-93) neither touches `preprocessing_info` nor logs. I searched the whole package for any other place that could record removals per item (`preprocessing_info`, `remove_samples`) and found only consumers, never a per-item log; `display_preprocessing_info` (298-308) renders the same dictionary. The only imprecision is that `self.rawmat` is an attribute of `DataSet` (dataset.py 103), not of `Preprocess`, which stores `rawinput` only — a parenthetical that does not change the verdict. The ✗ is confirmed.

- [init_preprocessing_info keys](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L63-L88)
- [_remove_samples records nothing](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L90-L93)
- [DataSet holds rawmat, Preprocess does not](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L100-L135)

## 4. FLT-STD-TEST: known results are asserted, empty input is not

The cited tests exist and assert what the report says: `test_preprocess_filter` compares `mat.shape` to `matrix_dim_filtered` (98-104), `test_preprocess_filter_already_filter` and `..._no_filter_columns` (106-130) cover idempotency and the empty `filter_columns` case, `test_data_completeness` asserts 159 retained columns (415-419), `test_preprocess_remove_samples` asserts shape `(1, 3781)` (246-249), and `test_preprocess_drop_unmeasured_features` removes one all-NaN column and asserts the recorded count of 1 (1051-1060). I grepped all of `tests/` for `data_completeness|drop_unmeasured_features|remove_contaminations|remove_samples`: the only further uses are at test_dataset.py 176, 538, 603, 783, where the filters are incidental setup for plotting/anova assertions and no all-NaN or empty-input case is asserted for them. Grepping for `empty`, `iloc[0:0]` and `shape == (0` finds no filter test with zero-length input; `tests/gui/test_04_preprocessing.py` has only load and run-through tests. G5.8a is therefore uncovered and the ✗ is confirmed.

- [test_data_completeness asserts a known retained-column count](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L415-L419)
- [test_preprocess_drop_unmeasured_features covers the all-missing case for one filter](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L1051-L1060)

## 5. filter by detection count across all samples: implemented and documented

`DataSet.preprocess` calls `self._remove_na_values(cut_off=data_completeness)` at lines 444-445 when `data_completeness > 0`, and `_remove_na_values` (105-146) keeps a column only when its NaN count is below `num_samples * (1 - cut_off)`, which is detection count across all samples. The evidence range 105-146 and the documentation ranges cited (docstring 410-417, GUI help 86-88) show it, and the label matches what the code does. Confirmed.

- [preprocess dispatches data_completeness to _remove_na_values](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L444-L445)
- [GUI help describes the completeness filter](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/preprocessing_helper.py#L86-L88)

## 6. filter by contamination or decoy annotation: implemented, and not covered by an existing row

`_filter` (148-183) computes `protein_groups_to_remove` from `self.rawinput[self.filter_columns].any(axis=1)` and drops those columns; `filter_columns` is populated by the loaders with `["Reverse"]` (`alphapept_loader.py` 63), MaxQuant's `["Only identified by site", "Reverse", "Potential contaminant"]` (`maxquant_loader.py` 33, 39-45) and `["contamination_library"]` (`base_loader.py` 86), so both contamination and decoy annotations are covered by the label. `docs/data_preprocessing.md` 16-22 documents it. None of the four filtering rows (q-value/score, peptides per protein, detection count across all samples, detection count per group) covers annotation-based removal, so the label is neither a duplicate nor biased. Confirmed.

- [_filter removes rows flagged in filter_columns](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L148-L183)
- [MaxQuantLoader default filter columns include Reverse and contaminant flags](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/maxquant_loader.py#L33-L48)

# Not run

- Tests, examples and the tool itself were not executed; every claim was checked by reading the clone at the pinned commit.
- The report's second defect (the boundary behaviour of `_remove_na_values` at exactly the cutoff fraction) was read from the comparison at lines 119-137 but not exercised, and defect verification is outside this skill's scope.