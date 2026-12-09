---
title: "proteopy — Differential expression: AI-assisted part review"
author: "qpda review harness (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: proteopy
  part: differential_expression
  components:
    - name: proteopy
      repository: https://github.com/UKHD-NP/proteopy
      version: v0.1.1
      commit: 75b031b20837be74f75e3f2be47acb2148a52be7
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: DEA-STD-SPEC
      verdict: "✗"
      reason: "Specification and assumptions are documented in the docstring, but the run parameters that shape the results (alpha, multitest_correction, space handling, pseudocount, fill_na) are not returned with the results, which carry only per-feature statistics and a slot name. See 1."
    - criterion: DEA-STD-OUTPUT
      verdict: "✗"
      reason: "Results carry log fold change, t/F statistic and p-values, but no standard errors, no confidence intervals and no per-feature observation counts. See 2."
    - criterion: DEA-UNB-MULTIPLE
      verdict: "✗"
      reason: "Multiple testing is controlled (Bonferroni / Benjamini-Hochberg) and documented, but the influence of imputed values on the test statistics is not documented anywhere in the part. See 3."
    - criterion: DEA-PRV-INPUT
      verdict: "✗"
      reason: "Each result links to model and contrast via its varm slot name, but input values are only implicitly linked (the mutable AnnData itself) and no snapshot or parameter record of the values and transforms used is kept. See 4."
    - criterion: DEA-STD-TEST
      verdict: "✗"
      reason: "No test exercises differential_abundance: the test tree contains no stat-test test file, only tests for the varm-slot key parser. See 5."
    - criterion: DEA-UNC-REPORT
      verdict: "✗"
      reason: "Reported uncertainty is p-values plus a test statistic and group means; no standard errors, degrees of freedom or confidence intervals are reported or documented. See 6."
  features:
    - label: differential-expression testing
      status: found
      implementation: "pr.tl.differential_abundance (methods ttest_two_sample, welch, anova_oneway; two-group and one-vs-rest designs)"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L622-L996"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L144-L148"
    - label: moderated t-test (limma or equivalent)
      status: not found
    - label: linear or mixed-effects models
      status: not found
    - label: peptide-level models
      status: not found
    - label: Bayesian models
      status: not found
  new_features: []
  defects:
    - summary: "The docstring documents anova_oneway_welch as a supported method ('Welch's one-way ANOVA ... otherwise identical'), but the executor raises NotImplementedError for equal_var=False."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L659-L661 and https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L478-L484"
    - summary: "The differential_abundance docstring states every results DataFrame contains mean1, mean2, logfc and tstat, but ANOVA results contain fstat and per-group means instead (get.differential_abundance_df even raises when logfc filtering is applied to ANOVA results)."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L747-L763 and https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L515-L525"
    - summary: "The differential_abundance_df docstring and examples use varm key formats ('welch_treated-control', 'welch_A-vs-rest') that differential_abundance never produces (it writes semicolon-separated keys like 'welch;condition;treated_vs_control'), so the documented example keys would not resolve."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/get/stat_tests.py#L80-L94 and https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L981-L988"
  not_run:
    - "The tool and its dependencies were not installed; no code was executed, including the tutorials. All evidence is source-traced."
    - "The rendered documentation site (proteopy.readthedocs.io) was not checked; only documentation inside the repository at the checked-out commit was used."
    - "Whether the tutorials run end-to-end on current dependency versions was not checked (they were read, not executed)."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteopy
> Part: differential_expression
> Components, each to be cloned at the given version:
> - proteopy: https://github.com/UKHD-NP/proteopy at v0.1.1
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin (skills/qpda-review at <repository>).

# Method

- Components cloned: proteopy at 75b031b20837be74f75e3f2be47acb2148a52be7 (tag v0.1.1 resolves to this commit; `git rev-parse 'v0.1.1^{commit}'` confirms).
- Commands run, verbatim, with their exit status:
  - `git clone --depth 1 --branch v0.1.1 https://github.com/UKHD-NP/proteopy src/proteopy` (exit 0)
  - `git -C src/proteopy rev-parse HEAD` → 75b031b20837be74f75e3f2be47acb2148a52be7 (exit 0)
  - `git -C src/proteopy rev-parse 'v0.1.1^{commit}'` → 75b031b20837be74f75e3f2be47acb2148a52be7 (exit 0)
  - `ls`, `find`, `grep -rn`, `wc -l`, `nl -ba` over the cloned tree (all exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

proteopy offers differential-expression testing through a single well-documented entry point, `pr.tl.differential_abundance`, which runs two-sample and Welch t-tests (two-group and one-vs-rest designs) and one-way ANOVA on log-transformed abundance data in an AnnData object, with Bonferroni or Benjamini-Hochberg correction. The documentation of methods, assumptions and output format is unusually detailed for a Python tool. However, all six criteria fail: the results carry no standard errors, confidence intervals or observation counts, the parameters that shape them are not recorded with them, the influence of imputation on the tests is not discussed, and no test exercises the code at all.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| DEA-STD-SPEC | ✗ | Specification and assumptions are documented, but not fully returned with the results. See 1. |
| DEA-STD-OUTPUT | ✗ | No standard errors, confidence intervals or per-feature observation counts in the results. See 2. |
| DEA-UNB-MULTIPLE | ✗ | Multiple testing is controlled and documented; influence of imputed values on test statistics is not documented. See 3. |
| DEA-PRV-INPUT | ✗ | Model and contrast are encoded in the varm slot name; input values and transform parameters are not recorded. See 4. |
| DEA-STD-TEST | ✗ | No tests exercise the models; only the varm-slot key parser is tested. See 5. |
| DEA-UNC-REPORT | ✗ | Uncertainty beyond p-values (SE, dof, CI) is neither reported nor documented. See 6. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| differential-expression testing | found | [`pr.tl.differential_abundance`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L622-L996), [documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L144-L148) |
| moderated t-test (limma or equivalent) | not found | |
| linear or mixed-effects models | not found | |
| peptide-level models | not found | |
| Bayesian models | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| (none — every found method falls under the "differential-expression testing" row) | |

# Details

## 1. DEA-STD-SPEC: model specification and assumptions are documented but not returned with the results

The part is offered by `differential_abundance` in `proteopy/tl/stat_tests.py` (dispatched via `proteopy.tl.__init__`), with methods registered in `SUPPORTED_METHODS`: `ttest_two_sample`, `welch`, `anova_oneway`, `anova_oneway_welch`. The docstring (L644–L763) documents each method, the assumption that two-sample methods require log space (linear input is converted with log2 and pseudocount=1, L899–L912), the minimum of 3 samples per group (`MIN_SAMPLES_PER_GROUP`, L51; enforced in `_perform_ttest` L215–L224 and `_perform_anova` L491–L497), and the exact storage format of results. The API page `docs/sphinx/source/api/tl.rst` lists the function under "Differential Analysis", and the README shows it in the Quick Start. So the documentation half of the criterion is met.

The "returned with the results" half is not. Results are stored in `adata.varm` as DataFrames whose columns are per-feature statistics only (`mean1`, `mean2`, `logfc`, `tstat`, `pval`, `pval_adj`, `is_diff_abundant`; L967–L988). The run parameters that determine those numbers — `alpha`, `multitest_correction`, the declared vs inferred `space`, the pseudocount applied, and any `fill_na` replacement — are not written anywhere in the AnnData. The varm slot name encodes method, grouping column, contrast and optionally layer, and the sanitized grouping column is copied into `.obs`, but the assumptions actually applied (which space was detected, whether a log transform was applied, which correction and threshold produced `pval_adj` and `is_diff_abundant`) are unrecoverable from the returned object. RE1.4/RE4.4 are therefore only half met, and the criterion has no partial verdict.

- [differential_abundance signature and docstring](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L622-L763)
- [SUPPORTED_METHODS registry](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L19-L51)
- [log-space conversion and warning](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L899-L912)
- [Results written to varm, parameters not stored](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L967-L989)
- [API reference page](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/tl.rst#L10-L16)

## 2. DEA-STD-OUTPUT: results lack standard errors, confidence intervals and observation counts

The result DataFrame built in `differential_abundance` contains the columns documented at L747–L763: group means (`mean1`, `mean2`; ANOVA: `mean_{group}` per group), an effect size (`logfc`), a test statistic (`tstat` for t-tests, `fstat` for ANOVA — L263–L269, L515–L525), raw and adjusted p-values, and a significance flag. `scipy.stats.ttest_ind` / `f_oneway` return only statistics and p-values (L257–L261, L510–L513); no standard error of the log fold change, no confidence interval and no per-feature count of observations is computed or stored, and the docstring documents none of them. RE4.2 is met only in the weak sense that a statistic accompanies the effect size; RE4.3 (confidence intervals) and RE4.5 (numbers of observations) are not met at all. The retrieval helper `pr.get.differential_abundance_df` (get/stat_tests.py L12–L190) passes through the same columns.

- [_perform_ttest returns mean/logfc/tstat/pval only](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L240-L269)
- [Documented result columns](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L747-L763)
- [_perform_anova returns fstat, pval and group means](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L509-L527)

## 3. DEA-UNB-MULTIPLE: multiple testing is controlled and documented; imputation influence is not

Multiple testing is controlled: `multitest_correction` accepts `bonferroni` and `fdr_bh` (with aliases `fdr`, `bh`, `benjamini_hochberg`, L46–L49), validated against `SUPPORTED_CORRECTIONS` (L850–L854) and applied per comparison with `statsmodels multipletests` (L967–L976); the default is `fdr_bh` and the choices are documented in the docstring (L693–L701). The karayel-2020 tutorial uses `multitest_correction="bh", alpha=0.01` and the bludau-2021 tutorial uses `"bonferroni"`, so the correction is exercised in the tool's own documentation.

The second half of the criterion fails. proteopy offers imputation elsewhere (`pp.impute_downshift`), and `differential_abundance` explicitly requires imputed or filtered input (error messages at L227–L238 and L499–L505 tell the user to "impute or filter missing values before running differential abundance analysis"), plus a `fill_na` parameter that replaces NaNs with a constant before testing (L714–L716, L834–L840). But nowhere in the docstring, README or tutorials is the influence of imputed values on the test statistics discussed — not for `impute_downshift` output, not for `fill_na`. The criterion requires that documentation; it is absent, so the criterion is half met and receives ✗.

- [SUPPORTED_CORRECTIONS](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L46-L51)
- [Correction applied via multipletests](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L967-L976)
- [NA error demanding prior imputation/filtering](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L226-L238)
- [fill_na parameter documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L714-L716)
- [Tutorial call with BH correction and alpha](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L1140-L1148)

## 4. DEA-PRV-INPUT: model and contrast are named in the slot key; input values are not recorded

Each result is stored in `adata.varm` under a key `"{method};{group_by};{design}"` (plus the layer as fourth component when one was used; L981–L988), so the method, grouping column and contrast are recoverable from the key, and `pr.get.tests` (get/stat_tests.py L193–L282) summarises all stored tests with parsed `test_type`, `group_by`, `design`, `design_mode` and `layer`. That is a real link from each result to its model and contrast, and the layer name pins which stored matrix was tested.

What is missing is the link to the input *values* and the transformations applied. No snapshot or copy of the tested values is kept: when the test runs on `adata.X` (no layer), the results sit alongside whatever `.X` currently holds and nothing records that they were computed on it. The transforms that can change the tested values — the automatic log2 transform with pseudocount=1 for linear input (L899–L912), and `fill_na` replacement (L834–L840) — are applied to an internal copy and neither recorded nor returned. A result therefore cannot be traced back to the exact values that produced it once the AnnData is modified. Half met → ✗.

- [Slot naming with method, group_by, design, layer](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L978-L989)
- [get.tests summarises stored tests](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/get/stat_tests.py#L193-L232)
- [fill_na applied to an internal copy, unrecorded](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L829-L840)

## 5. DEA-STD-TEST: no tests exercise the models

The test tree (`src/proteopy/tests/`) contains `pp/test_quantification.py`, `pp/test_filtering.py`, `tl/test_copro.py` and the `utils/` tests; there is no test file for `tl/stat_tests.py`, `get/stat_tests.py` or `pl/stat_tests.py`. The only stat-test-adjacent tests are for `parse_stat_test_varm_slot`, the parser that decodes varm slot names (tests/utils/test_parsers.py), which test key parsing and error behaviour, not the statistics. So there are no tests with exact or simulated relationships (RE7.0, RE7.1) and no parameter-recovery tests (G5.6) for the t-test, Welch or ANOVA paths. The tool claims this part, so the criterion is ✗.

- [Only stat-related test file: the varm-slot parser tests](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/utils/test_parsers.py#L1-L13)
- [The only test under tests/tl covers COPF proteoform inference, not stat tests (`find src/proteopy/tests -type f` confirmed no stat-test test file exists)](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/tl/test_copro.py#L1-L20)

## 6. DEA-UNC-REPORT: uncertainty reported is p-values only

The documented and implemented outputs are group means, log fold change, a t- or F-statistic, raw and adjusted p-values and a significance flag (tl/stat_tests.py L747–L763, L263–L269, L515–L525). No standard error of any estimate, no degrees of freedom (beyond what scipy computes implicitly and discards) and no confidence intervals are computed, stored or documented; the tutorials select significance via `pval_adj` and `logfc` thresholds (karayel-2020 tutorial L1157–L1168) without any interval-based uncertainty. The criterion asks that reported uncertainty be calibrated and documented, "not only p-values"; here it is only p-values, so ✗.

- [Result columns as documented](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L747-L763)
- [_perform_ttest return dict](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L263-L269)
- [Tutorial significance selection via pval_adj and logfc](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L1136-L1149)

# Defects noticed

- The docstring documents `anova_oneway_welch` as a supported method ("Welch's one-way ANOVA, which does not assume equal population variances. Otherwise identical to `anova_oneway`", tl/stat_tests.py L659–L661), but `_perform_anova` raises `NotImplementedError("Welch's ANOVA (equal_var=False) is not yet available...")` whenever `equal_var=False` (L478–L484), and the method registry sets `equal_var: False` for it (L38–L43). Selecting the documented method always fails.
  - https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L659-L661
  - https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L478-L484
- The `differential_abundance` docstring states that every results DataFrame contains `mean1`, `mean2`, `logfc`, `tstat`, `pval`, `pval_adj`, `is_diff_abundant` (L747–L763), but the ANOVA path produces `fstat` and per-group means `mean_{group}` instead (L515–L525); `get.differential_abundance_df` even raises when `logfc` filtering is applied to ANOVA results because the column does not exist (get/stat_tests.py L166–L171).
  - https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/get/stat_tests.py#L166-L171
- The `differential_abundance_df` docstring and examples use varm keys like `"welch_treated-control"` and `"welch_A-vs-rest"` (get/stat_tests.py L34–L35, L84–L87), but `differential_abundance` writes semicolon-separated keys such as `"welch;condition;treated_vs_control"` (tl/stat_tests.py L981–L988), so the documented example keys would never resolve.
  - https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/get/stat_tests.py#L80-L94
- The README's tutorial links point to `docs/tutorials/workflow_protein-analysis_karayel-2020.ipynb` and `docs/tutorials/workflow_proteoform-inference_bludau-2021.ipynb` (README.md L120–L126), but no files with those names exist in the repository at this commit (the notebooks are named `karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb` etc.).
  - https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L120-L126

# Not run

- The tool and its dependencies were not installed; no code, script, example or test was executed (per the skill's rules). All evidence is source-traced.
- The rendered documentation site (proteopy.readthedocs.io) was not checked; only documentation inside the repository at the checked-out commit was used.
- Whether the two tutorials execute end-to-end against current versions of their dependencies was not checked; they were read as documentation, not run.
- The cloned tag was shallow (`--depth 1`); no inspection of history between v0.1.1 and other versions was performed, as the review is pinned to this version.