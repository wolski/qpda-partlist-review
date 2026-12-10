---
title: "alphapepttools — Normalisation: adversary review"
author: "automated adversary reviewer (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: "2026-12-09"
qpda:
  schema: 1
  kind: adversary
  tool: alphapepttools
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
      reason: "IRS cites Plubell 2017 with documented assumptions; normalize documents both strategies, with the disclosed caveat that its docstring has no method-specific citation. See 1."
    - criterion: NRM-UNB-LABELS
      outcome: "confirmed"
      reason: "Both functions take group_column, and an independent search of docs and README finds no statement of the consequence for the downstream test. See 2."
    - criterion: NRM-PRV-RAW
      outcome: "confirmed"
      reason: "Layer/inplace semantics in code, docstring and tests keep unnormalised values; the tutorial stores raw and log2 layers. See 3."
    - criterion: NRM-STD-TEST
      outcome: "confirmed"
      reason: "test_norm.py asserts against hard-coded expected arrays for both strategies and both IRS modes; methods are deterministic. See 4."
  feature_checks:
    - label: choice among several normalisation methods
      outcome: "confirmed"
      reason: "normalize (two strategies) and irs exist at the pinned commit and are listed in docs/api.md. See 5."
    - label: median or mean centring
      outcome: "confirmed"
      reason: "total_mean/total_median normalisation scales sample totals to the mean/median of totals; scale_and_center(center=True) adds feature-wise centring. See 6."
    - label: robust scaling (e.g. z-score with robust estimators)
      outcome: "confirmed"
      reason: "scale_and_center(scaler=\"robust\") uses RobustScaler with median and IQR; \"standard\" is mean/std z-score. See 7."
  not_run:
    - "The two \"not found\" feature rows (quantile normalisation, variance-stabilising normalisation) are not checked, per the skill; my own greps found no such method in src/, consistent with the report."
    - "Runtime behaviour was not verified (the tool was never installed or executed by either session); all checks are source-traced at the pinned commit."
    - "The report's claim that the TMT tutorial 'keeps a raw/log2 baseline' was verified at tutorial_05_tmt-data.ipynb lines 250-252 and 443-450; the review session opened lines 415-455 but not 250-252, so that specific creation site was checked only by me."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: alphapepttools
> Part: normalisation
> Components, each to be cloned at the given version:
> - alphapepttools: https://github.com/MannLabs/alphapepttools at v0.5.1
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: alphapepttools at a72c02b051954b2bc63b8b3abf89d58c2fad7445 (tag v0.5.1, matching the report's pinned commit)
- Session read: the reviewed session (pi JSONL, 129 lines) shows the reviewer cloned the repo (`git clone --depth 1 --branch v0.5.1`, `rev-parse HEAD`, `status --short`), then read-only inspection only: read of the skill files (SKILL.md, partlist.md, report-template.md, standards/general.md), and of `pp/norm.py` (full), `pp/__init__.py`, `__init__.py`, `pp/data.py`, `pp/transform.py`, `_decorator.py`, `_utils.py`, `pp/_utils.py`, `docs/api.md`, `README.md`, `CHANGELOG.md`, `docs/references.bib`, `tests/pp/test_norm.py` (full, plus nl ranges 1-120, 193-300, 300-360), `tests/pp/test_data.py` (nl 749-860 and a grep of all `def test` lines), and ranges of `tutorial_05_tmt-data.ipynb` (8-100, 415-455, 602-630), plus greps over docs/notebooks/README for normalisation, references, group-wise use and test-consequence wording, and greps for quantile / variance-stabilising terms. No installation and no execution of the tool or its tests; the only non-git commands are `nl`/`sed`/`grep`/`find`/`ls`/`wc`/`cat`, `pi --version`, and YAML-validation one-liners run against the reviewer's own report.md.
- Prompt check: "passed: the session's first user message equals the rendered prompt" (input/prompt_check.txt)

# Headline

All four verdicts are confirmed and all three found features are confirmed; there are no false feature claims and no disputes. The report is source-traced and honest: the one place where a criterion is arguably only partly met (NRM-STD-DOC for `normalize`, which has no method-specific primary reference in its own docstring) is explicitly disclosed in the report's Details with a reasoned justification, and the evidence at the pinned commit supports the verdict as reasoned. The reviewed session never installed or executed the tool, and every cited evidence link was opened by the session (one supplementary notebook range, tutorial lines 250-252 creating the `raw`/`log2` layers, was not opened by the reviewer but was verified here).

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| NRM-STD-DOC | ✓ | confirmed | IRS documents method, assumptions and cites Plubell 2017; normalize documents both strategies and the tutorial cites Huang 2020; the missing method-specific citation for normalize is disclosed in the report. See 1. |
| NRM-UNB-LABELS | ✗ | confirmed | `group_column` enters both `normalize` and `irs`; my independent grep over docs/ and README for test-consequence wording ("degrees of freedom", "confound", "bias the", "test statistic", "inflated") finds nothing about normalisation's effect on the downstream test. See 2. |
| NRM-PRV-RAW | ✓ | confirmed | `layer`/`inplace` semantics keep the source matrix intact (code, docstring examples, tests); the tutorial keeps `raw` and `log2` layers alongside `normalized__tss`/`normalized__irs`. See 3. |
| NRM-STD-TEST | ✓ | confirmed | `tests/pp/test_norm.py` asserts normalised arrays against hard-coded expected values for both strategies (all_equal/different/nan), group-wise mode, layer/inplace behaviour, and both IRS reference modes plus error cases; no randomness, so G5.5 is n/a. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| choice among several normalisation methods | confirmed | `normalize` with `strategy="total_mean"/"total_median"` and `irs` exist at the pinned commit and are listed in `docs/api.md`. See 5. |
| median or mean centring | confirmed | `_total_mean_normalization`/`_total_median_normalization` scale sample totals to the mean/median of totals; `scale_and_center(center=True)` additionally centres feature-wise. See 6. |
| robust scaling (e.g. z-score with robust estimators) | confirmed | `scale_and_center(scaler="robust")` wraps sklearn `RobustScaler` (median + IQR); `scaler="standard"` is mean/std z-score, both documented and tested. See 7. |

# Details

## 1. NRM-STD-DOC: references and assumptions

At the pinned commit, `irs` documents its method (per-run reference profile rescaled to the geometric mean across runs), its NaN handling ("NaNs are propagated", norm.py line 265), the virtual-reference fallback, and a Reference section citing Plubell, D. L. et al., Mol Cell Proteomics 16, 873-890 (2017) plus the Wilmarth web resource (norm.py lines 257-298). The report's claim is accurate. For `normalize`, the docstring precisely defines `total_mean` and `total_median` (norm.py lines 143-149) and the TMT tutorial states the equal-total-protein assumption and its within-plex limitation (tutorial lines 415-433) while citing Huang et al. 2020 (tutorial lines 17, 25, 31) and Plubell et al. 2017 (line 33). The one counter-point I looked for: the `normalize` docstring contains no `:cite:` for the total-mean/total-median strategies themselves, so strictly the method lacks a method-specific primary reference. The report discloses exactly this in its Note and judges the criterion met on the grounds that assumptions are documented and the tool lists primary references elsewhere. G1.0 ("list at least one primary reference") is satisfied at the software level and the caveat is transparent, so I confirm the verdict while noting the tension.

- [irs docstring with references and assumptions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L257-L298)
- [normalize strategy definitions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L143-L154)
- [TMT tutorial: total-sum assumption and citations](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb#L415-L433)

## 2. NRM-UNB-LABELS: group labels and the test

`normalize` accepts `group_column` and computes statistics per group (norm.py lines 150-154, 218-233); `irs` requires it to define runs (lines 248-275). The tutorial applies both with `group_column="plex"` and explains the within-plex/between-plex division of labour (tutorial lines 431, 446, 622). I re-ran the reviewer's search (`grep -rn -i "group.*normaliz|normaliz.*group|within-group|degrees of freedom|confound|bias the|test statistic|inflated"` over `docs/` and `README.md`) and independently confirmed: the only hits are about batch-correction confounding in the study notebooks and QC metrics (pooled MAD/CV, silhouette width) in tutorial_05 lines 1085 and 1322 — none states the consequence of group-wise normalisation for a downstream statistical test. The ✗ verdict stands; the session shows the reviewer ran this same search and saw the same results.

- [normalize group_column docstring and group-wise body](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L150-L233)
- [irs group_column parameter](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L248-L275)
- [Tutorial group-wise use](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb#L431-L446)

## 3. NRM-PRV-RAW: unnormalised values kept

`normalize` and `irs` write to `adata.X` only when `layer is None`, otherwise to `adata.layers[layer]`, leaving the source matrix untouched (norm.py lines 235-239 and 354-357); `inplace=False` returns a copy (lines 212, 311). The docstring shows normalising a separate layer while `adata.X` stays unchanged (lines 189-208), and `tests/pp/test_norm.py` asserts the untouched-source behaviour (`np.array_equal(modified_adata.X, original_X)`, lines 305-306, 336-337). The tutorial stores `raw` and `log2` layers (lines 250-252) and writes normalised results to `normalized__tss`/`normalized__irs` (lines 443-450, 617-626). One nuance: the review session opened tutorial lines 415-455 but not 250-252 where the `raw`/`log2` layers are created; line 444 (which it opened) references `layers["raw"]`, and I verified lines 250-252 myself, so the claim holds. Confirmed.

- [normalize layer/inplace write logic](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L204-L244)
- [Tutorial raw/log2 layer creation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb#L249-L253)
- [Tutorial normalised layers](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb#L443-L450)

## 4. NRM-STD-TEST: correctness tests

`tests/pp/test_norm.py` (read in full by the session) contains `TestNormalizationFunctions` asserting `_total_mean_normalization`/`_total_median_normalization` against `expected_arrays` from a test-data factory for "all_equal", "different", "nan" (lines 90-104); `TestNormalizeFunction` covering default, group-column, key_added and layer/inplace combinations against the same fixed arrays (lines 107-192); and `TestIRS` checking reference-channel and virtual-mean IRS against hand-computed expected arrays with hand-written norm factors (lines 195-337) plus missing-reference error cases (lines 339-353 and beyond). These are correctness tests against fixed data sets (G5.4). The methods contain no randomness (no seed needed, G5.5 n/a). The report's supplementary claim about `TestScaleAndCenter` in `tests/pp/test_data.py` (lines 749-904) is also accurate: I verified the standard/robust, center-only, scale-only, in-place and copy tests with hard-coded expected values; the session opened only lines 749-860 with line numbers plus a grep listing all `def test` names, so lines 861-904 were seen by name only — a minor gap that does not affect the verdict, which rests on test_norm.py.

- [test_norm.py low-level and high-level correctness tests](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_norm.py#L90-L192)
- [test_norm.py IRS tests](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_norm.py#L195-L353)
- [test_data.py TestScaleAndCenter](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_data.py#L749-L904)

## 5. Feature: choice among several normalisation methods

`STRATEGIES = ["total_mean", "total_median"]` and the `normalize(strategy=...)` parameter exist (norm.py lines 14, 126-134, cited range matches), `irs` is a separate method, and `docs/api.md` lines 15-19 list `pp.scale_and_center`, `pp.nanlog`, `pp.detect_special_values`, `pp.normalize`, `pp.irs` under Preprocessing (cited range matches; normalize and irs are on lines 18-19). The label "lets users select among multiple intensity normalisation methods" is met. Confirmed.

- [normalize signature with strategy parameter](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L125-L134)
- [docs/api.md preprocessing list](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L15-L19)

## 6. Feature: median or mean centring

`_total_mean_normalization` divides each sample's total by the mean of totals; `_total_median_normalization` by the median (norm.py lines 34-122, cited range matches), which aligns sample intensities via the mean/median of sample totals — consistent with the part-list scope "Aligns sample intensities by centring on a sample median or mean". The report additionally credits `scale_and_center(center=True)`; that centres features (columns), not samples, so it goes beyond the row's sample-wise scope, but the row is covered by `normalize` regardless, and the label itself ("median or mean centring") is not false. The cited "documentation" link (norm.py L143-L149) is the docstring strategy definitions inside the source rather than a separate doc page, which is weak but does show the behaviour. Confirmed.

- [_total_mean_normalization / _total_median_normalization](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L34-L122)
- [strategy docstring](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L143-L149)

## 7. Feature: robust scaling

`scale_and_center` (data.py lines 812-917; cited range 813-917 matches) selects `StandardScaler` (mean + std) or `RobustScaler` with `quantile_range=(25.0, 75.0)` (median + IQR) at lines 902-908, and the docstring documents both scalers and the center/scale switches (lines 828-845, cited range matches). `tests/pp/test_data.py` `TestScaleAndCenter` asserts both scalers against hard-coded expected values. The label "Scales intensities using robust estimates of location or spread" is met. Confirmed.

- [scale_and_center implementation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L812-L917)
- [scaler docstring](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L828-L845)

# Not run

- The two "not found" feature rows (quantile normalisation, variance-stabilising normalisation) are not checked, per the skill; my own greps of `src/` for "quantile", "variance.stab", "vst", "lognorm" found no such normalisation method, consistent with the report.
- Runtime behaviour was not verified: neither session installed or executed the tool, including the `copy`/`inplace` deprecation wrapper (`_decorator.py` was read but not exercised).
- The tutorial's cell outputs were not reproduced (notebooks not executed), so only the stored source text was checked.