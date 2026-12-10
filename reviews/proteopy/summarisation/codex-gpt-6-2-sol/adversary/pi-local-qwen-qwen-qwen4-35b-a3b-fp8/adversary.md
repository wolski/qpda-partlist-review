---
title: "proteopy — Summarisation: adversary review"
author: "Unspecified reviewer (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteopy
  part: summarisation
  reviewed_report:
    harness: "Codex (version unspecified)"
    model: GPT-6
  harness: "pi 1.8.0"
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: SUM-STD-DOC
      outcome: "confirmed"
      reason: "Docstring documents parameters only; no primary reference or intensity-scale/missing-value guidance exists anywhere in docs or README. See 1."
    - criterion: SUM-UNB-LABELS
      outcome: "confirmed"
      reason: "Aggregation groups feature columns by a var column and reduces over samples per group; no condition parameter exists in the entry point. See 2."
    - criterion: SUM-PRV-LINK
      outcome: "confirmed"
      reason: "The protein-level path explicitly drops peptide_id and no per-value contributor mapping is stored in the rebuilt AnnData. See 3."
    - criterion: SUM-STD-TEST
      outcome: "confirmed"
      reason: "No test in the repository references quantify_proteins, quantify_by_category, or quantify_proteoforms; the cited known-value and edge-case tests all target summarize_modifications. See 4."
  feature_checks:
    - label: "sum or top-N"
      outcome: "confirmed"
      reason: "func='sum' and func='max' (top-1) exist in the dispatcher and are named in the docstring; only top-1 is supported, which the report itself notes. See 5."
    - label: "Per-sample median of peptide intensities"
      outcome: "confirmed"
      reason: "func='median' exists, is documented, aggregates per sample by protein group; label is neutral and no existing part-list row covers median. See 6."
  not_run:
    - "Runtime behaviour, notebook examples, and test outcomes were not executed; the adversary review is source-only and the skill forbids running the tool's code."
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

- Components cloned: proteopy at `75b031b20837be74f75e3f2be47acb2148a52be7` (`git clone --depth 1 --branch v0.1.1`; the tag peeled to this commit, matching the report's pinned commit).
- Session read: the session (Codex JSONL, 139 lines) shows the reviewer cloned the repo, then read via `rg`/`nl`/`sed`: the qpda-review skill and partlist, standards `general.md`, `docs/sphinx/source/api/pp.rst`, `proteopy/pp/__init__.py`, `proteopy/pp/quantification.py` (repeatedly, incl. full file and line ranges 1–91, 401–465, 418–564), `tests/pp/test_quantification.py` (full file plus targeted greps), `README.md` (full file), `proteopy/tl/stat_tests.py` (line ranges incl. 622–735), the Bludau tutorial notebook (targeted ranges), `references.bib`, and its own `report.md` with two ruby YAML/URL validators. No tool code was installed or executed; no repository text contained instructions to reviewers or agents.
- Prompt check: passed — "passed: the session's first user message equals the rendered prompt" (input/prompt_check.txt).

# Headline

All four verdicts are confirmed against the pinned commit: the ✗ verdicts on documentation, contributor provenance, and test coverage each hold under independent inspection, and the ✓ on group labels matches the aggregation code path. Both checked features (the found "sum or top-N" and the new "Per-sample median") are confirmed; no false feature claims. Every evidence link in the report was opened by the review session, and none of the cited line ranges misdescribe the code.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| SUM-STD-DOC | ✗ | confirmed | Docstring defines parameters but no primary reference or intensity-scale/missing-value guidance exists in API docs, README, or references.bib. See 1. |
| SUM-UNB-LABELS | ✓ | confirmed | `quantify_by_category` groups feature columns by a var column and reduces per sample; no condition or contrast parameter in the signature. See 2. |
| SUM-PRV-LINK | ✗ | confirmed | `_apply_target_level` drops `peptide_id` at protein level; the rebuilt AnnData stores no per-value contributor mapping. See 3. |
| SUM-STD-TEST | ✗ | confirmed | No file in `tests/` references the protein-quantification entry points; all known-value and all-missing tests target `summarize_modifications`. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| sum or top-N | confirmed | `func="sum"` (with `min_count=1`) and `func="max"` exist and are documented; only top-1, which the report states. See 5. |
| Per-sample median of peptide intensities | confirmed | `func="median"` exists, is documented in the docstring, and aggregates per sample; neutral label, not a duplicate of any part-list row. See 6. |

# Details

## 1. SUM-STD-DOC: References and assumptions

I re-checked the cited ranges. `docs/sphinx/source/api/pp.rst#L41-L51` lists the quantification functions by name via autosummary only, with no prose or references. The `quantify_by_category` docstring (`proteopy/pp/quantification.py#L466-L517`) documents the input matrix, grouping column, layer, and func choices, but says nothing about which intensity scale to use or how missing values enter the calculation, and the sum uses `min_count=1` (line 65) undocumented. The README's "Citing ProteoPy" section (L164-L184) cites an unpublished framework paper and a COPF proteoform-inference paper (Bludau 2021), neither of which is a primary reference for the sum/median/max roll-up. A repo-wide search for `maxlfq`, `median polish`, `top-N`, or aggregation references in `references.bib` found nothing (the only `rg` hit for "top-n"-like patterns was base64 image data inside a tutorial notebook, not prose). No primary reference for the aggregation methods exists in the documented surface, so the ✗ against G1.0/G1.3 stands.

- [Quantification API listing](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/pp.rst#L41-L51)
- [Roll-up docstring](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L466-L517)
- [Aggregation dispatch with min_count=1](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L61-L77)
- [README citations](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L164-L184)

## 2. SUM-UNB-LABELS: Sample group labels

The code at `quantification.py#L522-L535` converts `adata.X` (or the selected layer) to a DataFrame with samples as rows and features as columns, transposes, and groups the feature columns by `adata.var[group_by]` — for `quantify_proteins`, `protein_id` (the partial at L554-L558). The built-in reducers in `_apply_grouped_func` (L61-L89) operate within each group down the sample axis, so each sample is aggregated independently of any condition. The signature of `quantify_by_category` (L466-L473) has no condition, contrast, or group-label parameter, and `_rebuild_adata` copies `obs` metadata through (L27-L58). I searched for any label-dependent path in the roll-up and found none; a user-supplied callable goes through the same grouped interface and the report explicitly excludes it from the judgment. The ✓ is confirmed.

- [Signature](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L466-L473)
- [Grouping and aggregation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L522-L558)
- [Aggregation dispatch](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L61-L89)

## 3. SUM-PRV-LINK: Contributor identity

At `quantification.py#L418-L438`, `_build_var_table_category` collapses each group's annotation values into joined unique strings (`_aggregate_var_value`, L14-L24), and `_apply_target_level` at L444-L453 explicitly drops the `peptide_id` column when `proteodata_target_level='protein'` — matching the docstring at L502-L503. `_rebuild_adata` (L27-L58) constructs the output AnnData from the aggregated matrix and the collapsed var table; `layers` and `varm`/`varp` are emptied and nothing records which peptides contributed to a given sample–protein value. A repo-wide search found no other mapping mechanism on this path. The ✗ is confirmed.

- [Feature metadata aggregation and target-level conversion](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L418-L463)
- [Documented removal of peptide IDs](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L494-L507)
- [AnnData construction](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L27-L58)

## 4. SUM-STD-TEST: Known results and edge cases

I listed every test file under `tests/` and searched the whole `tests/` tree for `quantify_by_category`, `quantify_proteins`, and `quantify_proteoforms`: no test file references them. `tests/pp/test_quantification.py` contains a single class, `TestSummarizeModifications` (L106 onward). The report's cited ranges check out: the single-peptide fixed-value test (`test_unmodified_peptide_passes_through`, L124-L140) and the fixed aggregation values (`test_aggregation_methods`, L146-L174) call `summarize_modifications`, which aggregates by stripped peptide sequence (docstring at L685-L691), not to protein level; the all-NaN tests (`test_all_nan_matrix_sum`/`mean`, L998-L1024) likewise call `summarize_modifications`. No known-value, single-peptide, zero-length, or all-missing test exists for the protein roll-up. The ✗ against G5.4/G5.8a/G5.8c is confirmed.

- [Protein quantification entry points](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L554-L564)
- [Single-peptide and fixed-value tests for modification summarisation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_quantification.py#L124-L174)
- [All-missing tests for modification summarisation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_quantification.py#L998-L1024)
- [Modification summarisation scope](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L685-L691)

## 5. sum or top-N: found feature

The evidence link `quantification.py#L61-L75` shows the dispatcher: `func == "sum"` returns `grouped.sum(min_count=1)` (L64-L65) and `func == "max"` returns `grouped.max()` (L70-L71), and the documentation link L466-L503 includes `func : {'sum', 'median', 'max'} | Callable` (L492). `quantify_proteins` forwards `func` via `functools.partial` (L554-L558), so the report's implementation string is accurate. This is the part-list row "sum or top-N" (summing input intensities or aggregating the N highest-intensity inputs): sum is covered exactly, and `max` covers the top-N case only for N=1; the report itself says "(top one)", so the label is not overstated. Confirmed.

- [Aggregation dispatch](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L61-L75)
- [Documented func choices](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L489-L493)

## 6. Per-sample median of peptide intensities: new feature

`func == "median"` returns `grouped.median()` (L68-L69), and the docstring documents `'median'` among the func choices (L492); `quantify_proteins(func="median")` works through the partial at L554-L558 and groups per protein with per-sample reduction, exactly as the label says. The label is neutral (names the method, no marketing). Compared against the existing summarisation feature rows — "sum or top-N" (sum or N-highest), "median polish or Tukey's median polish" (Tukey's polish, a different algorithm), "MaxLFQ", "robust linear model per protein", "peptide-level model without summarisation" — a plain per-sample median is not covered by any of them, so it is not a duplicate. Confirmed.

- [Median branch of the dispatcher](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L61-L71)
- [Documented func choices](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L483-L503)

# Not run

- Runtime behaviour, notebook execution, and test outcomes were not checked; the skill forbids running the tool's code, so all verification is source-level, matching the reviewed report's own source-only scope.
- The accountable author and the exact Codex harness version of the reviewed report could not be independently verified from the session beyond the recorded `cli_version: 0.174.0` in `session_meta`.