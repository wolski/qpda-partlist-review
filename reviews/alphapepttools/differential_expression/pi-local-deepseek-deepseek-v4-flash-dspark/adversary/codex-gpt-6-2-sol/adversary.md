---
title: "alphapepttools — Differential expression: adversary review"
author: "wolski (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: alphapepttools
  part: differential_expression
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: Codex version unavailable
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: DEA-STD-SPEC
      outcome: "confirmed"
      reason: "The public results omit the model specification and the documented interface uses named condition and covariate arguments. See 1."
    - criterion: DEA-STD-OUTPUT
      outcome: "confirmed"
      reason: "The documented result format omits coefficient uncertainty and per-feature observation counts. See 2."
    - criterion: DEA-UNB-MULTIPLE
      outcome: "disputed"
      reason: "The BH and no-imputation evidence covers the local tests, while AlphaQuant delegates correction and missing-value handling. See 3."
    - criterion: DEA-PRV-INPUT
      outcome: "disputed"
      reason: "The returned identifiers locate a contrast and feature but leave the fitted model settings and exact input values ambiguous. See 4."
    - criterion: DEA-STD-TEST
      outcome: "disputed"
      reason: "The simulated parameter-recovery test is present, but the cited exact-relationship tests use responses with nonzero residual variance. See 5."
    - criterion: DEA-UNC-REPORT
      outcome: "confirmed"
      reason: "The public results expose p-values and FDR, with an eBayes statistic, while omitting coefficient uncertainty and degrees of freedom. See 6."
  feature_checks:
    - label: "differential-expression testing"
      outcome: "false claim"
      reason: "The cited implementation range substantiates eBayes alone, while the report attributes all three implementations to that range. See 7."
    - label: "moderated t-test (limma or equivalent)"
      outcome: "confirmed"
      reason: "The documented eBayes entry point calls limma moderation and returns the moderated t-statistic. See 8."
    - label: "linear or mixed-effects models"
      outcome: "confirmed"
      reason: "The documented eBayes entry point constructs a condition and covariate design matrix and fits per-feature least squares. See 9."
    - label: "peptide-level models"
      outcome: "false claim"
      reason: "The cited wrapper range standardizes peptide output and does not show the three claimed analysis paths. See 10."
  not_run:
    - "No alphapepttools code, dependencies, tests, notebooks, examples or builds were executed. Runtime behavior was checked only by inspection."
    - "AlphaQuant and inmoose internals were outside the pinned component. AlphaQuant’s adjustment, imputation and model internals were not independently checked."
    - "The Codex build version was unavailable in the exposed session metadata."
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

- Components cloned: alphapepttools at `a72c02b051954b2bc63b8b3abf89d58c2fad7445` (tag `v0.5.1`).
- Session read:
  - Pi recorded successful runs of `git clone --depth 1 --branch v0.5.1 https://github.com/MannLabs/alphapepttools src/alphapepttools` and `git -C src/alphapepttools rev-parse HEAD`. The final Git status check showed no changed clone paths.
  - The reviewer opened the review skill, part list, report template and regression and general standards. Repository reads covered `README.md`, `docs/api.md`, `docs/index.md`, `docs/tutorials.md`, `docs/references.md`, both study notebooks cited in the report and the basic-workflow and volcano-plot tutorial notebooks.
  - Source and test reads covered the `tl` and `tl/diff_exp` initializers, `ebayes.py`, `ttest.py`, `alphaquant_wrapper.py`, `tl/defaults.py`, `tl/stats.py`, `tl/utils.py` and `tests/tl/test_diff_exp.py`. The reviewer opened every file cited for a verdict or feature.
  - Other shell activity consisted of `ls`, `find`, `sort`, `grep`, `head`, `sed -n`, `nl -ba`, environment and version checks, and `date`. The first numbered read of `tl/utils.py` used the wrong directory and later reads succeeded.
  - Pi wrote, edited and reread `report.md`. Both `python3 -c` calls targeted that report. YAML parsing failed because PyYAML was absent, and the fallback counted front-matter entries. No command installed or executed alphapepttools.
- Prompt check: “passed: the session's first user message equals the rendered prompt”

# Headline

Three verdicts are confirmed and three are disputed. Two feature entries are marked false claims because their cited implementation ranges fail to substantiate the full entries, although both capabilities exist in the pinned source. The prompt check passed and the session shows no tool installation or execution.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| DEA-STD-SPEC | ✗ | confirmed | The public results omit the model specification and the documented interface uses named condition and covariate arguments. See 1. |
| DEA-STD-OUTPUT | ✗ | confirmed | The documented result format omits coefficient uncertainty and per-feature observation counts. See 2. |
| DEA-UNB-MULTIPLE | ✓ | disputed | The BH and no-imputation evidence covers the local tests, while AlphaQuant delegates correction and missing-value handling. See 3. |
| DEA-PRV-INPUT | ✓ | disputed | The returned identifiers locate a contrast and feature but leave the fitted model settings and exact input values ambiguous. See 4. |
| DEA-STD-TEST | ✓ | disputed | The simulated parameter-recovery test is present, but the cited exact-relationship tests use responses with nonzero residual variance. See 5. |
| DEA-UNC-REPORT | ✗ | confirmed | The public results expose p-values and FDR, with an eBayes statistic, while omitting coefficient uncertainty and degrees of freedom. See 6. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| differential-expression testing | false claim | The cited implementation range substantiates eBayes alone, while the report attributes all three implementations to that range. See 7. |
| moderated t-test (limma or equivalent) | confirmed | The documented eBayes entry point calls limma moderation and returns the moderated t-statistic. See 8. |
| linear or mixed-effects models | confirmed | The documented eBayes entry point constructs a condition and covariate design matrix and fits per-feature least squares. See 9. |
| peptide-level models | false claim | The cited wrapper range standardizes peptide output and does not show the three claimed analysis paths. See 10. |

# Details

## 1. DEA-STD-SPEC: Model specification

The cited files were read in the session. The eBayes docstring describes contrast direction, covariate selection, missingness and replicate gating. The entry point constructs the design and contrast matrices internally and returns standardized tables. Neither the shared schema nor the method-specific statistic gives access to the fitted design or a formula. That supports the negative verdict independently of whether the documentation fully satisfies RE1.4, which also addresses the consequences of violating assumptions.

- [Documented arguments and output](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L638-L693)
- [Design, fit and contrast construction](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L768-L804)
- [Standardized output](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L576-L635)
- [Shared columns](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/defaults.py#L11-L22)

## 2. DEA-STD-OUTPUT: Coefficient uncertainty and observation counts

The session opened all three citations. The eBayes result documents the common columns plus the moderated statistic. The group totals come from counting rows in `.obs`. The t-test computes feature-specific sample counts before selecting the shared output columns. AlphaQuant’s stacked schema adds identifiers and quality or modality-specific fields. The omissions support the negative verdict on the documented design independently of the separate t-test docstring discrepancy about ratios and t-statistics.

- [eBayes output](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L607-L635)
- [T-test output selection](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L94-L135)
- [T-test intermediate feature counts](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L256-L276)
- [Group totals](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/utils.py#L59-L100)
- [AlphaQuant result schema](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L22-L35)

## 3. DEA-UNB-MULTIPLE: Multiple testing across the documented methods

All three citations were opened. The helper applies BH to non-NaN p-values, and both local entry points call it. The CSF notebook documents skipping imputation for eBayes. The AlphaQuant wrapper reads FDR values produced by its dependency and passes valid-value filtering options to it. These sources leave the delegated correction and the influence of imputed values unverified for that path, so the part-wide pass is unsupported.

- [BH implementation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/stats.py#L11-L57)
- [eBayes BH call](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L613-L614)
- [T-test BH call and NaN omission](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L240-L254)
- [CSF notebook guidance](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_01_biomarker_csf.ipynb#L1975-L1976)
- [AlphaQuant FDR mapping](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L73-L119)
- [Delegated pipeline and filtering parameters](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L286-L318)

## 4. DEA-PRV-INPUT: Provenance of fitted inputs

The reviewer opened all three cited files. The eBayes table records the same method label whether a covariate is selected or the expression values come from a different layer. The t-test’s cited range ends at the call to the standardizer. The assignments to `condition_pair`, `protein` and `method` are earlier, and the method label also leaves the variance setting ambiguous. AlphaQuant’s `modality` and `feature_id` identify the result row while the pipeline receives a separate report and sample map. These identifiers fall short of linking each result to the fitted specification and exact measurements used.

- [eBayes row fields](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L616-L635)
- [eBayes options](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L638-L646)
- [AlphaQuant stacking](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L122-L149)
- [AlphaQuant pipeline inputs](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L282-L308)
- [Cited t-test return path](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L256-L276)
- [T-test row fields and model options](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L125-L165)

## 5. DEA-STD-TEST: Assertions and fixture data

The session opened the cited test file and all three ranges. The covariate test recovers a simulated effect of 1.0 within 0.5. The claimed noiseless examples have residual sums of squares of 10 and 8 and assert positive residual variances. They verify analytical group means and variance on fixed fixtures, so the source does not support the report’s characterization as noiseless predictor–response tests under RE7.1. The direct limma comparison corroborates fold changes, p-values and FDR on complete data, with both paths using the same moderation implementation.

- [Known-effect simulation and assertions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L1287-L1351)
- [Fixture values and exact assertions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L930-L978)
- [Reference helper and compared columns](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L651-L695)
- [Reference comparison](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L707-L742)

## 6. DEA-UNC-REPORT: Reported uncertainty

The cited files were opened. The t-test citation ends at the handoff to the shared-column selection, whose implementation confirms the limited schema. eBayes calculates residual degrees of freedom internally and uses them for moderation. Its output includes the moderated statistic, and all three public schemas omit standard errors, degrees of freedom and confidence intervals. This supports the negative reporting verdict. The report’s claim that degrees of freedom are never produced is too broad.

- [Internal residual degrees of freedom](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L193-L230)
- [eBayes output](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L616-L635)
- [Cited t-test return path](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L256-L276)
- [T-test selection](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L125-L135)
- [Shared schema](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/defaults.py#L11-L22)
- [AlphaQuant stacked schema](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L22-L35)

## 7. differential-expression testing: Three public entry points

The API index lists all three methods. The cited eBayes range shows the eBayes path and cross-references the t-test. The Welch/Student implementation and the AlphaQuant call are in separate files. The capability exists, and the false claim outcome applies to the report’s implementation evidence for the combined entry.

- [API listing](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L42-L44)
- [Cited eBayes entry point](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L638-L851)
- [Welch/Student test and correction](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L240-L254)
- [AlphaQuant delegation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L286-L308)

## 8. moderated t-test (limma or equivalent): Moderated t-test

The cited notebook introduces differential expression using `diff_exp_ebayes`. The public docstring identifies it as the limma moderated t-test. The cited helper calls `limma.eBayes`, extracts `fit.t`, and is reached from the public entry point. The result names that statistic `stat`.

- [Cited notebook introduction](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_01_biomarker_csf.ipynb#L1948-L1951)
- [Moderation helper](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L405-L462)
- [Public documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L647-L650)
- [Call from the public entry point](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L798-L804)
- [Moderated statistic in the result](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L616-L635)

## 9. linear or mixed-effects models: Linear fit

The cited code builds condition indicators and an optional categorical covariate block, then solves least squares on observed responses per feature. The documented public entry point invokes both helpers. A linear model satisfies the feature row.

- [Design and least-squares helpers](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L63-L230)
- [Documented model arguments](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L647-L693)
- [Public call path](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L768-L779)

## 10. peptide-level models: Peptide-level implementation evidence

The cited notebook range demonstrates t-test and eBayes on `adata_precursor`. The cited wrapper range maps sequence identifiers and peptide p-values and stacks results. The actual AlphaQuant pipeline call and extraction of peptide results are later in the wrapper, and the notebook’s AlphaQuant example is later in the notebook. The feature exists, and the false claim outcome applies to the coverage of the submitted evidence for the three implementations.

- [Cited wrapper range](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L22-L149)
- [Cited peptide workflow](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_02_peptidomics_pelsa.ipynb#L540-L578)
- [AlphaQuant example](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_02_peptidomics_pelsa.ipynb#L602-L615)
- [AlphaQuant dispatch and peptide results](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L286-L326)

# Not run

- No alphapepttools code, dependencies, tests, notebooks, examples or builds were executed. Runtime behavior was checked only by inspection.
- AlphaQuant and inmoose internals were outside the pinned component. AlphaQuant’s adjustment, imputation and model internals were not independently checked.
- The Codex build version was unavailable in the exposed session metadata.
