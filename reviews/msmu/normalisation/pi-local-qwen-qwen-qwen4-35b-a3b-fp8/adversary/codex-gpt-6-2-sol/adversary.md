---
title: "msmu — Normalisation: adversary review"
author: "qpda maintainer (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: msmu
  part: normalisation
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: "Codex version unavailable"
  model: "GPT-6"
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: NRM-STD-DOC
      outcome: "confirmed"
      reason: "The five intensity methods lack primary references in the pinned documentation and source. See 1."
    - criterion: NRM-UNB-LABELS
      outcome: "disputed"
      reason: "The documented group_obs argument accepts condition labels without explaining the effect of grouping by condition on the downstream test. See 2."
    - criterion: NRM-PRV-RAW
      outcome: "disputed"
      reason: "The public function writes to a copy and leaves the caller’s original data available without a layer snapshot. See 3."
    - criterion: NRM-STD-TEST
      outcome: "confirmed"
      reason: "The quantile tests check shape, missingness, storage, parity and provenance without asserting expected normalized values. See 4."
  feature_checks:
    - label: "choice among several normalisation methods"
      outcome: "confirmed"
      reason: "The documented public entry points expose all five method choices. See 5."
    - label: "median or mean centring"
      outcome: "confirmed"
      reason: "Both median options subtract sample medians and median restores the block-wide median. See 6."
    - label: "quantile normalisation"
      outcome: "confirmed"
      reason: "The documented quantile option maps sample ranks onto a shared reference distribution. See 7."
    - label: "total-intensity (constant-sum) normalisation"
      outcome: "confirmed"
      reason: "The total_sum option rescales linear intensity totals to a common median target. See 8."
    - label: "pairwise-median normalisation (alignment on co-observed features)"
      outcome: "confirmed"
      reason: "The public option aligns co-observed features using median differences between sample pairs. See 9."
  not_run:
    - "Runtime behaviour and test results were not checked because the skill requires source inspection only."
    - "Rendered API reference pages were not checked because the pinned checkout does not contain them and building or inspecting the published site was outside the source-only review."
    - "The Codex harness version and exact serving model identifier were not exposed in the session metadata available to this review."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: msmu
> Part: normalisation
> Components, each to be cloned at the given version:
> - msmu: https://github.com/bertis-informatics/msmu at v0.4.5
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: msmu v0.4.5 at `fafd424cfe6f96e45f34524878d6983b5c4d4d82`.
- Session read: pi tool calls and results show the skill, part list, standards and template inspected using `read`, `ls`, `grep` and `sed`. The session shows the pinned clone and revision check, full reads of `_normalisation.py`, `_normalise.py`, `normalization.md` and `test_preprocessing_normalise.py`, and targeted `grep`, `nl` and `sed` output from `data.md`, `dda-lfq.ipynb`, the package exports, `_base_reader.py`, `_provenance.py` and the other three normalization test files. The reviewer searched the docs, tests and golden-file directory, checked the harness version and date, wrote the report, and checked the clone status. The reviewer also ran Python and Ruby commands to validate the report YAML. The Python attempt and first Ruby attempt failed, and the second Ruby attempt parsed the header. No msmu installation or execution appears in the session. The report abbreviates several commands and omits the YAML-validation and status commands from its purported verbatim list.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

Two verdicts are confirmed and two are disputed. All five feature claims are confirmed, with zero false claims and zero duplicates. The disputed verdicts concern condition-based grouping and the public API’s preservation of the caller’s original data.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| NRM-STD-DOC | ✗ | confirmed | The five intensity methods lack primary references in the pinned documentation and source. See 1. |
| NRM-UNB-LABELS | ✓ | disputed | The documented group_obs argument accepts condition labels without explaining the effect of grouping by condition on the downstream test. See 2. |
| NRM-PRV-RAW | ✗ | disputed | The public function writes to a copy and leaves the caller’s original data available without a layer snapshot. See 3. |
| NRM-STD-TEST | ✗ | confirmed | The quantile tests check shape, missingness, storage, parity and provenance without asserting expected normalized values. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| choice among several normalisation methods | confirmed | The documented public entry points expose all five method choices. See 5. |
| median or mean centring | confirmed | Both median options subtract sample medians and median restores the block-wide median. See 6. |
| quantile normalisation | confirmed | The documented quantile option maps sample ranks onto a shared reference distribution. See 7. |
| total-intensity (constant-sum) normalisation | confirmed | The total_sum option rescales linear intensity totals to a common median target. See 8. |
| pairwise-median normalisation (alignment on co-observed features) | confirmed | The public option aligns co-observed features using median differences between sample pairs. See 9. |

# Details

## 1. NRM-STD-DOC: Missing primary references

The guide lists the five methods and their log2 input requirement. The public docstring explains the assumptions behind pairwise median, and the total-sum helper explains its scale and target. Quantile is named in the guide and its implementation has no docstring. The search across the guide, source, tutorials and changelog found no primary reference for the five intensity methods. The Demeulemeester reference in source applies to PTM adjustment. The reviewer inspected the cited guide and source ranges.

- [Method guide](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/normalization.md#L17-L30)
- [Pairwise-median assumptions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L137-L150)
- [Total-sum assumptions and separate PTM attribution](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L394-L423)

## 2. NRM-UNB-LABELS: Condition labels can define normalization blocks

The default call uses no observation groups. The public API accepts any populated observation column, including a condition column, and passes its values to both grouped execution paths. The guide explains independent within-group normalization, with batch and sample type as examples. It gives no downstream testing guidance for grouping by condition. The docstring warns that median and pairwise median can remove a true global change between conditions, but does not explain the consequences of using condition itself to form the blocks. Quantile also remaps individual values by rank. Its recorded shift is a median summary of cellwise differences.

- [Grouping contract and global-change warning](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L120-L150)
- [Metadata read and grouped execution](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L185-L219)
- [Documented grouping option](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/normalization.md#L17-L29)
- [Quantile rank remapping](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L216-L255)
- [Shift summary](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L262-L284)

## 3. NRM-PRV-RAW: Original object survives normalization

The return contract states that the result is a normalized copy. Line 176 copies the MuData before the selected matrix is read or replaced. The report cites the assignment at lines 227–232 and misses its target. The returned object has no automatic raw layer for the selected input matrix, so assigning the result back to the only reference, as the DDA-LFQ tutorial does, can lose access to that original matrix. A snapshot is a documented way to keep both matrices in one object. The pi log shows a grep result displaying the cited tutorial line. The Fulcher tutorial also snapshots PSM data before normalizing peptides, so it does show snapshotting, although its snapshot is of a different modality.

- [Copy return contract](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L134-L135)
- [Copy before matrix selection](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L174-L183)
- [Write to copy and return](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L227-L234)
- [Optional snapshot workflow](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L43-L53)
- [DDA-LFQ call](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/dda-lfq.ipynb#L688-L692)
- [Fulcher workflow](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/2024_Fulcher/01_process_protein_data.ipynb#L290-L296)

## 4. NRM-STD-TEST: Quantile lacks a known-result check

The cited tests compare median centering and total sum to known properties and use seeded inputs to verify pairwise-median offsets. The cited parity test covers four methods and compares sparse and dense representations. Quantile goes through the same dense rank transform for both representations. Its additional provenance test checks record fields and excludes quantile from its shift assertion. The report’s broad four-method count combines checks of expected results and parity. The supplied ranges support the negative verdict under the known-result criterion.

- [Quantile shape and missingness and total-sum expectations](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_normalisation.py#L13-L56)
- [Public quantile shape test](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_normalise.py#L26-L28)
- [Seeded fixture and recovery assertions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_normalise_pairwise_median.py#L34-L40)
- [Known offsets and least squares](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_normalise_pairwise_median.py#L74-L120)
- [Sparse/dense parity](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_normalise_sparse.py#L108-L126)
- [Quantile provenance checks](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_normalise_pairwise_median.py#L231-L245)

## 5. choice among several normalisation methods: Public method selection

The report’s signature and literal ranges identify the selector and its five accepted values. Both public spellings are exported, and the guide lists the choices with a call example.

- [Accepted choices](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L20-L22)
- [Public alias and forwarding](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L393-L423)
- [Guide and example](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/normalization.md#L19-L30)

## 6. median or mean centring: Median centring

The guide names both median options. The dispatch and helper ranges show subtraction of each sample median for median centring. The median option then adds the common block median. The feature row requires median or mean centring and median suffices.

- [Median variants](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L105-L113)
- [Median subtraction](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L260-L267)
- [Guide](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/normalization.md#L19)

## 7. quantile normalisation: Rank mapping

The guide documents the method keyword by name. The dispatch calls the cited helper, which sorts each sample, averages aligned ranks across samples, and maps ranks back to the original feature positions.

- [Quantile dispatch](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L93-L94)
- [Shared rank distribution and mapping](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L196-L257)
- [Guide](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/normalization.md#L19)

## 8. total-intensity (constant-sum) normalisation: Constant-sum normalization

The guide describes the common total and the cited helper computes it on the linear scale before applying the equivalent log2 shift. The proposed label describes a distinct operation within the general method selector. No existing row specifically covers equalizing intensity totals.

- [Total-sum implementation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L394-L414)
- [Guide](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/normalization.md#L19)

## 9. pairwise-median normalisation (alignment on co-observed features): Alignment on co-observed features

The cited helper implements the stated operation. The public dispatch calls the same estimator directly, and the guide lists the keyword while the public docstring and changelog explain the alignment. The proposed label is neutral. The median or mean centring row aligns each sample by its own marginal location. This option derives shifts from paired differences on shared features, so that row does not cover it.

- [Cited helper](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L296-L306)
- [Public method dispatch](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L96-L103)
- [Shared-feature estimator](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L309-L322)
- [Guide](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/normalization.md#L19)
- [Public method documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L141-L150)
- [Changelog description](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/CHANGELOG.md#L151-L155)

# Not run

- Runtime behaviour and test results were not checked because the skill requires source inspection only.
- Rendered API reference pages were not checked because the pinned checkout does not contain them and building or inspecting the published site was outside the source-only review.
- The Codex harness version and exact serving model identifier were not exposed in the session metadata available to this review.
