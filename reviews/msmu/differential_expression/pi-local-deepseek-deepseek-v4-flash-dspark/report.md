---
title: "msmu — Differential expression: AI-assisted part review"
author: "wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: msmu
  part: differential_expression
  components:
    - name: msmu
      repository: https://github.com/bertis-informatics/msmu
      version: v0.4.5
      commit: fafd424cfe6f96e45f34524878d6983b5c4d4d82
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: DEA-STD-SPEC
      verdict: "✗"
      reason: "Assumptions are documented (RE1.4), but the model specification is not returned with the results — DeaResult carries only a contrast label, not a formula/design (RE4.4), and there is no formula interface (RE1.0). See 1."
    - criterion: DEA-STD-OUTPUT
      verdict: "✗"
      reason: "log2fc (the contrast coefficient) is returned, but standard errors/confidence intervals (RE4.3) and per-feature observation counts (RE4.5) are not; pct_ctrl/pct_expr are percentages, not counts. See 2."
    - criterion: DEA-UNB-MULTIPLE
      verdict: "✓"
      reason: "Multiple testing is controlled (R p.adjust family and a permutation-based empirical FDR) and documented; run_de does not impute, so no imputed values influence the test statistics. See 3."
    - criterion: DEA-PRV-INPUT
      verdict: "✗"
      reason: "DeaResult carries a contrast label and derived summaries, but not the model specification, the full contrast, or the input values; provenance (parameters + input hashes) is recorded separately on the input MuData. See 4."
    - criterion: DEA-STD-TEST
      verdict: "✗"
      reason: "Tests verify against R limma golden values and edge cases, but there are no parameter-recovery tests on data with known effects (G5.6) and no noiseless exact-relationship tests (RE7.0/RE7.1). See 5."
    - criterion: DEA-UNC-REPORT
      verdict: "✗"
      reason: "The output reports p-values, q-values and a test statistic, but no standard errors, degrees of freedom or confidence intervals. See 6."
  features:
    - label: differential-expression testing
      status: "found"
      implementation: "mm.tl.run_de(mdata, modality=..., category=..., ctrl=..., expr=...) — the public DE entry point (exported as tl.run_de)."
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L340-L460"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L1-L9"
    - label: moderated t-test (limma or equivalent)
      status: "found"
      implementation: "mm.tl.run_de(stat_method='limma') — empirical-Bayes moderated-t via inmoose."
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L213-L250"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L34-L41"
    - label: linear or mixed-effects models
      status: "found"
      implementation: "mm.tl.run_de(stat_method='limma') — a means-model linear design (lmFit), including interaction (difference-in-differences) and covariate-adjusted contrasts."
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L110-L187"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L74-L78"
    - label: peptide-level models
      status: "unclear"
      note: "run_de can be pointed at a peptide-level modality via the `modality` parameter, so peptide-level measurements can be the model response, but it applies the same feature-wise limma/permutation engine rather than a dedicated peptide-level modelling approach; no documentation describes a distinct peptide-level model."
    - label: Bayesian models
      status: "not found"
  new_features:
    - label: label-permutation test
      implementation: "mm.tl.run_de(stat_method='welch' | 'student' | 'wilcoxon', n_resamples=...) — a label-permutation test of a two-group statistic with an empirical FDR by default."
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L168-L243"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L38-L43"
  defects:
    - summary: "The StatTestResult docstring describes pct_ctrl / pct_expr as 'Percentage of non-zero values', but the code computes the percentage of non-missing (non-NaN) values, so a measured zero is counted as observed while the docstring implies it would not be."
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_de_base.py#L86-L87"
  not_run:
    - "Nothing of msmu or its dependencies was installed or executed; tests were read, never run. All evidence is source-traced from the checked-out commit."
    - "The auto-generated docs/reference/tl/run_de.md (referenced from docs/how-it-works/dea.md) is not in the repository; it is produced by mkdocs at build time, so the run_de docstring in the source was used as the API documentation."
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

# Skill

qpda-review, from local plugin at `<repository>/skills/qpda-review/SKILL.md` (references/partlist.md, references/report-template.md, references/standards/*.md).

# Method

- Components cloned: msmu at commit `fafd424cfe6f96e45f34524878d6983b5c4d4d82` (the annotated tag `v0.4.5` resolves to this commit).
- Commands run, verbatim, with their exit status:
  - `git clone --depth 1 --branch v0.4.5 https://github.com/bertis-informatics/msmu src/msmu` (exit 0; the tag is annotated, so HEAD detached at the underlying commit)
  - `git -C src/msmu rev-parse HEAD` → `fafd424cfe6f96e45f34524878d6983b5c4d4d82` (exit 0)
  - `git -C src/msmu ls-remote https://github.com/bertis-informatics/msmu | grep -i "v0.4.5"` → `bb13d348d3b5c53a5d0030fdc69c7203807a2514 refs/tags/v0.4.5` and `fafd424cfe6f96e45f34524878d6983b5c4d4d82 refs/tags/v0.4.5^{}` (exit 0)
  - Read-only inspection: `ls`, `find`, `cat`, `grep`, `rg`, `nl -ba` for the reviewed files.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

The differential-expression part is implemented by `mm.tl.run_de()`, which compares two (or, via limma interaction/covariates, more complex) groups with a default empirical-Bayes moderated-t engine (limma via inmoose) or an opt-in label-permutation test (welch/student/wilcoxon), with selectable multiple-testing correction and a fold-change guidance line. The design is well documented and the limma path is validated against R limma golden values, but the returned `DeaResult` exposes p-values, a statistic and fold changes only: the model specification, standard errors/degrees of freedom/confidence intervals, per-feature observation counts and a direct link to the input values are not returned, and the tests lack parameter-recovery and noiseless-relationship coverage.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| DEA-STD-SPEC | ✗ | Assumptions documented (RE1.4), but model specification not returned with results (RE4.4); no formula interface (RE1.0). See 1. |
| DEA-STD-OUTPUT | ✗ | Coefficient returned, but no SE/CI (RE4.3) or per-feature observation counts (RE4.5). See 2. |
| DEA-UNB-MULTIPLE | ✓ | Multiple testing controlled and documented; run_de does not impute, so no imputed values. See 3. |
| DEA-PRV-INPUT | ✗ | Result does not link to the model, the full contrast, or the input values. See 4. |
| DEA-STD-TEST | ✗ | Golden-value and edge-case tests only; no parameter-recovery (G5.6) or noiseless-relationship (RE7.0/RE7.1) tests. See 5. |
| DEA-UNC-REPORT | ✗ | Only p-values, q-values and a statistic; no SE, df, or CI. See 6. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| differential-expression testing | found | [mm.tl.run_de](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L340-L460), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L1-L9) |
| moderated t-test (limma or equivalent) | found | [mm.tl.run_de(stat_method="limma")](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L213-L250), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L34-L41) |
| linear or mixed-effects models | found | [mm.tl.run_de(stat_method="limma")](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L110-L187), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L74-L78) |
| peptide-level models | unclear | run_de can target a peptide-level modality, but it is the same feature-wise engine; no dedicated peptide-level model is documented. |
| Bayesian models | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| label-permutation test | [mm.tl.run_de(stat_method="welch"/"student"/"wilcoxon", n_resamples=...)](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L168-L243), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L38-L43) |

# Details

## 1. DEA-STD-SPEC: model specification and assumptions documented and returned

The assumptions of the DEA step are documented: `min_pct` semantics and the statement that `run_de()` does not impute are described in `docs/how-it-works/dea.md`, and the `run_de` docstring documents `log_transformed` ("Limma expects log2-transformed input"), the stat methods and the correction options. This satisfies RE1.4 (documenting input assumptions).

However, the model specification is not returned with the results. `run_de` returns a `DeaResult` whose fields are `stat_method`, `ctrl`, `expr`, `features`, `repr_ctrl/expr`, `pct_ctrl/expr`, `log2fc`, `statistic`, `p_value`, `q_value`, `contrast_label` and the fold-change guidance lines — but no design matrix, formula, contrast vector or covariate list. Only `contrast_label` (a human-readable string such as "B vs A" or "(c vs d) interaction across treat: a vs b") is carried back, and for a covariate-adjusted contrast the label does not record which covariates were used (the label is built before covariates are appended). The actual means-model design and contrast weights are built in `build_contrast` and used only inside the fit. There is also no formula interface (RE1.0): the comparison is expressed through domain arguments (`category`, `ctrl`, `expr`, `interaction`, `interaction_levels`, `covariates`).

- [run_de signature/return, DeaResult fields](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L340-L403)
- [DeaResult dataclass fields](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_de_base.py#L127-L147)
- [build_contrast builds the design and contrast internally; label set before covariates](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L110-L187)
- [Documented assumptions (log2 input, min_pct, no imputation)](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L26-L30)

## 2. DEA-STD-OUTPUT: coefficients, standard errors, observation counts

`to_df()` returns `log2fc` (the contrast coefficient) and `statistic` (moderated t for limma, or the observed parametric statistic for the permutation path), so a coefficient is reported (RE4.2). But there is no standard error or confidence interval column: `_fit_contrast` computes `standard_error` and `df_total` internally to derive the moderated t and p-value, yet neither is carried into `LimmaResult` or `DeaResult`. There is also no per-feature number of observations: the output has `pct_ctrl`/`pct_expr` (percentage of samples with a non-missing value), not a count, so RE4.5 (`nobs`) is not met.

- [to_df output columns](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_de_base.py#L149-L162)
- [limma computes SE and df internally but returns only log2fc/moderated_t/p/q](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L244-L250)
- [pct computed as percentage of non-missing, not count](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_statistics.py#L253-L256)
- [Documented result columns](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L112-L124)

## 3. DEA-UNB-MULTIPLE: multiple testing control and imputation influence

Multiple testing is controlled and documented. `p_adjust` exposes R's `p.adjust` family (`bh`, `by`, `bonferroni`, `holm`, `hochberg`, `hommel`) applied to the non-missing p-values via `PvalueCorrection.adjust`, plus a permutation-based empirical FDR (`PvalueCorrection.empirical`) for the permutation engines; `"auto"` resolves to `"bh"` for limma and `"empirical"` for permutation. The choice and its meaning are documented, including that family-wise methods write adjusted p-values into `q_value` rather than FDR-based q-values. The `run_de` documentation explicitly states that the tool does not impute missing values, so there are no imputed values entering the test statistics whose influence would need documenting — the missing-value consequence (untestable features get `NaN` in `p_value`/`q_value`) is documented instead.

- [PvalueCorrection.adjust (R p.adjust family)](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_multiple_test_correction.py#L41-L72)
- [PvalueCorrection.empirical (permutation FDR)](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_multiple_test_correction.py#L213-L259)
- [Documented p_adjust options and no-imputation statement](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L26-L30)
- [Documented empirical FDR estimator](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L64-L72)

## 4. DEA-PRV-INPUT: result link to model, contrast and input values

The `DeaResult` carries `contrast_label` (a description of the comparison), `stat_method`, `ctrl`/`expr`, `features`, and derived summary values, but it does not carry the model specification (design matrix / contrast vector / covariate list) nor a reference to the input values that produced it. `run_de` is decorated with `@log_provenance`, which records the call parameters (including the model arguments) and hashes of the input `MuData` in that object's `uns['_log']`; this provenance is stored on the input container, not on the returned `DeaResult`. The result therefore links to the contrast only via a human-readable label, and does not itself link to the model or the input values.

- [DeaResult has no model/input link, only contrast_label and summaries](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_de_base.py#L127-L147)
- [run_de decorated with log_provenance; returns DeaResult, not the mdata](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L340-L403)
- [Provenance event records parameters and input hashes](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L570-L585)
- [Provenance log stored in the input MuData's uns['_log']](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L646-L666)

## 5. DEA-STD-TEST: parameter recovery and noiseless relationships

The tests for the DEA engines validate behaviour and correctness: the limma path is checked against R limma 3.62 golden values on fixed datasets (main effect and interaction), the correction methods are checked against transcribed R `p.adjust` references, and edge cases (too-few samples, low coverage, unknown levels, invalid methods) are covered. There are, however, no parameter-recovery tests that simulate data with known effect sizes and verify the recovered coefficients (G5.6), and no tests with noiseless exact relationships between predictors and response or that reject perfectly noiseless input (RE7.0 / RE7.1). The golden-value comparisons are correctness tests against a reference implementation, not parameter recovery.

- [limma golden-value tests vs R limma](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_tools_limma.py#L76-L97)
- [p.adjust parity tests](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_statistics_multiple_test_correction.py#L140-L144)
- [Edge-case tests (too few samples, low coverage, unknown levels)](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_tools_dea_edge_cases.py#L25-L42)

## 6. DEA-UNC-REPORT: calibrated, documented uncertainty

The reported per-feature output is `log2fc`, `statistic`, `p_value` and `q_value`. No standard error, degrees of freedom or confidence interval is reported; `_fit_contrast` computes the standard error and total degrees of freedom but returns only the moderated t and p-value, and the permutation path reports the observed parametric statistic and an empirical p-value. The uncertainty conveyed to the user is therefore p-values/q-values and a test statistic, not a calibrated interval.

- [limma returns log2fc/moderated_t/p/q only; SE and df not surfaced](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L244-L250)
- [DeaResult fields: no SE/df/CI](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_de_base.py#L127-L147)
- [Documented result columns: log2fc, statistic, p_value, q_value only](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L114-L122)

# Defects noticed

- The `StatTestResult` docstring states that `pct_ctrl` / `pct_expr` are the "Percentage of non-zero values in the control group", but `_get_pct_expression` computes the percentage of non-missing (non-NaN) values (`np.sum(~np.isnan(arr), axis=0) / arr.shape[0] * 100`). A measured zero is therefore counted as observed while the docstring implies it would not be. The `docs/how-it-works/dea.md` table correctly describes these columns as the percentage of samples with an observed value, so the source docstring is the inconsistent one.
  - Evidence: [StatTestResult docstring (non-zero)](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_de_base.py#L86-L87) and [`_get_pct_expression` (non-missing)](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_statistics.py#L253-L256)

# Not run

- Nothing of msmu or its dependencies was installed or executed; tests were read, never run. All evidence is source-traced from the checked-out commit.
- The auto-generated `docs/reference/tl/run_de.md` (linked from `docs/how-it-works/dea.md`) is not present in the repository at this commit; it is produced by mkdocs at build time, so the `run_de` docstring in the source was used as the API documentation.
