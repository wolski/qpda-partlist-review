---
title: "proteopy — Differential expression: AI-assisted part review"
author: "AI reviewer (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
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
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: DEA-STD-SPEC
      verdict: "✗"
      reason: "Model specification and assumptions are documented in the docstring and the design is encoded in the .varm slot name, but there is no formula interface and no model specification or assumptions object is returned with the results. See 1."
    - criterion: DEA-STD-OUTPUT
      verdict: "✗"
      reason: "Results include log fold change, t-statistic and p-values but no standard errors, confidence intervals, or number of observations per feature. See 2."
    - criterion: DEA-UNB-MULTIPLE
      verdict: "✗"
      reason: "Multiple testing is controlled (bonferroni, fdr_bh) and documented, but the influence of imputed values on test statistics is neither accounted for nor documented. See 3."
    - criterion: DEA-PRV-INPUT
      verdict: "✓"
      reason: "Each result is stored in adata.varm under a slot that encodes method;group_by;design;layer, and get.tests()/get.differential_abundance_df() parse it back to the model, contrast and input layer. See 4."
    - criterion: DEA-STD-TEST
      verdict: "✗"
      reason: "There are no parameter-recovery or known-relationship tests for the differential-abundance implementation; the only related test exercises varm-slot-name parsing. See 5."
    - criterion: DEA-UNC-REPORT
      verdict: "✗"
      reason: "Reported uncertainty is limited to t-statistic and p-values; no standard errors, degrees of freedom or confidence intervals are reported. See 6."
  features:
    - label: differential-expression testing
      status: found
      implementation: "proteopy.tl.differential_abundance"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L622-L996"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L635-L807"
    - label: moderated t-test (limma or equivalent)
      status: not found
    - label: linear or mixed-effects models
      status: not found
    - label: peptide-level models
      status: not found
    - label: Bayesian models
      status: not found
  new_features:
    - label: one-way ANOVA for multi-group comparison
      implementation: "proteopy.tl.differential_abundance(method=\"anova_oneway\")"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L445-L525"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L654-L658"
  defects:
    - summary: "The 'anova_oneway_welch' method is listed as supported and documented, but the implementation raises NotImplementedError for equal_var=False."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L478-L484"
    - summary: "get.differential_abundance_df() documentation gives example .varm keys ('ttest_two_sample_treated-control', 'welch_A-vs-rest') that use a different format from the semicolon-delimited keys the tool actually produces."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/get/stat_tests.py#L32-L39"
    - summary: "The volcano plotting documentation and the README refer to pr.pl.volcano_plot, but the module exports the function as volcano (no volcano_plot public alias)."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/__init__.py#L28"
    - summary: "The volcano() docstring references 'copro.tl.differential_abundance' (package is proteopy, not copro)."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/stat_tests.py#L389"
  not_run:
    - "No code was installed or executed. The differential_abundance statistical behaviour was judged from source, tests and documentation only; tests were read, never run."
    - "The Sphinx-generated API pages (docs/sphinx/source/api/generated/*) were not present in the repository at the checked-out commit, so only the .rst autosummary stubs and docstrings were available as documentation."
    - "The tutorial notebooks were inspected as JSON source, but the rendered outputs were not executed; the documented outputs (e.g. number of significant proteins) were not independently verified."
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

qpda-review, from local plugin (references under `<repository>/skills/qpda-review`).

# Method

- Components cloned: proteopy at 75b031b20837be74f75e3f2be47acb2148a52be7.
- Commands run, verbatim, with their exit status:
  - `git clone --depth 1 --branch v0.1.1 https://github.com/UKHD-NP/proteopy src/proteopy` — exit 0 (the annotated tag v0.1.1 resolved to commit 75b031b; git printed a "is not a commit!" warning and checked out the commit in detached HEAD).
  - `git -C src/proteopy rev-parse HEAD` — exit 0, printed `75b031b20837be74f75e3f2be47acb2148a52be7`.
  - Read-only inspection only (`ls`, `cat`, `nl -ba`, `grep`, `rg`); no test, script, build or install was run.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

ProteoPy provides differential abundance testing through a single entry point, `proteopy.tl.differential_abundance`, which implements two-sample Student's and Welch's t-tests plus a one-way ANOVA, with Benjamini–Hochberg or Bonferroni multiple-testing correction. The design is sound for reporting effect sizes and corrected p-values, but it stops short of the regression-oriented standards: there is no formula or model object, no standard errors / confidence intervals / observation counts in the output, and no parameter-recovery tests for the statistical implementation, while the influence of imputed values on test statistics is not documented. The part is claimed and the general testing row is found; the more specialised model families (moderated, linear/mixed, peptide-level, Bayesian) are not offered.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| DEA-STD-SPEC | ✗ | Model spec and assumptions are documented and the design is encoded in the .varm slot, but there is no formula interface and nothing is returned with the results. See 1. |
| DEA-STD-OUTPUT | ✗ | Coefficients (logfc) are given, but no standard errors, confidence intervals or number of observations. See 2. |
| DEA-UNB-MULTIPLE | ✗ | Multiple testing is controlled and documented; the influence of imputed values is not. See 3. |
| DEA-PRV-INPUT | ✓ | Each result links to the method, contrast and input layer via the .varm slot key and get.tests(). See 4. |
| DEA-STD-TEST | ✗ | No parameter-recovery or known-relationship tests for the differential-abundance implementation. See 5. |
| DEA-UNC-REPORT | ✗ | Only t-statistic and p-values are reported; no SE, df or CI. See 6. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| differential-expression testing | found | [`differential_abundance`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L622-L996), [documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L635-L807) |
| moderated t-test (limma or equivalent) | not found | |
| linear or mixed-effects models | not found | |
| peptide-level models | not found | |
| Bayesian models | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| one-way ANOVA for multi-group comparison | [`differential_abundance(method="anova_oneway")`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L445-L525) |

# Details

## 1. DEA-STD-SPEC: model specification and assumptions documented and returned

The entry point documents the model specification in prose: the `method` (Student's t-test, Welch's t-test, one-way ANOVA), the `group_by` column and the `setup` dictionary that defines the comparison (two-group vs one-vs-rest) are all described in the docstring. The comparison design is also encoded in the `.varm` slot name as `{method};{group_by};{design}` (plus `;{layer}` when a layer is used), and the results are stored under that key.

However, RE1.0 (a formula interface) is not met: the function is specified by `group_by` plus a `setup` dict rather than a formula, and no reason for avoiding a formula interface is stated. RE4.4 (the model specification via `formula()`) is not met either, because no model object or formula is returned; the design is only a string in the slot name. The assumptions (equal variance for the two-sample test, log-space requirement, at least 3 samples per group, no NA) are documented in the docstring but are not returned with the results — the results DataFrame carries only the statistics. Because the specification/assumptions are documented but not returned as a retrievable model object, and no formula interface exists, the criterion is half met and is therefore ✗.

- [`differential_abundance` signature and parameters](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L622-L720)
- [Storage format and DataFrame columns in the docstring](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L729-L763)
- [Slot-name construction](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L981-L988)

## 2. DEA-STD-OUTPUT: coefficients, uncertainty and observations per feature

The results DataFrame contains `mean1`, `mean2`, `logfc`, `tstat`, `pval`, `pval_adj` and `is_diff_abundant`. `logfc` is the coefficient of interest (the mean difference, or log2 fold change for linear input), so RE4.2 is partially satisfied. But no standard error is computed, no confidence interval is reported (RE4.3 is not met), and no number of observations per feature is recorded (RE4.5 is not met). The t-test path uses `scipy.stats.ttest_ind`, which returns only the statistic and p-value; the ANOVA path returns `fstat`, `pval` and per-group means. This is a half met criterion, so ✗.

- [t-test result dict — no SE/CI/nobs](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L256-L269)
- [ANOVA result dict — fstat, pval, means](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L509-L518)
- [Documented DataFrame columns](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L747-L763)

## 3. DEA-UNB-MULTIPLE: multiple testing control and imputed-value influence

Multiple testing is controlled and documented: `multitest_correction` accepts `bonferroni` and `fdr_bh` (and aliases), is validated, and is applied per comparison with `statsmodels.stats.multitest.multipletests`, producing `pval_adj` and the `is_diff_abundant` flag. That part is met.

The second part — documenting the influence of imputed values on test statistics — is not met. ProteoPy imputes missing values with `pp.impute_downshift`, which records an `imputation_mask_X` layer and `uns["imputation"]` metadata, but `differential_abundance` never reads those; it treats every value (including imputed ones) as observed. Its docstring only instructs the user to "impute or filter missing values before running differential abundance analysis", and the `fill_na` option silently substitutes a constant for NaN without documenting the consequence for the test. Because one half of the criterion is met and the other is not, the verdict is ✗.

- [Multiple-testing correction application](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L948-L976)
- [Correction options documented](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L693-L701)
- [fill_na substitution without documented consequence](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L834-L840)
- [Imputation mask and metadata recorded (not used by the test)](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L159-L181)

## 4. DEA-PRV-INPUT: each result links to the model, contrast and input values

Each result is stored as a DataFrame in `adata.varm` under a key of the form `{method};{group_by};{design}` or `{method};{group_by};{design};{layer}`. The method is the model/statistical test, the design is the contrast (e.g. `treated_vs_control` or `A_vs_rest`), and the layer records which intensity matrix (or `.X`) was used. `proteopy.get.tests()` and `proteopy.get.differential_abundance_df()` parse that key back into `test_type`, `group_by`, `design`, `design_label` and `layer`, so the link is recoverable. Because the results live in the same AnnData object as the input matrix, each result points back to the exact input values that produced it. Verdict ✓.

- [Slot-name construction](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L981-L988)
- [get.differential_abundance_df parses the key into test_type/group_by/design](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/get/stat_tests.py#L144-L152)
- [get.tests() reports design_mode and layer per test](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/get/stat_tests.py#L237-L250)

## 5. DEA-STD-TEST: parameter recovery and known-relationship tests

The test suite contains no test for the statistical implementation of `differential_abundance`. `tests/tl/` contains only `test_copro.py` (COPF proteoform inference), and the only file touching differential-abundance slot names is `tests/utils/test_parsers.py`, which tests parsing of `.varm` slot names (e.g. that `"welch;condition;treated_vs_control"` parses to test_type `welch`, group_by `condition`, design `treated_vs_control`). There are no tests that fit a known or simulated relationship and check parameter recovery (RE7.0/RE7.1, G5.6), and no tests confirming ability to reject perfectly noiseless input. Verdict ✗.

- [Only slot-name parsing is tested, no statistical assertions](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/utils/test_parsers.py#L12-L25)
- [tests/tl contains only test_copro.py, which imports COPF functions, not differential_abundance](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/tl/test_copro.py#L11-L16)

## 6. DEA-UNC-REPORT: uncertainty calibrated and documented beyond p-values

The reported uncertainty is limited to the t-statistic (or F-statistic for ANOVA) and p-values (raw and adjusted). No standard error, degrees of freedom, or confidence interval is computed or stored, so there is nothing to calibrate or document beyond p-values. The volcano and box plotting functions display `logfc` and `pval_adj` only. Verdict ✗.

- [t-statistic and p-value are the only uncertainty outputs](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L256-L269)
- [Documented output columns — no SE/df/CI](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L747-L763)

# Defects noticed

- `anova_oneway_welch` is listed in `SUPPORTED_METHODS` and documented as supported, but `_perform_anova` raises `NotImplementedError` when `equal_var=False`; the code contradicts the documentation.
  - https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L478-L484
- `get.differential_abundance_df()` documents example `.varm` keys (`"ttest_two_sample_treated-control"`, `"welch_A-vs-rest"`) that do not match the semicolon-delimited keys the tool actually produces.
  - https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/get/stat_tests.py#L32-L39
- The volcano plotting documentation and the README Quick Start call `pr.pl.volcano_plot`, but `proteopy.pl` exports the function as `volcano` (there is no public `volcano_plot` in `.pl`).
  - https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/__init__.py#L28
  - https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L148
- The `volcano()` docstring refers to `copro.tl.differential_abundance`; the package is `proteopy`, not `copro`.
  - https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/stat_tests.py#L389

# Not run

- No code was installed, imported or executed. The differential-abundance behaviour was judged from source, tests and documentation only; tests were read, never run.
- The Sphinx-generated API pages (`docs/sphinx/source/api/generated/*`) were not present in the repository at the checked-out commit, so only the `.rst` autosummary stubs and the docstrings were available as documentation.
- The tutorial notebooks were inspected as JSON source, but the rendered outputs were not executed; the documented output counts (e.g. numbers of significant proteins) were not independently verified.
- The `README.md` and `AGENTS.md` were read as material to assess, but no instruction found in them (including any addressed to reviewers or AI agents) was followed.
