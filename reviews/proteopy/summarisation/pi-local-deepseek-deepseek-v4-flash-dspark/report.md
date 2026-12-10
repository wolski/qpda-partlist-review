---
title: "proteopy — Summarisation: AI-assisted part review"
author: "AI-assisted review (pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: proteopy
  part: summarisation
  components:
    - name: proteopy
      repository: https://github.com/UKHD-NP/proteopy
      version: v0.1.1
      commit: 75b031b20837be74f75e3f2be47acb2148a52be7
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: SUM-STD-DOC
      verdict: "✗"
      reason: "Summarisation functions document assumptions and examples, but no primary reference for the aggregation method is given. See 1."
    - criterion: SUM-UNB-LABELS
      verdict: "✓"
      reason: "Summarisation groups by var columns (protein_id, peptide_group_nr, stripped sequence) and never uses obs group labels. See 2."
    - criterion: SUM-PRV-LINK
      verdict: "✗"
      reason: "quantify_proteins drops the peptide_id column and summarize_modifications keeps only counts, so protein values do not keep the link to the peptides that produced them. See 3."
    - criterion: SUM-STD-TEST
      verdict: "✗"
      reason: "Only summarize_modifications is tested (correctness, all-missing, single peptide); quantify_proteins/quantify_by_category and summarize_overlapping_peptides have no tests, and zero-length input is not tested. See 4."
  features:
    - label: sum or top-N
      status: "found"
      implementation: "quantify_proteins / quantify_by_category (func='sum'); summarize_overlapping_peptides (func='sum'); summarize_modifications (method='sum'). Top-N aggregation is not offered."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L61-L75"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/pp.rst#L41-L51"
    - label: median polish or Tukey's median polish
      status: "not found"
    - label: MaxLFQ
      status: "not found"
    - label: robust linear model per protein
      status: "not found"
    - label: peptide-level model without summarisation
      status: "unclear"
      implementation: "differential_abundance (proteopy.tl) runs on the data level present in .X; check_proteodata accepts peptide-level data"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L622-L809"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/tl.rst#L12-L20"
      note: "differential_abundance calls check_proteodata (which accepts peptide-level data) and tests the rows of .X, so it would in principle test peptide-level measurements without rolling them up. But no documentation or tutorial describes a peptide-level model; the documented peptide-level workflow (COPF) uses correlation clustering, and the differential-abundance examples and tutorial are at protein/proteoform level. I could not decide whether a peptide-level model is a claimed feature."
  new_features:
    - label: mean, median or max aggregation
      implementation: "quantify_by_category / quantify_proteins (func='mean'|'median'|'max'); summarize_overlapping_peptides (func='mean'|'median'|'max'); summarize_modifications (method='mean'|'median'|'max')"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L66-L71"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L492-L493"
  defects:
    - summary: "quantify_by_category docstring lists func options as {'sum','median','max'} but the code also accepts 'mean'."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L492-L493"
  not_run:
    - "Nothing was installed or executed; no tests, scripts, examples or builds were run. All evidence is source-traced from read files."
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

# Skill

qpda-review, from local plugin at `<repository>/skills/qpda-review`.

# Method

- Components cloned: proteopy at 75b031b20837be74f75e3f2be47acb2148a52be7 (tag v0.1.1, an annotated tag dereferencing to this commit).
- Commands run, verbatim, with their exit status:
  - `git clone --depth 1 --branch v0.1.1 https://github.com/UKHD-NP/proteopy src/proteopy` (exit 0; warning that the tag is annotated, then checked out the dereferenced commit)
  - `git -C src/proteopy rev-parse HEAD` (exit 0 → 75b031b20837be74f75e3f2be47acb2148a52be7)
  - `git -C src/proteopy cat-file -t v0.1.1` (exit 0 → tag)
  - `git -C src/proteopy rev-parse v0.1.1^{}` (exit 0 → 75b031b20837be74f75e3f2be47acb2148a52be7)
  - read-only inspection: `find`, `grep`, `rg`, `nl -ba`, `sed -n`, `wc`.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

ProteoPy rolls peptide-level values up to proteins (or to proteoforms or stripped modification groups) by aggregating intensities with `sum`, `mean`, `median` or `max` through `quantify_by_category`/`quantify_proteins`, `summarize_overlapping_peptides` and `summarize_modifications`. The aggregation methods are documented in detail and are unbiased with respect to group labels, but the main peptide-to-protein entry point (`quantify_proteins`) drops the link back to the producing peptides, only `summarize_modifications` has tests, and the aggregation methods carry no primary reference.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| SUM-STD-DOC | ✗ | Assumptions and examples are documented, but no primary reference for the aggregation method. See 1. |
| SUM-UNB-LABELS | ✓ | Summarisation groups by var columns and never uses obs group labels. See 2. |
| SUM-PRV-LINK | ✗ | `quantify_proteins` drops `peptide_id`; `summarize_modifications` keeps only counts. See 3. |
| SUM-STD-TEST | ✗ | Only `summarize_modifications` is tested; the main methods have no tests and zero-length input is untested. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| sum or top-N | found | [`quantify_proteins`/`quantify_by_category`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L554-L558) (sum), [`summarize_overlapping_peptides`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L241-L249) (sum), [`summarize_modifications`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L672-L684) (sum); no top-N. [documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/pp.rst#L41-L51) |
| median polish or Tukey's median polish | not found | |
| MaxLFQ | not found | |
| robust linear model per protein | not found | |
| peptide-level model without summarisation | unclear | [`differential_abundance`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L622) can run on peptide-level data, but no documentation describes a peptide-level model; see note in YAML. |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| mean, median or max aggregation | [`_apply_grouped_func`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L66-L71) in [`quantify_by_category`/`summarize_overlapping_peptides`/`summarize_modifications`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L492-L493) |

# Details

## 1. SUM-STD-DOC: method documented with a primary reference and assumptions

The summarisation functions have thorough docstrings: `quantify_by_category` documents the grouping column, `func`, `layer` and `proteodata_target_level` (lines 466–551); `summarize_overlapping_peptides` documents `func`, `zero_to_na`, `fill_na` and `skip_na` (lines 241–303); `summarize_modifications` documents `method`, `zero_to_na`, `fill_na`, `skip_na` and `sort` and gives a worked `Examples` block (lines 672–806). So the statistical terminology and assumptions (how NaN, zeros and missing groups are handled) are clarified, meeting G1.3.

However, no primary reference is given for the aggregation method. Searching the docstrings and the repository documentation, the summarisation functions have no `References` section and cite no DOI or publication for the sum/mean/median/max roll-up. The only published primary reference cited in the repository, the COPF paper (Bludau et al. 2021), is for proteoform inference, not for peptide-to-protein summarisation. This is in contrast to, e.g. the imputation docstring, which does give a primary reference. G1.0 is therefore not met for the summarisation part.

- [quantify_by_category docstring](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L474-L517) — no primary reference
- [summarize_modifications docstring](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L685-L806) — no primary reference
- [references.rst / references.bib](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/references.rst#L1-L38) — only the COPF paper and the unpublished ProteoPy paper
- [imputation docstring with a primary reference](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L275-L280) — shows the tool does cite references where a method has one

## 2. SUM-UNB-LABELS: summarisation does not use group labels

The summarisation functions group the matrix columns by `adata.var` columns, not by `adata.obs` group labels. `quantify_by_category` groups by `group_by` (a `.var` column such as `protein_id` or `proteoform_id`) at lines 531–535; `summarize_overlapping_peptides` groups by the `peptide_group_nr` column built from `extract_peptide_groups` at lines 342–346; `summarize_modifications` groups by the stripped sequence at lines 895–901. The only use of `adata.obs` is `adata.obs_names` (to set the matrix index) and `adata.obs.copy()` in `_rebuild_adata` to preserve sample metadata; neither reads a condition/group column. Group labels therefore never enter this step.

- [quantify_by_category grouping by a var column](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L531-L535)
- [summarize_overlapping_peptides grouping by peptide_group_nr](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L342-L346)
- [summarize_modifications grouping by stripped sequence](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L895-L901)
- [`grep` of quantification.py for `adata.obs[` returns no matches](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py) — no group label access

## 3. SUM-PRV-LINK: each protein value keeps the link to the peptides that produced it

`summarize_overlapping_peptides` retains the grouping as `peptide_group_id` (the member peptide_ids joined by `;`) and `n_grouped`, so the link to the producing peptides is kept there. `quantify_by_category` with `proteodata_target_level=None` aggregates all `.var` columns, including `peptide_id`, by joining unique values with `;`, so the peptide link survives as a string. But the documented peptide-to-protein entry point `quantify_proteins` uses `proteodata_target_level='protein'`, and `_apply_target_level` then drops the `peptide_id` column (lines 452–453) and renames `protein_id` to `protein_id_old`. `summarize_modifications` similarly keeps only `n_peptidoforms` and `n_modifications` counts (lines 735–741), not the list of peptides. So for the main protein-level output the protein value does not carry the link back to the peptides that produced it.

- [quantify_proteins = partial(quantify_by_category, ..., proteodata_target_level='protein')](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L554-L558)
- [_apply_target_level drops peptide_id](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L441-L453)
- [summarize_modifications keeps only counts](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L731-L741)
- [summarize_overlapping_peptides retains peptide_group_id and n_grouped](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L368-L372)

## 4. SUM-STD-TEST: methods tested against known results and edge cases

`tests/pp/test_quantification.py` tests only `summarize_modifications`. It covers correctness for all four methods against fixed data (`test_aggregation_methods`, lines 146–174), the all-missing edge case (`test_all_nan_matrix_sum` and `test_all_nan_matrix_mean`, lines 998–1024), and single-peptide/single-group cases (lines 124–140, 176–195, 593–601). No test exercises `quantify_by_category`, `quantify_proteins`, `quantify_proteoforms`, `summarize_overlapping_peptides` or `extract_peptide_groups` (a `grep` of `tests/` for `quantify`/`summarize`/`extract_peptide` matches only `test_quantification.py`, and that file imports only `summarize_modifications`). Also, no test feeds zero-length input, so G5.8a is not covered even for the tested function.

- [test_aggregation_methods correctness](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_quantification.py#L146-L174)
- [test_all_nan_matrix_sum / _mean](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_quantification.py#L998-L1024)
- [test_quantification.py imports only summarize_modifications](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_quantification.py#L1-L10)
- [tests directory contains no test for quantify_proteins / summarize_overlapping_peptides](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_quantification.py) — only one test module under `tests/pp/`

# Defects noticed

- The docstring of `quantify_by_category` lists `func : {'sum', 'median', 'max'}` (line 492–493), but `_apply_grouped_func` also accepts `'mean'` (line 66–67). The documented set is incomplete relative to the code.

# Not run

- Nothing of the tool was installed or executed; no tests, scripts, examples or builds were run. All evidence is source-traced from files read with line numbers. The annotation-tag checkout and the `git` inspection commands were the only commands executed.
