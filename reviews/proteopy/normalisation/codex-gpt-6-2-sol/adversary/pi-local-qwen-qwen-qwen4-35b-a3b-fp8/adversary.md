---
title: "proteopy — Normalisation: adversary review"
author: "Wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteopy
  part: normalisation
  reviewed_report:
    harness: Codex
    model: GPT-6
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: NRM-STD-DOC
      outcome: "confirmed"
      reason: "The docstring gives formulas and parameter meanings but no primary reference or assumptions; references.bib has no normalisation entry. See 1."
    - criterion: NRM-UNB-LABELS
      outcome: "confirmed"
      reason: "batch_id accepts any obs column including condition labels, and the documentation says nothing about the consequence for downstream tests. See 2."
    - criterion: NRM-PRV-RAW
      outcome: "confirmed"
      reason: "Both code paths store only the per-sample factors in uns and overwrite or return the normalised matrix; no raw snapshot is kept. See 3."
    - criterion: NRM-STD-TEST
      outcome: "confirmed"
      reason: "No file under tests/ mentions normalize_median or normalization_factors; the two pp tests cover filtering and quantification only. See 4."
  feature_checks:
    - label: "median or mean centring"
      outcome: "confirmed"
      reason: "The log-space branch computes sample medians and shifts each sample by target - sample_median, matching the row's median-centring scope. See 5."
    - label: "robust scaling (e.g. z-score with robust estimators)"
      outcome: "confirmed"
      reason: "The linear-space branch scales X by target/sample_median, i.e. scaling by a robust location estimate, which the part-list row covers; a judgement but defensible. See 6."
  not_run:
    - "Runtime behaviour, test results and documentation builds were not checked; the adversary rules forbid running the tool's code or installing it, so all checks are source-level."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: proteopy
> Part: normalisation
> Components, each to be cloned at the given version:
> - proteopy: https://github.com/UKHD-NP/proteopy at v0.1.1
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: proteopy at `75b031b20837be74f75e3f2be47acb2148a52be7` (tag v0.1.1)
- Session read: the session is a Codex session. It shows one clone, then read-only inspection: `rg` sweeps for normalisation terms over the repo, `nl -ba` of `proteopy/pp/normalization.py`, `docs/sphinx/source/api/pp.rst`, `proteopy/pp/__init__.py` and `AGENTS.md`, `rg` of the standards file, tutorial notebooks (karayel, proteodata_basics, bludau), `HISTORY.md`, the CI workflow, `references.bib`, and grep/git-grep over `tests/`. It ran the tool's own commands only as text searches; nothing was installed and no tool code, tests or build was executed.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

All four verdicts are confirmed and both found features are confirmed; no false feature claims were found. Every evidence link in the report was opened by the review session and shows the claimed code at the pinned commit. The only item worth flagging is an interpretive judgement in the robust-scaling feature row, which I found defensible.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| NRM-STD-DOC | ✗ | confirmed | Docstring documents parameters and formulas but cites no primary reference and states no assumptions; no normalisation entry in references.bib. See 1. |
| NRM-UNB-LABELS | ✗ | confirmed | batch_id can be any obs column, including condition labels, and the docstring does not discuss the consequence for downstream tests. See 2. |
| NRM-PRV-RAW | ✗ | confirmed | Both inplace paths store only `uns["normalization_factors"]` and put the normalised matrix in X; the raw matrix is not kept in the output. See 3. |
| NRM-STD-TEST | ✗ | confirmed | Grep of the whole tests tree finds no reference to normalize_median or its factor table; the CI runs only those tests. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| median or mean centring | confirmed | Log-space mode centres samples on the sample median; cited lines show exactly this. See 5. |
| robust scaling (e.g. z-score with robust estimators) | confirmed | Linear-space mode scales by target/sample_median, a robust location estimate; the part-list row covers scaling by robust location estimates. See 6. |

# Details

## 1. NRM-STD-DOC: No primary reference or assumptions

G1.0 requires at least one primary reference from published literature; G1.3 requires terminology to be clarified. The full docstring of `normalize_median` (lines 20–80) defines the `target` options and shows the log and linear formulas, but cites no publication and does not explain when aligning sample medians is appropriate. A grep of `docs/sphinx/source/references.bib` for batch/normalisation/median returns nothing (exit 1), and the API page lists `normalize_median` under an autosummary with no method reference. The Karayel tutorial uses `pr.pp.normalize_median(adata, log_space=True)` at file line 745, inside the cited range L741–L746. The reviewer read the whole file with `nl -ba`, so all cited ranges were actually opened. The ✗ stands.

- [Docstring and formulas](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L21-L66)
- [Tutorial call](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L741-L746)

## 2. NRM-UNB-LABELS: Group labels usable, consequence undocumented

The criterion is met only if the tool does not use group labels or documents the consequence for the test. The `batch_id` parameter (lines 42–43) selects any column of `adata.obs`, and the code at lines 161–172 fits a separate target per category of that column. A condition column can therefore drive the normalisation, and the docstring only says "Column in adata.obs to perform normalization within batches" with no statement about the effect on tests of those groups. Both cited ranges were opened by the reviewer (`nl -ba` of the whole file) and show exactly this. The ✗ stands.

- [Batch parameter documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L42-L66)
- [Pooled and category-specific fits](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L152-L172)

## 3. NRM-PRV-RAW: No raw snapshot kept

The criterion requires unnormalised values to be kept alongside normalised ones. Lines 202–211 show that the inplace path replaces `adata.X` with the normalised matrix and stores only `factors_df` under `uns["normalization_factors"]`; the `inplace=False` path sets `X` on a copy and returns it with the same factors table. The reviewer's own Detail 3 acknowledges that `inplace=False` leaves the input object intact, so the counter-consideration was weighed, not missed: the normalised object itself carries no raw values and there is no documented mechanism (e.g. a layer) to retain them. The ✗ stands.

- [Input and in-place behaviour](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L42-L54)
- [Factor table and output assignments](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L179-L211)

## 4. NRM-STD-TEST: No correctness tests

G5.4 requires correctness tests against fixed data sets. My independent greps of `tests/` for `normalize_median` and `normalization_factors` return nothing (exit 1); the only "median" hits are aggregation labels in `test_quantification.py` for `summarize_modifications`. `tests/pp/` contains only `test_filtering.py` and `test_quantification.py`, whose imports (lines 1–6 and 1–8) match the report's cited evidence. The CI workflow at lines 113–115 runs `pytest -v -s tests/`, so the checked-in suite is what CI sees. The report also correctly notes that the method is deterministic, so the G5.5 seed clause does not apply. The ✗ stands.

- [Filtering test imports](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L1-L6)
- [Quantification test imports](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_quantification.py#L1-L8)
- [CI test step](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/.github/workflows/format-code_perform-tests_on_push-pr.yaml#L113-L115)

## 5. median or mean centring: Found

The evidence range L126–L144 shows `_normalize_samples` computing `np.nanmedian(X_work, axis=1)` and, in log space, applying `X_work + (target_val - sample_medians)`, which is exactly centring each sample on a common target derived from sample medians. The documentation range L56–L66 shows the formula `X + target - sample_median`. The label says "median or mean centring"; the tool implements the median variant only, which satisfies the part-list row ("Aligns sample intensities by centring on a sample median or mean"). Confirmed.

- [Median computation and log-space shift](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L126-L144)
- [Formula documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L56-L66)

## 6. robust scaling: Found, interpretive but defensible

The evidence range L126–L148 includes the linear-space branch `factors = target_val / sample_medians; sub_norm = X_work * factors`, i.e. intensities are scaled by the ratio of a target to the per-sample median. The part-list row covers "Scales intensities using robust estimates of location or spread", and the sample median is a robust location estimate, so the linear mode fits the row's scope. This is a judgement rather than a strict z-score-style robust scaling, but the report states this reasoning explicitly and the cited lines support it. Confirmed.

- [Median and target computation with both branches](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L126-L150)

# Not run

- Runtime behaviour, test results, and the documentation build were not checked; the adversary rules forbid installing or executing the tool, so every check above is a source-level reading at the pinned commit.