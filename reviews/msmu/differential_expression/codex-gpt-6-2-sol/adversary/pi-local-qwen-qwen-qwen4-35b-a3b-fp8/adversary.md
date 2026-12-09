---
title: "msmu — Differential expression: adversary review"
author: "Wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: msmu
  part: differential_expression
  reviewed_report:
    harness: Codex (version unavailable)
    model: GPT-6
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: DEA-STD-SPEC
      outcome: "confirmed"
      reason: "The design matrix and weights stay internal and the guide never states error-distribution assumptions; the cited ranges say what the report claims. See 1."
    - criterion: DEA-STD-OUTPUT
      outcome: "confirmed"
      reason: "The moderated standard error is computed and discarded inside _fit_contrast; to_df and the guide expose no SE, CI or per-feature counts. See 2."
    - criterion: DEA-UNB-MULTIPLE
      outcome: "confirmed"
      reason: "Correction is applied and documented in both engines, but no page documents how upstream-imputed layer values affect the statistic. See 3."
    - criterion: DEA-PRV-INPUT
      outcome: "confirmed"
      reason: "The @log_provenance decorator records bound arguments, hashes the input MuData and stores the DeaResult hash on the input history; the cited test asserts it. See 4."
    - criterion: DEA-STD-TEST
      outcome: "confirmed"
      reason: "An independent search of tests/ finds no parameter-recovery, simulated-response or noiseless-exactness test; the cited tests only check R parity, weights and finiteness. See 5."
    - criterion: DEA-UNC-REPORT
      outcome: "confirmed"
      reason: "DeaResult carries no effect-size uncertainty field for either engine, and the documented result table lists only statistic, p_value and q_value. See 6."
  feature_checks:
    - label: "differential-expression testing"
      outcome: "confirmed"
      reason: "mm.tl.run_de() implements the documented DE path and the guide describes it. See 7."
    - label: "moderated t-test (limma or equivalent)"
      outcome: "confirmed"
      reason: "_fit_contrast computes an empirical-Bayes moderated t via inmoose lmFit/squeezeVar, as documented. See 8."
    - label: "linear or mixed-effects models"
      outcome: "confirmed"
      reason: "The linear side of the row is satisfied by the means-model lmFit with interaction and covariate columns; no mixed-effects model exists, but the row is disjunctive. See 9."
    - label: "peptide-level models"
      outcome: "confirmed"
      reason: "run_de is modality-generic over msmu's first-class peptide modality and the guide states it compares protein or peptide abundance, though no peptide-specific example exists. See 10."
    - label: "label-permutation Welch t-test"
      outcome: "confirmed"
      reason: "Implemented as a label permutation of Welch's t and documented in the stat_method table; no partlist row covers it. See 11."
    - label: "label-permutation Student t-test"
      outcome: "confirmed"
      reason: "Implemented as a label permutation of Student's t and documented; not covered by the moderated-t row, which requires variance moderation. See 11."
    - label: "label-permutation Wilcoxon rank-sum test"
      outcome: "confirmed"
      reason: "Implemented as a label permutation of the Wilcoxon rank-sum statistic and documented; no existing row covers it. See 11."
  not_run:
    - "Runtime behaviour, numerical calibration and provenance replay: the tool was not installed or executed, per the skill's read-only ground rule."
    - "The checked report's harness version and exact model identifier ('Codex version unavailable / GPT-6') could not be verified from the session."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: msmu
> Part: differential_expression
> Components, each to be cloned at the given version:
> - msmu: https://github.com/bertis-informatics/msmu at v0.4.5
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: msmu at `fafd424cfe6f96e45f34524878d6983b5c4d4d82` (tag v0.4.5; matches the report's pinned commit)
- Session read: the session shows the reviewer cloned the repo, read `docs/how-it-works/dea.md` in full, and read or grepped `msmu/_tools/_dea.py`, `msmu/_statistics/_limma.py`, `_de_base.py`, `_permutation.py`, `_statistics.py`, `msmu/_core/_provenance.py`, `_hashing.py`, `tests/test_tools_limma.py`, `tests/test_provenance.py`, `tests/test_tools_sparse_layer.py`, the regression/general standards, the part list, the DE tutorial notebook, and `docs/tutorials/2024_Fulcher/index.md`. It also parsed its own `harness.log` to reconstruct the command list and validated its report YAML with ruby. No tool code was installed or executed; every command is git, rg, sed, nl, cat, head or a self-check of the reviewer's own files. Every evidence link cited by the report falls in a range the session opened.
- Prompt check: "passed: the session's first user message equals the rendered prompt" (from input/prompt_check.txt)

# Headline

All 6 verdicts are confirmed and all 7 checked features (4 found, 3 new) are confirmed; no false claims and no duplicates were found. The reviewer opened every cited evidence range, ran nothing of the tool, and the report's claims survive re-verification at the pinned commit, including the negative claims (no parameter-recovery tests, no returned uncertainty). No injected or instruction-like text was found in the repository.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| DEA-STD-SPEC | ✗ | confirmed | Design/weights are internal and error assumptions are undocumented. See 1. |
| DEA-STD-OUTPUT | ✗ | confirmed | SE computed then discarded; no CI or per-feature counts in the result. See 2. |
| DEA-UNB-MULTIPLE | ✗ | confirmed | Correction documented and applied; imputed-layer effects undocumented. See 3. |
| DEA-PRV-INPUT | ✓ | confirmed | Provenance decorator links args, input hash and result hash. See 4. |
| DEA-STD-TEST | ✗ | confirmed | No recovery/simulated/noiseless tests exist. See 5. |
| DEA-UNC-REPORT | ✗ | confirmed | No effect-size uncertainty exposed by either engine. See 6. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| differential-expression testing | confirmed | run_de() is the documented DE entry point. See 7. |
| moderated t-test (limma or equivalent) | confirmed | Empirical-Bayes moderated t in _fit_contrast. See 8. |
| linear or mixed-effects models | confirmed | Linear means-model with covariates satisfies the disjunctive row. See 9. |
| peptide-level models | confirmed | Modality-generic run over msmu's peptide modality, per docs. See 10. |
| label-permutation Welch t-test | confirmed | New, implemented and documented. See 11. |
| label-permutation Student t-test | confirmed | New, implemented and documented. See 11. |
| label-permutation Wilcoxon rank-sum test | confirmed | New, implemented and documented. See 11. |

# Details

## 1. DEA-STD-SPEC: model specification and assumptions not returned or documented

`run_de` takes named `category`/`ctrl`/`expr`/`interaction`/`covariates` arguments and documents the log2 input requirement for limma (L364-L394), matching the report. `build_contrast` (_limma.py L110-L187) builds a cell-means design DataFrame and numeric weight vector internally; `LimmaEngine.test` (L319-L337) returns only `stat_method`, `moderated_t`, `p_value`, `q_value` plus `log2fc` and `contrast_label` — no design matrix, formula or weights. I searched the guide for an assumptions discussion: it covers missing values, methods, correction, interactions, but never states an error/normality assumption or its violation implications (RE1.4). RE4.4 (specification returned with results) is not met. Verdict ✗ confirmed; all three cited ranges were opened by the session.

- [Model arguments and input scale](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L364-L394)
- [Design and contrast construction](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L110-L187)
- [Public limma result assembly](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L319-L337)

## 2. DEA-STD-OUTPUT: standard error computed and discarded

`_fit_contrast` computes `standard_error = stdev_unscaled * sqrt(posterior_variance)` and `df_total` at _limma.py L235-L250, then returns only `(log2fc, moderated_t, p_value)` — the SE and df are discarded. `DeaResult.to_df` (_de_base.py L149-L162) exposes `features`, `repr_ctrl`, `repr_expr`, `pct_ctrl`, `pct_expr`, `log2fc`, `statistic`, `p_value`, `q_value`: no SE, no CI, no observation counts (only detection percentages, as the guide's results table at dea.md L110-L124 documents). RE4.2 is met via `log2fc` (the contrast coefficient), but RE4.3 and RE4.5 are not. Verdict ✗ confirmed.

- [Coefficient and internal standard error](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L235-L250)
- [Result columns](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_de_base.py#L128-L162)
- [Documented coverage percentages](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L110-L124)

## 3. DEA-UNB-MULTIPLE: correction covered, imputed-input influence not documented

Multiplicity is genuinely handled: `fit_limma` applies `PvalueCorrection.adjust` across estimable features (_limma.py L280-L300, default "bh"), and the permutation engine applies empirical FDR or R p.adjust methods to permutation p-values (_permutation.py L199-L219); the guide documents all of this (dea.md L45-L72). On the imputation half I checked for counter-evidence: dea.md says only that "`run_de()` does not impute missing values" (L30) and `min_pct` counts observed fraction; `DeaInputs.from_mudata` (_dea.py L91-L125) will read any user-supplied `layer` (e.g. a PIMMS-imputed layer) and pass its values through with no flag or guidance about their influence on eligibility or statistics. The Fulcher tutorial (index.md L16-L18) states its DE uses the observed matrix but does not generalize this into guidance. Nothing documents how imputed values affect the statistics, so RE-less criterion DEA-UNB-MULTIPLE fails on its second clause. Verdict ✗ confirmed.

- [Sample and layer selection](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L91-L125)
- [Limma correction](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L280-L300)
- [Permutation correction](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_permutation.py#L199-L219)
- [Observed matrix in the worked workflow](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/2024_Fulcher/index.md#L16-L18)

## 4. DEA-PRV-INPUT: provenance link verified

`run_de` is decorated with `@log_provenance` (_dea.py L340-L357). The decorator binds the signature with `apply_defaults()`, records all call arguments as `arguments/<name>` entities and serializes them into the event's `parameters` (_provenance.py L553-L585); `_entity` hashes the MuData argument when hashing is enabled (L476-L501), and the MuData hash covers obs/var/obsm/varm/obsp/varp, uns (minus `_log`), mod maps, X and layers (_hashing.py L258-L276). After the call, a `DeaResult` is recorded as `return/DeaResult` with its hash and the event log is stored on the input MuData's `uns["_log"]` (_provenance.py L646-L670). `test_dea_result_is_recorded_on_input` (test_provenance.py L306-L315) asserts the function name, role and hash equality for a Welch call. The method, contrast arguments and hashed input are all linked, so ✓ stands. I found no counter-evidence (e.g. no silent skip for run_de in the decorator).

- [Decorated DE entry point](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L340-L357)
- [Call arguments and input entities](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L553-L585)
- [Input hash coverage](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_hashing.py#L258-L276)
- [Output hash and history storage](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L646-L670)
- [DEA provenance assertion](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_provenance.py#L306-L315)

## 5. DEA-STD-TEST: no parameter-recovery or exactness tests

The cited tests are exactly as described: fixed datasets with stored R limma golden logFC/p-values at atol 1e-4 (test_tools_limma.py L17-L43, L74-L97), exact contrast-weight assertions (L102-L119), and a covariate test that only asserts feature count and `np.isfinite(res.log2fc).any()` (L192-L198). My own search of `tests/` for `recovery|noiseless|known effect|simulate` returns nothing beyond covariate mentions, confirming the report's negative claim: there is no test that generates data from a known model and recovers prespecified parameters (G5.6, RE7.0, RE7.1), and the sign-convention test (L124-L131) only checks direction, not recovered values. Verdict ✗ confirmed.

- [Fixed fixtures and R reference values](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_tools_limma.py#L17-L43)
- [Reference parity and exact contrast weights](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_tools_limma.py#L74-L119)
- [Covariate fit assertions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_tools_limma.py#L192-L198)

## 6. DEA-UNC-REPORT: no returned effect-size uncertainty

For limma the moderated SE and `df_total` exist only inside `_fit_contrast` (L235-L250) and are not stored on `LimmaResult` or `DeaResult`. For the permutation engines, `_perm_test` (_permutation.py L199-L227) returns p-values, q-values, the observed statistic and fold-change null percentiles (`fc_pct_1`, `fc_pct_5`) — guidance thresholds, not an effect-size uncertainty. `DeaResult` (_de_base.py L128-L143) has no SE/df/CI field for any engine, and the documented results table (dea.md L110-L124) lists only `statistic`, `p_value`, `q_value`. There is no returned uncertainty whose calibration could be assessed, so ✗ is confirmed.

- [Moderated t and total degrees of freedom](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L235-L250)
- [Permutation significance calculations](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_permutation.py#L199-L219)
- [Documented result fields](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L110-L124)

## 7. differential-expression testing: run_de is the DE entry point

`run_de` at _dea.py L409-L460 performs the four documented stages (input preparation via `DeaInputs.from_mudata`, engine `validate`/`test`, fold change, guidance line) and returns a `DeaResult`; dea.md L1-L23 documents exactly this comparison of protein or peptide abundance between conditions. The cited range L409-L445 shows stages 1-3; the label matches. Confirmed.

- [run_de body](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L409-L445)
- [Guide introduction](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L1-L23)

## 8. moderated t-test (limma or equivalent): empirical-Bayes moderation verified

`_fit_contrast` (_limma.py L213-L250) fits with inmoose `lmFit`/`contrasts_fit`, then computes `squeezeVar(sigma**2, df_residual)` and a moderated t `log2fc / (stdev_unscaled * sqrt(var_post))` — a t-statistic whose residual variance is moderated across features, matching the row scope. dea.md L32-L41 documents the moderated-t default with Smyth (2004)/Ritchie (2015) references. Confirmed.

- [_fit_contrast](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L213-L250)
- [Statistical methods documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L32-L41)

## 9. linear or mixed-effects models: linear side satisfied

The row is disjunctive ("linear or mixed-effects"). `build_contrast` supports covariate columns (numeric or dummy-coded, _limma.py L95-L107) and interaction cells, fitted by OLS `lmFit` — a linear model, documented at dea.md L74-L78. I found no mixed-effects/random-effects capability anywhere in the repo, but the linear branch alone satisfies the row. Confirmed, with the caveat that only the linear half is real.

- [Covariate design and contrast](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L213-L250)
- [Interactions and covariates documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L74-L78)

## 10. peptide-level models: modality-generic support, documented

`DeaInputs.from_mudata` (_dea.py L91-L125) selects whatever `modality` is given, and msmu's data model treats `peptide` as a first-class modality (docs/how-it-works/data.md L12); dea.md L1-L11 states DE compares "protein or peptide abundance". So running the documented models over peptide-level measurements is a supported, documented path. Caveat, noted rather than disputed: the support is generic — no test or tutorial example runs `run_de` on a peptide modality, and there is no peptide-specific model (the row's wording could imply one). The label "does what it says" at the level of the row scope ("estimates differential abundance using a model of peptide-level measurements"), so confirmed.

- [Modality/layer input selection](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L91-L125)
- [Guide on input and comparison](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L1-L11)

## 11. label-permutation Welch / Student / Wilcoxon tests: new and correctly labelled

`run_de(stat_method=...)` accepts `"welch"`, `"student"`, `"wilcoxon"` (_dea.py L349), routing through `PermutationEngine.test` (L219-L243) to `HypothesisTesting.test`, which dispatches to manual Welch (_statistics.py L92-L140), Student (L142-L170+) and `wilcoxon_rank_sum` implementations (dispatch at L75-L87); the observed statistic is ranked against a label-shuffled null in `_perm_test`. dea.md L36-L43 documents each as a "Label permutation of …" test. Labels are neutral and accurate. Duplication check against the partlist rows: "differential-expression testing" is the generic coverage row (the partlist also lists concrete methods as separate rows, e.g. the moderated t-test), and no existing row mentions permutation or non-moderated t tests — the moderated-t row explicitly requires variance moderation across features, which these lack. Not duplicates. Confirmed.

- [Permutation engine test path](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L219-L243)
- [Statistic dispatch](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_statistics.py#L75-L87)
- [Method table documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L36-L43)

# Not run

- Runtime behaviour, numerical calibration and provenance replay: the tool was not installed or executed, per the skill's read-only ground rule.
- The checked report's harness version and exact model identifier ("Codex (version unavailable) / GPT-6") could not be verified from the supplied session; the session's message payloads do not state them.