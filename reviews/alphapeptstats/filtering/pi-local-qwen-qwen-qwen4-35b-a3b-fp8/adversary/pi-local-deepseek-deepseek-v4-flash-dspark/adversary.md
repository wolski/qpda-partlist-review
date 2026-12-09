---
title: "alphapeptstats — Filtering: adversary review"
author: "Wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: alphapeptstats
  part: filtering
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: FLT-STD-DOC
      outcome: "confirmed"
      reason: "Each offered filter carries a documented rule and the contamination filter cites Frankenfield et al. 2022; every cited line was opened by the reviewer. See 1."
    - criterion: FLT-UNB-LABELS
      outcome: "confirmed"
      reason: "No filter reads group labels; group/condition references in the module belong to testing and plotting, not to the filtering entry points. See 2."
    - criterion: FLT-PRV-RECORD
      outcome: "confirmed"
      reason: "Removals are recorded only as counts and cutoffs; the identities of removed features/samples are computed locally and discarded, and _remove_samples records nothing. See 3."
    - criterion: FLT-STD-TEST
      outcome: "confirmed"
      reason: "Filters are tested against known results and the all-missing-row case, but no filter is exercised with empty input; the only empty-input test targets the loader check. See 4."
  feature_checks:
    - label: filter by detection count across all samples
      outcome: "confirmed"
      reason: "Preprocess._remove_na_values counts NaNs per protein across all samples and keeps those above the data_completeness cutoff; documented in the GUI help text. See 5."
    - label: contaminant removal
      outcome: "confirmed"
      reason: "Preprocess._filter removes protein groups flagged in filter_columns, documented in docs/data_preprocessing.md, and is not covered by any existing filtering row. See 6."
    - label: removal of samples by explicit list
      outcome: "confirmed"
      reason: "Preprocess._remove_samples drops the given sample names from matrix and metadata, documented in docs/data_preprocessing.md, and is not covered by an existing row. See 7."
    - label: subsetting samples to those present in metadata
      outcome: "confirmed"
      reason: "Preprocess.subset filters the matrix to samples present in metadata, documented in docs/data_preprocessing.md, and is not covered by an existing row. See 8."
  not_run:
    - "No tool code was installed, executed or its tests run; all verification is read-only inspection of the pinned checkout (git/grep/nl/sed)."
    - "The streamlit GUI was not exercised; preprocessing_helper.py was read as documentation of the options only."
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

- Components cloned: alphapeptstats at cfcaf9092a3b45b701d24519ac5be031032f5b06 (HEAD verified as cfcaf9092a3b45b701d24519ac5be031032f5b06)
- Session read: the reviewer opened `skills/qpda-review/SKILL.md`, `references/partlist.yaml`, `references/report-template.md`, then the repo files `docs/data_preprocessing.md`, `alphastats/dataset/preprocessing.py`, `alphastats/dataset/dataset.py`, `alphastats/loader/spectronaut_loader.py`, `alphastats/gui/utils/preprocessing_helper.py`, `tests/test_dataset.py`, and ran read-only `ls`/`wc`/`grep`/`rg`/`nl -ba ... | sed -n` plus the git clone command. It wrote `report.md`, then ran YAML-validation commands and edited one link (L17-L44 → L16-L40). Nothing of the tool was installed or executed.
- Prompt check: passed (from input/prompt_check.txt: "passed: the session's first user message equals the rendered prompt")

# Headline

All four verdicts (FLT-STD-DOC ✓, FLT-UNB-LABELS ✓, FLT-PRV-RECORD ✗, FLT-STD-TEST ✗) are confirmed against the pinned commit, and every cited evidence link was opened in the review session. The one found feature and all three proposed new features are confirmed as real, correctly implemented and correctly documented, with no false claims or duplicates. The two defects the report lists (SpectronautLoader docstring advertising nonexistent `filter_qvalue`/`qvalue_cutoff` parameters, and the `log2_transform` docstring/signature default mismatch) are both accurate.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| FLT-STD-DOC | ✓ | confirmed | Each offered filter has a documented rule; the contamination filter cites Frankenfield et al. 2022. See 1. |
| FLT-UNB-LABELS | ✓ | confirmed | No filter reads group labels; detection-count filtering pools all samples. See 2. |
| FLT-PRV-RECORD | ✗ | confirmed | Only counts and cutoffs are recorded; removed feature/sample identities are not stored. See 3. |
| FLT-STD-TEST | ✗ | confirmed | Known-result and all-missing tests exist, but no filter is tested on empty input. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| filter by detection count across all samples | confirmed | `_remove_na_values` (preprocessing.py L105-L146) counts NaNs per protein across all samples against a cutoff; documented in the GUI help text. See 5. |
| contaminant removal | confirmed | `_filter` (L148-L183) removes protein groups flagged in `filter_columns`; documented at docs/data_preprocessing.md L16-L22; no existing row covers it. See 6. |
| removal of samples by explicit list | confirmed | `_remove_samples` (L90-L93) drops the given sample names from matrix and metadata; documented at docs/data_preprocessing.md L67-L69; no existing row covers it. See 7. |
| subsetting samples to those present in metadata | confirmed | `subset` (L95-L103) filters the matrix to samples present in metadata; documented at docs/data_preprocessing.md L63-L65; no existing row covers it. See 8. |

# Details

## 1. FLT-STD-DOC: each offered filter is documented with a rule

I checked every filtering entry point for a documented rule and, where a published method is implemented, a primary reference. Contaminant removal is described in `docs/data_preprocessing.md` L16-L22 and cites the contamination library of Frankenfield et al. 2022; `remove_contaminations` is exposed through `DataSet.preprocess` and `Preprocess.preprocess`. The `data_completeness` rule is stated in the `preprocess` docstring (L414, "data completeness across all samples between 0-1") and in the GUI help text (preprocessing_helper.py L86-L89, "detected in at least 70% of the samples") and on the widget label (L215-L221). `drop_unmeasured_features` is documented by its GUI help text (L102-L105). Sample removal and subsetting each have dedicated doc sections (docs/data_preprocessing.md L63-L69). None of these implements a published statistical method beyond the cited contamination library, so no further primary reference is required. The q-value filter is not an implemented filter, so it does not create a documentation gap. The verdict ✓ holds.

- [docs/data_preprocessing.md](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L16-L22)
- [Preprocess.preprocess docstring](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L377-L418)

## 2. FLT-UNB-LABELS: no filter reads group labels

I traced each filter body at the pinned commit. `_remove_na_values` (L105-L146) counts `column.isna().sum()` per protein column against `limit = num_samples * (1 - cut_off)`, i.e. pooled across all samples, with no group or condition argument. `_filter` (L148-L183) uses only the loader-provided annotation columns (`filter_columns`). `_remove_samples` (L90-L93) drops a user-supplied list of sample names. `subset` (L95-L103) matches samples against metadata sample names, not group labels. `drop_unmeasured_features` (L461-L469) keeps columns with any finite value. `DataSet.preprocess` (dataset.py L170-L182) has no condition/group parameter. A repository-wide grep confirms group/condition usage only in testing and plotting methods (e.g. `tukey_test`, `plot_pca`, `volcano`), not in the filtering path. No "detected in at least one group" filter exists, so no label-dependent consequence arises. The verdict ✓ holds.

- [Preprocess._remove_na_values](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L105-L146)
- [DataSet.preprocess signature](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L170-L182)

## 3. FLT-PRV-RECORD: removals recorded only as counts, not per item

The `PreprocessingStateKeys` (L16-L40) define count/cutoff keys only: `NUM_REMOVED_PG_DUE_TO_CONTAMINATION`, `NUM_PG_REMOVED_DUE_TO_DATA_COMPLETENESS_CUTOFF`, `DATA_COMPLETENESS_CUTOFF`, `DROP_UNMEASURED_FEATURES`. `_filter` (L148-L183) computes `protein_groups_to_remove` locally and discards it, recording only the count and `CONTAMINATIONS_REMOVED`. `_remove_na_values` (L105-L146) builds `keep_list` locally and discards it, recording only the count and the cutoff. `_remove_samples` (L90-L93) records nothing at all about the removed samples. `drop_unmeasured_features` (L461-L469) records only a count. The full unfiltered matrix is retained in `self.rawmat` (dataset.py L103) and restored by `reset_preprocessing` (L200-L209), but no per-item removal is recorded with the rule that produced it. The criterion requires every removed value, feature or sample to be recorded and recoverable; only counts are recorded, so the verdict ✗ holds.

- [Preprocess._filter](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L148-L183)
- [PreprocessingStateKeys definitions](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L16-L40)

## 4. FLT-STD-TEST: known results and all-missing covered, empty input not

I checked the filter tests at the pinned commit: contaminant removal asserts matrix shape and log message, including the no-filter-columns and already-filtered cases (test_dataset.py L98-L130); sample removal asserts the resulting shape (L246-L249); `data_completeness=0.7` asserts exactly 159 protein groups (L415-L419); subsetting asserts 48 samples (L490-L492); `drop_unmeasured_features` is tested on a matrix with one all-missing protein group and asserts the recorded count (L1051-L1060), covering the all-missing-rows edge case. However, no filter test passes an empty input (empty matrix or empty sample list). The only empty-input test is `test_check_loader_error_empty_df` (L52-L58), which targets `_check_loader` on an empty `rawinput`, not a filter. A grep of the whole `tests/` tree (including `tests/gui/test_04_preprocessing.py`) finds no filter-level zero-length test. The criterion asks for both edge cases; the ✗ verdict holds.

- [tests/test_dataset.py filter tests](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L98-L130)
- [tests/test_dataset.py drop_unmeasured_features test](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L1051-L1060)

## 5. filter by detection count across all samples (found)

The row's implementation, `DataSet.preprocess(data_completeness=...)` via `Preprocess._remove_na_values`, exists at the pinned commit. `_remove_na_values` (L105-L146) iterates the matrix columns (protein groups), counts NaNs per column across all samples, and keeps columns whose NaN count is below `num_samples * (1 - cut_off)`, i.e. it filters by detection count across all samples. The documentation link (preprocessing_helper.py L86-L89) states the rule ("detected in at least 70% of the samples"), and the widget label (L215-L221) restates it. The label "filter by detection count across all samples" describes exactly what the code does. Confirmed.

- [Preprocess._remove_na_values](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L105-L146)
- [GUI help text](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/preprocessing_helper.py#L86-L89)

## 6. contaminant removal (new feature)

`_filter` (L148-L183) exists and removes the protein groups flagged as contaminations in the loader-provided `filter_columns`, dropping them from `self.mat` and updating `preprocessing_info`. `docs/data_preprocessing.md` L16-L22 describes the rule and cites Frankenfield et al. 2022. The label "contaminant removal" is neutral and descriptive. None of the four existing filtering rows (q-value/score, peptides per protein, detection count across all samples, detection count per group) covers contaminant removal, so it is not a duplicate. Confirmed.

- [Preprocess._filter](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L148-L183)
- [docs/data_preprocessing.md](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L16-L22)

## 7. removal of samples by explicit list (new feature)

`_remove_samples` (L90-L93) exists and drops the given sample names from both `self.mat` and `self.metadata`. `docs/data_preprocessing.md` L67-L69 documents it ("give a list of sample names `DataSet.preprocess(remove_samples=[...])`"). The label "removal of samples by explicit list" is neutral and descriptive. No existing filtering row covers sample removal by list. Confirmed.

- [Preprocess._remove_samples](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L90-L93)
- [docs/data_preprocessing.md](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L67-L69)

## 8. subsetting samples to those present in metadata (new feature)

`subset` (L95-L103) exists and returns the matrix restricted to the sample names present in the metadata (`mat[mat.index.isin(metadata[Cols.SAMPLE])]`), updating `NUM_SAMPLES`. `docs/data_preprocessing.md` L63-L65 documents it ("filtered based on the samples present in the metadata using `DataSet.preprocess(subset=True)`"). The label "subsetting samples to those present in metadata" is neutral and descriptive. No existing filtering row covers this. Confirmed.

- [Preprocess.subset](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L95-L103)
- [docs/data_preprocessing.md](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L63-L65)

## 9. Report's defects (spot-checked, not adjudicated)

The two listed defects are accurate at the pinned commit: (a) the `SpectronautLoader` docstring (L33-L34) documents `filter_qvalue`/`qvalue_cutoff` and `EG.Qvalue`-based filtering, but `__init__` (L16-L36) accepts neither parameter and a repository-wide grep finds no `EG.Qvalue`/`filter_qvalue`/`qvalue_cutoff` code in the loader; (b) `Preprocess.preprocess` states `log2_transform ... Default to True` (L412) while the signature default is `False` (L366), and the `Args` list omits `drop_unmeasured_features` and `replace_zeroes` (L410-L417). These are consistent with the reviewer's "unclear" status for the q-value/score feature (a documentation claim without implementing code), which is a defect rather than a found feature.

- [SpectronautLoader docstring](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L33-L34)

# Not run

- No tool code was installed, executed, or its tests run; all verification is read-only inspection of the pinned checkout (git/grep/rg/nl/sed).
- The streamlit GUI was not exercised; `preprocessing_helper.py` was read as documentation of the options only.
- Only the single named component (alphapeptstats at cfcaf9092a3b45b701d24519ac5be031032f5b06) was cloned and inspected; no other repositories were checked.
- The two features marked "not found" (filter by number of peptides per protein, filter by detection count per group) and the one marked "unclear" (filter by q-value or score) were not checked, per the skill's instruction to check only "found" features and new features.
