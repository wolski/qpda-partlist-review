---
title: "msmu — Missing values: adversary review"
author: "Wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: msmu
  part: missing_values
  reviewed_report:
    harness: "Codex version unavailable"
    model: "GPT-6"
  harness: "pi 1.8.0"
  model: "Qwen/Qwen4-35B-A3B-FP8"
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: "MIS-STD-CHECKS"
      outcome: "confirmed"
      reason: "NaN handled by coverage and rollup masks, no public option for Inf/undefined values. See 1."
    - criterion: "MIS-STD-OPTIONS"
      outcome: "confirmed"
      reason: "Only min_pct coverage and an external layer; no error/warning/impute policy. See 2."
    - criterion: "MIS-UNB-LABELS"
      outcome: "confirmed"
      reason: "The package contains no imputation code at all. See 3."
    - criterion: "MIS-PRV-MARK"
      outcome: "confirmed"
      reason: "msmu outputs model results, not an imputed matrix to mark. See 4."
    - criterion: "MIS-STD-TEST"
      outcome: "confirmed"
      reason: "No imputation exists to test; cited tests cover available-data edge cases. See 5."
  feature_checks:
    - label: "model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout)"
      outcome: "confirmed"
      reason: "run_de/to_protein/to_ptm exported; limma and matrix rollups handle NaN without filling. See 6."
  not_run:
    - "Runtime behaviour, tests and notebook execution were not checked; the adversary review is source-only, as required."
    - "inmoose and PIMMS internals (limma lmFit NaN behaviour, CollaborativeFilteringTransformer) were outside the pinned component and not inspected."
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

# Method

- Components cloned: msmu at `fafd424cfe6f96e45f34524878d6983b5c4d4d82` (tag v0.4.5, HEAD matches the report's pinned commit)
- Session read: the session shows the reviewer cloned the repo at v0.4.5, then ran only read-only inspection: `cat`/`sed -n`/`nl -ba` on the skill files, the part list, standards, `docs/how-it-works/dea.md`, `docs/how-it-works/summarization.md`, `docs/how-it-works/data.md`, `docs/tutorials/2024_Fulcher/index.md`, and `rg` over `msmu/`, `tests/`, `docs/` and the Fulcher notebook (`imput|missing|isnan|isfinite|min_pct|lmFit|...`), plus `git rev-parse HEAD` and `git status --short`, then wrote `report.md`. Every command in the report's Method list appears in the session; nothing of the tool was installed or executed, and no injected instructions were found in the repository.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

All five verdicts confirmed and the one found feature confirmed; no false claims and no disputes. The reviewer only read source at the pinned commit, opened every cited evidence range, and the cited lines say what the report claims.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| MIS-STD-CHECKS | ✗ | confirmed | Coverage and rollup checks use `np.isnan`; no public option handles `Inf`/undefined values (G2.16). See 1. |
| MIS-STD-OPTIONS | ✗ | confirmed | `run_de` offers only `min_pct` and `layer`; no error/ignore-with-warning/impute option (G2.14a–c). See 2. |
| MIS-UNB-LABELS | not claimed | confirmed | No imputation exists in the package; imputation is delegated to external PIMMS in a tutorial. See 3. |
| MIS-PRV-MARK | not claimed | confirmed | msmu returns per-feature statistics, not an imputed matrix requiring observed/imputed marks. See 4. |
| MIS-STD-TEST | not claimed | confirmed | There is no imputation to test; cited tests cover available-data edge cases. See 5. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout) | confirmed | `run_de` with limma and `median_polish`/`directlfq` rollups handle unobserved values without filling the matrix. See 6. |

# Details

## 1. MIS-STD-CHECKS: NaN handled, Inf unaddressed

Checked all four cited ranges at the pinned commit. `_dea.py` L94-L104 shows `from_mudata` restoring sparse absences as `NaN` (comment at L102-L104). `_de_base.py` L35-L46 shows the coverage check counting `~np.isnan` per cell with `min_pct` and a residual-df requirement. `_summarisation.py` L384-L401 shows the median-polish masks built on `np.isnan`. `_dea.py` L342-L354 shows the full `run_de` signature, which has no option concerning `Inf` or undefined values, and a package-wide `rg` finds no `Inf` policy on these paths (the only `isfinite` uses are plotting, hashing, TMT channel masks and a log-scale sanity warning). G2.16 asks for options to ignore or remove undefined values including `Inf`; the verdict ✗ rests on the documented public entry point, so it is confirmed. The session shows the reviewer read all of these files.

- [Sparse input handling](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L94-L104)
- [Coverage check](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_de_base.py#L35-L46)
- [Median-polish observation mask](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L384-L401)
- [Differential-expression arguments](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L342-L354)

## 2. MIS-STD-OPTIONS: no missing-value handling policy

Checked the three cited ranges. `docs/how-it-works/dea.md` L26-L34 documents `min_pct` eligibility and states "`run_de()` does not impute missing values"; `_dea.py` L365-L374 documents the `layer` and `min_pct` parameters; the Fulcher tutorial index L12-L18 describes the external PIMMS-imputed layer. The `run_de` signature (verified at L341-L356) offers no error-on-missing or ignore-with-warning option, and G2.14a–c options are absent from the public API. The verdict ✗ is grounded in the documented design, so it is confirmed.

- [Missing-value eligibility](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L26-L34)
- [Layer and coverage parameters](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L365-L374)
- [External imputed layer](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/2024_Fulcher/index.md#L12-L18)

## 3. MIS-UNB-LABELS: no imputation in the tool

Searched the package for imputation: `rg -in 'imput' src/msmu/msmu` returns nothing; imputation appears only in documentation and the external-PIMMS tutorial. The cited ranges check out: `_dea.py` L292-L307 shows contrast construction and the coverage/contrast wiring, and `_limma.py` L280-L289 shows the eligible rows handed to the fit with no fill step. With no imputation implemented, "not claimed" is the correct verdict for a criterion about imputation and group labels.

- [Contrast and coverage wiring](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L292-L307)
- [Handoff to the fit](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L280-L289)

## 4. MIS-PRV-MARK: no imputed matrix in the output

`_limma.py` L280-L300 (verified) builds `LimmaResult` with per-feature log2fc, moderated t, p- and q-values, NaN where not estimable — no cell-level matrix is returned, so there are no output values to mark as observed or imputed. The notebook ranges cited as context also check out: L1470-L1473 separates observed from filled positions for plotting and L1552 assigns the PIMMS result to a separate `imputed` layer, but both belong to the external tutorial, not to msmu output. "not claimed" confirmed.

- [Limma result construction](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L280-L300)
- [Notebook position comparison](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/2024_Fulcher/02_impute_protein_data.ipynb#L1470-L1473)
- [Notebook layer assignment](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/2024_Fulcher/02_impute_protein_data.ipynb#L1552-L1552)

## 5. MIS-STD-TEST: nothing imputed to test

The criterion tests imputation against known values and edge cases. There is no imputation in the package (see 3), so "not claimed" is correct. The cited tests, which the report uses only as context for available-data behaviour, check out: `test_tools_limma.py` L164-L184 asserts a low-coverage feature is `NaN` under `min_pct=0.5` and a partially observed feature is tested under the default; `test_preprocessing_summarisation.py` L106-L132 covers a fully missing sample and all-NaN rows, L154-L157 covers an all-NaN matrix; the notebook L140-L147 builds simulated-missingness train/validation splits.

- [Limma coverage assertions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_tools_limma.py#L164-L184)
- [Median-polish edge assertions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_summarisation.py#L106-L132)
- [Entirely missing matrix assertion](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_summarisation.py#L154-L157)
- [Tutorial split construction](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/2024_Fulcher/02_impute_protein_data.ipynb#L140-L147)

## 6. Found feature: model-based handling without an imputed matrix

Verified the implementation exists and is public: `run_de` is exported from `msmu/_tools/__init__.py` and `to_protein`/`to_ptm` from `msmu/_preprocessing/__init__.py`, with `agg_method` supporting the matrix rollups. `_limma.py` L213-L226 (verified) hands the eligible matrix to inmoose `lmFit` without filling; `_summarisation.py` L673-L679 (verified) dispatches `median_polish`/`directlfq` per group over the full submatrix. The documentation links check out: `docs/how-it-works/dea.md` L26-L34 documents eligibility without imputation and `docs/how-it-works/summarization.md` L24-L39 documents the matrix rollups and their three missing-value rules. Unobserved values are accounted for in the fit and rollup models with no filled matrix, matching the feature row's scope.

- [limma fit path](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L213-L226)
- [Rollup dispatch](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L673-L679)
- [Rollup documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L24-L39)

# Not run

- Runtime behaviour, tests and notebook execution were not checked; the adversary review is source-only, as required by the skill.
- inmoose and PIMMS internals (how `lmFit` treats NaN, `CollaborativeFilteringTransformer`) were outside the pinned component and not inspected.
- The report's "unclear" and "not found" feature rows were not checked, per the skill (only "found" and new features are checked).