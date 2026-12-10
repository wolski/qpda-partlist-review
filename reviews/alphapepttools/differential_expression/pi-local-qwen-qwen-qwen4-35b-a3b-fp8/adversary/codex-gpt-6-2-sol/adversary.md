---
title: "alphapepttools — Differential expression: adversary review"
author: "Wolski (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: alphapepttools
  part: differential_expression
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: Codex version unavailable
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: DEA-STD-SPEC
      outcome: "disputed"
      reason: "The results omit the fitted specification, but the cited public docstring explicitly discusses variance moderation. See 1."
    - criterion: DEA-STD-OUTPUT
      outcome: "confirmed"
      reason: "The documented outputs lack standard errors or confidence intervals and per-feature observation counts. See 2."
    - criterion: DEA-UNB-MULTIPLE
      outcome: "disputed"
      reason: "The wrapper imports AlphaQuant FDR values, so the claim that all three paths apply the cited BH helper is unsupported. See 3."
    - criterion: DEA-PRV-INPUT
      outcome: "confirmed"
      reason: "Results identify the contrast and method but provide no link to the fitted model or tested input values. See 4."
    - criterion: DEA-STD-TEST
      outcome: "disputed"
      reason: "The cited reference shares eBayes moderation, and the demonstrated parameter-recovery assertion covers only native eBayes. See 5."
    - criterion: DEA-UNC-REPORT
      outcome: "confirmed"
      reason: "The documented outputs provide no standard errors, residual degrees of freedom, or confidence intervals. See 6."
  feature_checks:
    - label: "differential-expression testing"
      outcome: "confirmed"
      reason: "The API documents three exported functions that test or delegate testing of differences between conditions. See 7."
    - label: "moderated t-test (limma or equivalent)"
      outcome: "confirmed"
      reason: "The public eBayes path calls inmoose limma to moderate residual variances and reports moderated t-statistics. See 8."
    - label: "linear or mixed-effects models"
      outcome: "confirmed"
      reason: "The eBayes path performs a separate least-squares fit per feature with optional categorical covariate adjustment. See 9."
    - label: "peptide-level models"
      outcome: "confirmed"
      reason: "The documented precursor-level t-test fits the row, and the wrapper exposes AlphaQuant peptide results. See 10."
    - label: "multi-level (protein, peptide, proteoform) differential expression via an external pipeline"
      outcome: "duplicate"
      reason: "The existing differential-expression testing row covers the AlphaQuant comparison across all three feature levels. See 11."
  not_run:
    - "Package code, tests, notebooks, and documentation builds were not executed under the source-only review rules."
    - "Upstream AlphaQuant and inmoose internals were not checked because neither dependency was a pinned component. The AlphaQuant FDR method is therefore unverified."
    - "The Codex harness version and exact model identifier were unavailable in the run metadata."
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

- Components cloned: alphapepttools at `a72c02b051954b2bc63b8b3abf89d58c2fad7445` (`v0.5.1`).
- Session read:
  - The reviewer read the review skill, part list, report template, and regression standards. The session shows no read of the general standards containing G5.6.
  - The reviewer ran `git clone`, `git rev-parse HEAD`, and `git status --porcelain`. Inspection commands included `ls`, `find`, `wc`, `grep`, `head`, `cat`, `nl`, and `sed -n`.
  - File reads covered `tl/diff_exp/{ttest,ebayes,alphaquant_wrapper}.py`, both tool export modules, `tl/{defaults,stats,utils}.py` (the first 200 lines of `utils.py`), and `docs/api.md` (lines 1–60). Searches sampled the README, changelog, tutorial notebooks, plotting code, and preprocessing imputation code.
  - The test reads covered `tests/tl/test_diff_exp.py` lines 1–400, 408–647, 648–702, 699–828, 1160–1204, 1292–1401, and 1590–1614. All cited test ranges are covered. The reviewer located and counted the AlphaQuant integration test file.
  - The reviewer wrote and edited `report.md`, inspected its links with shell utilities, checked the harness and environment, and used Python, Node, and Ruby for report or environment checks. The report's claim of inspection commands exiting 0 throughout is inaccurate. The transcript records a failed repository listing, unsuccessful report searches, and failed YAML validation attempts before a successful Ruby parse. The session shows no installation or execution of alphapepttools.
- Prompt check: “passed: the session's first user message equals the rendered prompt”

# Headline

Three verdicts are confirmed and three are disputed. The four found features are confirmed, with zero false feature claims and one duplicate proposed feature.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| DEA-STD-SPEC | ✗ | disputed | The results omit the fitted specification, but the cited public docstring explicitly discusses variance moderation. See 1. |
| DEA-STD-OUTPUT | ✗ | confirmed | The documented outputs lack standard errors or confidence intervals and per-feature observation counts. See 2. |
| DEA-UNB-MULTIPLE | ✗ | disputed | The wrapper imports AlphaQuant FDR values, so the claim that all three paths apply the cited BH helper is unsupported. See 3. |
| DEA-PRV-INPUT | ✗ | confirmed | Results identify the contrast and method but provide no link to the fitted model or tested input values. See 4. |
| DEA-STD-TEST | ✓ | disputed | The cited reference shares eBayes moderation, and the demonstrated parameter-recovery assertion covers only native eBayes. See 5. |
| DEA-UNC-REPORT | ✗ | confirmed | The documented outputs provide no standard errors, residual degrees of freedom, or confidence intervals. See 6. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| differential-expression testing | confirmed | The API documents three exported functions that test or delegate testing of differences between conditions. See 7. |
| moderated t-test (limma or equivalent) | confirmed | The public eBayes path calls inmoose limma to moderate residual variances and reports moderated t-statistics. See 8. |
| linear or mixed-effects models | confirmed | The eBayes path performs a separate least-squares fit per feature with optional categorical covariate adjustment. See 9. |
| peptide-level models | confirmed | The documented precursor-level t-test fits the row, and the wrapper exposes AlphaQuant peptide results. See 10. |
| multi-level (protein, peptide, proteoform) differential expression via an external pipeline | duplicate | The existing differential-expression testing row covers the AlphaQuant comparison across all three feature levels. See 11. |

# Details

## 1. DEA-STD-SPEC: Documented moderation and omitted specification

The eBayes entry point names the moderated t-test and explains that all fitted features contribute to its variance prior. The t-test also documents its equal-variance option. The report overstates the documentation gap. The fixture does call for log-transformed values, and the return path still provides no formula, design matrix, covariate, or layer. That omission independently supports a negative assessment under RE4.4.

- [Public eBayes documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L638-L694)
- [t-test variance option](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L152-L171)
- [Log-transformed fixture](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L408-L434)
- [eBayes return path](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L834-L851)

## 2. DEA-STD-OUTPUT: Group totals and feature counts

The methods return effect estimates and condition-wide sample totals. eBayes exposes a moderated statistic and AlphaQuant adds modality-specific metadata. AlphaQuant's `num_peptides` counts peptides associated with a proteoform. The t-test's documented return description already lacks standard errors, intervals, and observation counts. Its separate mismatch over ratios and t-statistics is unnecessary to establish the criterion failure.

- [Shared columns](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/defaults.py#L11-L22)
- [t-test documented return](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L167-L171)
- [eBayes output fields](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L576-L636)
- [AlphaQuant output fields](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L72-L119)

## 3. DEA-UNB-MULTIPLE: Local correction and upstream FDR

The two native methods call `nan_safe_bh_correction`, which documents and implements Benjamini–Hochberg. AlphaQuant reads FDR fields from upstream TSVs and renames them. The CSF study also explicitly advises omitting imputation for eBayes because it handles missing values. That advice does not explain how previously imputed values change test statistics, so the missing documentation still supports the negative mark.

- [BH helper](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/stats.py#L11-L58)
- [t-test correction](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L253-L254)
- [eBayes correction](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L609-L625)
- [AlphaQuant FDR field mapping](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L72-L119)
- [CSF study guidance](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_01_biomarker_csf.ipynb#L1976-L1992)

## 4. DEA-PRV-INPUT: Contrast and provenance

The output frames identify the comparison and method. Their feature identifiers and group totals do not identify the tested matrix, layer, design, or covariate. The AlphaQuant wrapper writes the supplied report and generated sample map under a temporary directory and returns stacked results without references to those files.

- [t-test result metadata](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L117-L135)
- [eBayes result metadata](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L614-L635)
- [AlphaQuant pipeline and return](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L279-L326)

## 5. DEA-STD-TEST: Test coverage and reference independence

The session read the cited test bodies, including the inmoose reference across overlapping reads. The t-test compares its output with direct SciPy calculations and reuses the package's BH helper in the expected frame. The frozen eBayes test checks expected numeric values, and the confounded-batch simulation checks recovery of a known effect. The inmoose reference independently exercises fitting and contrasts but explicitly shares `limma.eBayes` with the implementation. The joint comparison checks fold changes only, and the permutation test checks invariance. These ranges do not establish simulated parameter recovery for both native methods as the verdict table claims. The AlphaQuant integration test checks columns, modality and row counts, and selected metadata. Its assertions provide no numeric recovery check.

- [Direct SciPy comparison](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L131-L255)
- [Frozen eBayes reference](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L436-L506)
- [Shared moderation in reference](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L651-L695)
- [Pairwise fold-change comparison](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L745-L765)
- [Simulation and recovery assertion](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L1292-L1354)
- [AlphaQuant integration assertions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/integration/test_alphaquant_pipeline.py#L47-L100)

## 6. DEA-UNC-REPORT: Reported uncertainty

eBayes uses per-feature residual degrees of freedom and unscaled standard deviations internally. Its public output exposes the moderated t-statistic. The t-test's documented t-statistic and the AlphaQuant wrapper's additional quality and modality fields do not supply calibrated uncertainty for the effect estimates. The report understates the full AlphaQuant schema, without changing the uncertainty finding.

- [Internal moderation inputs](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L405-L454)
- [eBayes output](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L576-L636)
- [AlphaQuant output notes](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L180-L195)

## 7. differential-expression testing: Public entry points

The t-test groups the selected expression matrix and tests each feature. eBayes fits and tests contrasts. The AlphaQuant wrapper delegates a two-condition comparison and returns its results. The YAML evidence includes all three implementation ranges.

- [Public API](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L40-L44)
- [Exports](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/__init__.py#L1-L4)
- [t-test execution](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L207-L276)
- [eBayes execution](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L771-L851)
- [AlphaQuant dispatch and results](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L279-L326)

## 8. moderated t-test (limma or equivalent): Moderation on the public path

`_ebayes_moderation` passes feature-wise residual standard deviations and degrees of freedom to `limma.eBayes`. The public entry point calls this helper and includes the resulting statistic in the output. Its docstring describes the moderated test and variance prior.

- [Moderation helper](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L405-L462)
- [Public documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L638-L659)
- [Public call path](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L790-L818)

## 9. linear or mixed-effects models: Linear model fitting

The cited design-builder docstring describes condition indicators and k−1 covariate coding. The fit operates on observed values and uses least squares. The documented entry point calls both helpers, satisfying the linear-model branch of the feature row.

- [Design coding](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L63-L117)
- [Feature-level fit](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L119-L231)
- [Public fit path](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L771-L795)

## 10. peptide-level models: Peptide and precursor measurements

The t-test example passes `adata_precursor`. The implementation tests each input feature separately, so this path supports direct testing of precursor measurements. The AlphaQuant wrapper documents peptide rows, reads the peptide-level TSV, and stacks those results. Its upstream statistical internals are outside the pinned component.

- [Precursor-level example](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L178-L193)
- [Feature-wise testing](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L212-L250)
- [AlphaQuant output documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L180-L195)
- [Peptide results import](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L310-L326)

## 11. multi-level (protein, peptide, proteoform) differential expression via an external pipeline: Existing feature coverage

The label is neutral and the wrapper genuinely stacks results from all three levels. The existing differential-expression testing row covers abundance tests between conditions without limiting the feature level, and the report already cites this same AlphaQuant entry point for that row. The additional detail describes which levels the method returns and how they are packaged.

- [Three-level output documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L180-L195)
- [Pipeline execution and stacking](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L279-L326)

# Not run

- Package code, tests, notebooks, and documentation builds were not executed under the source-only review rules.
- Upstream AlphaQuant and inmoose internals were not checked because neither dependency was a pinned component. The AlphaQuant FDR method is therefore unverified.
- The Codex harness version and exact model identifier were unavailable in the run metadata.
