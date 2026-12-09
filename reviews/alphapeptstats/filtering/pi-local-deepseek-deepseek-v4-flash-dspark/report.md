---
title: "alphapeptstats — Filtering: AI-assisted part review"
author: "AlphaPeptStats part reviewer (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-08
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
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: FLT-STD-DOC
      verdict: "✓"
      reason: "Each implemented filter is documented with its rule, and the contaminant filter cites a primary reference. See 1."
    - criterion: FLT-UNB-LABELS
      verdict: "✓"
      reason: "The implemented filters never use group labels; completeness is computed across all samples. See 2."
    - criterion: FLT-PRV-RECORD
      verdict: "✗"
      reason: "Only counts and rule flags are recorded; the identity of each removed feature or sample is not recorded, and remove_samples records nothing. See 3."
    - criterion: FLT-STD-TEST
      verdict: "✗"
      reason: "Correctness tests exist and all-missing columns are covered for one filter, but no filter test covers zero-length/empty input, and all-missing is not covered for the data-completeness filter. See 4."
  features:
    - label: filter by q-value or score
      status: unclear
      implementation: "SpectronautLoader (docstring documents filter_qvalue/qvalue_cutoff); MaxQuantLoader/FragPipeLoader set a confidence_column but never filter on it"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L25-L43"
      note: "The SpectronautLoader docstring documents filter_qvalue and qvalue_cutoff parameters, but these are absent from the __init__ signature (lines 17-24) and no code filters by q-value or score; the MaxQuantLoader and FragPipeLoader confidence_column (Q-value / Protein Probability) is set but never used to filter. Documentation claims the feature but no implementing code was found."
    - label: filter by number of peptides per protein
      status: not found
    - label: filter by detection count across all samples
      status: found
      implementation: "DataSet.preprocess(data_completeness=...) -> Preprocess._remove_na_values"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L105-L146"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L410-L417"
    - label: filter by detection count per group
      status: not found
  new_features:
    - label: filter by contamination or decoy annotation
      implementation: "DataSet.preprocess(remove_contaminations=True) -> Preprocess._filter"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L148-L183"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L16-L22"
  defects:
    - summary: "SpectronautLoader documents filter_qvalue and qvalue_cutoff parameters that do not exist in the signature and are never used, so the documented q-value filter is not implemented."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L25-L43"
    - summary: "The data-completeness filter keeps a protein only when its NaN count is strictly less than (1-cutoff)*n, so a protein detected in exactly the cutoff fraction of samples is dropped, contradicting the GUI description 'detected in at least 70% of the samples' at boundary cases."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L119-L137"
  not_run:
    - "The tool's code and tests were not executed (per the ground rules); all evidence is source-traced by reading source, documentation and test files."
    - "The runtime behaviour of the documented-but-unimplemented Spectronaut filter_qvalue parameter could not be verified beyond reading the signature and body (no code path uses it)."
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

qpda-review, from https://github.com/wolski/qpda-partlist-review at 848bab45d78a13a3666b37d430f29e22aad0cfcf.

# Method

- Components cloned: alphapeptstats at cfcaf9092a3b45b701d24519ac5be031032f5b06
- Commands run, verbatim, with their exit status
  - `git init -q src/alphapeptstats && git -C src/alphapeptstats fetch -q --depth 1 https://github.com/MannLabs/alphapeptstats cfcaf9092a3b45b701d24519ac5be031032f5b06 && git -C src/alphapeptstats checkout -q --detach FETCH_HEAD` → exit 0
  - `git -C src/alphapeptstats rev-parse HEAD` → exit 0, printed cfcaf9092a3b45b701d24519ac5be031032f5b06
  - read-only inspection (`ls`, `find`, `grep`, `nl -ba`, `sed -n`) of the clone → exit 0 throughout
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

The Filtering part of alphapeptstats is realised through `DataSet.preprocess()`, which removes contaminants/decoy entries, drops samples by an explicit list, subsets to metadata, and filters by data completeness across all samples. It does not offer per-group detection-count filtering or a peptide-count filter, and the q-value/score filter that the Spectronaut loader docstring describes is not implemented. Filters are well documented and avoid group labels, but removed items are only recorded as counts (not identities) and the filter tests do not cover empty input.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| FLT-STD-DOC | ✓ | Each implemented filter is documented with its rule, and the contaminant filter cites a primary reference. See 1. |
| FLT-UNB-LABELS | ✓ | The implemented filters never use group labels; completeness is computed across all samples. See 2. |
| FLT-PRV-RECORD | ✗ | Only counts and rule flags are recorded; the identity of each removed feature or sample is not recorded, and remove_samples records nothing. See 3. |
| FLT-STD-TEST | ✗ | Correctness tests exist and all-missing columns are covered for one filter, but no filter test covers zero-length/empty input, and all-missing is not covered for the data-completeness filter. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| filter by q-value or score | unclear | [SpectronautLoader](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L25-L43) documents filter_qvalue/qvalue_cutoff but they are not in the signature; MaxQuantLoader/FragPipeLoader set a confidence_column but never filter on it |
| filter by number of peptides per protein | not found | |
| filter by detection count across all samples | found | [Preprocess._remove_na_values](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L105-L146), via [DataSet.preprocess(data_completeness=...)](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L444-L445); [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/preprocessing_helper.py#L86-L88) |
| filter by detection count per group | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| filter by contamination or decoy annotation | [DataSet.preprocess(remove_contaminations=True) -> Preprocess._filter](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L148-L183) |

# Details

## 1. FLT-STD-DOC: filters are documented with rules and a reference where a published method is used

Each filter that alphapeptstats actually implements is described with its rule, and the contaminant filter gives a primary reference.

- The contaminant/decoy filter removes any row where a configured `filter_columns` entry is true; the rule is in the `preprocess` docstring ("Removes all observations, that were identified as contaminations.") and is described in the data-preprocessing page. The contaminant library is attributed to Frankenfield et al. 2022 in the loader and in the import documentation.
- The data-completeness filter (`data_completeness`) is documented as "data completeness across all samples between 0-1" in the `preprocess` docstring and as "protein has to be detected in at least 70% of the samples" in the GUI help.
- The remove-samples and subset operations are documented in the docstring and in the data-preprocessing page.

- [preprocess docstring: contaminant removal rule](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L377-L381)
- [preprocess docstring: data_completeness rule](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L410-L417)
- [data_preprocessing.md: Removal of contaminations](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L16-L22)
- [data_preprocessing.md: Subset Data / Remove Samples](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L65-L69)
- [GUI help: Filter data completeness](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/preprocessing_helper.py#L86-L88)
- [contaminant library reference (Frankenfield et al. 2022)](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/base_loader.py#L76-L92)
- [import_data.md: contaminant library reference](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L32)

## 2. FLT-UNB-LABELS: filters do not use group labels

The filtering steps operate on the matrix and on explicit sample lists, never on condition/group metadata columns. The data-completeness filter iterates over protein columns and counts missing values across all samples (rows), independent of any grouping.

- [Preprocess._remove_na_values: counts across all samples, no group column](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L105-L146)
- [Preprocess._filter: removes on filter_columns, no group column](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L148-L183)
- [Preprocess._remove_samples: explicit sample list](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L90-L93)

## 3. FLT-PRV-RECORD: removed items are recorded as counts, not identities

The `preprocessing_info` dictionary records the rule (e.g. `CONTAMINATION_COLUMNS`, `DATA_COMPLETENESS_CUTOFF`, `CONTAMINATIONS_REMOVED`, `MISSING_VALUES_REMOVED`) and the number removed (`NUM_REMOVED_PG_DUE_TO_CONTAMINATION`, `NUM_PG_REMOVED_DUE_TO_DATA_COMPLETENESS_CUTOFF`, `DROP_UNMEASURED_FEATURES`), but not the identities of the removed features or samples. `_remove_samples` drops rows and filters the metadata without recording anything in `preprocessing_info`. The raw input and raw matrix are retained (`self.rawinput`, `self.rawmat`) so removed items can be reconstructed by comparison, but they are not explicitly recorded per item and rule.

- [preprocessing_info keys and counts](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L63-L88)
- [_filter records only the count of removed groups](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L157-L177)
- [_remove_na_values records only the count](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L139-L146)
- [_remove_samples records nothing](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L90-L93)
- [drop_unmeasured_features records only the count](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L461-L469)

## 4. FLT-STD-TEST: correctness tested, edge cases only partly covered

Correctness tests exist: the data-completeness filter asserts a known number of retained columns, the contaminant filter asserts the filtered matrix dimensions (and idempotency and the no-filter-columns case), and the all-missing column case is exercised for the `drop_unmeasured_features` filter. However, no test passes empty/zero-length data to a filter function, and the all-missing case is not exercised for the data-completeness filter. This leaves G5.8a (zero-length data) uncovered and G5.8c (all-`NA`) only partially covered within this part.

- [test_data_completeness: known result (159 columns)](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L415-L419)
- [test_preprocess_filter: filtered matrix dimensions](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L98-L104)
- [test_preprocess_filter_already_filter / _no_filter_columns](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L107-L130)
- [test_preprocess_drop_unmeasured_features: all-missing column](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L1051-L1060)
- [test_preprocess_remove_samples](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L246-L249)

# Defects noticed

- The Spectronaut loader documents `filter_qvalue` and `qvalue_cutoff` parameters that are not present in the `__init__` signature and are never used by any code path, so the documented q-value filter is not implemented. [spectronaut_loader.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L25-L43) documents them, but the signature is at lines 17-24 and the body sets `confidence_column = None` and `filter_columns = []` only.
- The data-completeness filter keeps a protein only when its NaN count is strictly less than `(1-cutoff)*n`; at the exact boundary a protein detected in precisely the cutoff fraction of samples is dropped, which contradicts the GUI description "detected in at least 70% of the samples". [preprocessing.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L119-L137) vs [GUI help](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/preprocessing_helper.py#L86-L88).

# Not run

- The tool's code and tests were not executed (per the ground rules); all evidence is source-traced by reading source, documentation and test files.
- The runtime behaviour of the documented-but-unimplemented Spectronaut `filter_qvalue` parameter could not be verified beyond reading the signature and body, because no code path uses it.
