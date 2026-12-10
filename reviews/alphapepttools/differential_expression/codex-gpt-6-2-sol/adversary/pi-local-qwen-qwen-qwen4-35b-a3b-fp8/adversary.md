---
title: "alphapepttools — Differential expression: adversary review"
author: "Accountable person unspecified (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: alphapepttools
  part: differential_expression
  reviewed_report:
    harness: "Codex (version unavailable)"
    model: GPT-6
  harness: "pi 1.8.0"
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: DEA-STD-SPEC
      outcome: "confirmed"
      reason: "Returned frames carry no design matrix, formula or covariate specification, and assumption documentation is absent from the public docstrings. See 1."
    - criterion: DEA-STD-OUTPUT
      outcome: "confirmed"
      reason: "The shared DIFF_EXP_COLS schema has the fold change but no standard errors, confidence intervals or per-feature observation counts. See 2."
    - criterion: DEA-UNB-MULTIPLE
      outcome: "confirmed"
      reason: "BH correction is applied in the native code but the AlphaQuant wrapper documents neither its correction procedure nor the effect of imputed inputs. See 3."
    - criterion: DEA-PRV-INPUT
      outcome: "confirmed"
      reason: "Result rows carry only method, contrast and feature identifiers; nothing links a result back to the fitted specification or input values. See 4."
    - criterion: DEA-STD-TEST
      outcome: "confirmed"
      reason: "Recovery tests exist but the simulated recovery uses one fixed seed and no test fits a noiseless exact predictor–response relationship across the offered methods. See 5."
    - criterion: DEA-UNC-REPORT
      outcome: "confirmed"
      reason: "Outputs expose p-values, FDR and a moderated t-statistic only; no calibrated standard errors, degrees of freedom or intervals are returned or documented. See 6."
  feature_checks:
    - label: differential-expression testing
      outcome: "confirmed"
      reason: "All three entry points exist at the pinned commit and are listed in the public API autosummary. See 7."
    - label: moderated t-test (limma or equivalent)
      outcome: "confirmed"
      reason: "_ebayes_moderation hands coefficients, unscaled standard deviations, residual sigma and df to inmoose's limma.eBayes, i.e. residual variance moderated across features. See 8."
    - label: linear or mixed-effects models
      outcome: "confirmed"
      reason: "The feature row is satisfied by the linear half: _nan_lmfit fits a linear model with an optional categorical covariate. See 9."
    - label: peptide-level models
      outcome: "confirmed"
      reason: "All three methods test peptide-level AnnData directly and the study notebook runs them on precursor (peptide) data. See 10."
    - label: unmoderated two-sample t-test
      outcome: "confirmed"
      reason: "The unmoderated t-test is distinct from the moderated-t-test row and is implemented without any variance shrinkage; label is neutral. See 11."
    - label: tree-based differential quantification
      outcome: "confirmed"
      reason: "The label matches the repository's own section title for the AlphaQuant wrapper and no existing part-list row covers it. See 12."
  not_run:
    - "Runtime behavior of alphapepttools, inmoose or AlphaQuant: the skill forbids installing or executing the tool, so all checks were source-only at the pinned commit a72c02b."
    - "Internal algorithms of AlphaQuant and inmoose that the wrappers delegate to; only the wrapper-level claims of the report were checked."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: alphapepttools
> Part: differential_expression
> Components, each to be cloned at the given version:
> - alphapepttools: https://github.com/MannLabs/alphapepttools at v0.5.1
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: alphapepttools at `a72c02b051954b2bc63b8b3abf89d58c2fad7445` (tag v0.5.1, matches the commit pinned in the report)
- Session read: the Codex session shows read-only inspection only — `cat` of the review skill and templates, `git clone --depth 1 --branch v0.5.1`, `git rev-parse HEAD`, `rg`/`nl`/`sed` over `tl/diff_exp/__init__.py`, `tl/diff_exp/ttest.py` (full), `tl/diff_exp/alphaquant_wrapper.py` (full, plus L152-365), `tl/diff_exp/ebayes.py` (L63-231, L405-462, L576-696, L760-855), `tl/defaults.py`, `tl/stats.py` (head 85), `tl/__init__.py`, `docs/api.md` (L31-48), `tests/tl/test_diff_exp.py` (L165-255, L461-502, L707-742, L931-966, L1290-1352), `tests/integration/test_alphaquant_pipeline.py` (L60-110), `docs/notebooks/studies/study_02_peptidomics_pelsa.ipynb` (L494-617), `docs/notebooks/studies/study_01_biomarker_csf.ipynb` (L1968-2006), and `head -12 harness.log`. No install or execution of the tool's code appears in the session; the strings `pip`, `pytest` and `install` occur only inside quoted source text, never in a command. Every evidence link cited by the report was opened by the reviewer in this session.
- Prompt check: passed — `input/prompt_check.txt` reads "passed: the session's first user message equals the rendered prompt".

# Headline

All six verdicts (each ✗) are confirmed against the code at the pinned commit, and all six checked feature entries (four found, two proposed new) are confirmed; no verdict or feature claim is disputed. The report's one defect entry is also real: the t-test docstring advertises ratios and t-statistics that standardization drops. The session shows only read-only inspection, the prompt check passed, and no injected instructions were found in the reviewed repository's text.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| DEA-STD-SPEC | ✗ | confirmed | No fitted specification is returned with results and assumption documentation is incomplete. See 1. |
| DEA-STD-OUTPUT | ✗ | confirmed | Shared schema lacks standard errors, confidence intervals and per-feature observation counts. See 2. |
| DEA-UNB-MULTIPLE | ✗ | confirmed | Native paths apply BH, but the AlphaQuant wrapper documents no correction procedure and imputation effects are not documented. See 3. |
| DEA-PRV-INPUT | ✗ | confirmed | Rows identify method and contrast only; no durable link to the model or input values. See 4. |
| DEA-STD-TEST | ✗ | confirmed | Recovery tests exist but with one fixed seed and without noiseless exact-relationship fits across the offered methods. See 5. |
| DEA-UNC-REPORT | ✗ | confirmed | Only p-values, FDR and a moderated t-statistic are exposed; no SEs, df or intervals. See 6. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| differential-expression testing | confirmed | All three entry points exist and are documented in api.md. See 7. |
| moderated t-test (limma or equivalent) | confirmed | inmoose limma.eBayes moderation is invoked on the contrast fits. See 8. |
| linear or mixed-effects models | confirmed | Linear model with optional categorical covariate satisfies the row's linear half. See 9. |
| peptide-level models | confirmed | Methods operate on peptide-level data; the study notebook demonstrates it. See 10. |
| unmoderated two-sample t-test (new) | confirmed | Implemented without moderation; not covered by the moderated-t-test row. See 11. |
| tree-based differential quantification (new) | confirmed | AlphaQuant wrapper; label neutral and not covered by existing rows. See 12. |

# Details

## 1. DEA-STD-SPEC: Model specification and assumptions

The report's ✗ rests on two claims, both verified at the pinned commit. First, results omit the fitted specification: the returned frames carry only the shared `DIFF_EXP_COLS` plus a `stat` column (ebayes) or method-specific extras (ttest, alphaquant) — no design matrix, contrast matrix, formula or covariate specification appears in any output (defaults.py L11-22; ebayes.py L614-635). Second, assumption documentation is incomplete: `diff_exp_ebayes` documents its missing-value gating and parameters (L647-693) but says nothing about distributional or residual-variance assumptions, and the t-test docstring documents only the `equal_var` option (L138-165). A grep for "assumption", "formula", "confidence" and "specification" over the README and api.md returns nothing. I found no counter-evidence elsewhere in the component. The verdict stands.

- [Shared result columns](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/defaults.py#L11-L22)
- [empirical-Bayes docstring](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L638-L693)
- [t-test docstring](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L138-L165)

## 2. DEA-STD-OUTPUT: Effect estimates and observation counts

Verified: `DIFF_EXP_COLS` (defaults.py L11-22) contains `log2fc` (the coefficient, RE4.2), `p_value`, `fdr`, `-log10` transforms, `method`, and `max_level_1_samples`/`max_level_2_samples`. There are no standard-error or confidence-interval columns (RE4.3) and no per-feature observation count (RE4.5); the `max_level_*` columns are group-level maxima set from `determine_max_replicates` (ttest.py L219-220, alphaquant_wrapper.py L322-323, ebayes.py L834-837), repeated per contrast and identical for every feature, so they cannot tell how many observed values entered a given feature's fit. The empirical-Bayes path additionally returns `stat` (moderated t). The report's characterization is exact; verdict stands.

- [Shared result columns](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/defaults.py#L11-L22)
- [t-test group maxima](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L219-L224)

## 3. DEA-UNB-MULTIPLE: Multiple testing and imputation

Verified: the t-test applies `nan_safe_bh_correction` (ttest.py L253-254), which calls `scipy.stats.false_discovery_control(..., method="bh")` over the non-NaN p-values (stats.py L11-58); the empirical-Bayes path applies the same BH correction per contrast inside `_standardize_contrast_frame` after the replicate gate (ebayes.py L585-588, L614, L820-832). Neither native path imputes (ebayes.py L649: "Handles missing values without imputation"; per-feature NaN responses are dropped at fit time, L173-176). The AlphaQuant wrapper's full docstring (L161-225) describes inputs, filters and return columns but never names an adjustment algorithm, a testing family, or how imputed report values affect the statistics; the delegated pipeline is outside the component. The study notebook discusses imputation trade-offs qualitatively (L503-507) but the result interfaces do not record which values were imputed. The report's reasoning says "native tests apply Benjamini–Hochberg" where it means the native implementations — a wording slip, not an error of evidence. Verdict stands.

- [BH helper](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/stats.py#L11-L58)
- [t-test correction call](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L253-L254)
- [per-contrast BH in ebayes](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L607-L635)
- [AlphaQuant wrapper docstring](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L152-L225)

## 4. DEA-PRV-INPUT: Result provenance

Verified: each output row carries `method` ("ttest", "ebayes", "alphaquant"), `condition_pair` ("A_VS_B") and a feature identifier (`protein`, `feature_id`, or the index), but nothing else about provenance. The empirical-Bayes output assembly (ebayes.py L614-635) attaches no design matrix, layer name, sample identifiers or input values. The AlphaQuant wrapper writes the report and sample map to temporary files (L279-287) that are deleted with the context manager, and returns a stacked table whose per-row fields are modality and feature id (L122-149, L310-326); no reference to those inputs survives in the result. Verdict stands.

- [ebayes output assembly](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L614-L635)
- [AlphaQuant tempfile handoff](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L277-L299)
- [stacked output identifiers](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L122-L149)

## 5. DEA-STD-TEST: Exact relationships and parameter recovery

Verified against the full test list (42 tests in `tests/tl/test_diff_exp.py` plus the integration file). The linear-fit test recovers known group means, df, sigma2 and pinv covariance exactly (L949-962); the covariate test recovers a simulated batch-confounded effect within tolerances (L1327-1351); the reference test compares against a direct inmoose.limma chain on complete data (L707-742); the t-test is checked against SciPy `ttest_ind` on fixed data (L183-253); the AlphaQuant integration test asserts only shape, modalities, identifiers and labels (L77-100). Counter-searches: the simulated recovery uses `np.random.default_rng(0)` — a single fixed seed, with no parametrisation over seeds (G5.6b); no test fits a noiseless exact predictor–response relationship through a model entry point (the hand-computed unit tests at L1001-1038 exercise `_run_contrasts` arithmetic, not a fit); and there is no parameter-recovery assertion for the delegated AlphaQuant method. The report's ✗ is supported.

- [linear-fit exact recovery](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L949-L962)
- [single-seed covariate recovery](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L1292-L1351)
- [inmoose reference comparison](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L707-L742)
- [AlphaQuant integration assertions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/integration/test_alphaquant_pipeline.py#L77-L100)

## 6. DEA-UNC-REPORT: Reported uncertainty

Verified: the fit computes residual df and unscaled coefficient covariance (ebayes.py L193-230) and passes sigma and df_residual into `limma.eBayes` (L447-453), but the extracted outputs kept for reporting are only p-values and moderated t-statistics (L456-462), which land in the output as `p_value`, `fdr` and `stat`. No standard errors, degrees of freedom or confidence intervals appear in any returned frame (defaults.py L11-22; ebayes.py L614-635; alphaquant_wrapper.py L72-119), and no documentation claims calibration. The reference test checks numerical agreement with a direct inmoose chain, not interval calibration. Verdict stands.

- [residual uncertainty internals](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L193-L230)
- [moderation inputs and extracted outputs](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L437-L462)
- [returned columns](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L614-L635)

## 7. differential-expression testing: found

All three entry points exist at the pinned commit: `diff_exp_ttest` (ttest.py L138-276), `diff_exp_ebayes` (ebayes.py L638-851), `diff_exp_alphaquant` (alphaquant_wrapper.py L152-326), each testing abundance differences between condition groups or contrasts, and all three are listed in the public API autosummary (api.md L42-44). The evidence and documentation links show exactly this. Confirmed.

- [diff_exp_ttest](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L207-L276)
- [api.md autosummary](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L35-L44)

## 8. moderated t-test (limma or equivalent): found

`_ebayes_moderation` (ebayes.py L405-462) builds a `limma.MArrayLM` container with coefficients, unscaled standard deviations, residual sigma and residual df, calls `limma.eBayes(fit)`, and extracts moderated t-statistics and p-values — the residual variance is moderated across features, matching the row's scope. The cited documentation range is the `diff_exp_ebayes` docstring, which names the method "the Limma eBayes moderated t-test" (L647). Confirmed.

- [moderation step](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L437-L462)
- [docstring naming the method](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L647-L659)

## 9. linear or mixed-effects models: found

The implementation is a linear model only: `_nan_lmfit` fits per-feature least squares on an internally built design matrix (ebayes.py L119-230), and the public API exposes condition levels plus one optional categorical covariate (`categorical_covariate_column`, L642, L673-674). No mixed-effects component exists in this part, but the part-list row is "linear **or** mixed-effects models" and its scope is satisfied by the linear half; the report's implementation label says so explicitly ("linear model with optional categorical covariate"). Confirmed.

- [linear fit loop](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L168-L230)
- [covariate parameter documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L661-L693)

## 10. peptide-level models: found

All three methods operate directly on the AnnData feature matrix without summarisation: the t-test groups samples and tests each feature (ttest.py L212-251), the empirical-Bayes fit is per feature (ebayes.py L768-804), and the AlphaQuant wrapper reports at protein, proteoform and peptide levels (alphaquant_wrapper.py L279-326). The cited documentation is the PELSA peptidomics study, which runs `diff_exp_ttest` and `diff_exp_ebayes` on `adata_precursor` peptide data under headings "Vanilla ttest on peptide data" and the empirical-Bayes section (study_02 notebook L523-578). Confirmed.

- [study notebook peptide-level runs](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_02_peptidomics_pelsa.ipynb#L523-L578)

## 11. unmoderated two-sample t-test (new feature): confirmed

The implementation is real and neutral: `diff_exp_ttest` computes per-feature two-sample t-tests (Welch by default, `equal_var` option) with no variance moderation or shrinkage anywhere in the path (ttest.py L238-254; the docstring at L138-165 documents the equal-variance option). Comparing with the existing rows: the "moderated t-test (limma or equivalent)" row explicitly requires moderation, so it does not cover this; the generic "differential-expression testing" row coexists with the specific moderated-t-test row in the part list, so specific method rows are not duplicates of it. The label is descriptive and neutral. Confirmed as a new feature.

- [t-test inference and correction](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L238-L254)
- [parameter docstring](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L138-L165)

## 12. tree-based differential quantification (new feature): confirmed

The implementation exists: `diff_exp_alphaquant` builds a condition-labelled sample map, writes the quantification report and sample map to temporary files, runs the external AlphaQuant pipeline, and standardizes protein/proteoform/peptide results (alphaquant_wrapper.py L279-326). The cited documentation is the study notebook section headed "Tree-based differential quantification" (L585), the repository's own characterisation of the method, so the label is neutral and traceable. No existing part-list row covers delegated tree-based quantification. Confirmed as a new feature.

- [AlphaQuant pipeline call](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L279-L326)
- [notebook section heading](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_02_peptidomics_pelsa.ipynb#L585-L615)

# Not run

- Runtime behavior of alphapepttools, inmoose or AlphaQuant and any test execution: forbidden by the skill (never install or execute the tool), so every check was a source inspection at the pinned commit `a72c02b051954b2bc63b8b3abf89d58c2fad7445`.
- Internal algorithms of AlphaQuant and inmoose behind `diff_exp_alphaquant` and `diff_exp_ebayes`: outside the reviewed component; only the wrapper-level claims of the report were verified.
- The report's minor metadata claim that the Codex harness version was "unavailable": the session's `session_meta` does record `cli_version: 0.174.0`, but this is report metadata, not a verdict or feature claim, so it was not scored.