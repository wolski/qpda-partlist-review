---
title: "msmu — Normalisation: adversary review"
author: "qpda adversary agent (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: msmu
  part: normalisation
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: NRM-STD-DOC
      outcome: "confirmed"
      reason: "No sample-normalisation method cites a primary reference; only the PTM adjustment cites Demeulemeester et al. (2024), and the README citation is the tool's own paper. See 1."
    - criterion: NRM-UNB-LABELS
      outcome: "confirmed"
      reason: "group_obs/group_var default to None, grouping is opt-in, and the docstring documents that a true global change between conditions is removed. See 2."
    - criterion: NRM-PRV-RAW
      outcome: "confirmed"
      reason: "normalise writes the normalised array back to the same .X or layer of the copy; only per-sample summary diagnostics are recorded, and provenance stores hashes, not values. See 3."
    - criterion: NRM-STD-TEST
      outcome: "disputed"
      reason: "median_center, total_sum and pairwise_median are correctness-tested with fixed seeds, but quantile has no test against known results (shape/NaN and sparse-vs-dense only), so the unqualified ✓ overstates the criterion. See 4."
  feature_checks:
    - label: choice among several normalisation methods
      outcome: "confirmed"
      reason: "mm.pp.normalise/normalize expose a required method= selecting among median, median_center, quantile, total_sum, pairwise_median, as documented. See 5."
    - label: median or mean centring
      outcome: "confirmed"
      reason: "Normalisation._median and _median_center exist at the cited lines and do median centring; median-only still satisfies the 'median or mean centring' row. See 6."
    - label: quantile normalisation
      outcome: "confirmed"
      reason: "normalise_quantile implements rank-based quantile alignment and is dispatched from Normalisation._quantile; documented in normalization.md. See 7."
    - label: total-intensity (constant-sum) normalisation
      outcome: "confirmed"
      reason: "normalise_total_sum rescales each sample to the median per-sample linear total; the label is neutral and no existing normalisation row covers it. See 8."
    - label: pairwise-median normalisation
      outcome: "confirmed"
      reason: "normalise_pairwise_median aligns samples on co-observed features; the label is neutral and no existing normalisation row covers it. See 9."
  not_run:
    - "Nothing was left unchecked; per the skill's rules no tool code or tests were executed, only read."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: msmu
> Part: normalisation
> Components, each to be cloned at the given version:
> - msmu: https://github.com/bertis-informatics/msmu at v0.4.5
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: msmu at fafd424cfe6f96e45f34524878d6983b5c4d4d82 (`git clone --depth 1 --branch v0.4.5 https://github.com/bertis-informatics/msmu src/msmu`; the annotated tag v0.4.5 points to this commit, verified with `git rev-parse HEAD`)
- Session read: the session shows the reviewer cloned the repo, then read (read-only) `msmu/_preprocessing/_normalise.py` (lines 1–560 and 618–630), `msmu/_preprocessing/_normalisation.py` (lines 1–420), `msmu/_preprocessing/__init__.py`, `msmu/__init__.py`, `docs/how-it-works/normalization.md`, `tests/test_preprocessing_normalise.py`, `tests/test_preprocessing_normalisation.py`, `tests/test_preprocessing_normalise_pairwise_median.py`, `tests/test_preprocessing_normalise_sparse.py`, `README.md`, `CHANGELOG.md`, `mkdocs.yml`, plus greps for normalisation terms, references and group/condition wording. No tool code, tests or scripts were installed or executed. Every evidence link cited in the report was opened in the session.
- Prompt check: passed — "passed: the session's first user message equals the rendered prompt"

# Headline

Three of the four verdicts are confirmed (NRM-STD-DOC ✗, NRM-UNB-LABELS ✓, NRM-PRV-RAW ✗); NRM-STD-TEST ✓ is disputed because the quantile method has no correctness test against known results, only shape/NaN and sparse-vs-dense equivalence tests, which contradicts the report's own detail section. All five feature checks (three found, two proposed new) are confirmed with no false claims. No tool code was executed by the reviewer and no instructions addressed to reviewers were found in the repository.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| NRM-STD-DOC | ✗ | confirmed | No sample-normalisation method cites a primary reference; only the PTM adjustment cites Demeulemeester et al. (2024). See 1. |
| NRM-UNB-LABELS | ✓ | confirmed | Grouping is opt-in (defaults None) and the consequence for the test is documented. See 2. |
| NRM-PRV-RAW | ✗ | confirmed | The target layer is overwritten in the returned copy; only summary diagnostics are kept. See 3. |
| NRM-STD-TEST | ✓ | disputed | quantile is not tested for correctness against known results; the ✓ overstates the criterion. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| choice among several normalisation methods | confirmed | `normalise`/`normalize` expose five methods via a required `method=` argument, as documented. See 5. |
| median or mean centring | confirmed | `_median`/`_median_center` exist at the cited lines and perform median centring. See 6. |
| quantile normalisation | confirmed | `normalise_quantile` implements rank-based quantile alignment, dispatched from `_quantile`. See 7. |
| total-intensity (constant-sum) normalisation | confirmed | `normalise_total_sum` exists and is documented; no existing row covers it. See 8. |
| pairwise-median normalisation | confirmed | `normalise_pairwise_median` exists and is documented; no existing row covers it. See 9. |

# Details

## 1. NRM-STD-DOC: no primary reference for the normalisation methods

I opened the `normalise` docstring (`msmu/_preprocessing/_normalise.py` L104–234, method list at L120–121, Notes at L137–157): it describes behaviour but has no References block. `docs/how-it-works/normalization.md` L17–30 describes the five methods in prose with no citation. A repo-wide grep for citations (`doi`, `et al`, `Bolstad`, years) finds the only published reference in the normalisation module at `_normalise.py` L622–628 (Demeulemeester et al. 2024), which belongs to `adjust_ptm_by_protein`, not to the sample-normalisation methods. The README (L55) cites the msmu tool paper itself (Choi et al. 2026), which is not a primary reference for median/quantile/total-sum/pairwise-median normalisation. G1.0 ("should list at least one primary reference from published academic literature") is therefore not met for the methods, and the report's ✗ stands.

- [`normalise` docstring, no references](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L104-L158)
- [documentation page, no citation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/normalization.md#L17-L30)
- [only published reference, for the PTM adjustment](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L622-L628)

## 2. NRM-UNB-LABELS: label-free by default, consequence documented

`normalise` declares `group_obs: str | None = None` and `group_var: str | None = None` (L109–110), so the default path uses no group label. Grouping is opt-in, and the docstring states for `median` and `pairwise_median` that "A true global change between conditions is removed" (L147), which is the documented consequence the criterion asks for. Missing `group_obs` values are rejected with a `ValueError` rather than silently processed (L189–193). The documentation page describes within-group normalisation via `group_obs`/`group_var` (L19, L26–27). The ✓ is supported.

- [`normalise` signature, group arguments default to None](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L104-L114)
- [pairwise_median Notes documenting the removed global change](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L141-L150)
- [missing group values rejected](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L189-L193)

## 3. NRM-PRV-RAW: unnormalised values are not kept in the returned container

`normalise` copies the MuData (L176), reads the selected `.X` or layer (L180–183), and writes the normalised array back to that same `.X` or layer in the copy (L227–230). `_record_normalisation` (L293–362) stores only per-sample summary statistics (`n_observed_features`, `shift_log2`, `location_before/after`) and pairwise matrices, not values. The `@log_provenance` decorator records execution provenance including content hashes in `adata.uns['_log']` (`msmu/_core/_provenance.py`), not the raw intensities. Notably, the `adjust_ptm_by_protein` docstring (L600–603) explicitly tells users to copy values into a layer to keep unadjusted ones, while `normalise` offers no such retention. The ✗ is supported.

- [read target, normalise, write back to the same layer](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L176-L234)
- [record holds summary diagnostics only](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L293-L362)

## 4. NRM-STD-TEST: quantile lacks a correctness test

Three methods are correctness-tested against known results with fixed seeds: `normalise_median_center` (centres per-sample medians to zero, `tests/test_preprocessing_normalisation.py` L13–17), `normalise_total_sum` (known linear totals and loading-shift removal, L33–48), and `pairwise_median` (recovers known zero-sum offsets to atol 1e-10 and equals the least-squares solution, `tests/test_preprocessing_normalise_pairwise_median.py` L34–40, L74–96). But `quantile` has no test against known results: `test_normalise_quantile_shape_and_nans` asserts only shape and NaN preservation (`test_preprocessing_normalisation.py` L26–30), the entry-point test `test_normalise_quantile_runs` asserts only shape (`test_preprocessing_normalise.py` L26–28), and the remaining quantile tests check sparse-vs-dense equivalence and re-sparsification (`test_preprocessing_normalise_sparse.py` L108–126, L156–161). The entry-point `median` test is likewise shape-only (L31–33). The report's own detail 4 concedes the quantile test checks "shape and NaN preservation". Since NRM-STD-TEST requires methods to be tested for correctness against known results, the unqualified ✓ does not hold; the verdict should reflect the quantile gap (and would be ✗ under a strict reading).

- [quantile test: shape and NaN only](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_normalisation.py#L26-L30)
- [entry-point quantile test: shape only](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_normalise.py#L26-L33)
- [pairwise_median correctness tests with fixed seeds](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_normalise_pairwise_median.py#L74-L96)

## 5. choice among several normalisation methods: confirmed

`mm.pp.normalise` and its alias `mm.pp.normalize` take a required `method` argument typed by `NormalisationMethod = Literal["median", "median_center", "quantile", "total_sum", "pairwise_median"]` (`_normalisation.py` L20–22), and the entry point spans `_normalise.py` L104–234 as cited. `docs/how-it-works/normalization.md` L17–30 lists all five methods and the code example marks `method` as required. This matches the existing part list row "choice among several normalisation methods".

- [`normalise` entry point](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L104-L234)
- [`NormalisationMethod` Literal](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L20-L22)

## 6. median or mean centring: confirmed

The cited range `_normalisation.py` L105–113 shows `Normalisation._median` (median-center then restore the global median) and `Normalisation._median_center` (pure `normalise_median_center`, L260–267), dispatched via `getattr(self, f"_{method}")` (L89). The implementation centres on the median only (no mean variant), but the row's scope ("centring on a sample median or mean") is satisfied by median centring, and the documentation (L19) lists `median_center`.

- [`_median` and `_median_center`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L105-L113)
- [`normalise_median_center`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L260-L267)

## 7. quantile normalisation: confirmed

`Normalisation._quantile` at `_normalisation.py` L93–94 dispatches to `normalise_quantile` (L196–257), which sorts each column, interpolates onto the mean ranked distribution and maps values back by rank — standard quantile normalisation, NaN-aware. Documented at `normalization.md` L19. The implementation exists and does what the label says.

- [`_quantile` dispatch](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L93-L94)
- [`normalise_quantile` implementation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L196-L257)

## 8. total-intensity (constant-sum) normalisation: confirmed as a new feature

The cited range `_normalisation.py` L394–414 is `normalise_total_sum`, which rescales each sample so its linear total (`2 ** arr` summed) equals the median of per-sample totals, returning a per-sample log2 shift; it is reachable as `normalise(method="total_sum")` via `_total_sum` (L115–116) and documented at `normalization.md` L19. The label is neutral, and none of the existing normalisation rows (choice among methods, median/mean centring, quantile, variance-stabilising, robust scaling) covers constant-sum rescaling, so it is not a duplicate.

- [`normalise_total_sum`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L394-L414)

## 9. pairwise-median normalisation: confirmed as a new feature

The cited range `_normalisation.py` L296–306 is `normalise_pairwise_median`, which aligns each sample by subtracting the mean of its pairwise median log2 differences over co-observed features (least-squares solution, shifts summing to zero); reachable as `normalise(method="pairwise_median")` via `_pairwise_median` (L96–103) and documented at `normalization.md` L19 and the `normalise` Notes. The label is neutral and no existing normalisation row covers pairwise alignment, so it is not a duplicate.

- [`normalise_pairwise_median`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L296-L306)

# Not run

- Nothing was left unchecked; per the skill's rules no tool code or tests were executed, only read.