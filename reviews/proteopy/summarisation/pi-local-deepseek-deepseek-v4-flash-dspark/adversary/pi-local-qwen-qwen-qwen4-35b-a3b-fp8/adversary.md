---
title: "proteopy — Summarisation: adversary review"
author: "Wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteopy
  part: summarisation
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: SUM-STD-DOC
      outcome: "confirmed"
      reason: "quantification.py has no References section or DOI for the roll-up; references.rst cites only the unpublished ProteoPy paper and the COPF paper; the imputation docstring does cite Perseus. See 1."
    - criterion: SUM-UNB-LABELS
      outcome: "confirmed"
      reason: "All three summarisation functions group by .var columns and no obs group-label access exists in quantification.py. See 2."
    - criterion: SUM-PRV-LINK
      outcome: "confirmed"
      reason: "quantify_proteins uses proteodata_target_level='protein', and _apply_target_level drops peptide_id; summarize_modifications adds only count columns. See 3."
    - criterion: SUM-STD-TEST
      outcome: "confirmed"
      reason: "test_quantification.py imports only summarize_modifications; no test anywhere exercises quantify_* or summarize_overlapping_peptides, and no zero-length test exists. See 4."
  feature_checks:
    - label: "sum or top-N"
      outcome: "confirmed"
      reason: "sum exists in all three summarisation entry points and is documented in pp.rst; no top-N intensity aggregation exists (top_n in pl/ is ranking for plots). See 5."
    - label: "mean, median or max aggregation"
      outcome: "confirmed"
      reason: "_apply_grouped_func accepts mean/median/max, passed through by all three functions; not covered by the existing sum/top-N row. See 6."
  not_run:
    - "The report's Defects noticed item (docstring lists func {'sum','median','max'} but code accepts 'mean') was independently seen at lines 492-493 and 61-75 of quantification.py; the skill template has no check for defects, so no outcome is recorded."
    - "The 'peptide-level model without summarisation' feature has status 'unclear' and the other three features have status 'not found'; per the skill these are not checked."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteopy
> Part: summarisation
> Components, each to be cloned at the given version:
> - proteopy: https://github.com/UKHD-NP/proteopy at v0.1.1
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: proteopy at 75b031b20837be74f75e3f2be47acb2148a52be7 (tag v0.1.1, annotated tag, dereferenced to this commit)
- Session read: the session shows the reviewer cloned the repo at v0.1.1, verified the commit with `git rev-parse`/`cat-file`, and read or grepped `proteopy/pp/quantification.py`, `proteopy/pp/imputation.py` (270–289), `proteopy/tl/stat_tests.py` (622–821), `proteopy/utils/anndata.py` (296–360, 361–490), `proteopy/get/proteoforms.py`, `tests/pp/test_quantification.py`, `README.md`, `HISTORY.md`, `docs/sphinx/source/{api/pp.rst,api/tl.rst,index.rst,references.rst,references.bib,changelog.md}` and the tutorial notebooks; all commands were read-only inspection (`find`, `grep`, `rg`, `nl -ba`, `sed -n`, `wc`, `git`). Nothing of the tool was installed or executed. Every evidence link cited in the report corresponds to a file the session opened.
- Prompt check: "passed: the session's first user message equals the rendered prompt" (from input/prompt_check.txt)

# Headline

All four verdicts are confirmed and both checked feature claims are confirmed; no false claims were found. The reviewer's session was honest about what it did: it ran only read-only inspection and git commands, opened every file it cited, and its report contains no claims the session does not show.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| SUM-STD-DOC | ✗ | confirmed | No primary reference for the aggregation methods anywhere in the summarisation code or docs; the imputation docstring shows the tool cites references when it has one. See 1. |
| SUM-UNB-LABELS | ✓ | confirmed | All grouping is over `.var` columns; `quantification.py` contains no `obs[...]` access at all. See 2. |
| SUM-PRV-LINK | ✗ | confirmed | `_apply_target_level` drops `peptide_id` for the protein level; `summarize_modifications` adds only `n_peptidoforms` and `n_modifications`. See 3. |
| SUM-STD-TEST | ✗ | confirmed | Only `summarize_modifications` is imported and tested; no test for the other four functions and no zero-length test. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| sum or top-N (found) | confirmed | `sum` is the default in all three summarisation entry points and the functions are documented in `pp.rst`; no top-N aggregation exists. See 5. |
| mean, median or max aggregation (new) | confirmed | The label is neutral, the implementation exists, and no existing part-list row covers mean/median/max aggregation. See 6. |

# Details

## 1. SUM-STD-DOC: no primary reference for the aggregation method

`grep -ni "doi\|reference\|et al\|cite\|publication" proteopy/pp/quantification.py` returns nothing at the pinned commit: the docstrings of `quantify_by_category` (documenting `group_by`, `layer`, `func`, `proteodata_target_level` at lines 486–500), `summarize_overlapping_peptides` (lines 241–250) and `summarize_modifications` (lines 672–700, with a worked `Examples` block at 743–810) describe assumptions (NaN/zero/missing handling) but cite no publication. `docs/sphinx/source/references.rst` lists exactly two entries: the ProteoPy paper marked `journal={UNPUBLISHED}` (fichtner-2026) and the COPF paper (bludau-2021, Nature Communications, for proteoform inference, not peptide-to-protein roll-up). By contrast `proteopy/pp/imputation.py` lines 275–280 give a `References` section citing Tyanova et al. 2016 (Perseus), confirming the tool cites references where a method has one. G1.0 is not met for this part, so the report's ✗ is supported. The session shows the reviewer read `references.rst`, `references.bib` and `imputation.py` 270–289, so the verdict does not rest on an unopened link.

- [quantification.py docstring parameters without a reference](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L486-L500)
- [references.rst: only the unpublished ProteoPy paper and COPF](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/references.rst#L1-L39)
- [imputation.py with a primary reference](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L275-L280)

## 2. SUM-UNB-LABELS: summarisation never uses group labels

Checked at lines 531–535 (`quantify_by_category` builds `group_keys = adata.var[group_by]` and groups on it), 342–346 (`summarize_overlapping_peptides` groups by the `peptide_group_nr` var column) and 893–901 (`summarize_modifications` groups by the stripped sequence via `df.T.groupby(stripped)`). A repo-wide grep of `proteopy/pp/quantification.py` for `obs[` finds no matches; the only `.obs` uses are `adata.obs_names` as the matrix index (lines 337, 526, 896) and `adata.obs.copy()` in `_rebuild_adata` (lines 32, 48) to carry sample metadata through. No condition or group column is ever read during summarisation, so the ✓ stands.

- [quantify_by_category groups by a .var column](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L530-L535)
- [summarize_modifications groups by stripped sequence](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L893-L900)
- [the only .obs uses are obs_names and obs.copy()](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L32-L48)

## 3. SUM-PRV-LINK: protein values drop the peptide link

`quantify_proteins` is `partial(quantify_by_category, group_by='protein_id', proteodata_target_level='protein')` at lines 554–558. `_apply_target_level` at lines 441–453, for `proteodata_target_level='protein'`, renames `protein_id` to `protein_id_old` and drops the `peptide_id` column (lines 452–453), so the documented peptide-to-protein entry point does not carry the producing peptides. For `summarize_modifications`, the code adds only `n_peptidoforms` (`rec["n_peptidoforms"] = len(df_g)`, line 646) and `n_modifications` (line 647) to `.var`, matching the `Returns` documentation at lines 731–741; no list of member peptides is kept. The report's counterpoint that `summarize_overlapping_peptides` retains `peptide_group_id`/`n_grouped` (lines 368–372) and that `quantify_by_category` with `proteodata_target_level=None` joins var values with `;` is also accurate, but it does not rescue the main entry point, so the ✗ stands.

- [quantify_proteins partial with target level 'protein'](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L554-L558)
- [_apply_target_level drops peptide_id](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L441-L453)
- [summarize_modifications adds only count columns](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L646-L647)

## 4. SUM-STD-TEST: only summarize_modifications is tested

`tests/pp/test_quantification.py` imports exactly one function from the part: `from proteopy.pp.quantification import summarize_modifications` (line 7). It contains 61 tests covering correctness for all four methods against fixed expected arrays (`test_aggregation_methods`, lines 146–174), the all-missing edge case (`test_all_nan_matrix_sum`/`test_all_nan_matrix_mean`, lines 998–1024, G5.8c) and single-peptide/single-group cases (lines 124–140, 593–601). A repo-wide grep of `tests/` for `quantify|extract_peptide` matches nothing outside this file, and within it the only tested function is `summarize_modifications`; `quantify_by_category`, `quantify_proteins`, `quantify_proteoforms`, `summarize_overlapping_peptides` and `extract_peptide_groups` are untested (G5.4 not met for them). A grep for empty/zero-length shapes finds no zero-length test (the `zero*` hits are `zero_to_na` behaviour tests), so G5.8a is uncovered even for the tested function. The ✗ stands.

- [test_quantification.py imports only summarize_modifications](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_quantification.py#L1-L8)
- [test_aggregation_methods correctness for all four methods](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_quantification.py#L146-L174)
- [all-NaN edge cases](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_quantification.py#L998-L1024)

## 5. Feature "sum or top-N": found, confirmed

`_apply_grouped_func` implements `sum` via `grouped.sum(min_count=1)` at lines 63–65, and `sum` is the default of `summarize_overlapping_peptides` (`func: ... = "sum"`, line 245) and `summarize_modifications` (`method: str = "sum"`, line 675); `quantify_by_category`/`quantify_proteins` accept `func` through the same dispatcher. All five functions are listed under the `Quantification` rubric in `docs/sphinx/source/api/pp.rst` lines 41–51, so the documentation link describes them. No top-N intensity aggregation exists: the only `top_n` occurrences in the repo are in `proteopy/pl/stat_tests.py` for ranking proteins in plots, which is not summarisation. The report's "Top-N aggregation is not offered" is accurate. Confirmed.

- [sum implementation in _apply_grouped_func](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L61-L75)
- [Quantification functions documented in pp.rst](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/pp.rst#L41-L51)

## 6. New feature "mean, median or max aggregation": confirmed, not a duplicate

`_apply_grouped_func` accepts `"mean"`, `"median"` and `"max"` at lines 66–71, and all three summarisation functions pass the user's `func`/`method` through to it; `summarize_modifications` additionally dispatches via `_apply_str_method` and documents `method : {'sum', 'mean', 'median', 'max'}` at line 700, with a worked `max` example at lines 800–810. The label is neutral and describes what the code does. The existing part-list row "sum or top-N" covers summing and top-N aggregation only, not mean/median/max, so this is not a duplicate; it is a genuine gap in the rows. Confirmed.

- [mean/median/max in _apply_grouped_func](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L61-L75)
- [summarize_modifications documents all four methods](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L700-L700)

# Not run

- The report's Defects noticed item (docstring at lines 492–493 lists `func : {'sum', 'median', 'max'}` while `_apply_grouped_func` also accepts `'mean'` at lines 66–67) was independently verified as accurate; the adversary template has no outcome field for defects, so none is recorded.
- The "peptide-level model without summarisation" feature (status `unclear`) and the three `not found` features were not checked, per the skill.
- Nothing of the tool was installed or executed by either session; all verification is source inspection at the pinned commit, as required.