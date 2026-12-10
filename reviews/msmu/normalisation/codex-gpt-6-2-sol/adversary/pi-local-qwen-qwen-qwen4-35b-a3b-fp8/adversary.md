---
title: "msmu — Normalisation: adversary review"
author: "Unspecified (AI-assisted, pi 1.8.0 / Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: msmu
  part: normalisation
  reviewed_report:
    harness: "Codex (version unspecified)"
    model: GPT-6
  harness: "pi 1.8.0"
  model: Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: NRM-STD-DOC
      outcome: "confirmed"
      reason: "No primary reference exists for the five sample-alignment methods at the pinned commit; only the PTM adjustment cites one. See 1."
    - criterion: NRM-UNB-LABELS
      outcome: "confirmed"
      reason: "Grouping is opt-in via group_obs/batch_key and independent per-block fits are real, but no documentation addresses downstream contrasts across grouped samples. See 2."
    - criterion: NRM-PRV-RAW
      outcome: "confirmed"
      reason: "normalise overwrites the selected matrix in a copy with no automatic raw snapshot; the docs themselves state the layers are not created automatically. See 3."
    - criterion: NRM-STD-TEST
      outcome: "confirmed"
      reason: "Quantile tests assert only shape/NaNs/sparsity, never expected values, and the median smoke test checks shape only. See 4."
  feature_checks:
    - label: "choice among several normalisation methods"
      outcome: "confirmed"
      reason: "The Literal method list and Normalisation dispatch exist at the cited lines and the guide names all five methods. See 5."
    - label: "median or mean centring"
      outcome: "confirmed"
      reason: "method='median' and 'median_center' subtract the per-sample median at the cited lines. See 6."
    - label: "quantile normalisation"
      outcome: "confirmed"
      reason: "normalise_quantile implements rank-interpolation to a mean target distribution at the cited lines. See 7."
    - label: "variance-stabilising normalisation"
      outcome: "confirmed"
      reason: "log2_transform exists at the cited lines and the guide documents it as variance stabilisation. See 8."
    - label: "constant-sum normalisation"
      outcome: "confirmed"
      reason: "normalise_total_sum rescales to the median of linear per-sample totals; no existing part-list row covers it. See 9."
    - label: "pairwise median normalisation"
      outcome: "confirmed"
      reason: "normalise_pairwise_median and the shift estimator exist at the cited lines; no existing part-list row covers it. See 10."
    - label: "parent-protein adjustment of PTM intensities"
      outcome: "confirmed"
      reason: "adjust_ptm_by_protein with ratio/ridge estimators is exported and documented; no existing part-list row covers it. See 11."
  not_run:
    - "Runtime behaviour of msmu (tests, notebooks, H5MU round-trips) was not exercised, per the skill's rule against running the tool's code; all checks were source-level against the pinned clone."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: msmu
> Part: normalisation
> Components, each to be cloned at the given version:
> - msmu: https://github.com/bertis-informatics/msmu at v0.4.5
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: msmu at `fafd424cfe6f96e45f34524878d6983b5c4d4d82` (tag v0.4.5)
- Session read: the Codex session shows the reviewer cloned the repo, then read (via `nl -ba`, full files) `docs/how-it-works/normalization.md`, `msmu/_preprocessing/_normalisation.py`, `msmu/_preprocessing/_normalise.py`, `tests/test_preprocessing_normalisation.py`, `tests/test_preprocessing_normalise.py`, and the standards/partlist references; it also grepped `msmu/_data.py` (save_layer lines), `msmu/_preprocessing/__init__.py`, `docs/how-it-works/data.md` (matched lines 48 and 53 visible in rg output), the pairwise-median, sparse and PTM test files (assert/seed lines), `CHANGELOG.md`, tutorial notebooks (keyword hits only), and `harness.log`. No tool code was installed or executed; `git status --short` in the clone was clean. Nothing in the repository contained instructions addressed to the reviewer.
- Prompt check: passed — "passed: the session's first user message equals the rendered prompt"

# Headline

All four verdict checks are confirmed and all seven feature checks are confirmed; there are no false feature claims and no disputed verdicts. The report is accurate at the pinned commit, its evidence links were all opened or matched by the reviewer's own commands, and its one noticed defect (sparse pairwise-median early return omitting the promised diagnostic matrices) also matches the code.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| NRM-STD-DOC | ✗ | confirmed | No primary reference for the five sample-alignment methods anywhere in docs or docstrings; only the PTM adjustment cites Demeulemeester et al. See 1. |
| NRM-UNB-LABELS | ✗ | confirmed | Opt-in `group_obs`/`group_var` partition samples for independent fits; no doc mentions the consequence for downstream tests across those groups. See 2. |
| NRM-PRV-RAW | ✗ | confirmed | The function overwrites `.X`/layer in a copy without any automatic raw snapshot; retention needs explicit `save_layer`. See 3. |
| NRM-STD-TEST | ✗ | confirmed | Quantile tests assert shape/NaNs/sparsity only; the median smoke test checks shape only; value checks exist for median centring, total_sum and pairwise median. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| choice among several normalisation methods | confirmed | Five-method Literal list and dispatch at `_normalisation.py#L20`, `#L84-L116`; guide names all five. See 5. |
| median or mean centring | confirmed | `_median`/`_median_center` at `_normalisation.py#L105-L113` and kernel at `#L260-L267`. See 6. |
| quantile normalisation | confirmed | `normalise_quantile` at `_normalisation.py#L196-L257`. See 7. |
| variance-stabilising normalisation | confirmed | `log2_transform` at `_normalise.py#L18-L52`; guide documents variance stabilisation. See 8. |
| constant-sum normalisation (new) | confirmed | `normalise_total_sum` at `_normalisation.py#L394-L414`; not covered by any existing part-list row. See 9. |
| pairwise median normalisation (new) | confirmed | `normalise_pairwise_median`/`estimate_pairwise_median_shifts` at `_normalisation.py#L296-L322`; not covered by any existing row. See 10. |
| parent-protein adjustment of PTM intensities (new) | confirmed | `adjust_ptm_by_protein` (ratio/ridge) exported from `msmu.pp`, estimators at `_normalisation.py#L583-L637`; not covered by any existing row. See 11. |

# Details

## 1. NRM-STD-DOC: no primary references for the five alignment methods

I re-checked the documented design at the pinned commit. `docs/how-it-works/normalization.md` L17-L29 names median, median_center, quantile, total_sum and pairwise_median and states "All methods assume log2-transformed input", but gives no literature reference. The `normalise` docstring (`_normalise.py` L118-L158) explains the pairwise-median shared-feature assumption and the total-sum docstring (`_normalisation.py` L394-L408) explains the linear-scale total, but neither the median variants nor quantile carry an assumption statement or a primary reference. A repo-wide grep for citations found exactly one primary reference, Demeulemeester et al. 2024 (doi 10.1016/j.mcpro.2023.100708), attached to `adjust_ptm_by_protein` (`_normalise.py` L622-L628), not to any of the five alignment methods. The reviewer read both source files in full, so the ✗ verdict and its cited links stand. The report's own defect handling is unaffected.

- [Guide, method list and log2 assumption](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/normalization.md#L17-L29)
- [Pairwise-median assumptions in the docstring](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L141-L150)
- [The only primary reference, for PTM adjustment](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L622-L628)

## 2. NRM-UNB-LABELS: grouping consequences undocumented

The criterion allows either "does not use group labels" or "documents the consequence for the test". By default `normalise` uses no labels (`_normalise.py` L195-L196), but `group_obs` (and deprecated `batch_key`) partition samples and each block is normalised independently (`_partition_indices` L427-L432, `_normalise_by_groups` L515-L542), so a biological-condition column can define separate fits for groups later contrasted. The guide (L19) motivates grouping only with "sample batch or type"; the docstring's warning that "a true global change between conditions is removed" (L147-L148) concerns global alignment generally, not what per-group reference distributions imply for downstream tests. I found no text elsewhere in `docs/` addressing this. The reviewer read the full `normalise` docstring and the guide, so the ✗ verdict is supported, though it is a judgment on an ambiguous criterion that the report argues transparently.

- [group_obs contract and independent fits](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L124-L139)
- [Partition construction](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L427-L432)
- [Guide grouping guidance](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/normalization.md#L19-L27)

## 3. NRM-PRV-RAW: no automatic retention of unnormalised values

`normalise` copies the input (`_normalise.py` L176), selects `.X` or the named layer (L180-L183), and overwrites it in the copy (L227-L230). The recorded `uns["normalisation"]` summaries (L293-L334) store counts, shifts and locations, not cell-level intensities. The docs state the design explicitly: `data.md` L43 says normalise "update[s] `.X` or a selected existing layer; they do not create those layers automatically", and L45-L53 show the explicit `save_layer` workflow — which is exactly the "caller explicitly saves a separate layer" path in the report's reason. I also verified `save_layer` copies `.X` into a layer (`_data.py` L18-L44). The reviewer saw data.md lines 48 and 53 through an rg match, and `_data.py` lines 18/43 likewise, so the cited evidence was inspected. ✗ confirmed.

- [Copy, matrix selection and overwrite](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L174-L234)
- [Docs: layers are not created automatically; explicit save_layer](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L43-L53)
- [save_layer copies .X into a layer](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_data.py#L18-L44)

## 4. NRM-STD-TEST: quantile lacks expected-value tests

I read all four cited test files at the pinned commit. `test_normalise_quantile_shape_and_nans` (test_preprocessing_normalisation.py L26-L30) asserts only shape and NaN placement, and `test_normalise_quantile_runs` (test_preprocessing_normalise.py L26-L28) only shape; the sparse quantile test (test_preprocessing_normalise_sparse.py L156-L161) asserts sparsity and absent-cell count. No test asserts the quantile target distribution or transformed values. The `median` smoke test (test_preprocessing_normalise.py L31-L33) checks shape only. By contrast, median centring (L13-L17), total_sum (L33-L48), log2 (L7-L23) and pairwise median (seed default 0 at pairwise_median test L34-L40, offset recovery L74-L78, least-squares check L81-L96) do have value-based checks, and the grouped sparse/dense parity test (sparse L189-L209) compares paths within msmu. All cited ranges match; ✗ confirmed.

- [Quantile test: shape and NaNs only](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_normalisation.py#L26-L30)
- [Pairwise-median fixed seed and offset recovery](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_normalise_pairwise_median.py#L34-L96)
- [Sparse quantile assertions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_normalise_sparse.py#L156-L161)

## 5. choice among several normalisation methods

`NormalisationMethod = Literal["median", "median_center", "quantile", "total_sum", "pairwise_median"]` (`_normalisation.py` L20), the `Normalisation` class dispatching on method (L84-L116), and `normalise`/`normalize` exposing the method parameter (`_normalise.py` L104-L121, L393; exported in `_preprocessing/__init__.py`). The guide lists all five (L19, L25). Cited range L84-L116 shows exactly the class with the five method rescalers. Confirmed.

- [Normalisation class and method dispatch](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L84-L116)

## 6. median or mean centring

`_median` (subtract sample median, add block median) and `_median_center` at `_normalisation.py` L105-L113, kernel `normalise_median_center` at L260-L267. The part-list scope ("centring on a sample median or mean") is satisfied by the median variants; there is no separate mean-centring method, but `scale_data` mean-centres as part of z-scoring and the report does not claim otherwise. Confirmed.

- [Median and median-center rescalers](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L105-L113)

## 7. quantile normalisation

`normalise_quantile` (`_normalisation.py` L196-L257) sorts per column, interpolates ranks, and maps back to the mean ranked distribution — standard quantile normalisation, nan-aware. The cited range shows the whole function. Confirmed.

- [normalise_quantile implementation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L196-L257)

## 8. variance-stabilising normalisation

`log2_transform` (`_normalise.py` L18-L52) applies `np.log2` elementwise, sparse-aware; the guide (L5-L14) states it "helps stabilize variance". The cited range matches. Confirmed.

- [log2_transform](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L18-L52)

## 9. constant-sum normalisation (new feature)

`normalise_total_sum` (`_normalisation.py` L394-L414) rescales each sample by `log2(T) - log2(S_i)` with T the median of linear per-sample totals — constant-sum/total-intensity normalisation on log2 input. The guide documents it at L19 and L25. I compared with the part-list rows for this part (choice among methods; median/mean centring; quantile; variance-stabilising; robust scaling) and found no row covering total-intensity rescaling, and no matching row elsewhere in the part list (the "sum or top-N" row belongs to Summarisation and covers aggregation, not normalisation). Label is neutral. Confirmed.

- [normalise_total_sum](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L394-L414)

## 10. pairwise median normalisation (new feature)

`normalise_pairwise_median` and `estimate_pairwise_median_shifts` (`_normalisation.py` L296-L322) implement the median-of-pairwise-log2-differences alignment; the sparse path and recorded diagnostics exist; the docstring (`_normalise.py` L141-L150) and guide (L19, L25) describe it. No existing part-list row covers pairwise-median sample alignment (the summarisation "median polish" row is a different part and a different algorithm). Label is neutral. Confirmed.

- [Pairwise-median normalisation and shift estimator](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L296-L322)

## 11. parent-protein adjustment of PTM intensities (new feature)

`adjust_ptm_by_protein` is defined in `_normalise.py` (L571) and exported from `msmu.pp`; the ratio and ridge estimators sit at `_normalisation.py` L586-L637 (the cited range L583-L636 covers both). The guide section L32-L53 describes the slope-one ratio and ridge alternatives, and the code cites Demeulemeester et al. 2024. No part-list row covers PTM/site-level adjustment against parent proteins. Label is neutral. Confirmed.

- [Ratio and ridge estimators](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L583-L637)
- [PTM adjustment guide](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/normalization.md#L32-L53)

# Not run

- Runtime behaviour of msmu (test outcomes, notebook/example execution, H5MU round-trips) was not exercised, per the skill's rule against running the tool's code; every check above was source-level against the clone at `fafd424cfe6f96e45f34524878d6983b5c4d4d82`.
- The report's noticed defect (sparse pairwise-median early return at `_normalisation.py` L151-L152 leaving `block_diagnostics` unset while `_record_normalisation` L314-L317 conditionally records the pair matrices) was sanity-checked against the code and matches, but its runtime consequence was not exercised, for the same reason.