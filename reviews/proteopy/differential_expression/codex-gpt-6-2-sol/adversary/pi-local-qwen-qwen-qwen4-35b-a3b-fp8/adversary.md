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
    harness: "Codex (version unavailable)"
    model: "GPT-6 (exact identifier unavailable)"
  harness: "pi 1.8.0"
  model: "Qwen/Qwen4-35B-A3B-FP8"
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: "DEA-STD-SPEC"
      outcome: "confirmed"
      reason: "The docstring documents no distributional assumptions and the stored key carries no full specification; every cited range matches. See 1."
    - criterion: "DEA-STD-OUTPUT"
      outcome: "confirmed"
      reason: "Result dicts hold means, logfc, tstat and pvals but no standard errors, intervals or observation counts. See 2."
    - criterion: "DEA-UNB-MULTIPLE"
      outcome: "confirmed"
      reason: "multipletests control is documented, but no documentation anywhere ties imputed values to the test statistics. See 3."
    - criterion: "DEA-PRV-INPUT"
      outcome: "confirmed"
      reason: "The varm key stores method, grouping, design and optional layer only; the filled/transformed matrix and its settings are not preserved. See 4."
    - criterion: "DEA-STD-TEST"
      outcome: "confirmed"
      reason: "No test in the tree calls differential_abundance; only result-key parser tests exist. See 5."
    - criterion: "DEA-UNC-REPORT"
      outcome: "confirmed"
      reason: "No standard errors, degrees of freedom or confidence intervals appear in the results or their documentation. See 6."
  feature_checks:
    - label: "differential-expression testing"
      outcome: "confirmed"
      reason: "The entry point, evidence and documentation ranges all match at the pinned commit and do what the label says. See 7."
    - label: "peptide-level models"
      outcome: "confirmed"
      reason: "Differential abundance runs on peptide-indexed AnnData validated by is_proteodata; per-peptide tests rather than a joint model, but the label holds. See 8."
    - label: "Independent two-sample Student’s and Welch’s t-tests"
      outcome: "duplicate"
      reason: "The implementation exists and the label is neutral, but the 'differential-expression testing' row scope covers it. See 9."
    - label: "One-way ANOVA"
      outcome: "duplicate"
      reason: "The implementation exists and the label is neutral, but the 'differential-expression testing' row scope covers it. See 10."
  not_run:
    - "The tool, its tests and its build were never executed or installed; numerical behaviour, calibration and runtime claims could not be checked."
    - "Tutorial notebook contents were not independently re-read; no report link cites them and the session had read the cited slices."
    - "The reviewed report's Defects noticed list is outside this check's scope; the defects were not adjudicated."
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

- Components cloned: proteopy at `75b031b20837be74f75e3f2be47acb2148a52be7`
- Session read: the session shows only read-only work — `git clone` of the tag, `git rev-parse HEAD`, `git status`, and `nl`/`sed`/`rg`/`cat` over `proteopy/tl/stat_tests.py` (whole file, in slices), `proteopy/get/stat_tests.py`, `proteopy/AGENTS.md`, `README.md`, `tests/utils/test_parsers.py`, `proteopy/utils/anndata.py` (filtered), `proteopy/ann/base_anndata.py`, `docs/sphinx/source/api/tl.rst`, slices of the two tutorial notebooks, `rg --files src/proteopy/tests`, searches for limma/mixed-effects/Bayesian/imputation terms, and the cited standards files; a final `ruby -ryaml` check validated the report's own YAML. Nothing of the tool was installed or executed, matching the report's Method section.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

All six verdict checks are confirmed and none disputed; the reviewer read every cited file and each cited line range says what the report claims. Of the four feature checks, two found features are confirmed and both proposed new features are duplicates of the existing "differential-expression testing" row, since that row's scope already covers two-sample t-tests and one-way ANOVA; there are no false feature claims. The repository's AGENTS.md contains agent-facing development guidance, which the report itself flagged as a defect and which was treated as content here.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| DEA-STD-SPEC | ✗ | confirmed | Assumptions and the stored specification are indeed incomplete; cited ranges match. See 1. |
| DEA-STD-OUTPUT | ✗ | confirmed | No SEs, CIs or observation counts in either result path. See 2. |
| DEA-UNB-MULTIPLE | ✗ | confirmed | Correction is documented; imputation's influence on test statistics is documented nowhere. See 3. |
| DEA-PRV-INPUT | ✗ | confirmed | Keys link method/grouping/design/layer only; processed inputs and settings are not preserved. See 4. |
| DEA-STD-TEST | ✗ | confirmed | No test exercises differential_abundance or its statistics. See 5. |
| DEA-UNC-REPORT | ✗ | confirmed | Results and docs report statistics and p-values only. See 6. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| differential-expression testing | confirmed | `proteopy.tl.differential_abundance` exists, is documented in its docstring and in `tl.rst`, and the cited ranges match. See 7. |
| peptide-level models | confirmed | The entry point accepts peptide-indexed AnnData (validated by `is_proteodata`); tests are per-peptide, not a joint model, but the label holds. See 8. |
| Independent two-sample Student’s and Welch’s t-tests | duplicate | Implemented, but covered by the "differential-expression testing" row. See 9. |
| One-way ANOVA | duplicate | Implemented, but covered by the "differential-expression testing" row. See 10. |

# Details

## 1. DEA-STD-SPEC: assumptions and stored specification

I read the full docstring of `differential_abundance` (L635-L808) and the storage code (L962-L988). The docstring describes the four methods, the two comparison modes, space handling and `fill_na`, and mentions equal-variance assumptions for the t-test and ANOVA, but a repository-wide search for normality/assumption language finds nothing about within-group normality or the consequences of violations (RE1.4). The stored `varm` key is `{method};{group_by};{design}(;{layer})` and retains neither the effective space nor the missing-value settings as a complete specification (RE4.4). The cited ranges L644-L690, L705-L716, L962-L988 and the peptide-validation text in `utils/anndata.py` L386-L400 (inside the `is_proteodata` docstring, function defined at L361) all match what the report says. The session opened every one of these files. The ✗ verdict stands.

- [Method and design documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L644-L690)
- [Result key and storage](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L962-L988)
- [Peptide-level validation docstring](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/utils/anndata.py#L386-L400)

## 2. DEA-STD-OUTPUT: effect estimates and sample counts

The two-group result dict (L263-L269) contains `mean1`, `mean2`, `logfc`, `tstat`, `pval`; the ANOVA result dict (L515-L527) contains `fstat`, `pval` and `mean_<group>` per group; the post-test step (L967-L976) adds only `pval_adj` and `is_diff_abundant`. A search for standard-error/confidence/degrees-of-freedom terms in both `tl/stat_tests.py` and `get/stat_tests.py` returns nothing. Group sizes are validated (L211-L224, L491-L497) but never returned. RE4.3 and RE4.5 are unmet, so ✗ is correct; the cited ranges match.

- [Two-group estimates and output](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L240-L269)
- [ANOVA checks and output](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L486-L527)

## 3. DEA-UNB-MULTIPLE: multiplicity and imputation

`multipletests` is applied per contrast inside the result loop (L967-L976), so one-vs-rest sets are corrected separately as the report states, and the docstring documents `bonferroni` and `fdr_bh` with aliases (L693-L701, L948-L953). The README quick start imputes (`pr.pp.impute_downshift`, L142) before calling `differential_abundance` (L145), but I searched the README, HISTORY.md, the Sphinx sources, `pp/imputation.py` and `tl/stat_tests.py` for any account of how imputed values influence the test statistics and found none — the imputation module never mentions testing, and the DA docstrings only tell users to impute or filter before analysis. The criterion's second half is unmet, so ✗ is correct; all cited ranges match.

- [Default and correction options](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L622-L632)
- [Correction documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L691-L716)
- [Imputation before testing in the quick start](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L137-L145)

## 4. DEA-PRV-INPUT: traceability to tested inputs

The analysis matrix is extracted (L829-L832), optionally filled (L835-L840) and possibly log2-transformed with pseudocount (L899-L912), but only the copy `X_proc` reaches the executor and none of it is written back to the AnnData. The stored key (L981-L988) carries method, grouping column, design and optional layer; `space`, `force`, `fill_na`, `alpha` and the pseudocount are not recorded anywhere, and the exact sample selection per contrast is not stored. The long-format getter adds `test_type`, `group_by` and `design` but not the parsed layer (get/stat_tests.py L144-L163), as the report states. The ✗ verdict is supported; all cited ranges match and were opened by the session.

- [Input extraction and filling](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L829-L840)
- [Analysis-matrix transformation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L881-L912)
- [Long-format getter](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/get/stat_tests.py#L144-L163)

## 5. DEA-STD-TEST: exact and simulated cases

The test tree contains `tests/tl/test_copro.py`, `tests/pp/`, `tests/read/` and `tests/utils/`; a search for `differential_abundance` in `tests/` returns nothing, and there is no test module for `tl/stat_tests.py`. The only DA-related tests are the result-key parser tests in `tests/utils/test_parsers.py` L15-L74, which assert parsed metadata strings, not statistics. The docstring examples (L782-L807) call the function on an example dataset without numerical assertions. RE7.1 and G5.6 are unmet; RE7.0's noiseless-predictor relationships do not apply to a single grouping variable. The ✗ verdict stands.

- [Result-key parser tests](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/utils/test_parsers.py#L15-L74)
- [Differential abundance examples](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L782-L807)

## 6. DEA-UNC-REPORT: reported uncertainty

The two-group schema (L250-L269) reports `tstat` and `pval`; the ANOVA schema (L509-L527) reports `fstat`, `pval` and group means; the documented columns (L747-L763) add only `pval_adj` and `is_diff_abundant`. Degrees of freedom are implicit in the tests but never returned, and no standard errors, intervals or calibration statements exist in the code or documentation. For this candidate criterion the ✗ verdict is correct; all cited ranges match.

- [Two-group result schema](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L250-L269)
- [Documented result columns](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L747-L763)

## 7. differential-expression testing: found feature

`differential_abundance` is defined at L622 of `tl/stat_tests.py`, dispatched to the t-test/ANOVA executors at L920-L946, documented in the docstring L635-L687 and listed in `docs/sphinx/source/api/tl.rst`. The evidence range L920-L946 shows the executor selection and the documentation range L635-L687 describes exactly what the row's scope says ("tests abundance differences between experimental conditions or contrasts"). The session opened the whole file. Confirmed.

- [Executor dispatch](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L920-L946)
- [API listing](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/tl.rst#L16-L16)

## 8. peptide-level models: found feature

The report's reading is that differential abundance can be run on peptide-indexed AnnData: `is_proteodata` (utils/anndata.py, def at L361) validates the peptide-level structure (unique `peptide_id`, one `protein_id` per peptide, L386-L400), and `check_proteodata` is called at the start of `differential_abundance` (L809), which then tests each feature column independently (L240-L269). The README (L19-L23) advertises "protein- and peptide-level analysis ... including differential abundance testing". I looked for a within-protein or joint model of multiple peptides and found none, which the report itself states; the tests are per-peptide. Since the row's scope is "estimates differential abundance using a model of peptide-level measurements" and the tool does perform statistical inference on peptide-level measurements, the "found" status is defensible, though a maintainer wanting a joint peptide model would not be served by it. Confirmed with that note.

- [Peptide-level validation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/utils/anndata.py#L386-L400)
- [Feature-wise testing](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L240-L269)
- [README scope](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L19-L23)

## 9. Independent two-sample Student’s and Welch’s t-tests: new feature

The implementation is real and the label is neutral: `SUPPORTED_METHODS` maps `ttest_two_sample` to `equal_var=True` and `welch` to `equal_var=False` (L19-L44), both dispatch to `_execute_two_group_ttest`, which calls `scipy.stats.ttest_ind` with that flag (L256-L261), and the docstring documents both (L650-L653). However, the part list's existing row "differential-expression testing" has the scope "Tests abundance differences between experimental conditions or contrasts", which is exactly what these methods do — and the report itself marks that row "found" for the same entry point. The report template reserves `new_features` for "a feature no row covers", so this proposal duplicates the existing row. Duplicate.

- [Method configuration](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L19-L44)
- [Documented methods](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L647-L653)

## 10. One-way ANOVA: new feature

The implementation is real and the label is neutral: `anova_oneway` dispatches to `_execute_anova`, which runs `scipy.stats.f_oneway` per variable and returns `fstat`, `pval` and per-group means (L486-L527), documented at L654-L658. (The Welch variant raising `NotImplementedError` at L478-L484 is a defect the report already lists; it does not affect this check.) As with the t-tests, the existing row "differential-expression testing" covers a method that "tests abundance differences between experimental conditions or contrasts" — a multi-group omnibus test is within that scope — so the proposal duplicates the existing row rather than adding a feature no row covers. Note it is not covered by the "linear or mixed-effects models" row either, since no model is fitted. Duplicate.

- [ANOVA implementation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L486-L527)
- [Documented ANOVA method](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L654-L658)

# Not run

- The tool, its tests and its build were never executed or installed; numerical behaviour, calibration and runtime claims could not be checked.
- Tutorial notebook contents were not independently re-read; no report link cites them and the session had read the cited slices.
- The reviewed report's Defects noticed list is outside this check's scope; the defects were not adjudicated.