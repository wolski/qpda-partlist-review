---
title: "proteopy — Filtering: adversary review"
author: "wolski (AI-assisted, Codex version unavailable / model ID unavailable)"
date: "2026-12-09"
qpda:
  schema: 1
  kind: adversary
  tool: proteopy
  part: filtering
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: Codex version unavailable
  model: model ID unavailable
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: "FLT-STD-DOC"
      outcome: "disputed"
      reason: "The DIA-NN docstring names q-value columns and thresholds without defining the statistical term required by G1.3. See 1."
    - criterion: "FLT-UNB-LABELS"
      outcome: "disputed"
      reason: "The group-aware filtering gap is supported, but the cited testing code contradicts the report’s claim that Benjamini–Hochberg is the only correction. See 2."
    - criterion: "FLT-PRV-RECORD"
      outcome: "confirmed"
      reason: "The documented subsetting paths do not retain removed identifiers and their rules in the filtered result. See 3."
    - criterion: "FLT-STD-TEST"
      outcome: "disputed"
      reason: "The reviewer opened tests that assert removal of an all-NaN sample and an all-NaN feature. See 4."
  feature_checks:
    - label: "filter by q-value or score"
      outcome: "confirmed"
      reason: "The public DIA-NN reader applies documented q-value cutoffs before aggregation. See 5."
    - label: "filter by number of peptides per protein"
      outcome: "confirmed"
      reason: "The peptide-level filter removes features whose protein fails the documented peptide-count bounds. See 6."
    - label: "filter by detection count across all samples"
      outcome: "confirmed"
      reason: "The ungrouped feature path applies the documented minimum count of non-missing measurements. See 7."
    - label: "filter by detection count per group"
      outcome: "confirmed"
      reason: "The grouped feature path applies thresholds using maxima of within-group counts or fractions. See 8."
    - label: "zero-variance feature filtering"
      outcome: "confirmed"
      reason: "The documented variance threshold controls feature removal globally or within groups. See 9."
    - label: "contaminant removal"
      outcome: "confirmed"
      reason: "The public filter removes features whose protein IDs match a user-supplied contaminant list. See 10."
    - label: "sample filtering by detection count or completeness"
      outcome: "confirmed"
      reason: "The documented wrappers apply detection thresholds to observations. See 11."
    - label: "sample filtering by category frequency"
      outcome: "confirmed"
      reason: "The documented sample filter subsets observations by category size. See 12."
  not_run:
    - "Runtime behavior, including the reported sparse-zero behavior, was not exercised. The skill calls for source-only inspection, so no tool code, tests, notebooks or documentation build ran."
    - "The Codex harness version and exact model identifier were not exposed in the available run metadata."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: proteopy
> Part: filtering
> Components, each to be cloned at the given version:
> - proteopy: https://github.com/UKHD-NP/proteopy at v0.1.1
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: proteopy at `75b031b20837be74f75e3f2be47acb2148a52be7` (`v0.1.1`).
- Session read: the pi transcript shows the reviewer opened the review skill, part list, report template and general standards. Repository reads covered `README.md`, `HISTORY.md`, `pyproject.toml`, `AGENTS.md`, `proteopy/__init__.py`, `proteopy/pp/{__init__,filtering,quantification}.py`, `proteopy/read/{__init__,diann,long}.py`, `proteopy/utils/functools.py`, `proteopy/tl/stat_tests.py`, `proteopy/pl/copf.py`, `tests/pp/test_filtering.py`, `docs/sphinx/source/api/{pp,read,manual/maxquant}.rst`, and excerpts of the Karayel, Bludau and proteodata basics notebooks. The session shows the clone, ref and status checks, directory listings and searches using `ls`, `find`, `grep`, `cat`, `head`, `nl`, `sed` and `wc`, plus environment and version checks and Python and Ruby attempts to parse the report YAML. The Python attempt failed for lack of PyYAML and the final Ruby check succeeded. The report lists `rg`, which does not appear in the tool calls. Recorded writes and edits target `report.md`.
- Prompt check: “passed: the session's first user message equals the rendered prompt”

# Headline

One verdict is confirmed and three are disputed, with zero false feature claims across eight checked features. The session shows no ProteoPy installation or execution, and the repository’s `AGENTS.md` contains instructions addressed to LLM-based assistants. [Repository guidelines](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/AGENTS.md#L1-L5)

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| FLT-STD-DOC | ✓ | disputed | The DIA-NN docstring names q-value columns and thresholds without defining the statistical term required by G1.3. See 1. |
| FLT-UNB-LABELS | ✗ | disputed | The group-aware filtering gap is supported, but the cited testing code contradicts the report’s claim that Benjamini–Hochberg is the only correction. See 2. |
| FLT-PRV-RECORD | ✗ | confirmed | The documented subsetting paths do not retain removed identifiers and their rules in the filtered result. See 3. |
| FLT-STD-TEST | ✗ | disputed | The reviewer opened tests that assert removal of an all-NaN sample and an all-NaN feature. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| filter by q-value or score | confirmed | The public DIA-NN reader applies documented q-value cutoffs before aggregation. See 5. |
| filter by number of peptides per protein | confirmed | The peptide-level filter removes features whose protein fails the documented peptide-count bounds. See 6. |
| filter by detection count across all samples | confirmed | The ungrouped feature path applies the documented minimum count of non-missing measurements. See 7. |
| filter by detection count per group | confirmed | The grouped feature path applies thresholds using maxima of within-group counts or fractions. See 8. |
| zero-variance feature filtering | confirmed | The documented variance threshold controls feature removal globally or within groups. See 9. |
| contaminant removal | confirmed | The public filter removes features whose protein IDs match a user-supplied contaminant list. See 10. |
| sample filtering by detection count or completeness | confirmed | The documented wrappers apply detection thresholds to observations. See 11. |
| sample filtering by category frequency | confirmed | The documented sample filter subsets observations by category size. See 12. |

# Details

## 1. FLT-STD-DOC: Q-value terminology

The linked docstrings give the filtering rules, including count and fraction thresholds, variance, contaminant matching and the use of maximum imported q-values. The reviewer opened those ranges. G1.0 does not require a primary reference for simply thresholding an upstream column. G1.3 still requires statistical terminology to be defined. The DIA-NN docstring maps six options to input column names and never explains what a q-value represents. The rule is reproducible, but the documentation verdict overstates compliance with G1.3.

- [Completeness rule](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L23-L66)
- [Category count rule](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L316-L337)
- [DIA-NN threshold parameters](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L639-L672)

## 2. FLT-UNB-LABELS: Group-aware selection and multiple testing

The report correctly identifies group labels as inputs to both filters. The tutorial explains which proteins survive completeness filtering. I found no treatment of the effect of label-dependent selection on the downstream test. The report’s explanation nevertheless says that Benjamini–Hochberg is the only correction. The reviewer’s initial search exposed the BH arm, and the numbered read after the first report write exposed the Bonferroni arm as well. The cited range starts on the BH arm and ends at the correction comment, before the method is passed to `multipletests`. The underlying negative criterion still holds after correcting that evidence.

- [Completeness grouped branch](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L90-L147)
- [Variance grouped branch](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L553-L575)
- [Tutorial rule and call](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L421-L444)
- [Both correction options and their application](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L948-L975)

## 3. FLT-PRV-RECORD: Removal records

The reviewer opened the relevant subsetting branches. The masks and count messages are transient. Even where an out-of-place operation leaves the caller’s input available for comparison, the filtered output does not carry a record of removed items or the rules that removed them. The report’s description of the out-of-place `filter_axis` result as a copy is imprecise because the cited branch returns the slice directly. This does not affect the provenance gap.

- [Axis filtering output](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L142-L163)
- [Peptide-count output](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L274-L306)
- [Category-count output](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L356-L379)
- [Variance output](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L577-L602)
- [Contaminant output](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L683-L708)

## 4. FLT-STD-TEST: All-missing fixtures and assertions

The observation singleton fixture contains `obs0` with two NaNs. The variable singleton fixture contains `protein_0` with two NaNs. Their tests assert omission of these identifiers under both `min_fraction` and `min_count`, in place and out of place. The session contains the full test file and thus both fixtures and tests. The cited min-fraction, min-count and peptide-count tests also support the known-result coverage. I found no zero-length input test or tests for the other named filters, so those gaps still support a negative criterion. The cited zero-variance source range shows the implementation and cannot by itself establish that no tests exist.

- [All-NaN sample fixture](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L33-L54)
- [Sample removal assertions](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L323-L374)
- [All-NaN feature fixture](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L130-L148)
- [Feature removal assertions](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L593-L643)
- [Sample min-fraction assertions](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L212-L237)
- [Feature min-count assertions](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L511-L536)
- [Peptide-count tests](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L769-L878)

## 5. filter by q-value or score: DIA-NN q-value filtering

The cited evidence shows the three v1.9.1 threshold comparisons. The v1.0.0 comparisons are separately visible in the earlier handler, and `diann` dispatches to both handlers. These comparisons remove identifications before aggregation. The plot’s `score_threshold` sets a highlight mask, so the feature is supported by the q-value alternative.

- [Legacy thresholds](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L237-L250)
- [Newer thresholds](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L497-L508)
- [Dispatch and option documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L607-L672)
- [Public dispatch call](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L721-L729)
- [Plot highlight mask](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/copf.py#L207-L230)

## 6. filter by number of peptides per protein: Peptide support per protein

The docstring defines minimum and maximum peptide support. The implementation counts peptide features by protein ID, selects qualifying protein IDs, and subsets peptide features by membership. In this peptide-level object, all peptide features of a below-threshold protein are removed.

- [Peptide-count documentation and code](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L221-L306)

## 7. filter by detection count across all samples: Ungrouped feature counts

The public `filter_var` wrapper sets `axis=1`. With no `group_by`, the cited branch counts observations per feature and combines the resulting count mask with any requested fraction threshold. The `min_count` entry documents the minimum non-missing count.

- [Feature wrapper](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L193-L204)
- [Threshold documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L35-L44)
- [Ungrouped count and threshold](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L131-L147)

## 8. filter by detection count per group: Grouped feature counts

The grouped branch reads sample annotations for feature filtering, computes counts and fractions within groups and takes the corresponding maxima. The shared mask applies the thresholds, and the public wrapper and tutorial expose the route to callers.

- [Grouping documentation and implementation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L45-L48)
- [Grouped counts and threshold](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L90-L147)
- [Tutorial call](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L435-L444)

## 9. zero-variance feature filtering: Variance threshold

The documented filter compares per-feature variance to a tolerance and excludes all-NaN features, globally or within any group when grouping is requested. The label is neutral and covers a different selection rule from each existing filtering row.

- [Variance rule](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L437-L455)
- [Variance calculation and subsetting](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L545-L602)

## 10. contaminant removal: Contaminant-list match

The docstring describes matching protein IDs to entries from a FASTA or a tabular list, and the implementation uses an exclusion mask on features. The label is neutral and distinct from the existing rows. The report correctly identifies the inconsistent `inplace` default in the signature and docstring. The changelog corroborates the signature.

- [Contaminant rule and implementation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L605-L708)
- [Changelog default](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/HISTORY.md#L28-L34)

## 11. sample filtering by detection count or completeness: Sample detection thresholds

The cited wrappers bind the observation axis and document the fraction or count of non-missing values. The underlying shared mask subsets observations. The label is neutral. Existing detection-count rows specify retaining features using counts over samples, so they do not cover this observation filter.

- [Sample wrapper documentation and binding](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L166-L191)
- [Threshold and axis subsetting](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L131-L163)

## 12. sample filtering by category frequency: Sample category sizes

The `category_col` parameter is documented as a column in `adata.obs`. The code counts observations in each category and keeps observations in categories that pass the minimum or maximum bounds. The label is neutral. The existing per-group detection row measures detections within groups to select features and does not cover sample-category size.

- [Category frequency parameters](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L316-L337)
- [Category counts and sample selection](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L356-L379)

# Not run

- Runtime behavior, including the reported sparse-zero behavior, was not exercised. The skill calls for source-only inspection, so no tool code, tests, notebooks or documentation build ran.
- The Codex harness version and exact model identifier were not exposed in the available run metadata.
