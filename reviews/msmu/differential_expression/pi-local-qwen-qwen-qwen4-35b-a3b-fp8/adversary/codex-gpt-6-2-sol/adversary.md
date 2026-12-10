---
title: "msmu — Differential expression: adversary review"
author: "qpda adversary reviewer (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: msmu
  part: differential_expression
  reviewed_report:
    harness: "pi 1.8.0"
    model: "Qwen/Qwen4-35B-A3B-FP8"
  harness: "Codex version unavailable"
  model: "GPT-6"
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: DEA-STD-SPEC
      outcome: "disputed"
      reason: "The returned contrast label includes the interaction factor and levels, contrary to the report. See 1."
    - criterion: DEA-STD-OUTPUT
      outcome: "confirmed"
      reason: "The result exposes limma contrast estimates and group detection percentages, with no standard errors, confidence intervals or per-feature observation counts. See 2."
    - criterion: DEA-UNB-MULTIPLE
      outcome: "disputed"
      reason: "The documented layer input can supply imputed values, and the report does not establish how their influence is documented. See 3."
    - criterion: DEA-PRV-INPUT
      outcome: "disputed"
      reason: "The report misses the provenance event’s result fingerprint, which can associate the result with its recorded inputs and call parameters. See 4."
    - criterion: DEA-STD-TEST
      outcome: "disputed"
      reason: "The cited test range stops before the result-column assertions, and numerical reference checks do not establish the claimed noiseless regression coverage. See 5."
    - criterion: DEA-UNC-REPORT
      outcome: "confirmed"
      reason: "The public result reports test statistics and p/q-values without effect-size uncertainty. See 6."
  feature_checks:
    - label: "differential-expression testing"
      outcome: "confirmed"
      reason: "The exported `run_de` entry point performs feature-wise comparisons and returns the results. See 7."
    - label: "moderated t-test (limma or equivalent)"
      outcome: "confirmed"
      reason: "The limma engine computes a moderated t-statistic from variance estimates shrunk across features. See 8."
    - label: "linear or mixed-effects models"
      outcome: "confirmed"
      reason: "The documented interaction and covariate options feed a linear means model fitted by `lmFit`. See 9."
    - label: "peptide-level models"
      outcome: "confirmed"
      reason: "The selected peptide matrix is modeled directly at its feature level. See 10."
    - label: "permutation-based empirical FDR estimation"
      outcome: "confirmed"
      reason: "The permutation engine exposes an empirical FDR calculation from null exceedances and returns adjusted values. See 11."
    - label: "fold-change guidance line from the permutation null"
      outcome: "confirmed"
      reason: "The implementation derives volcano guidance thresholds from permuted fold changes for supported contrasts. See 12."
  not_run:
    - "Test execution, numerical reproduction and bit-for-bit parity with R limma were outside the source-only review. No tool code, tests, examples or builds were run."
    - "The generated API reference was not present in the checkout. The checked-in guide and docstrings were inspected instead."
    - "The exact Codex harness version and model variant were not exposed to this session."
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

- Components cloned: msmu at fafd424cfe6f96e45f34524878d6983b5c4d4d82 (v0.4.5)
- Session read:
  - The clone command included `git -C src/msmu rev-parse HEAD`. The session does not show the additional standalone invocation listed in the report.
  - Repository inspection included README.md, docs/nav.md, the DE and inference guides, DE tutorial cell source, package export lines, and a missingness source search. The session also shows reads of the DE entry point, statistical engines and result classes, correction and permutation code, and excerpts from the fold-change helper, provenance logger and replay implementation.
  - Tests read included the limma, base-statistics, multiple-correction, DE edge-case, adjustment and default-engine files, plus excerpts from the permutation floor and Storey tests. The session shows source reads and searches, with no installation, test execution or execution of msmu. Its Python command printed notebook cell source from JSON. The remaining Python and Ruby probes validated the report YAML, with several failed attempts before the successful Ruby parse. The no-match package imputation search also returned exit 1.
  - The reviewer opened files cited for the six verdicts. Some individual ranges omit the behavior attributed to them. The two reported defect citations were also inspected. The `StatTestResult` docstring lists fields absent from that class, and the public result uses `repr_ctrl` and `repr_expr` for the group summaries. The empirical correction calls the permutation-based pi0 estimator and public DE validation excludes `storey`.
- Prompt check: “passed: the session's first user message equals the rendered prompt”

# Headline

Two verdicts were confirmed and four disputed, with zero false claims among the six checked features. The original session shows source inspection and report validation, with no installation or execution of msmu. No reviewer-directed instructions were found in the repository material inspected.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| DEA-STD-SPEC | ✗ | disputed | The returned contrast label includes the interaction factor and levels, contrary to the report. See 1. |
| DEA-STD-OUTPUT | ✗ | confirmed | The result exposes limma contrast estimates and group detection percentages, with no standard errors, confidence intervals or per-feature observation counts. See 2. |
| DEA-UNB-MULTIPLE | ✓ | disputed | The documented layer input can supply imputed values, and the report does not establish how their influence is documented. See 3. |
| DEA-PRV-INPUT | ✗ | disputed | The report misses the provenance event’s result fingerprint, which can associate the result with its recorded inputs and call parameters. See 4. |
| DEA-STD-TEST | ✓ | disputed | The cited test range stops before the result-column assertions, and numerical reference checks do not establish the claimed noiseless regression coverage. See 5. |
| DEA-UNC-REPORT | ✗ | confirmed | The public result reports test statistics and p/q-values without effect-size uncertainty. See 6. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| differential-expression testing | confirmed | The exported `run_de` entry point performs feature-wise comparisons and returns the results. See 7. |
| moderated t-test (limma or equivalent) | confirmed | The limma engine computes a moderated t-statistic from variance estimates shrunk across features. See 8. |
| linear or mixed-effects models | confirmed | The documented interaction and covariate options feed a linear means model fitted by `lmFit`. See 9. |
| peptide-level models | confirmed | The selected peptide matrix is modeled directly at its feature level. See 10. |
| permutation-based empirical FDR estimation | confirmed | The permutation engine exposes an empirical FDR calculation from null exceedances and returns adjusted values. See 11. |
| fold-change guidance line from the permutation null | confirmed | The implementation derives volcano guidance thresholds from permuted fold changes for supported contrasts. See 12. |

# Details

## 1. DEA-STD-SPEC: Interaction levels survive in the contrast label

The public docstring gives the log2 input assumption and the guide describes design arguments. The negative verdict remains defensible because the result lacks the full design, covariates and assumptions. The stated evidence nevertheless overreaches. The label constructed for an interaction includes the factor and both levels, and the limma engine copies that label into `DeaResult`.

- [Interaction label construction](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L136-L161)
- [Label copied into result](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L319-L337)
- [Public input assumptions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L364-L387)
- [Result fields](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_de_base.py#L128-L162)

## 2. DEA-STD-OUTPUT: Coefficient and coverage output

The limma contrast coefficient reaches `log2fc`. The fit uses the standard error internally and returns the estimate, moderated statistic and p-value. The public result reports non-missing fractions multiplied by 100 for each comparison group. The design-cell counts used for fit eligibility stay internal.

- [Contrast fit and return](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L213-L250)
- [Detection percentage calculation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_statistics.py#L253-L256)
- [Result fields and table](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_de_base.py#L128-L162)

## 3. DEA-UNB-MULTIPLE: Imputed inputs can enter the test

Both engines expose the standard correction family, and empirical FDR is specific to permutation engines. The cited tests assert agreement with transcribed R corrections and hand-calculated empirical values. `run_de` performs no imputation itself, but its documented `layer` option reads quantification layers directly and the data guide identifies imputed values as a use for layers. The Fulcher tutorial uses PIMMS and describes its own DE analysis as using the observed matrix. That workflow choice does not establish that the imputation clause is inapplicable to the documented API. The DE guide gives no account of how supplied imputed values influence the statistics.

- [Layer input and missingness](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L7-L30)
- [Layers may contain imputed values](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L25-L35)
- [Fulcher workflow input choices](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/2024_Fulcher/index.md#L9-L20)
- [Correction methods](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L45-L72)
- [Engine-specific correction validation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L498-L528)
- [R-reference assertions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_statistics_multiple_test_correction.py#L126-L144)

## 4. DEA-PRV-INPUT: Result fingerprint in the input history

The detached object has no direct event pointer, and replay excludes non-MuData returns. The report read the event initializer and timing code, but its provenance excerpt stopped before the wrapper registers `vars(result)` as `return/DeaResult` and stores the event on the input `MuData`. Hashing is enabled by default, and a test explicitly asserts that the output hash equals the hash of the result fields. The log therefore provides a content-based link when the history is available. A negative verdict could still be argued if the criterion requires a self-contained pointer or coverage with hashing disabled.

- [Call parameters](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L570-L585)
- [Result registration and input history](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L639-L666)
- [Hashing documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L13-L35)
- [Result fingerprint assertion](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_provenance.py#L306-L315)
- [Replay scope](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L262-L274)

## 5. DEA-STD-TEST: Golden values and limits of the cited tests

The recorded reads show the main-effect and interaction tests asserting R limma 3.62 reference coefficients and p-values within tolerance. Welch and permutation p-value helpers have hand-computed assertions, and the correction tests compare with R-transcribed algorithms. These checks support a positive verdict on reference testing, but exact expected outputs on these fixtures do not demonstrate the specific noiseless predictor and response relationships in RE7.0 and RE7.1. The report also attributes result-column assertions to lines 124–198, while those assertions start at line 201.

- [Golden-value assertions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_tools_limma.py#L74-L97)
- [Original cited range](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_tools_limma.py#L124-L198)
- [Result-column assertions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_tools_limma.py#L201-L206)
- [Hand-computed assertions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_statistics_statistics.py#L20-L39)
- [Correction assertions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_statistics_multiple_test_correction.py#L130-L144)

## 6. DEA-UNC-REPORT: Uncertainty in public output

The fit uses a moderated standard error and total degrees of freedom internally. Neither is returned, and the public result and table have no confidence intervals. The permutation count describes resampling, and the volcano guidance thresholds summarize a pooled null for fold changes. Neither supplies a per-feature uncertainty interval.

- [Fit output](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L235-L250)
- [Public table](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_de_base.py#L128-L162)
- [Null-based guidance thresholds](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_fc_threshold.py#L16-L54)

## 7. differential-expression testing: Public DE entry point

The cited signature identifies the entry point, the tools package exports it, and the function dispatches to the selected engine and returns the result. The DE guide documents the comparison and supplies a worked call.

- [Public export](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/__init__.py#L1-L3)
- [Selection of engine and test](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L409-L460)
- [DE guide](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L1-L24)

## 8. moderated t-test (limma or equivalent): Moderated variance

The engine calls `fit_limma`, which reaches the cited contrast fit. The fit uses `lmFit`, `contrasts_fit` and `squeezeVar`. The posterior variance enters the moderated standard error and t-statistic. The guide identifies the default as empirical-Bayes moderated t.

- [Engine fit dispatch](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L319-L337)
- [Moderated contrast fit](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L213-L250)
- [Methods guide](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L32-L43)

## 9. linear or mixed-effects models: Fixed-effects design

The cited code constructs the cell design, adds optional covariates and forms the contrast weights. The next function fits the linear model with `lmFit`. The feature row requires a linear or mixed-effects fit, and this implementation meets the linear branch.

- [Means-model design](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L110-L187)
- [Linear fit](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L213-L233)
- [Interaction and covariate documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L74-L78)

## 10. peptide-level models: Direct peptide input

The guide explicitly documents protein or peptide abundance. The cited code selects the modality, converts its input matrix to features by samples and preserves its feature identifiers. Limma fits that matrix at the selected modality’s resolution.

- [Abundance levels in the guide](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L1-L9)
- [Modality selection and matrix preparation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L92-L125)
- [Fit on the selected matrix](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L319-L337)

## 11. permutation-based empirical FDR estimation: Empirical FDR

The cited implementation estimates the null proportion, compares observed statistics to the shuffled null and computes monotone adjusted values. The permutation engine dispatches to it, and the guide describes the calculation. The neutral label identifies an FDR estimation method beyond the existing DE test and model rows.

- [Permutation dispatch](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_permutation.py#L199-L217)
- [Empirical estimator](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_multiple_test_correction.py#L191-L259)
- [Empirical FDR guide](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L64-L72)

## 12. fold-change guidance line from the permutation null: Null fold-change thresholds

The cited function declaration and docstring describe the calculation, with its body forwarding the filtered data to the threshold routine below the cited range. The cited `PermTestResult` documentation names both percentile fields. The permutation engine reuses the shuffled fold changes, and the plain limma path computes the thresholds separately. Adjusted and interaction limma contrasts skip this step. The neutral label describes a plot guide that the existing feature rows do not cover.

- [Threshold calculation and wrapper](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_fc_threshold.py#L16-L101)
- [Percentile field documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_de_base.py#L108-L124)
- [Permutation byproduct](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_permutation.py#L186-L225)
- [Attachment and eligibility](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L609-L638)

# Not run

- Test execution, numerical reproduction and bit-for-bit parity with R limma were outside the source-only review. No tool code, tests, examples or builds were run.
- The generated API reference was not present in the checkout. The checked-in guide and docstrings were inspected instead.
- The exact Codex harness version and model variant were not exposed to this session.
