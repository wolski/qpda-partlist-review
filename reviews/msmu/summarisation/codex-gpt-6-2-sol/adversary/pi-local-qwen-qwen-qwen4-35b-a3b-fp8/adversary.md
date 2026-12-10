---
title: "msmu — Summarisation: adversary review"
author: "Accountable person unspecified (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: msmu
  part: summarisation
  reviewed_report:
    harness: Codex
    model: GPT-6
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: "SUM-STD-DOC"
      outcome: "confirmed"
      reason: "The guide cites only MSstats (Choi 2014) and DirectLFQ (Ammar 2023); no Tukey or top-N primary reference exists anywhere in the repo. See 1."
    - criterion: "SUM-UNB-LABELS"
      outcome: "confirmed"
      reason: "Neither summarisation module mentions condition or group labels; selection and ranking use only feature metadata and intensities. See 2."
    - criterion: "SUM-PRV-LINK"
      outcome: "confirmed"
      reason: "The protein var holds only counts and PEP, and the top-N mask is applied to a working copy without being recorded, so no per-value contributor map exists. See 3."
    - criterion: "SUM-STD-TEST"
      outcome: "confirmed"
      reason: "Matrix rollups have numerical and edge-case tests, but no test anywhere asserts column-wise protein abundances or edge cases for median/mean/sum. See 4."
  feature_checks:
    - label: "sum or top-N"
      outcome: "confirmed"
      reason: "to_protein dispatches agg_method to grouped .agg (sum) and top_n to a rank mask; both documented in the guide. See 5."
    - label: "median polish or Tukey's median polish"
      outcome: "confirmed"
      reason: "_median_polish implements the additive Tukey model and is reachable via to_protein(agg_method=\"median_polish\"); documented. See 6."
    - label: "per-sample median or arithmetic mean"
      outcome: "confirmed"
      reason: "Column-wise .agg path supports median and mean; label is neutral and no part-list row covers these reductions. See 7."
    - label: "DirectLFQ"
      outcome: "confirmed"
      reason: "_directlfq_rollup calls the external directlfq worker per protein group; distinct from the MaxLFQ row, label neutral. See 8."
  not_run:
    - "The msmu code and its tests were not installed or executed; all checks are source inspection at the pinned commit."
    - "The external directlfq package was not inspected; only its call site inside the pinned component was checked."
    - "The accountable person of the checked report was not supplied and could not be verified."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: msmu
> Part: summarisation
> Components, each to be cloned at the given version:
> - msmu: https://github.com/bertis-informatics/msmu at v0.4.5
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: msmu at fafd424cfe6f96e45f34524878d6983b5c4d4d82 (tag v0.4.5)
- Session read: Codex session showing exec calls only — `git clone --branch v0.4.5`, `git rev-parse HEAD`, `nl -ba` of `docs/how-it-works/summarization.md`, `msmu/_preprocessing/_summarise.py`, `msmu/_preprocessing/_summarisation.py`, `tests/test_preprocessing_summarisation.py`, plus `rg` searches of the repo, tests, `_utils/_mudata.py`, `docs/how-it-works/provenance.md`, `_read_write/_maxquant.py`, and `git status`. No installation, build, or test execution; every file the report cites was opened by the reviewer.
- Prompt check: passed — "passed: the session's first user message equals the rendered prompt"

# Headline

All four verdicts are confirmed and none are disputed; no false feature claims were found. Every cited evidence range shows the claimed code at the pinned commit, and both proposed new features exist, are neutrally labelled, and duplicate no part-list row. The one judgement call (SUM-STD-DOC) rests on whether MSstats counts as a primary reference for Tukey's method, and the report's reading is defensible since the method's originator is never cited.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| SUM-STD-DOC | ✗ | confirmed | The guide's References section holds only Choi et al. (2014) and Ammar et al. (2023); no Tukey citation exists anywhere in the repo and top-N has no reference at all. See 1. |
| SUM-UNB-LABELS | ✓ | confirmed | No condition or experimental-group label enters selection, ranking or quantification in either summarisation module. See 2. |
| SUM-PRV-LINK | ✗ | confirmed | Protein var carries only counts and PEP; the top-N mask mutates a working copy and is not recorded, so per-value contributor links are absent. See 3. |
| SUM-STD-TEST | ✗ | confirmed | `median_polish`/`directlfq` have fixed-value, single-feature and all-missing tests; no test asserts column-wise protein abundances or their edge cases. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| sum or top-N | confirmed | `to_protein(agg_method="sum", top_n=N)` reaches both paths; evidence and documentation ranges match. See 5. |
| median polish or Tukey's median polish | confirmed | `_median_polish` fits the additive Tukey model; reachable via `agg_method="median_polish"`. See 6. |
| per-sample median or arithmetic mean | confirmed | Column-wise `.agg` branch implements median/mean; no existing row covers these reductions. See 7. |
| DirectLFQ | confirmed | `_directlfq_rollup` calls the directlfq per-group worker; distinct from the MaxLFQ row by the tool's own documentation. See 8. |

# Details

## 1. SUM-STD-DOC: no primary reference for median polish or top-N

The guide describes median polish's additive model, its convergence and its three missingness rules in detail (assumptions well covered), and cites Ammar et al. (2023) for DirectLFQ. For median polish the only literature citation is Choi et al. (2014), the MSstats paper, described as "the protein summarization used by MSstats". A repo-wide grep for "Tukey" finds only name mentions in the guide and docstrings — no citation of Tukey's own work — and the References section (the guide's L253-L261) lists exactly two entries. The top-N selection approach is described at L131 with its missingness caveat but has no reference of any kind. Whether Choi et al. qualifies as the "most relevant published version" of the method is a judgement call under G1.0, but the report's factual claims all hold at the cited lines, so the ✗ verdict is supported.

- [Aggregation methods and citations](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L24-L31)
- [References section](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L253-L261)

## 2. SUM-UNB-LABELS: no experimental condition labels

`to_protein` selects peptides by `peptide_type` (unique vs shared) and groups by the `protein_group` column, an inference grouping, not an experimental label; the `top_n` ranking reduces each peptide across all sample columns before ranking within a protein group. A grep of both `msmu/_preprocessing/_summarise.py` and `_summarisation.py` for "condition", "group_label" or "covariate" returns nothing. The dense aggregator reduces sample columns independently or hands each group's full matrix to a rollup; sample names only label output columns. The ✓ verdict stands.

- [Public signature and unique-peptide filter](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L206-L257)
- [Ranking and grouping passed to the aggregator](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L266-L290)

## 3. SUM-PRV-LINK: no contributor map per protein value

`Aggregator.protein` builds its identification aggregation from `count_psm`, `count_stripped_peptide` and `PEP` only — no field lists the contributing peptides. The top-N mask is applied inside `SummarisationPrep` to a copy (`_summarise.py` L229-L230 copies the input twice; the filter and rank mask act on the working copy), so the returned protein modality records no per-value or per-group record of which peptides passed the mask. The returned MuData does retain the peptide modality via `add_modality(mdata=original_mdata, ...)`, which supports a group-membership lookup without top-N, as the report says. The ✗ verdict is supported.

- [Protein identification aggregation fields](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L603-L626)
- [Rank mask applied to the working copy](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L795-L826)
- [Protein output construction on the original copy](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L316-L333)

## 4. SUM-STD-TEST: column-wise protein rollups lack numerical and edge-case tests

`tests/test_preprocessing_summarisation.py` covers the matrix rollups thoroughly: fixed-value checks against R `medpolish` outputs (L160-L170), single-feature recovery (L206-L212, L340-L342) and all-missing behaviour (L154-L157, L359-L361), plus protein-level aggregator checks (L284-L312, L364-L392). For the column-wise methods, the only public `to_protein` tests assert the `top_n=None` default (a signature check) and protein q-values (L442-L444); `test_summarisation_prep_filters_and_ranks` asserts only one NaN in the rank mask. Repo-wide, no test asserts expected protein abundances for median/mean/sum at the protein level, nor single-peptide, all-missing or zero-length inputs for those estimators; the tutorial notebooks call `to_protein` without abundance assertions. The ✗ verdict is supported.

- [Peptide-level median shape check](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_summarisation.py#L34-L57)
- [Median polish matches R medpolish](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_summarisation.py#L154-L170)
- [DirectLFQ single-feature and all-missing checks](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_summarisation.py#L315-L361)
- [Only q-value assertions on the public to_protein](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_summarisation.py#L403-L444)

## 5. sum or top-N: implemented and documented

`to_protein` accepts `agg_method="sum"` and `top_n`; the cited evidence `_summarise.py` L259-L290 shows the preparation, the `rank_tuple` assignment when `top_n is not None`, and the `Aggregator.protein` call carrying both. The "sum" reduction runs through `grouped_quant.agg(self._agg_method)` in `aggregate_quantification` (L683-L684), and the top-N cut through `_make_rank_mask`/`_mask_quantification`. The documentation range L129-L146 describes top-N selection at L131 with its ranking caveat and shows the call signature. The feature does what the label says.

- [Preparation, ranking and aggregation dispatch](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L259-L290)
- [Documented top-N behaviour](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L129-L146)

## 6. median polish or Tukey's median polish: implemented and documented

`_median_polish` (L325-L401) fits the additive model `value = overall + row_effect + col_effect + residual` with the documented missingness rules and is registered in `MATRIX_ROLLUP_FUNCTIONS` (L407-L410), which `aggregate_quantification` dispatches to per group. It is reachable as `to_protein(agg_method="median_polish")`. The documentation at L24-L39 describes the model and the missing-value rules. The evidence range L324-L411 shown in the report matches the function.

- [_median_polish implementation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L325-L401)
- [Documented median polish model](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L24-L39)

## 7. per-sample median or arithmetic mean: exists, neutral label, no duplicate

The cited evidence `_summarisation.py` L661-L688 shows the column-wise branch: matrix rollups go per-group, everything else goes through `grouped_quant.agg(self._agg_method)`, so `median` and `mean` reduce each sample column independently (the sparse path at L698-L704 accepts the same three methods). The documentation L18-L24 lists `median` (default), `mean` and `sum` as column-wise reductions. The label "per-sample median or arithmetic mean" is neutral. The part list's rows are "sum or top-N" and "median polish"; neither covers per-sample median or mean reductions, so this is not a duplicate.

- [Dense column-wise and matrix-rollup dispatch](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L661-L688)
- [Documented column-wise reductions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L18-L24)

## 8. DirectLFQ: exists, neutral label, no duplicate

`_directlfq_rollup` (L95-L172) builds a feature-by-sample frame and calls the external `directlfq` package's `calculate_peptide_and_protein_intensities` per protein group; the cited evidence L138-L172 covers the matrix preparation, the worker call and the return. The documentation L24-L31 describes the alignment and per-sample median of aligned traces and cites Ammar et al. (2023). The label "DirectLFQ" is the method's published name, as neutral as the "MaxLFQ" row. The part list's MaxLFQ row covers the classical pairwise-ratio least-squares method, which the tool's own documentation explicitly distinguishes from DirectLFQ ("correlated, not identical"), so this is not a duplicate.

- [_directlfq_rollup worker call](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L138-L172)
- [Documented DirectLFQ method](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L24-L31)

# Not run

- The msmu code and its tests were not installed or executed; all checks are source inspection at the pinned commit, per the skill's rules.
- The external `directlfq` package source was not inspected; only the call site inside the pinned component was checked.
- The accountable person and the checked report's Codex version beyond `cli_version 0.174.0` were not supplied and could not be verified.