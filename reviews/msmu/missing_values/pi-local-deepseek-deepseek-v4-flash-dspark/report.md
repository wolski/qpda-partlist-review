---
title: "msmu — Missing values: AI-assisted part review"
author: "Automated reviewer (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: msmu
  part: missing_values
  components:
    - name: msmu
      repository: https://github.com/bertis-informatics/msmu
      version: v0.4.5
      commit: fafd424cfe6f96e45f34524878d6983b5c4d4d82
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: MIS-STD-CHECKS
      verdict: "not claimed"
      reason: "The tool offers no imputation or model-based missing-value handling, so there are no functions of this part to check. See 1."
    - criterion: MIS-STD-OPTIONS
      verdict: "not claimed"
      reason: "There is no imputation entry point, so no error/ignore/impute choice is offered. See 2."
    - criterion: MIS-UNB-LABELS
      verdict: "not claimed"
      reason: "No imputation exists, so no group-label use (or account-for) in imputation applies. See 3."
    - criterion: MIS-PRV-MARK
      verdict: "not claimed"
      reason: "The tool never imputes, so there are no imputed values to mark. See 4."
    - criterion: MIS-STD-TEST
      verdict: "not claimed"
      reason: "There is no imputation to test against known values or all-missing edges. See 5."
  features:
    - label: matrix imputation
      status: "not found"
    - label: left-censored imputation (e.g. down-shifted normal, minimum)
      status: "not found"
    - label: kNN or random-forest imputation
      status: "not found"
    - label: missingness-mechanism-specific imputation, chosen per value or per protein
      status: "not found"
    - label: hierarchical or within-batch imputation
      status: "not found"
    - label: model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout)
      status: "not found"
  new_features: []
  defects: []
  not_run:
    - "The generated API-reference .md pages under docs/reference are produced at build time by docs/gen_ref_pages.py and are not committed, so function behaviour was read from source docstrings instead of the rendered reference pages."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: msmu
> Part: missing_values
> Components, each to be cloned at the given version:
> - msmu: https://github.com/bertis-informatics/msmu at v0.4.5
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from https://github.com/wolski/qpda-partlist-review at 912e504db7a59dfd339b80b940f5d85af7d351ca.

# Method

- Components cloned: msmu at `fafd424cfe6f96e45f34524878d6983b5c4d4d82`.
  The `v0.4.5` tag is an annotated tag pointing at a non-commit object, so `--branch v0.4.5`
  detached `HEAD` at commit `fafd424cfe6f96e45f34524878d6983b5c4d4d82`; `git -C src/msmu rev-parse HEAD`
  returns that SHA.
- Commands run, verbatim, with their exit status:
  - `git clone --depth 1 --branch v0.4.5 https://github.com/bertis-informatics/msmu src/msmu` — exit 0
  - `git -C src/msmu rev-parse HEAD` — exit 0 → `fafd424cfe6f96e45f34524878d6983b5c4d4d82`
  - `git -C src/msmu status --short` — exit 0, empty (no modifications)
  - `grep -rni "imput" src/msmu` and related read-only `grep`/`rg`/`nl`/`sed` inspections of the
    package, docs and tests.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repository were modified.

# Headline

`msmu` does not impute missing values, and it does not account for unobserved values within a
statistical model. Missing values are only *counted* (`pp.calculate_missingness`), used to define
filters, and left as `NaN` for untestable features in differential expression (`tl.run_de`), whose
documentation states it "does not impute missing values". Consequently the `missing_values` part as
defined (imputing a matrix, or handling unobserved values within the model) is not offered by the
tool: every criterion is "not claimed" and every feature row "not found".

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| MIS-STD-CHECKS | not claimed | No imputation or model-based missing-value functions exist, so there is nothing to check. See 1. |
| MIS-STD-OPTIONS | not claimed | No imputation entry point, so no error/ignore/impute choice is offered. See 2. |
| MIS-UNB-LABELS | not claimed | No imputation exists, so group-label use in imputation does not apply. See 3. |
| MIS-PRV-MARK | not claimed | The tool never imputes, so there are no imputed values to mark. See 4. |
| MIS-STD-TEST | not claimed | There is no imputation to test against known values or all-missing edges. See 5. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| matrix imputation | not found | |
| left-censored imputation (e.g. down-shifted normal, minimum) | not found | |
| kNN or random-forest imputation | not found | |
| missingness-mechanism-specific imputation, chosen per value or per protein | not found | |
| hierarchical or within-batch imputation | not found | |
| model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| (none) | |

# Details

## 1. MIS-STD-CHECKS: no functions of this part exist to check

`msmu` has no imputation function and no model that accounts for unobserved values. The
missing-value machinery is limited to counting missing entries for filtering and to leaving
untestable DE features as `NaN`. `run_de()`'s own documentation states this explicitly.

- [dea.md — "Missing values and test eligibility" (run_de does not impute)](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L26-L30)
- [_missingness.py — calculate_missingness counts, does not impute](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_missingness.py#L35-L115)
- [_de_base.py — sufficient_feature_mask only masks features by coverage](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_de_base.py#L13-L48)

## 2. MIS-STD-OPTIONS: no error/ignore/impute choice is offered

There is no user-facing entry point that fills missing entries, so a choice among "error on missing",
"ignore with a warning" and "impute" cannot be made. The public `pp` API exposes filtering,
missingness counting, normalisation, summarisation and batch correction, but no imputation.

- [_preprocessing/__init__.py — public preprocessing API (no imputation)](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/__init__.py#L17-L36)
- [dea.md — "run_de() does not impute missing values"](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L26-L30)

## 3. MIS-UNB-LABELS: no imputation uses group labels

Because the tool never imputes, the question of whether imputation uses group labels does not arise.
`group_obs` in `calculate_missingness` is used only to compute per-group *missingness ratios* for
filtering, not to impute values.

- [_missingness.py — group_obs drives per-group missing ratios, not imputation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_missingness.py#L83-L98)
- [filter.md — Missingness section (counting then filtering)](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L100-L115)

## 4. MIS-PRV-MARK: no imputed values to mark

`msmu` can store an externally produced imputed matrix in `.layers` (the Fulcher tutorial fills
protein intensities with the external PIMMS package), but it never generates or marks imputed values
itself. The DE path leaves unobserved-feature statistics as `NaN` rather than marking anything as
imputed.

- [data.md — .layers "such as imputed values" (from external tools)](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L35-L35)
- [tutorial index — imputation is provided by PIMMS, not msmu](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/2024_Fulcher/index.md#L9-L18)

## 5. MIS-STD-TEST: no imputation to test against known values or all-missing edges

The tests covering missing values assert the *counting* behaviour of `calculate_missingness`
(dense vs sparse, group ratios, decoys) and the *NaN* behaviour of `run_de`; there is no imputation
code, and therefore no correctness test against imputed values or an all-missing imputation edge.

- [test_preprocessing_missingness.py — counts, not imputation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_missingness.py#L57-L80)
- [test_tools_dea_edge_cases.py — DE returns NaN for untestable features](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_tools_dea_edge_cases.py#L22-L38)

# Defects noticed

none

# Not run

- The generated API-reference `.md` pages under `docs/reference` are produced at build time by
  `docs/gen_ref_pages.py` and are not committed to the repository, so function behaviour was read
  from the source docstrings rather than the rendered reference pages.
- No tool code was executed (per the read-only ground rules), so nothing was run to verify behaviour;
  all conclusions are source-traced from documentation, source and tests.
