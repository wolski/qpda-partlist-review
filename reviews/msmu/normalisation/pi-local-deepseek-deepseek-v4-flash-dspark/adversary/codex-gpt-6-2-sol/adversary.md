---
title: "msmu — Normalisation: adversary review"
author: "Codex adversary review agent (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: msmu
  part: normalisation
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: Codex (version unavailable)
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: "NRM-STD-DOC"
      outcome: "confirmed"
      reason: "No sample normalisation method cites a primary reference. See 1."
    - criterion: "NRM-UNB-LABELS"
      outcome: "disputed"
      reason: "The cited global-shift warning does not explain the effect of grouping by the tested condition. See 2."
    - criterion: "NRM-PRV-RAW"
      outcome: "confirmed"
      reason: "The documented call replaces its selected matrix and creates no raw layer. See 3."
    - criterion: "NRM-STD-TEST"
      outcome: "disputed"
      reason: "The quantile tests do not assert expected normalised intensities. See 4."
  feature_checks:
    - label: "choice among several normalisation methods"
      outcome: "confirmed"
      reason: "The public API exposes five selectable methods. See 5."
    - label: "median or mean centring"
      outcome: "confirmed"
      reason: "Both median methods centre samples using their medians. See 6."
    - label: "quantile normalisation"
      outcome: "confirmed"
      reason: "The documented quantile option calls the rank-based implementation. See 7."
    - label: "total-intensity (constant-sum) normalisation"
      outcome: "confirmed"
      reason: "The documented total_sum option rescales each sample to the median linear total. See 8."
    - label: "pairwise-median normalisation"
      outcome: "false claim"
      reason: "The cited standalone helper is outside the documented public call path. See 9."
  not_run:
    - "Runtime behaviour and test results were not checked because the skill requires read-only inspection."
    - "The Codex harness version and exact model ID were unavailable in the session metadata exposed to this review."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: msmu
> Part: normalisation
> Components, each to be cloned at the given version:
> - msmu: https://github.com/bertis-informatics/msmu at v0.4.5
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: msmu at fafd424cfe6f96e45f34524878d6983b5c4d4d82
- Session read: the pi log shows reads of the review skill, report template, part list, general standards, package and preprocessing initialisers, both normalisation modules, the normalisation guide, README, changelog excerpts, `mkdocs.yml`, and the normalisation, normalise, pairwise-median and sparse test files. The reviewer ran `git clone`, `rev-parse`, `log` and `status`, used `ls`, `find`, `grep`, `nl -ba`, `sed -n`, `cat`, `head`, `sort` and `wc` for inspection, and queried `env`, `date` and `pi --version`. The session also shows a report write and readback, Ruby YAML validation and Python report checks. The PyYAML attempt and first feature-field script failed. None of these checks executed msmu.
- Prompt check: “passed: the session's first user message equals the rendered prompt”

# Headline

Two verdicts are confirmed and two are disputed. One feature claim has incorrect implementation evidence, and the other four are confirmed. The session shows no installation or execution of msmu.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| NRM-STD-DOC | ✗ | confirmed | No sample normalisation method cites a primary reference. See 1. |
| NRM-UNB-LABELS | ✓ | disputed | The cited global-shift warning does not explain the effect of grouping by the tested condition. See 2. |
| NRM-PRV-RAW | ✗ | confirmed | The documented call replaces its selected matrix and creates no raw layer. See 3. |
| NRM-STD-TEST | ✓ | disputed | The quantile tests do not assert expected normalised intensities. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| choice among several normalisation methods | confirmed | The public API exposes five selectable methods. See 5. |
| median or mean centring | confirmed | Both median methods centre samples using their medians. See 6. |
| quantile normalisation | confirmed | The documented quantile option calls the rank-based implementation. See 7. |
| total-intensity (constant-sum) normalisation | confirmed | The documented total_sum option rescales each sample to the median linear total. See 8. |
| pairwise-median normalisation | false claim | The cited standalone helper is outside the documented public call path. See 9. |

# Details

## 1. NRM-STD-DOC: The sample normalisation methods lack primary references

The guide names five methods and states the log2-input assumption. The public docstring describes the pairwise-median assumption. The published reference cited by the report belongs to PTM adjustment. The session shows reads of the cited guide, method list, docstring and reference block. G1.0 and G1.3 apply through the criterion’s requirement to document each method with a primary reference and assumptions.

- [Method list and assumptions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/normalization.md#L17-L30)
- [Supported methods](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L20-L22)
- [Public docstring](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L115-L157)
- [PTM reference](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L622-L628)

## 2. NRM-UNB-LABELS: The quoted warning does not explain the effect of grouping by condition

The cited signature and implementation confirm label-free defaults, and the session shows that the reviewer read them. The documented interface also accepts sample groups, including sample type. The cited warning explains that median and pairwise-median remove a true global change when samples are normalised together. It does not tell users how defining separate blocks by the tested condition affects the between-condition comparison. The guide describes the block partition without explaining that consequence.

- [Defaults and grouping notes](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L104-L150)
- [Group validation and selection](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L185-L196)
- [Grouping in the guide](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/normalization.md#L17-L30)

## 3. NRM-PRV-RAW: The normalisation call does not create an unnormalised snapshot

The copied container receives the result in its selected `.X` or layer. The diagnostic record contains sample summaries and, for pairwise median, pair summaries. The session shows reads of all three cited ranges. The data guide documents an optional snapshot with `mm.dt.save_layer`, which copies `.X` into a distinct layer before processing. The negative verdict applies to the documented behaviour of `normalise()` itself. A caller who saves that layer first can retain both versions.

- [Copy and write-back](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L176-L234)
- [Block diagnostics](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L254-L290)
- [Stored record](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L293-L362)
- [Optional snapshots](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L39-L51)
- [Snapshot implementation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_data.py#L18-L44)

## 4. NRM-STD-TEST: Quantile tests do not assert known normalised results

The cited median-centering and total-intensity tests check expected numerical properties. Pairwise median has a known-offset assertion and a least-squares comparison using seeded fixtures. The cited quantile test checks shape and one NaN position. Other quantile cases check shape, sparsity, missingness or the diagnostic record. These checks leave the expected quantile-normalised intensities untested, so the blanket G5.4 verdict fails even though the cited random fixture meets G5.5. The session shows the reviewer opened every cited range.

- [Median centring and total-intensity assertions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_normalisation.py#L13-L38)
- [Fixed seed](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_normalise_pairwise_median.py#L34-L40)
- [Known offsets and least-squares assertions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_normalise_pairwise_median.py#L74-L96)
- [Quantile entry point test](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_normalise.py#L26-L28)
- [Quantile sparse output test](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_normalise_sparse.py#L156-L161)
- [Diagnostic record test](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_normalise_pairwise_median.py#L231-L245)

## 5. choice among several normalisation methods: Both public spellings accept the same five documented methods

The cited range declares the required `method` argument, lists five options and passes the choice to `Normalisation`. The American spelling is a wrapper defined later in the file and exported alongside `normalise`.

- [Public method selection](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L104-L178)
- [American spelling](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L393-L424)
- [Public exports](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/__init__.py#L5-L11)
- [Documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/normalization.md#L17-L30)

## 6. median or mean centring: The two documented median options centre on sample medians

The cited dispatch shows `median_center` calling the centring routine and `median` adding a common matrix median after centring. The underlying routine subtracts each sample median. Median centring satisfies the feature row.

- [Median dispatch](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L105-L113)
- [Median subtraction](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L260-L267)
- [Documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/normalization.md#L19)

## 7. quantile normalisation: The quantile option maps ranks onto a common distribution

The cited `_quantile` method calls `normalise_quantile`. Its implementation sorts and ranks sample values, averages ranked values and maps results back at the corresponding ranks. The guide documents the option.

- [Quantile dispatch](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L93-L94)
- [Rank mapping](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L196-L257)
- [Documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/normalization.md#L19)

## 8. total-intensity (constant-sum) normalisation: The total_sum option equalises linear sample totals

The cited routine computes per-sample totals on the linear scale and shifts the log2 values so those totals equal the median total. The guide describes that target. The neutral label names a distinct algorithm. The method-selection row covers the choice of algorithms, and the centring row covers alignment by location.

- [Dense dispatch](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L115-L116)
- [Total-intensity implementation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L394-L414)
- [Documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/normalization.md#L19)

## 9. pairwise-median normalisation: The cited helper is outside the documented entry point’s call path

The feature exists and the label is neutral. The guide lists it, and the public docstring explains that shifts come from pairwise differences over shared features. The precise evidence range points to the standalone `normalise_pairwise_median` helper. Public `normalise(method="pairwise_median")` dispatches to `Normalisation._pairwise_median` or its sparse counterpart, both of which use the estimator directly. The outcome flags the incorrect implementation evidence. None of the existing rows describes the shared-feature pairwise algorithm. The median-centring row concerns sample locations, and the choice row concerns selection among methods.

- [Cited standalone helper](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L296-L306)
- [Actual dense dispatch](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L84-L103)
- [Actual sparse path](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L147-L170)
- [Public algorithm documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L137-L150)
- [Guide](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/normalization.md#L19)

# Not run

- Runtime behaviour and test results were not checked because the skill requires read-only inspection.
- The Codex harness version and exact model ID were unavailable in the session metadata exposed to this review.
