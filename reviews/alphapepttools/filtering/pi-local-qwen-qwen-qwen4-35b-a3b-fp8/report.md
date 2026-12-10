---
title: "alphapepttools — filtering: AI-assisted part review"
author: "wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: alphapepttools
  part: filtering
  components:
    - name: alphapepttools
      repository: https://github.com/MannLabs/alphapepttools
      version: v0.5.1
      commit: a72c02b051954b2bc63b8b3abf89d58c2fad7445
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: FLT-STD-DOC
      verdict: "✓"
      reason: "Both filter functions carry detailed rule documentation in docstrings, are listed in the API reference and are used in the in-repo tutorials; neither implements a single published method, so no primary reference is required. See 1."
    - criterion: FLT-UNB-LABELS
      verdict: "✗"
      reason: "Group-wise completeness filtering uses group labels; the docstring documents the selection semantics but nothing in the repository documents the consequence for downstream tests or provides an accounting mechanism (e.g. independent filtering). See 2."
    - criterion: FLT-PRV-RECORD
      verdict: "✗"
      reason: "The 'flag' action records only a boolean pass/fail column, 'drop' removes features without any record in the output object, and no filter records the rule that removed a feature or sample or makes removals recoverable. See 3."
    - criterion: FLT-STD-TEST
      verdict: "✗"
      reason: "Correctness against known expected results is tested exhaustively (G5.4 met), but the named edge cases are not: no test feeds zero-length input or all-missing columns to filter_data_completeness, whose validation code for those cases is never exercised (G5.8a, G5.8c unmet). See 4."
  features:
    - label: "filter by q-value or score"
      status: "found"
      implementation: "io.AnnDataFactory / io.read_psm_table: DIA-NN imports default to filter_first_search_fdr=True and filter_second_search_fdr=True (q-value filtering executed by the alphabase PSM reader)"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L209-L220"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_01_basic_workflow.ipynb#L58"
    - label: "filter by number of peptides per protein"
      status: "not found"
    - label: "filter by detection count across all samples"
      status: "found"
      implementation: "pp.filter_data_completeness (max_missing_fraction / max_missing_count threshold across all samples, action 'flag' or 'drop')"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1048-L1058"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1059-L1072"
    - label: "filter by detection count per group"
      status: "found"
      implementation: "pp.filter_data_completeness with group_column, groups and keep_strategy ('all'/'any') for group-wise missingness thresholds"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1197-L1215"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1065-L1072"
  new_features:
    - label: "filter samples or features by metadata values"
      implementation: "pp.filter_by_metadata (filter dict on obs/var columns, and/or logic, keep/drop action)"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L367-L447"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L13"
    - label: "drop samples from singleton batches"
      implementation: "pp.drop_singleton_batches"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L64-L118"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L25"
  defects:
    - summary: "drop_singleton_batches logs its singleton-batch messages under the wrong function name ('coerce_nans_to_batch:'), a copy-paste from the neighbouring helper"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L110-L118"
    - summary: "tutorial_01 stores a filter_data_completeness log output ('... >0.25 missing in any group') whose wording does not match the current code's log message and whose cell comment says 'across all samples'; the stored output is stale"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_01_basic_workflow.ipynb#L867"
  not_run:
    - "The q-value threshold logic itself lives in the alphabase PSM reader (external dependency); alphabase was not cloned or inspected, only alphapepttools' configuration of it."
    - "Nothing was installed or executed; all verdicts rest on reading source, tests and documentation."
    - "The rendered documentation website (outside the repository) was not checked; only in-repository docs were considered."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: alphapepttools
> Part: filtering
> Components, each to be cloned at the given version:
> - alphapepttools: https://github.com/MannLabs/alphapepttools at v0.5.1
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from https://github.com/wolski/qpda-partlist-review.git at 912e504db7a59dfd339b80b940f5d85af7d351ca.

# Method

- Components cloned: alphapepttools at a72c02b051954b2bc63b8b3abf89d58c2fad7445 (tag v0.5.1)
- Commands run, verbatim, with their exit status:
  - `git clone --depth 1 --branch v0.5.1 https://github.com/MannLabs/alphapepttools src/alphapepttools` (exit 0)
  - `git -C src/alphapepttools rev-parse HEAD` (exit 0)
  - `ls`, `find`, `wc -l` on the cloned tree (exit 0)
  - `rg -l -i "filter" ...` and `grep -rn` over `src/`, `tests/`, `docs/`, `README.md`, `CHANGELOG.md` for `filter`, `q_value`, `score`, `peptide`, `independent filtering`, `bias`, `_validate`, `duplicat` (exit 0)
  - `nl -ba` / `sed -n` line-numbered reads of `src/alphapepttools/pp/data.py`, `src/alphapepttools/pp/batch_correction.py`, `src/alphapepttools/io/anndata_factory.py`, `src/alphapepttools/io/psm_reader.py`, `src/alphapepttools/tl/diff_exp/ebayes.py`, `tests/pp/test_data.py`, `tests/pp/test_batch_correction.py`, `tests/io/test_anndata_factory.py`, `docs/api.md`, `docs/tutorials.md`, `docs/notebooks/tutorials/tutorial_01_basic_workflow.ipynb`, `docs/notebooks/supplementary/supplementary_01_filtering_demo.ipynb` (exit 0)
  - `python3 -c` to list notebook cells (read-only inspection of the JSON notebooks; no tool code imported or executed) (exit 0)
  - `pi --version`, `date +%F`, `env | grep ^PI_`, `git -C <skill dir> rev-parse HEAD`, `git -C <skill dir> remote get-url origin` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

alphapepttools offers filtering through two documented `pp` functions — `filter_data_completeness` (missingness-based detection-count filters, globally or per group) and `filter_by_metadata` (generic metadata filtering) — plus default q-value filtering on DIA-NN import delegated to alphabase. Documentation and correctness tests for the filters are thorough, but removed features are not recorded with their rule or recoverable, group-aware filtering does not discuss its consequences for downstream testing, and the named edge cases (empty input, all-missing columns) are untested. Verdicts: one ✓, three ✗.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| FLT-STD-DOC | ✓ | Both filters document their rules in detail; no published-method reference required. See 1. |
| FLT-UNB-LABELS | ✗ | Group-label filtering is offered but its consequence for tests is nowhere documented and not accounted for. See 2. |
| FLT-PRV-RECORD | ✗ | No filter records removals with their rule in a recoverable way; only a boolean flag column or a log line. See 3. |
| FLT-STD-TEST | ✗ | Known results tested exhaustively; empty-input and all-missing-column edge cases untested. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| filter by q-value or score | found | [io.AnnDataFactory / io.read_psm_table (DIA-NN default FDR filters)](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L209-L220), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_01_basic_workflow.ipynb#L58) |
| filter by number of peptides per protein | not found | |
| filter by detection count across all samples | found | [pp.filter_data_completeness](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1048-L1058), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1059-L1072) |
| filter by detection count per group | found | [pp.filter_data_completeness (group_column, groups, keep_strategy)](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1197-L1215), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1065-L1072) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| filter samples or features by metadata values | [pp.filter_by_metadata](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L367-L447) |
| drop samples from singleton batches | [pp.drop_singleton_batches](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L64-L118) |

# Details

## 1. FLT-STD-DOC: filters documented with their rules

The part is offered by two exported preprocessing functions, both listed in the API reference ([docs/api.md L12-L14](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L12-L14)) and both exercised in in-repository tutorials.

`filter_by_metadata` documents its rule completely in its docstring: the filter-dict value semantics (exact match for strings/numbers, membership for lists, inclusive-lower/exclusive-upper numeric ranges with open ends via `None`), the `and`/`or` combination logic, and the `keep`/`drop` action ([pp/data.py L374-L402](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L374-L402)). `filter_data_completeness` documents that exactly one of `max_missing_fraction`/`max_missing_count` must be given, that features with *strictly more* missing values than the threshold are filtered out, the group-wise evaluation semantics including the group-size caveat for absolute counts, and the `flag`/`drop` actions ([pp/data.py L1059-L1072](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1059-L1072)), with worked examples for global and group-wise modes ([pp/data.py L1130-L1178](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1130-L1178)). The tutorial demonstrates the completeness filter with an explanatory comment ("proteins with no more than 25 % missing values across all samples", [tutorial_01 L892-L899](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_01_basic_workflow.ipynb#L892-L899)) and the metadata filter ([tutorial_01 L808](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_01_basic_workflow.ipynb#L808)), and a dedicated supplementary notebook covers `filter_by_metadata` ([supplementary_01 L7-L8](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/supplementary/supplementary_01_filtering_demo.ipynb#L7-L8)).

Neither filter implements a single published method (missingness-based and metadata-based filtering are generic techniques), so the primary-reference clause of the criterion and of G1.0 does not bite. The statistical terminology involved — missing fraction vs. absolute count, strict vs. non-strict thresholds, group-wise combination — is explicitly defined (G1.3). The q-value import filter is described in the tutorial ("false-discovery-control for first and second search passes must be applied. `alphapepttools` handles this filtering with its AnnData factory class, based on `alphabase`", [tutorial_01 L58](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_01_basic_workflow.ipynb#L58)) and the rule (Q value, Library Q value, Global Q value under MBR) in the code comment ([anndata_factory.py L212-L219](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L212-L219)).

- [filter_by_metadata docstring](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L374-L402)
- [filter_data_completeness docstring](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1059-L1072)
- [API reference listing](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L12-L14)
- [Tutorial usage of filter_data_completeness](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_01_basic_workflow.ipynb#L892-L899)

## 2. FLT-UNB-LABELS: group labels in filtering

The global mode of `filter_data_completeness` (`group_column=None`) does not use group labels: the keep mask is the per-feature missing count/fraction over all samples ([pp/data.py L1195-L1196](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1195-L1196)). But the tool also offers group-aware filtering — `group_column` reads sample group labels from `adata.obs` and the threshold is evaluated within each group, combined by `keep_strategy` ([pp/data.py L1197-L1215](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1197-L1215)). `filter_by_metadata` can likewise filter on any metadata column, including group columns, at the user's direction.

Where group labels are used, the criterion requires the tool to document the consequence for the test and account for it. The docstring documents the *selection* semantics well — e.g. that `keep_strategy="all"` removes a feature that is missing in every sample of any one condition, and that `"any"` retains condition-specific features ([pp/data.py L1163-L1178](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1163-L1178)) — but says nothing about the consequence for downstream statistical testing (p-value or FDR distortion from group-dependent feature selection). A search of `pp/data.py`, `docs/api.md` and `docs/tutorials.md` for "independent filtering" or "bias" finds nothing, and no accounting mechanism (e.g. independent filtering, or restricting the filter to a mode that leaves the tested feature set unchanged) is documented. The differential-expression docstrings only state that pre-filtering is the caller's responsibility ([ebayes.py L655-L659](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L655-L659)) without discussing the testing consequence. The criterion's second branch is therefore not met.

- [filter_data_completeness signature with group_column](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1048-L1058)
- [Group-wise mask computation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1197-L1215)
- [keep_strategy documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1163-L1178)

## 3. FLT-PRV-RECORD: recording and recovering removals

No filter in the part records removed features or samples together with the rule that removed them in a recoverable form:

- `filter_data_completeness` with `action="drop"` subsets the AnnData object and returns it; the removed features exist nowhere in the output — only a log line reports how many were dropped ([pp/data.py L1217-L1228](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1217-L1228)). With `action="flag"` a boolean column (`passed_threshold_missing_values` by default) is written to `adata.var`, which records *which* features failed but not the rule (threshold, mode, groups) that produced the decision, and the column name is user-configurable ([pp/data.py L1055-L1056](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1055-L1056), [pp/data.py L1220-L1221](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1220-L1221)).
- `filter_by_metadata` returns a masked subset with no record of what was removed or why ([pp/data.py L440-L447](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L440-L447)).
- `drop_singleton_batches` logs the dropped samples to the log only; the returned object contains no record ([batch_correction.py L110-L118](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L110-L118)).

The flag mode is a genuine step towards provenance (the decision is retained in the object and the input is untouched — asserted by the tests at [tests/pp/test_data.py L1242-L1249](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_data.py#L1242-L1249)), but the criterion requires every removal to be recorded with its rule and recoverable, which no entry point provides.

- [flag/drop handling and logging](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1217-L1228)
- [drop_singleton_batches logging only](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L110-L118)

## 4. FLT-STD-TEST: tests against known results and edge cases

Correctness testing (G5.4) is strong. `filter_by_metadata` has a parametrised suite of ~40 cases with hard-coded expected indices covering keep/drop on both axes, and/or logic, string/list/tuple conditions, open ranges, empty filter dicts, NA handling in filtered columns, and empty-result cases ([tests/pp/test_data.py L463-L746](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_data.py#L463-L746)). `filter_data_completeness` has a fixture with a graded missingness pattern ([tests/pp/test_data.py L907-L938](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_data.py#L907-L938)) and ~35 parametrised cases with expected surviving columns covering threshold boundary semantics (strict `>`), flag vs. drop, global/group/count/fraction modes, `keep_strategy` "all" vs "any", plus assertions that the input object is unmodified ([tests/pp/test_data.py L940-L1249](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_data.py#L940-L1249)); invalid-threshold and unknown-argument errors are each tested ([tests/pp/test_data.py L1252-L1292](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_data.py#L1252-L1292)), as is the empty-group edge for unused categorical levels ([tests/pp/test_data.py L1314-L1332](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_data.py#L1314-L1332)).

The criterion's named edge cases are not met, however. G5.8a (zero-length data): `filter_data_completeness` validates against an object with no features, non-numeric `X`, duplicated obs indices or a non-AnnData input ([pp/data.py L921-L971](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L921-L971)), but no test in `tests/pp/test_data.py` exercises any of those validation branches (a search for "no features"/"must be numeric"/`_validate` in the test file returns nothing). G5.8c (all-NA fields/columns): the completeness fixture's worst column is 4-of-5 missing, not fully missing, and no test passes an all-NA column through either filter; `filter_by_metadata` tests NA values in *filter* columns but not all-NA data columns. Since the criterion demands both known-result testing and these edge cases, and only the former is delivered, the verdict is ✗.

- [Parametrised correctness tests for filter_data_completeness](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_data.py#L940-L1249)
- [Validation code with no corresponding tests](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L921-L971)
- [Error-path tests that do exist](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_data.py#L1252-L1292)

# Defects noticed

- `drop_singleton_batches` logs its singleton-batch messages with the prefix `coerce_nans_to_batch:`, copied from the neighbouring helper; the messages describe dropping singleton batches ([batch_correction.py L110-L118](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L110-L118)).
- `tutorial_01_basic_workflow.ipynb` stores a log output `pp.filter_data_completeness(): drop 533 / 2162 features with >0.25 missing in any group.` ([L867](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_01_basic_workflow.ipynb#L867)) whose wording matches neither the current code's log message (`"... {action} n / N features with >{threshold}."`, [pp/data.py L1223-L1227](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1223-L1227)) nor the cell's own comment ("across all samples", [L893](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_01_basic_workflow.ipynb#L893)); the stored output is stale relative to the code at this commit.

# Not run

- The q-value threshold logic itself lives in the alphabase PSM reader (external dependency, configured via `filter_first_search_fdr`/`filter_second_search_fdr`); alphabase was not cloned or inspected, so only alphapepttools' configuration and documentation of the filter were assessed.
- Nothing was installed or executed; tests were read, not run (per the skill's ground rules).
- The rendered documentation website (built outside the repository) was not checked; only in-repository documentation counted as evidence.