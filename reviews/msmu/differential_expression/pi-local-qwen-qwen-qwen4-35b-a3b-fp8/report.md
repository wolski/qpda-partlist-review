---
title: "msmu — Differential expression: AI-assisted part review"
author: "qpda part-review reviewer (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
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
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: DEA-STD-SPEC
      verdict: "✗"
      reason: "Specification and assumptions are documented (dea.md, docstrings, Smyth/Ritchie/Colange references), but the returned DeaResult carries only stat_method and a contrast label — not the design, covariates or assumptions. See 1."
    - criterion: DEA-STD-OUTPUT
      verdict: "✗"
      reason: "Coefficients (log2fc) are reported, but no standard errors or confidence intervals appear in any output, and per-feature observation counts appear only as per-group detection percentages. See 2."
    - criterion: DEA-UNB-MULTIPLE
      verdict: "✓"
      reason: "Multiple testing is controlled via a documented p_adjust family and tested against R's p.adjust; the imputed-value clause is inapplicable because msmu never imputes and run_de documents that. See 3."
    - criterion: DEA-PRV-INPUT
      verdict: "✗"
      reason: "The result keeps a contrast label and the call parameters are logged on the MuData, but the returned result links to neither the model nor the input values, and replay does not support run_de. See 4."
    - criterion: DEA-STD-TEST
      verdict: "✓"
      reason: "Limma results are regression-tested against R limma 3.62 golden values, t-tests and corrections against exact hand-computed and R-transcribed references. See 5."
    - criterion: DEA-UNC-REPORT
      verdict: "✗"
      reason: "Reported uncertainty is p/q-values and a test statistic only; standard errors and degrees of freedom are computed internally but never reported, and no confidence intervals exist. See 6."
  features:
    - label: "differential-expression testing"
      status: "found"
      implementation: "mm.tl.run_de()"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L340-L357"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L1-L24"
    - label: "moderated t-test (limma or equivalent)"
      status: "found"
      implementation: "run_de(stat_method=\"limma\") -> LimmaEngine -> fit_limma via inmoose lmFit/contrasts_fit/squeezeVar"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L213-L250"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L32-L43"
    - label: "linear or mixed-effects models"
      status: "found"
      implementation: "run_de(stat_method=\"limma\", interaction=..., covariates=...) -> build_contrast (means-model design) + lmFit; no mixed-effects model is offered"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L110-L211"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L74-L78"
    - label: "peptide-level models"
      status: "found"
      implementation: "run_de(modality=\"peptide\", ...) — any MuData modality can be tested; documentation states protein or peptide abundance"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L92-L125"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L1-L5"
    - label: "Bayesian models"
      status: "unclear"
      note: "msmu offers an empirical-Bayes moderated-t (limma via inmoose, documented as 'Empirical-Bayes moderated-t' with the eBayes/squeezeVar mechanism described in the module docstring), which is a Bayesian-flavoured shrinkage estimator, but no fully Bayesian model (no prior specification, MCMC or posterior sampling) exists in the package. Whether this partial match counts is for the maintainers to decide."
  new_features:
    - label: "permutation-based empirical FDR estimation"
      implementation: "run_de(p_adjust=\"empirical\") -> PvalueCorrection.empirical"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_multiple_test_correction.py#L191-L259"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L64-L72"
    - label: "fold-change guidance line from the permutation null"
      implementation: "run_de result fields fc_pct_1/fc_pct_5 -> compute_fc_guidance_line (limma path) or permutation-shuffle byproduct"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_fc_threshold.py#L57-L75"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_de_base.py#L108-L124"
  defects:
    - summary: "StatTestResult docstring lists attributes (ctrl, expr, features, median_ctrl, median_expr, pct_ctrl, pct_expr, log2fc) that are not fields of the dataclass; only stat_method, statistic, p_value, q_value exist (those other names live on DeaResult)."
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_de_base.py#L75-L104"
    - summary: "PvalueCorrection.empirical docstring says pi0 uses 'Storey's method (default)', but the code uses the permutation-exceedance estimator estimate_pi0_null and the Storey pi0 path is commented out; separately, p_adjust='storey' is rejected by run_de although the PvalueCorrection class docstring lists storey as a method."
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_multiple_test_correction.py#L197-L236"
  not_run:
    - "No tests were executed (read-only review); the R-limma golden values and R p.adjust parity in the test files were read, not run."
    - "The claim that inmoose reproduces R limma bit-for-bit could not be verified; only the module documentation and the golden-value tests describing it were read."
    - "The generated API reference pages (docs/reference/...) are not present in the repository at this tag (built by docs/gen_ref_pages.py at site build), so run_de's rendered API page could not be checked in-repo; docstrings were reviewed instead."
    - "Tutorials were inspected only where they touch differential expression (docs/tutorials/dea.ipynb); other tutorial notebooks were not reviewed in full."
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

qpda-review, local plugin at `<repository>/skills/qpda-review` (commit not recorded in the skill directory).

# Method

- Components cloned: msmu at fafd424cfe6f96e45f34524878d6983b5c4d4d82 (tag v0.4.5)
- Commands run, verbatim, with their exit status:
  - `git clone --depth 1 --branch v0.4.5 https://github.com/bertis-informatics/msmu src/msmu && git -C src/msmu rev-parse HEAD` — exit 0 (HEAD fafd424cfe6f96e45f34524878d6983b5c4d4d82)
  - `git -C src/msmu rev-parse HEAD` — exit 0
  - `ls -R`, `find msmu tests -type f`, `wc -l ...`, `grep -n ...`, `nl -ba ...`, `sed -n ...`, `head`, reading `README.md`, `docs/how-it-works/dea.md`, `docs/how-it-works/inference.md`, `docs/nav.md`, `msmu/_tools/_dea.py`, `msmu/_statistics/_de_base.py`, `msmu/_statistics/_limma.py`, `msmu/_statistics/_permutation.py`, `msmu/_statistics/_statistics.py`, `msmu/_statistics/_multiple_test_correction.py`, `msmu/_statistics/_fc_threshold.py`, `msmu/_core/_provenance.py`, `msmu/_core/_replay.py`, `msmu/__init__.py`, `msmu/_tools/__init__.py`, and the DE-related test files — all exit 0 (one `grep` for "imput" in `msmu/` exited 1, meaning no matches)
  - `env | grep -i "^PI_"`, `pi --version` — exit 0 (harness metadata)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

msmu performs differential expression through a single entry point, `mm.tl.run_de()`, offering a limma moderated-t engine (via inmoose) as the default and label-permutation Welch/Student/Wilcoxon engines, with a documented multiple-testing family, interaction and covariate designs, and strong regression tests against R limma 3.62 and R's `p.adjust`. The statistical core is well tested and well documented, but the returned `DeaResult` is a flat table of effect sizes and p/q-values: it carries no standard errors, confidence intervals or degrees of freedom, and links back only weakly to the model and input values. Verdicts are therefore mixed: strong on testing and multiple-testing control, weak on result completeness and provenance.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| DEA-STD-SPEC | ✗ | Documented specification and assumptions, but the design/covariates/assumptions are not returned with the result. See 1. |
| DEA-STD-OUTPUT | ✗ | Coefficients yes; standard errors/confidence intervals no; observation counts only as detection percentages. See 2. |
| DEA-UNB-MULTIPLE | ✓ | Multiple testing controlled and documented; imputation clause inapplicable (no imputation anywhere). See 3. |
| DEA-PRV-INPUT | ✗ | Result keeps only a contrast label; no link to model or input values; replay unsupported for run_de. See 4. |
| DEA-STD-TEST | ✓ | Golden-value tests vs R limma 3.62, exact t-test values, R p.adjust parity. See 5. |
| DEA-UNC-REPORT | ✗ | Uncertainty reported as p/q-values only; SE/df computed internally but not returned; no CIs. See 6. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| differential-expression testing | found | [mm.tl.run_de()](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L340-L357), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L1-L24) |
| moderated t-test (limma or equivalent) | found | [stat_method="limma" → LimmaEngine → fit_limma/_fit_contrast](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L213-L250), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L32-L43) |
| linear or mixed-effects models | found | [build_contrast means-model design + covariates, fit by lmFit](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L110-L211), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L74-L78) |
| peptide-level models | found | [run_de(modality=...) over any modality](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L92-L125), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L1-L5) |
| Bayesian models | unclear | Empirical-Bayes moderated-t is offered and documented as such; no fully Bayesian model exists (see Details 7) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| permutation-based empirical FDR estimation | [p_adjust="empirical" → PvalueCorrection.empirical](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_multiple_test_correction.py#L191-L259) |
| fold-change guidance line from the permutation null | [compute_fc_guidance_line → fc_pct_1/fc_pct_5](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_fc_threshold.py#L57-L75) |

# Details

## 1. DEA-STD-SPEC: model specification and assumptions documented, but not returned with the result

The model design is documented well. `docs/how-it-works/dea.md` describes the comparison in domain terms (obs column, ctrl/expr, interactions, covariates) and cites Smyth (2004), Ritchie et al. (2015) and Colange et al. (2025) for the limma engine; the `run_de` docstring documents every parameter and states the input assumption "Limma expects log2-transformed input". There is no formula interface (RE1.0): the design is expressed through `category`/`ctrl`/`expr`/`interaction`/`covariates` arguments and a one-hot means-model design built internally ([build_contrast](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L110-L155)); the documentation explains the comparison in these domain terms but does not explicitly state reasons for not offering a formula interface (RE4.4's `formula()` accessor has no counterpart).

The gap is the "returned with the results" half of the criterion. The returned [DeaResult](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_de_base.py#L128-L147) holds `stat_method` and a human-readable `contrast_label` (e.g. `"B vs A"`), but not the design matrix, the covariate columns used, the interaction levels, the `min_pct` setting or the `log_transformed` assumption. [to_df()](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_de_base.py#L149-L162) likewise returns only per-feature columns. Half met (documented yes, returned no) → ✗.

- [docs/how-it-works/dea.md — methods, references](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L32-L43)
- [run_de signature and docstring (log2 assumption)](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L340-L380)
- [DeaResult fields and to_df](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_de_base.py#L128-L162)

## 2. DEA-STD-OUTPUT: coefficients yes, standard errors/confidence intervals no, observation counts only as percentages

The output table is fixed and documented: `features`, `repr_ctrl`, `repr_expr`, `pct_ctrl`, `pct_expr`, `log2fc`, `statistic`, `p_value`, `q_value` ([to_df](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_de_base.py#L149-L162), documented in [dea.md Results](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L110-L124)).

- RE4.2 (coefficients): met — `log2fc` is the contrast coefficient ([_fit_contrast](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L213-L250) returns it from `contrasts_fit`).
- RE4.3 (confidence intervals on coefficients): not met anywhere. The limma fit computes a standard error and total degrees of freedom internally ([_limma.py L238-L248](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L238-L248)) but returns only `log2fc`, moderated t and p-value; no `confint`-like accessor exists and `LimmaResult` has no SE/CI fields.
- RE4.5 (numbers of observations per feature): only partially represented — `pct_ctrl`/`pct_expr` report the percentage of samples with an observed value per group ([_get_pct_expression](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_statistics.py#L253-L256)), not observation counts.

RE4.2 is met while RE4.3 is not met at all → ✗.

- [LimmaResult / fit_limma outputs](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L253-L299)
- [documented result columns](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L114-L122)

## 3. DEA-UNB-MULTIPLE: multiple testing controlled and documented; imputation clause inapplicable

Multiple testing is an explicit, documented user choice: `p_adjust` selects among `"auto"`, `"empirical"` (permutation FDR), and the R `p.adjust` family (bh/by/bonferroni/holm/hochberg/hommel), applied identically by both engines through [PvalueCorrection.adjust](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_multiple_test_correction.py#L42-L76) / [PvalueCorrection.empirical](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_multiple_test_correction.py#L191-L259), and explained in [dea.md "Multiple testing and correction"](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L45-L62). Validation of the choice is explicit ([_validate_p_adjust](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L498-L520)), including an engine-specific error for `empirical` under limma, and the permutation path even warns when a design's permutation count floors the attainable q-value ([min_achievable_q](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_permutation.py#L29-L57)). The corrections are tested against transcribed R `p.adjust` references ([test_adjust_matches_r_padjust](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_statistics_multiple_test_correction.py#L140-L152)) and against hand-computed empirical-FDR values ([test_empirical](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_statistics_multiple_test_correction.py#L61-L75)).

The criterion's imputation clause does not apply: a search of the `msmu` package found no imputation code, and [dea.md](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L26-L30) states "`run_de()` does not impute missing values", with untestable features kept as NaN. There are therefore no imputed values whose influence on test statistics needs documenting. The first clause is fully met and the second is inapplicable → ✓.

- [p_adjust documentation table](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L45-L62)
- [no-imputation statement](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L26-L30)
- [R p.adjust parity test](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_statistics_multiple_test_correction.py#L140-L152)

## 4. DEA-PRV-INPUT: the result does not link to the model or the input values

`run_de` is decorated with [`@log_provenance`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L340-L341), which records the call (function name, serialised scalar parameters such as `modality`, `category`, `ctrl`, `expr`, `covariates`, timing, environment) as an event on the input `MuData`'s `_log` ([_provenance.py event construction](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L573-L585)). So the *container* keeps a record of which comparison was run, and the input values remain in that same container.

But the criterion is about each *result*: the returned [DeaResult](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_de_base.py#L128-L147) carries `stat_method` and a `contrast_label` string (the contrast, in loose form) but no reference to the design/covariates (the model) and no reference to the input matrix or the `MuData` that produced it; once detached from the container, the result cannot be traced back. Moreover, `replay` explicitly does not support non-`MuData` returns ([_replay.py L271-L272](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L262-L275)), so the recorded `run_de` call cannot be rerun through the replay machinery either. → ✗.

- [DeaResult fields (contrast label only)](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_de_base.py#L128-L147)
- [provenance event records call parameters on the MuData](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L573-L585)
- [replay: non-MuData returns unsupported](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L262-L275)

## 5. DEA-STD-TEST: models tested against known results and parameter recovery

The DE tests are regression tests against external references and hand-computed values:

- [test_tools_limma.py](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_tools_limma.py#L1-L97): main-effect and interaction log2fc/p-values are compared against golden values produced by R limma 3.62 (`lmFit -> contrasts.fit -> eBayes -> topTable`) on fixed datasets, within `atol=1e-4` — parameter recovery against a known reference (G5.6, RE7.x). Sign convention, min_pct coverage filtering, covariate runs and result columns are also tested ([L124-L198](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_tools_limma.py#L124-L198)).
- [test_statistics_statistics.py](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_statistics_statistics.py#L20-L43): Welch t-statistic and p-value checked against hand-derived exact values; permutation p-value checked against a hand-computed `(0+1)/(6+1)`.
- [test_statistics_multiple_test_correction.py](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_statistics_multiple_test_correction.py#L61-L152): empirical FDR checked against hand-computed steps; every exposed correction method checked against a transcription of R `stats::p.adjust` across four p-value vectors including ties.
- [test_tools_dea_p_adjust.py](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_tools_dea_p_adjust.py#L48-L103) and [test_tools_dea_edge_cases.py](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_tools_dea_edge_cases.py#L22-L41): end-to-end `run_de` checks that the chosen correction flows through exactly and that an under-powered design returns NaN p-values with intact fold changes.

This covers RE7.0/RE7.1 (exact relationships with known values) and G5.6 (parameter recovery against known/external results) → ✓.

- [R limma golden-value tests](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_tools_limma.py#L76-L97)
- [exact Welch t test](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_statistics_statistics.py#L20-L30)

## 6. DEA-UNC-REPORT: uncertainty reported as p/q-values only

The candidate criterion asks that reported uncertainty (standard errors, degrees of freedom, confidence intervals) be calibrated and documented, not only p-values. The tool's reported outputs are the test statistic, `p_value` and `q_value` plus effect sizes ([to_df](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_de_base.py#L149-L162), documented columns in [dea.md](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L114-L122)); the volcano plot works on raw p-values. No standard errors, confidence intervals or degrees of freedom reach the user: the limma engine computes `standard_error` and `df_total` internally ([_limma.py L238-L248](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L238-L248)) and discards them; the permutation path reports the number of permutations used but no uncertainty on the effect sizes. Since the tool does report uncertainty in this part but only as p-values, the criterion applies and is not met → ✗.

- [DeaResult.to_df columns](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_de_base.py#L149-L162)
- [SE/df computed but not returned](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L238-L250)

## 7. Feature notes

- **differential-expression testing / moderated t / linear models**: one entry point `mm.tl.run_de()` ([_dea.py L340-L460](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L340-L460)) dispatches to `LimmaEngine` ([L246-L338](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L246-L338)) or `PermutationEngine` ([L168-L244](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L168-L244)); the limma fit is a linear means-model fit via inmoose `lmFit` with one-hot cell indicators and optional covariate columns ([build_contrast](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L110-L188)), so the "linear models" row is met (no mixed-effects model exists).
- **peptide-level models**: the `modality` argument selects any modality of the `MuData` ([DeaInputs.from_mudata](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L92-L125)) and dea.md states the analysis "compares protein or peptide abundance", so a model can be fitted to peptide-level measurements; note this is a group-comparison model applied to a peptide-level matrix, not a hierarchical peptide-in-protein model.
- **Bayesian models (unclear)**: the default engine is documented as an "Empirical-Bayes moderated-t" ([dea.md L38](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L36-L41)); the module docstring describes the empirical-Bayes mechanism (squeezeVar posterior variance, eBayes lods deliberately skipped due to an inmoose bug: [_limma.py L1-L22](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L1-L22)). Empirical Bayes is a Bayesian-flavoured shrinkage approach, but the package contains no model with user-specified priors or posterior sampling; whether that satisfies the row is not decidable from the code alone, hence "unclear".
- **New features**: permutation-based empirical FDR ([PvalueCorrection.empirical](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_multiple_test_correction.py#L191-L259), documented in [dea.md L64-L72](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L64-L72)) and the fold-change guidance line (`fc_pct_1`/`fc_pct_5` from the label-permutation fold-change null, [compute_fc_guidance_line](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_fc_threshold.py#L57-L75), fields documented on [PermTestResult](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_de_base.py#L108-L124)). Note `PvalueCorrection.storey` exists but is not reachable through `run_de` (`p_adjust="storey"` is rejected), so it was not counted as a feature.

# Defects noticed

- The `StatTestResult` docstring documents attributes (`ctrl`, `expr`, `features`, `median_ctrl`, `median_expr`, `pct_ctrl`, `pct_expr`, `log2fc`) that are not fields of the dataclass — the class defines only `stat_method`, `statistic`, `p_value`, `q_value`; those other names exist on `DeaResult`. [msmu/_statistics/_de_base.py#L75-L104](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_de_base.py#L75-L104)
- `PvalueCorrection.empirical`'s docstring says pi0 uses "Storey's method for pi0 (default)", but the implementation uses the permutation-exceedance estimator `estimate_pi0_null` with the Storey path commented out; likewise the `PvalueCorrection` class docstring lists `storey` as an available method, but `run_de` rejects `p_adjust="storey"` for both engines (asserted by `test_adjust_rejects_unknown_method_and_none` and `test_limma_rejects_unknown_method`). [msmu/_statistics/_multiple_test_correction.py#L197-L236](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_multiple_test_correction.py#L197-L236), [msmu/_statistics/_multiple_test_correction.py#L31-L40](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_multiple_test_correction.py#L31-L40), [tests/test_statistics_multiple_test_correction.py#L164-L168](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_statistics_multiple_test_correction.py#L164-L168)

# Not run

- No tests were executed (read-only review); the R-limma golden values, R `p.adjust` parity and permutation-floor tests were read, not run, so their passing is not verified.
- The claim that inmoose reproduces R limma "bit-for-bit" could not be checked; only the module documentation and the golden-value tests describing it were read.
- The rendered API reference pages (`docs/reference/tl/run_de.md` etc.) are not present in the repository at this tag — they are generated by `docs/gen_ref_pages.py` at site build — so `run_de`'s published API page could not be reviewed in-repo; the docstring and `docs/how-it-works/dea.md` were reviewed instead.
- Tutorial notebooks were inspected only where they concern differential expression (`docs/tutorials/dea.ipynb`); other notebooks (including the Fulcher imputation tutorial) were not reviewed in full.