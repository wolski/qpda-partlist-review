---
title: "proteopy — Differential expression: adversary review"
author: "Wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteopy
  part: differential_expression
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: DEA-STD-SPEC
      outcome: "confirmed"
      reason: "Docstring documents method/group_by/setup and assumptions, but there is no formula interface and no model object returned; results carry only statistics. See 1."
    - criterion: DEA-STD-OUTPUT
      outcome: "confirmed"
      reason: "Result dict and documented DataFrame columns contain mean1/mean2/logfc/tstat/pval/pval_adj/is_diff_abundant only; no SE, CI or nobs anywhere in the module. See 2."
    - criterion: DEA-UNB-MULTIPLE
      outcome: "confirmed"
      reason: "Bonferroni/fdr_bh correction is applied and documented, but nothing documents how imputed values affect the statistics; differential_abundance never reads the imputation mask. See 3."
    - criterion: DEA-PRV-INPUT
      outcome: "confirmed"
      reason: "Slot key {method};{group_by};{design}[;{layer}] is constructed at the storage site and parsed back by get.tests()/get.differential_abundance_df(). See 4."
    - criterion: DEA-STD-TEST
      outcome: "confirmed"
      reason: "The full test tree contains no test referencing differential_abundance or the statistical routines; only varm-slot-name parsing is tested. See 5."
    - criterion: DEA-UNC-REPORT
      outcome: "confirmed"
      reason: "Uncertainty output is tstat/pval (or fstat/pval) only; no SE, df or CI is computed or documented. See 6."
  feature_checks:
    - label: differential-expression testing
      outcome: "confirmed"
      reason: "proteopy.tl.differential_abundance exists at the pinned commit and implements the documented entry point with examples in its docstring. See 7."
    - label: one-way ANOVA for multi-group comparison
      outcome: "confirmed"
      reason: "_perform_anova implements scipy.stats.f_oneway per variable, is reachable via method='anova_oneway', is documented in the docstring, and no existing part-list row covers it. See 8."
  not_run:
    - "Statistical behaviour of the t-test/ANOVA implementations was not executed or numerically verified; all checks are source, test-suite and documentation inspection at the pinned commit, as required for this review."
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

# Method

- Components cloned: proteopy at 75b031b20837be74f75e3f2be47acb2148a52be7 (tag v0.1.1; the annotated tag resolves to this commit, git printed the same "is not a commit!" warning the report records)
- Session read: the reviewed session (pi JSONL, 158 lines) shows only read-only work: skill/template/standards reads, one `git clone --depth 1 --branch v0.1.1`, `git rev-parse HEAD`/`log`, `ls`, `cat`, `nl -ba`, `grep`, `rg` over the clone (including `tl/stat_tests.py` read whole and by cited ranges, `get/stat_tests.py`, `tests/utils/test_parsers.py`, `tests/tl/test_copro.py`, `pl/__init__.py`, `pl/stat_tests.py`, `pp/imputation.py`, README, HISTORY, AGENTS.md, docs rst stubs, one tutorial notebook as JSON), then writing and YAML-checking `report.md` and `git -C src/proteopy status --short`. The tool was never installed or executed; no test was run; no repo file was modified.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

All six verdicts are confirmed and both checked features (the found differential-expression entry point and the proposed one-way ANOVA new feature) are confirmed; no false feature claims were found. Every evidence link the report cites was opened in the session and the cited lines say what the report claims, including all four defects in the report's Defects noticed list, which I re-checked at the pinned commit. The reviewed session shows no execution of the tool's code and no instructions embedded in the repository that were followed.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| DEA-STD-SPEC | ✗ | confirmed | Specification and assumptions are documented, but no formula interface and nothing is returned with the results. See 1. |
| DEA-STD-OUTPUT | ✗ | confirmed | No standard errors, confidence intervals or observation counts in the output. See 2. |
| DEA-UNB-MULTIPLE | ✗ | confirmed | Correction is controlled and documented; imputed-value influence is not documented. See 3. |
| DEA-PRV-INPUT | ✓ | confirmed | The .varm slot key encodes method/contrast/layer and is parsed back by the get functions. See 4. |
| DEA-STD-TEST | ✗ | confirmed | No parameter-recovery or statistical tests exist for the differential-abundance code. See 5. |
| DEA-UNC-REPORT | ✗ | confirmed | Only t/F statistics and p-values are reported. See 6. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| differential-expression testing | confirmed | `proteopy.tl.differential_abundance` exists at the pinned commit with full docstring and examples. See 7. |
| one-way ANOVA for multi-group comparison | confirmed | `method="anova_oneway"` runs a real one-way ANOVA (`stats.f_oneway`) per variable and is documented; not covered by an existing part-list row. See 8. |

# Details

## 1. DEA-STD-SPEC: no formula interface, model not returned

I opened the full entry point. The signature at L622-634 takes `method`, `group_by`, `setup`, `layer`, etc. — there is no formula parameter, and the only statsmodels import in the module is `multipletests` (L12), so no formula/matrix model interface exists anywhere in the DA path. The docstring (L642-720) documents the methods, the two `setup` modes and the assumptions (≥3 samples per group, log space requirement), and the Returns section (L721-807) documents only the varm storage format and result columns; no model object, formula or specification is returned with the results — the design lives only in the slot-name string (L981-988). RE1.0 allows no formula interface only if reasons are explicitly documented; none are. The report's ✗ ("half met") matches RE1.0/RE1.4/RE4.4 as read in `references/standards/regression.md`. The session shows the reviewer read the whole of `tl/stat_tests.py` plus the cited ranges, so no unopened-evidence issue. Confirmed.

- [`differential_abundance` signature and parameters](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L622-L720)
- [Returns section — storage format and columns, no model object](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L721-L807)
- [Slot-name construction](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L981-L988)

## 2. DEA-STD-OUTPUT: no SE, CI or observation counts

The t-test result dict (L263-269) contains `mean1`, `mean2`, `logfc`, `tstat`, `pval` only; the ANOVA result dict (L515-525) adds `fstat`, `pval` and per-group means. The wrapper adds only `pval_adj` and `is_diff_abundant` (L975-976). The documented DataFrame columns (L747-763) match exactly, and a module-wide grep for "standard error|stderr|confidence|degrees of freedom|nobs" returns nothing in the DA path. `logfc` is the coefficient (mean difference, or log2 fold change for linear input, L250-254), so RE4.2 is partly met; RE4.3 and RE4.5 are not. Half met → ✗. Confirmed.

- [t-test result dict — no SE/CI/nobs](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L256-L269)
- [ANOVA result dict — fstat, pval, per-group means](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L509-L525)
- [Documented DataFrame columns](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L747-L763)

## 3. DEA-UNB-MULTIPLE: correction documented, imputed-value influence not

The correction is real and documented: `SUPPORTED_CORRECTIONS` (L46-49), validation (L849-854), the match at L949-953 and `multipletests` at L969-976 producing `pval_adj`/`is_diff_abundant`, with options described in the docstring (L693-701). For the second half I searched independently: the only "impute" mentions in `tl/stat_tests.py` are the error messages telling the user to impute or filter before the test (L230, L236, L502); `differential_abundance` never reads `imputation_mask_X` or `uns["imputation"]`, which `pp/imputation.py` records (L159-181). The `fill_na` docstring (L714-716) documents the substitution itself but not its consequence for the test statistics. Nothing in the docs rst stubs covers it either. One half met, one not → ✗. Confirmed.

- [Multiple-testing correction application](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L948-L976)
- [Correction options documented](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L693-L701)
- [fill_na substitution, consequence not documented](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L834-L840)
- [Imputation mask and metadata recorded (not consumed by the test)](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L159-L181)

## 4. DEA-PRV-INPUT: result links to model, contrast and input

The storage site builds `slot_name = f"{method_label};{group_by_label};{group_label}"` (plus `;{layer_label}` when a layer is used) and stores the DataFrame there (L981-988). `get.differential_abundance_df()` calls `parse_stat_test_varm_slot` and copies `test_type`, `group_by`, `design` onto the merged frame (L149-152); `get.tests()` reports `test_type`, `group_by`, `design`, `design_label`, `design_mode` and `layer` per key (L237-257). The method (model), design (contrast) and layer (which input matrix) are therefore recoverable from each result, and the result lives in the same AnnData as the input. The session shows the reviewer opened all three cited ranges. Confirmed.

- [Slot-name construction](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L981-L988)
- [get.differential_abundance_df parses the key](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/get/stat_tests.py#L144-L152)
- [get.tests() reports design_mode and layer per test](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/get/stat_tests.py#L237-L257)

## 5. DEA-STD-TEST: no parameter-recovery or statistical tests

I enumerated the whole test tree: `tests/pp/test_quantification.py`, `tests/pp/test_filtering.py`, `tests/tl/test_copro.py`, `tests/utils/test_data_structures.py`, `tests/utils/test_parsers.py`, `tests/utils/test_anndata.py`. A grep for `differential_abundance` across `tests/` returns nothing, and the reviewer's own grep for `differential_abundance|_perform_ttest|_execute_anova|ttest_ind|f_oneway|pval_adj|logfc` in tests (visible in the session) likewise found nothing statistical. `tests/tl/test_copro.py` imports only COPF functions (L11-16). `tests/utils/test_parsers.py` L12-25 tests only that `"welch;condition;treated_vs_control"` parses to the expected fields — string parsing, not parameter recovery. G5.6 parameter-recovery tests (and RE7.0/RE7.1-style known-relationship checks) are absent. Confirmed.

- [Only slot-name parsing is tested, no statistical assertions](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/utils/test_parsers.py#L12-L25)
- [tests/tl contains only test_copro.py, which imports COPF functions](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/tl/test_copro.py#L11-L16)

## 6. DEA-UNC-REPORT: uncertainty beyond p-values is absent

Same evidence as 2: the only uncertainty outputs are `tstat`/`pval` from `stats.ttest_ind` (L256-269) or `fstat`/`pval` from `stats.f_oneway` (L509-518); no standard error, degrees of freedom or confidence interval is computed anywhere in the module, and the documented output columns (L747-763) confirm it. There is nothing calibrated or documented beyond p-values, so the candidate criterion is not met → ✗. Confirmed.

- [t-statistic and p-value are the only uncertainty outputs](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L256-L269)
- [Documented output columns — no SE/df/CI](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L747-L763)

## 7. differential-expression testing (found): entry point exists and does what the label says

`differential_abundance` is defined at L622 and runs to L996, matching the cited range. It validates inputs (space, method, correction, alpha, ≥3 samples per group, no NaN unless `fill_na`), dispatches to two-sample t-test executors or the ANOVA executor (L920-946), applies multiple-testing correction per comparison (L967-976) and stores DataFrames in `adata.varm` (L978-989). The documentation link L635-807 is exactly the function docstring, including worked examples (L782-807), and matches the part-list row "Tests abundance differences between experimental conditions or contrasts". The session shows the reviewer read the whole file plus every cited range. Confirmed.

- [`differential_abundance` implementation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L622-L996)
- [Documentation (docstring with examples)](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L635-L807)

## 8. one-way ANOVA for multi-group comparison (new feature): real and not a duplicate

`_perform_anova` (L445-527) validates group sizes and NaNs, runs `scipy.stats.f_oneway` per variable (L509-513) and returns `fstat`, `pval` and per-group means. It is reachable through the public API: `"anova_oneway"` is in `SUPPORTED_METHODS` (L32-37, `equal_var=True`) and dispatches to `_execute_anova` (L933-934). The documentation link L654-658 describes `anova_oneway` in the docstring ("One-way ANOVA assuming equal variances, testing whether any group differs from the others. Requires at least 3 groups."). The label is neutral and describes a distinct statistical method; no existing part-list row (moderated t-test, linear/mixed-effects, peptide-level, Bayesian) covers one-way ANOVA, and the generic "differential-expression testing" row is the parent row this new feature would sit alongside, not a duplicate of it. Note the report's related defect is accurate: `"anova_oneway_welch"` is listed as supported (L38-43) and documented (L659-661) but `_perform_anova` raises `NotImplementedError` for `equal_var=False` (L478-484) — I verified this independently; it belongs in the report's defects list, which it does. Confirmed.

- [`_perform_anova` implementation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L445-L527)
- [`anova_oneway` documented in the docstring](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L654-L658)
- [`anova_oneway_welch` documented but raises NotImplementedError](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L478-L484)

# Not run

- Statistical behaviour of the t-test/ANOVA implementations was not executed or numerically verified (running the tool is out of scope for this review); verdicts rest on source, the test suite and documentation at the pinned commit.
- The Sphinx-generated API pages (`docs/sphinx/source/api/generated/*`) were not checked for existence; the report states they were absent at this commit, and I only consulted the `.rst` autosummary stubs that are present.
- Tutorial notebook rendered outputs (e.g. significant-protein counts) were not independently verified; the report also did not run them.
- The four entries in the report's Defects noticed list were re-checked and all four citations match the code, but per the adversary skill they are not separately scored; the anova_oneway_welch defect is additionally noted under feature check 8.