---
title: "alphapepttools — Normalisation: adversary review"
author: "Accountable reviewer unspecified (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: alphapepttools
  part: normalisation
  reviewed_report:
    harness: Codex (version unspecified)
    model: GPT-6
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: NRM-STD-DOC
      outcome: "confirmed"
      reason: "Only IRS carries a primary literature citation (Plubell.2017); total-intensity and feature scaling have none. See 1."
    - criterion: NRM-UNB-LABELS
      outcome: "confirmed"
      reason: "The optional group_column accepts a condition column, and no documentation addresses the effect of group-wise targets on downstream tests. See 2."
    - criterion: NRM-PRV-RAW
      outcome: "confirmed"
      reason: "All entry points overwrite the selected matrix; retaining raw values requires a caller-created layer. See 3."
    - criterion: NRM-STD-TEST
      outcome: "confirmed"
      reason: "Deterministic fixtures with hard-coded expected arrays cover both strategies, both IRS modes and both scalers. See 4."
  feature_checks:
    - label: "choice among several normalisation methods"
      outcome: "confirmed"
      reason: "pp.normalize dispatches between total_mean and total_median and the pp module exposes several normalisation methods. See 5."
    - label: "robust scaling (e.g. z-score with robust estimators)"
      outcome: "confirmed"
      reason: "scaler=\"robust\" applies sklearn RobustScaler with the (25, 75) quantile range for median/IQR scaling. See 6."
    - label: "total-intensity scaling to a mean or median sample total"
      outcome: "duplicate"
      reason: "Covered by the existing part list row \"median or mean centring\", which aligns sample intensities by mean/median and carries the PSI term MedianNormalization. See 7."
    - label: "internal reference scaling"
      outcome: "confirmed"
      reason: "pp.irs exists, is documented with a primary reference, and no part list row covers it. See 8."
    - label: "feature-wise mean centring and standard-deviation scaling"
      outcome: "confirmed"
      reason: "scaler=\"standard\" applies StandardScaler per feature; no existing row covers standard (non-robust) feature scaling. See 9."
  not_run:
    - "Runtime behaviour, test execution and rendered documentation were not checked; the adversary skill forbids installing or running the tool, so all verification is source-only."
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

- Components cloned: alphapepttools at `a72c02b051954b2bc63b8b3abf89d58c2fad7445` (tag v0.5.1)
- Session read: the Codex session shows read-only inspection only — `cat`/`sed`/`nl`/`rg` over the skill references (`SKILL.md`, `report-template.md`, `partlist.md` lines 56–95, `standards/general.md`), `git clone --depth 1 --branch v0.5.1`, `git rev-parse HEAD`, full reads of `pp/norm.py`, `tests/pp/test_norm.py`, `docs/api.md`, `_utils.py`, `pp/__init__.py`; ranged reads of `pp/data.py` (811–925), `tests/pp/test_data.py` (720–905), `tests/pp/test_norm.py` (1–160, 195–337), `docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb` (cells at 415–450, 595–630, 1060–1080, 1318–1325), plus searches of README, `docs/index.md` and `docs/references.bib`. Nothing of the tool was installed or executed; no repository files were modified. The report's "Commands run" list matches the session (wrapped in the harness's JS exec calls). Note: the report's Not run section says the Codex harness version was not in the metadata, but the session's `session_meta` records `cli_version: 0.174.0`; this does not affect any verdict, and the scope requires the reviewed report's strings to be copied verbatim.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

All four verdicts are confirmed and no false feature claims were found. Of the five feature checks, two found features are confirmed and two of three proposed new features are confirmed; the new "total-intensity scaling to a mean or median sample total" is disputed as a duplicate of the existing part list row "median or mean centring". The review session ran only read-only inspection commands and never installed or executed the tool, and no prompt-injection text was found in the repository.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| NRM-STD-DOC | ✗ | confirmed | Only IRS cites a primary reference (Plubell.2017); total-intensity and feature scaling have no method-specific literature citation. See 1. |
| NRM-UNB-LABELS | ✗ | confirmed | The optional `group_column` can carry a condition column and no documentation addresses the consequence for downstream tests. See 2. |
| NRM-PRV-RAW | ✗ | confirmed | Every entry point overwrites the selected matrix; raw retention relies on a caller-created layer. See 3. |
| NRM-STD-TEST | ✓ | confirmed | Deterministic fixtures assert hard-coded expected arrays and factors for all tested methods. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| choice among several normalisation methods | confirmed | `pp.normalize` selects between two total-intensity strategies and the pp module exposes several methods. See 5. |
| robust scaling (e.g. z-score with robust estimators) | confirmed | `scaler="robust"` uses RobustScaler median/IQR scaling as documented. See 6. |
| total-intensity scaling to a mean or median sample total | duplicate | Existing row "median or mean centring" already covers alignment of sample intensities by mean/median (PSI term MedianNormalization). See 7. |
| internal reference scaling | confirmed | `pp.irs` exists with documentation and primary reference; no part list row covers it. See 8. |
| feature-wise mean centring and standard-deviation scaling | confirmed | `scaler="standard"` centres and scales per feature; not covered by the robust-scaling or sample-centring rows. See 9. |

# Details

## 1. NRM-STD-DOC: method references and assumptions

The report's ✗ rests on an uneven documentation state, and the pinned code supports it. IRS is the only normalisation method with a primary literature citation: `:cite:`Plubell.2017`` appears in the `irs` docstring (norm.py L261) and in its Reference section (L295–298), and the tutorial states the shared-reference assumption (cell at L602–608). The `normalize` docstring (L135–165) defines both strategies and the equal-loading assumption appears in the tutorial (L415–433), but neither carries a method-specific citation; the only normalization-related entry in `docs/references.bib` besides Plubell is Stacklies.2007, which is cited by imputation, not by `normalize`. The `scale_and_center` docstring (L822–894) links only to the scikit-learn `StandardScaler`/`RobustScaler` classes (software references, not academic literature) and gives no guidance on when feature-wise standardisation is appropriate. Against G1.0 ("at least one primary reference from published academic literature" per method), the ✗ verdict stands. All cited links were opened by the review session.

- [IRS primary citation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L257-L298)
- [Total-intensity docstring without citation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L135-L165)
- [Feature-scaling docstring linking sklearn classes](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L822-L894)

## 2. NRM-UNB-LABELS: use of group labels

The report's ✗ is supported. With `group_column=None`, one target is computed from all sample totals (norm.py L218–219); with it set, `adata.obs` is read and a separate target is fitted per group (L220–233), so the option accepts any `obs` column, including a biological condition column. The docstring motivates it only as "useful when working with data from different batches" (L150–154), and the tutorial documents only the technical-batch consequence (equal loading justified within a plex, L431; TSS leaves between-plex variability, L1070–1074). A search of the docstrings, the tutorial, `docs/*.md` (only `api.md` mentions normalisation, as an autosummary) and README found no statement of how fitting targets per condition affects tests between those conditions. `scale_and_center` fits to the matrix without reading observation labels (data.py L895–915). The criterion requires that where group labels are used, the consequence for the test is documented; it is not, so ✗ stands.

- [Group-wise API](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L143-L156)
- [Group-wise implementation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L210-L233)
- [Between-plex note in tutorial](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb#L1070-L1074)

## 3. NRM-PRV-RAW: preservation of unnormalised intensities

The report's ✗ matches the code. `normalize` writes `normalized_data` back to `adata.X` or `adata.layers[layer]` (norm.py L235–239); `irs` copies the input and writes the scaled data to the same slot (L311–313, L354–357); `scale_and_center` does the same (data.py L910–915). In no path is the original matrix stored. Retention requires the caller to copy the input into a separate layer first, as the `normalize` docstring example (L189–202) and the TMT tutorial (L443–446, L618–622) demonstrate — a caller-created layer, not a tool behaviour. With `inplace=False` the original object survives but the tool itself never keeps raw values alongside transformed ones, so ✗ under "Unnormalised values are kept alongside normalised ones" is confirmed.

- [normalize write-back](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L235-L244)
- [irs write-back](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L350-L359)
- [scale_and_center write-back](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L910-L917)

## 4. NRM-STD-TEST: correctness tests

The report's ✓ is supported by the fixtures at the pinned commit. `TestDataFactory` holds hard-coded input and expected arrays and factors for tied totals, unequal totals and NaN inputs for both strategies (test_norm.py L14–53); parametrised tests assert the low-level functions (L93–104), the high-level `normalize` (L110–119) and grouped normalisation with tiled expected factors (L121–146). IRS tests use fixtures with known per-run reference factors for both explicit reference channels and the virtual per-run mean reference, asserting the scaled matrix and that the untouched `.X` is unchanged (L195–337). Feature-scaling tests assert hard-coded expected standard and robust outputs for combined centring/scaling and for each operation alone (test_data.py L749–897). All fixtures are deterministic, so the fixed-seed requirement of G5.5 is inapplicable and G5.4 correctness testing against known results is met. Every cited range was opened by the review session.

- [Total-intensity fixtures](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_norm.py#L14-L53)
- [IRS fixtures and assertions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_norm.py#L195-L337)
- [Feature-scaling expectations](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_data.py#L749-L897)

## 5. choice among several normalisation methods: implementation and evidence

Confirmed. `pp.normalize` takes `strategy: Literal["total_mean", "total_median"]` (norm.py L129), validates it (L210) and dispatches between the two implementations (L216); the cited evidence range L210–233 shows exactly this selection, and the documentation range L126–154 describes both strategies. Beyond the strategy choice, the documented preprocessing API (`pp.normalize`, `pp.irs`, `pp.scale_and_center`, api.md L12–25) exposes several normalisation methods, so the row's scope ("lets users select among multiple intensity normalisation methods") is met.

- [Strategy dispatch](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L210-L233)
- [Preprocessing API](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L12-L25)

## 6. robust scaling: implementation and evidence

Confirmed. In `scale_and_center`, `scaler == "robust"` constructs `RobustScaler(with_centering=center, with_scaling=scale, quantile_range=(25.0, 75.0))` (data.py L904–906) and `fit_transform` is applied to the selected matrix (L910–911), giving median centring and IQR scaling — robust estimates of location and spread, matching the part list row scope. The documentation range L822–845 defines both the `robust` scaler option and the centring/scaling options. The cited evidence range L902–915 shows the robust branch and the write-back.

- [Robust branch](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L902-L915)
- [Scaler documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L822-L845)

## 7. total-intensity scaling to a mean or median sample total: duplicate of an existing row

The implementation is real — `_total_mean_normalization` divides by the ratio of the grand mean of sample totals to each sample total (norm.py L69–74) and `_total_median_normalization` uses the median (L117–122) — but the proposed label duplicates the existing part list row "median or mean centring", whose scope is "aligns sample intensities by centring on a sample median or mean" and which carries the PSI draft term MedianNormalization. Both strategies align each sample's intensity by a factor derived from the mean or median of the sample totals, which is what mean/median normalisation of sample intensities denotes in this field; the review's own note that the centring row "requires a location statistic computed within each sample" is not what the row scope says, and the total-intensity target is precisely a mean or median statistic over the samples. The proposal is therefore not a new feature row; the disputed point is the reviewer's "not found" status for the centring row, which the adversary check does not grade directly.

- [Total-intensity implementations](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L69-L122)

## 8. internal reference scaling: implementation and evidence

Confirmed. `pp.irs` exists at norm.py L248–359: it groups samples by run (`group_column` L321), builds per-run reference profiles from reference channels or the per-run mean (L328–348), computes the geometric-mean target across runs (L350) and writes back the scaled data (L354–357). The cited evidence range L321–357 shows exactly this; the documentation range L248–298 carries the docstring with the Plubell.2017 citation, the virtual-reference option and the shared-reference assumption. The label is neutral, and no part list row in the normalisation part covers IRS; the technical-effects rows target ComBat-style batch correction (PSI terms ComBatBatchCorrection, RemoveBatchEffectBatchCorrection), which is a different mechanism from per-feature reference-profile scaling, and the tool itself documents IRS as normalisation (`pp.norm`, tutorial section 2.3).

- [IRS implementation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L321-L357)
- [IRS documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L248-L298)

## 9. feature-wise mean centring and standard-deviation scaling: implementation and evidence

Confirmed. `scaler == "standard"` constructs `StandardScaler(with_mean=center, with_std=scale)` (data.py L902–903) and `fit_transform` is applied to the selected matrix (L910–911); since the matrix is (samples, features), the location and scale statistics are computed per feature across samples, exactly as the label states. The documentation range L822–845 defines the `standard` option ("mean centering and scaling by standard deviation"). The label is neutral and does not duplicate an existing row: the robust-scaling row is restricted to robust estimators, and the "median or mean centring" row concerns sample intensities, not per-feature standardisation.

- [Standard branch](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L902-L915)
- [Standard-scaler documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L822-L845)

# Not run

- Runtime behaviour, test execution, tutorial notebook execution and documentation builds were not checked; the adversary skill forbids installing or running the tool, so all verification is source-only at the pinned commit.
- The `pp.normalize` group-branch dtype defect listed in the report's "Defects noticed" was not independently graded, as the adversary check covers verdicts and feature claims rather than defects.