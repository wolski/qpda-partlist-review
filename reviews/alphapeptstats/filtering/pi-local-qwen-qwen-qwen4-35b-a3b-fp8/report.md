---
title: "alphapeptstats — Filtering: AI-assisted part review"
author: "Wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: alphapeptstats
  part: filtering
  components:
    - name: alphapeptstats
      repository: https://github.com/MannLabs/alphapeptstats
      version: cfcaf9092a3b45b701d24519ac5be031032f5b06
      commit: cfcaf9092a3b45b701d24519ac5be031032f5b06
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: FLT-STD-DOC
      verdict: "✓"
      reason: "Each offered filter has a documented rule; the contamination filter cites Frankenfield et al. 2022. See 1."
    - criterion: FLT-UNB-LABELS
      verdict: "✓"
      reason: "No filter reads group labels; detection-count filtering pools all samples. See 2."
    - criterion: FLT-PRV-RECORD
      verdict: "✗"
      reason: "Removed counts and cutoffs are recorded in preprocessing_info, but the identities of removed features and samples are not recorded and cannot be recovered individually. See 3."
    - criterion: FLT-STD-TEST
      verdict: "✗"
      reason: "Filters are tested against known results and the all-missing-row edge case, but no filter is tested against empty input. See 4."
  features:
    - label: filter by q-value or score
      status: "unclear"
      implementation: "SpectronautLoader docstring documents filter_qvalue and qvalue_cutoff arguments; no such arguments or code exist"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L33-L34"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L33-L34"
      note: "The SpectronautLoader docstring claims filter_qvalue and qvalue_cutoff parameters that filter intensities via the EG.Qvalue column, but __init__ (L16-L24) has neither parameter and no code anywhere in the repository references EG.Qvalue or filter_qvalue. Documentation claims the feature but no implementing code was found."
    - label: filter by number of peptides per protein
      status: "not found"
    - label: filter by detection count across all samples
      status: "found"
      implementation: "DataSet.preprocess(data_completeness=...) via Preprocess._remove_na_values; DataSet.preprocess(drop_unmeasured_features=True)"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L105-L146"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/preprocessing_helper.py#L86-L89"
    - label: filter by detection count per group
      status: "not found"
  new_features:
    - label: "contaminant removal"
      implementation: "DataSet.preprocess(remove_contaminations=True) via Preprocess._filter"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L148-L183"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L16-L22"
    - label: "removal of samples by explicit list"
      implementation: "DataSet.preprocess(remove_samples=[...]) via Preprocess._remove_samples"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L90-L93"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L67-L69"
    - label: "subsetting samples to those present in metadata"
      implementation: "DataSet.preprocess(subset=True) via Preprocess.subset"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L95-L103"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L63-L65"
  defects:
    - summary: "SpectronautLoader docstring documents filter_qvalue and qvalue_cutoff arguments and EG.Qvalue-based filtering that do not exist in __init__ or anywhere in the code"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L33-L34"
    - summary: "Preprocess.preprocess docstring says log2_transform 'Default to True' while the signature default is False"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L366-L412"
  not_run:
    - "The tool and its tests were not installed or executed (per the skill's read-only rule); all evidence is source-traced."
    - "GUI behaviour was not exercised; the streamlit widgets in preprocessing_helper.py were read as documentation of the options, not run."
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

# Skill

qpda-review, from local plugin (skills directory of this review run).

# Method

- Components cloned: alphapeptstats at cfcaf9092a3b45b701d24519ac5be031032f5b06
- Commands run, verbatim, with their exit status:
  - `git init -q src/alphapeptstats && git -C src/alphapeptstats fetch -q --depth 1 https://github.com/MannLabs/alphapeptstats cfcaf9092a3b45b701d24519ac5be031032f5b06 && git -C src/alphapeptstats checkout -q --detach FETCH_HEAD && git -C src/alphapeptstats rev-parse HEAD` — exit 0
  - `ls`, `wc -l`, `grep -rn/-n`, `rg`, `nl -ba ... | sed -n ...` (read-only inspection of documentation, source and tests) — exit 0
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

alphapeptstats offers filtering inside `DataSet.preprocess`: contaminant removal, detection-count filtering across all samples (`data_completeness`, plus `drop_unmeasured_features`), sample removal by list, and subsetting to metadata samples. Filters are documented and tested against known results, and none of them uses group labels, but the documentation only records removal counts, not the identities of removed items, empty input is not tested, and a q-value filter is documented in a docstring yet absent from the code.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| FLT-STD-DOC | ✓ | Each offered filter has a documented rule; the contamination filter cites Frankenfield et al. 2022. See 1. |
| FLT-UNB-LABELS | ✓ | No filter reads group labels; detection-count filtering pools all samples. See 2. |
| FLT-PRV-RECORD | ✗ | Removed counts and cutoffs are recorded in `preprocessing_info`, but the identities of removed features and samples are not recorded and cannot be recovered individually. See 3. |
| FLT-STD-TEST | ✗ | Filters are tested against known results and the all-missing-row edge case, but no filter is tested against empty input. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| filter by q-value or score | unclear | The `SpectronautLoader` docstring documents `filter_qvalue`/`qvalue_cutoff` arguments, but neither the arguments nor any EG.Qvalue-handling code exists in the checkout; documentation claims the feature, code not found. |
| filter by number of peptides per protein | not found | |
| filter by detection count across all samples | found | [`DataSet.preprocess(data_completeness=...)`](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L105-L146) and [`drop_unmeasured_features`](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L461-L469), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/preprocessing_helper.py#L86-L89) |
| filter by detection count per group | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| contaminant removal | [`DataSet.preprocess(remove_contaminations=True)`](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L148-L183) |
| removal of samples by explicit list | [`DataSet.preprocess(remove_samples=[...])`](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L90-L93) |
| subsetting samples to those present in metadata | [`DataSet.preprocess(subset=True)`](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L95-L103) |

# Details

## 1. FLT-STD-DOC: filters documented with rule and reference

The filtering entry points live in `DataSet.preprocess` ([dataset.py L170-L197](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L170-L197)), which delegates to `Preprocess.preprocess` ([preprocessing.py L364-L478](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L364-L478)). Each offered filter carries a documented rule: contaminant removal is described in `docs/data_preprocessing.md` including which columns flag contaminants, and cites the contamination library of Frankenfield et al. 2022 as primary reference ([data_preprocessing.md L16-L22](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L16-L22)); sample removal and subsetting have their own documented sections ([data_preprocessing.md L63-L69](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L63-L69)); the `data_completeness` rule ("data completeness across all samples between 0-1") is documented in the `preprocess` docstring ([preprocessing.py L414](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L414)), in the GUI help text ("a protein has to be detected in at least 70% of the samples", [preprocessing_helper.py L86-L89](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/preprocessing_helper.py#L86-L89)) and on the widget label ([preprocessing_helper.py L215-L221](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/preprocessing_helper.py#L215-L221)); `drop_unmeasured_features` is documented by its GUI help text ([preprocessing_helper.py L102-L105](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/preprocessing_helper.py#L102-L105)). None of the offered filters implements a published method beyond the cited contamination library, so no further primary reference is required. The q-value filter is not an offered filter (see Features): it exists only as a docstring claim without code, which is recorded as a defect rather than a documentation gap of an implemented method.

- [docs/data_preprocessing.md](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L1-L22)
- [Preprocess.preprocess docstring](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L377-L418)
- [GUI help texts](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/preprocessing_helper.py#L69-L110)

## 2. FLT-UNB-LABELS: filters do not use group labels

I traced every filter body. `_remove_na_values` (detection-count filter) counts NaNs per protein across all samples pooled — `column.isna().sum()` against a limit derived from the total sample count ([preprocessing.py L105-L146](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L105-L146)) — with no group or condition argument. `_filter` (contaminant removal) uses only the loader-provided annotation columns (`filter_columns`) ([preprocessing.py L148-L183](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L148-L183)). `_remove_samples` takes a user-supplied list of sample names ([preprocessing.py L90-L93](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L90-L93)), `subset` matches samples against metadata sample names, not group labels ([preprocessing.py L95-L103](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L95-L103)), and `drop_unmeasured_features` keeps columns with any finite value ([preprocessing.py L461-L469](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L461-L469)). The `preprocess` signature (dataset.py L170-L181) has no condition/group parameter. No "detected in at least one group" style filter exists, so no label-dependent consequence for testing arises.

- [Preprocess._remove_na_values](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L105-L146)
- [DataSet.preprocess signature](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L170-L182)

## 3. FLT-PRV-RECORD: removals recorded only as counts, not recoverable per item

`Preprocess` maintains a `preprocessing_info` dictionary. On contaminant removal it records `NUM_REMOVED_PG_DUE_TO_CONTAMINATION` (a count) and the filter columns used ([preprocessing.py L169-L177](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L169-L177)); on detection-count filtering it records the number removed and the cutoff ([preprocessing.py L139-L146](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L139-L146)); `drop_unmeasured_features` records only a count ([preprocessing.py L461-L469](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L461-L469)). The lists of protein groups actually removed (`protein_groups_to_remove`) are computed locally and discarded; removed sample names are not recorded at all in `_remove_samples`. Nothing in the code stores which features or samples were removed, so an individual removal cannot be traced or recovered from the recorded information — only the full unfiltered matrix is retained (`rawmat`, restored by `reset_preprocessing`, [dataset.py L200-L209](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L200-L209)). The criterion requires every removed value, feature or sample to be recorded with the rule that removed it and recoverable; only counts are recorded.

- [Preprocess._filter](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L148-L183)
- [PreprocessStateKeys definitions](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L16-L40)

## 4. FLT-STD-TEST: known results and edge cases partly covered

The test suite exercises the filters against known results: contaminant removal asserts the resulting matrix shape and the log message, including the no-filter-columns and already-filtered edge cases ([test_dataset.py L98-L130](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L98-L130)); sample removal asserts the resulting shape ([test_dataset.py L246-L249](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L246-L249)); `data_completeness=0.7` asserts exactly 159 remaining protein groups ([test_dataset.py L415-L419](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L415-L419)); subsetting asserts 48 remaining samples ([test_dataset.py L490-L492](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L490-L492)); `drop_unmeasured_features` is tested on a matrix containing one completely empty (all-missing) protein group and asserts the count recorded ([test_dataset.py L1051-L1060](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L1051-L1060)), which covers the all-missing-rows edge case. However, no test passes an empty input (empty matrix or empty sample list) to any filter — the only empty-input test found is for the loaders (`test_check_loader_error_empty_df`, [test_dataset.py L52-L58](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L52-L58)) — and the docstring-claimed q-value filter has neither implementation nor test. The criterion asks for both edge cases, so the verdict is ✗ with the all-missing-row and known-result parts met.

- [tests/test_dataset.py filter tests](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L98-L130)
- [tests/test_dataset.py drop_unmeasured_features test](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L1051-L1075)

# Defects noticed

- The `SpectronautLoader` docstring documents `filter_qvalue` and `qvalue_cutoff` arguments and EG.Qvalue-based intensity filtering ([spectronaut_loader.py L33-L34](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L33-L34)), but `__init__` accepts neither parameter ([spectronaut_loader.py L16-L36](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L16-L36)) and no code in the repository references `EG.Qvalue` or `filter_qvalue`; the documentation claims behaviour the code does not implement.
- The `Preprocess.preprocess` docstring states `log2_transform ... Default to True` ([preprocessing.py L412](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L412)) while the signature default is `False` ([preprocessing.py L366](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L366)); the docstring `Args` also omits `drop_unmeasured_features` and `replace_zeroes` ([preprocessing.py L410-L417](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L410-L417)).

# Not run

- The tool and its tests were not installed or executed (per the skill's read-only rule); all findings are from reading documentation, source and test files.
- The streamlit GUI was not exercised; GUI option descriptions were read as in-repository documentation only.
- Only the single component named in the prompt (alphapeptstats) was reviewed; no other repositories were provided or checked.