---
title: "msmu — Filtering: adversary review"
author: "Adversary review operator (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: msmu
  part: filtering
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: Codex version unavailable
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: "FLT-STD-DOC"
      outcome: "confirmed"
      reason: "Filter rules are documented, and the README supplies the project citation. See 1."
    - criterion: "FLT-UNB-LABELS"
      outcome: "confirmed"
      reason: "Group-specific missingness can drive prior feature removal without a documented downstream adjustment. See 2."
    - criterion: "FLT-PRV-RECORD"
      outcome: "disputed"
      reason: "The result drops failed mask rows, and replay requires a supported file-backed workflow. See 3."
    - criterion: "FLT-STD-TEST"
      outcome: "disputed"
      reason: "A cited range is mislabeled, and an all-NA metadata column is a different case from the criterion’s all-missing feature. See 4."
  feature_checks:
    - label: "filter by q-value or score"
      outcome: "false claim"
      reason: "The cited code range stops at the add_filter docstring and omits the threshold and application logic. See 5."
    - label: "filter by detection count across all samples"
      outcome: "confirmed"
      reason: "The cited code calculates overall missing counts, and the guide shows application of a threshold. See 6."
    - label: "filter by detection count per group"
      outcome: "confirmed"
      reason: "The cited code computes the observed fraction within each group and converts it to a filterable missing ratio. See 7."
    - label: "sample filtering by metadata-column condition"
      outcome: "false claim"
      reason: "The cited branch chooses the observation source and axis but omits mask storage and application. See 8."
    - label: "precursor isolation purity threshold during aggregation"
      outcome: "confirmed"
      reason: "The cited TMT branch sets a strict purity threshold that limits contributions to peptide quantification. See 9."
  not_run:
    - "No msmu code, tests, examples or documentation build were executed. Generated API pages were checked through their source documentation only."
    - "The Codex harness version and exact serving model identifier were unavailable in the supplied environment."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: msmu
> Part: filtering
> Components, each to be cloned at the given version:
> - msmu: https://github.com/bertis-informatics/msmu at v0.4.5
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: msmu at `fafd424cfe6f96e45f34524878d6983b5c4d4d82` (`v0.4.5`).
- Session read: The reviewer opened the review skill, part list, template, and general standards. The log shows the clone and HEAD check, listings and source searches, and reads or numbered excerpts of `README.md`, `_filter.py`, `_missingness.py`, `_summarise.py`, `filter.md`, `provenance.md`, `purity.md`, `summarization.md`, `test_preprocessing_filter.py`, `test_preprocessing_missingness.py`, and `conftest.py`. All cited verdict ranges appeared in tool results. The session also shows searches of the tutorial, provenance, replay and API files, an environment and version check, a date query, a write to `report.md`, and Python and Ruby checks of report text. The report's command list groups or omits several calls even though it is labeled verbatim. Its explicit clone, HEAD and listing commands appear in the session. The searches used `grep` and `find`.
- Prompt check: `passed: the session's first user message equals the rendered prompt`

# Headline

Two verdicts are confirmed and two are disputed. Two of the five checked feature claims have implementation citations that fail to show the claimed behavior, although both capabilities exist. The session shows no msmu installation or execution, and the review's peptide-count search missed the column emitted by protein rollup. [Protein rollup count](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L615-L626)

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| FLT-STD-DOC | ✓ | confirmed | Filter rules are documented, and the README supplies the project citation. See 1. |
| FLT-UNB-LABELS | ✗ | confirmed | Group-specific missingness can drive prior feature removal without a documented downstream adjustment. See 2. |
| FLT-PRV-RECORD | ✓ | disputed | The result drops failed mask rows, and replay requires a supported file-backed workflow. See 3. |
| FLT-STD-TEST | ✗ | disputed | A cited range is mislabeled, and an all-NA metadata column is a different case from the criterion’s all-missing feature. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| filter by q-value or score | false claim | The cited code range stops at the add_filter docstring and omits the threshold and application logic. See 5. |
| filter by detection count across all samples | confirmed | The cited code calculates overall missing counts, and the guide shows application of a threshold. See 6. |
| filter by detection count per group | confirmed | The cited code computes the observed fraction within each group and converts it to a filterable missing ratio. See 7. |
| sample filtering by metadata-column condition | false claim | The cited branch chooses the observation source and axis but omits mask storage and application. See 8. |
| precursor isolation purity threshold during aggregation | confirmed | The cited TMT branch sets a strict purity threshold that limits contributions to peptide quantification. See 9. |

# Details

## 1. FLT-STD-DOC: Documented rules

The guide and docstrings cover filter sources, operators, naming, missing source values, and detection counts. The filter comparisons and counts do not implement a published method requiring a separate citation. The README identifies the project reference as a preprint. The summarization guide separately documents the TMT threshold.

- [Rules](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L10-L48)
- [Counts](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_missingness.py#L41-L71)
- [Project citation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/README.md#L51-L55)
- [TMT threshold](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L93-L97)

## 2. FLT-UNB-LABELS: Group-dependent selection

The group branch calculates ratios within each experimental group, and the docstring describes using them to filter. The DE guide documents its own min_pct eligibility check and label permutation. That check operates on the features supplied to DE. The documentation and code examined give no account of the statistical consequences of prior group-dependent removal or a correction for it.

- [Group filtering described](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_missingness.py#L41-L47)
- [Group calculations](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_missingness.py#L83-L101)
- [DE eligibility and permutations](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L26-L43)

## 3. FLT-PRV-RECORD: Limits of recovery

add_filter records named masks and stores structured conditions for explicit names. apply_filter slices the modality and decoy masks, dropping records for removed rows. The cited test writes and rereads the original H5MU and verifies reproduction of the filtered output. The public filter accepts an in-memory MuData, while documented replay requires a file-backed workflow. The log records the operation but does not guarantee an item-level removal record or recovery for every call.

- [Mask storage](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L101-L145)
- [Subsetting](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L294-L316)
- [File-backed replay contract](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L262-L283)
- [Replay assertions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_filter.py#L400-L424)

## 4. FLT-STD-TEST: Edge-case assertions

The tests assert fixed expected masks and counts under G5.4. The cited lines 76–82 show the public filtering workflow dropping a feature with no observed values. The link text also claims a zero-observation check, which is in the separately cited lines 119–124 and exercises calculate_missingness. The all-missing feature case is already covered under G5.8c. The G5.8a concern remains for add_filter and apply_filter specifically, where I found no test starting with zero-length input.

- [Fixed expected masks](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_filter.py#L13-L30)
- [Missing metadata values](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_filter.py#L312-L334)
- [All-missing feature removal](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_missingness.py#L76-L82)
- [Zero observations](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_missingness.py#L119-L124)

## 5. filter by q-value or score: Threshold evidence range

The guide documents thresholding q_value and applying the resulting filter. The score test likewise asserts the resulting feature IDs. The cited implementation range contains the add_filter signature and docstring. The actual comparison, storage and subsetting are outside it. The outcome applies to the implementation citation.

- [Cited range](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L16-L49)
- [Mask storage](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L113-L124)
- [Q-value workflow](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L50-L97)
- [Score filtering assertion](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_filter.py#L328-L334)

## 6. filter by detection count across all samples: Overall detection

The cited code computes n_missing and missing_ratio over all samples and the common write loop adds them to .var. With a fixed sample count, a missing-count cutoff is equivalent to a detection-count cutoff. The guide shows add_filter and apply_filter on a derived missingness column.

- [Counts and write loop](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_missingness.py#L74-L101)
- [Documented workflow](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L100-L116)

## 7. filter by detection count per group: Group detection

The cited code computes missing_ratio_<level> from the within-group detection count. The write loop exposes the ratios as feature metadata, and the docstring explicitly describes using them to filter within a group. The worked example itself uses the overall ratio.

- [Group filtering contract](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_missingness.py#L41-L47)
- [Group calculation and writes](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_missingness.py#L83-L107)
- [Group ratio assertions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_missingness.py#L54-L63)

## 8. sample filtering by metadata-column condition: Sample filter evidence range

The cited branch selects adata.obs and obsm. The storage and application steps are outside that range. The documentation includes a sample condition and describes applying it, and the test asserts which sample survives. The outcome applies to the implementation citation. The proposed sample filter has no equivalent existing row.

- [Cited dispatch](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L67-L72)
- [Observation mask storage](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L113-L124)
- [Documented sample filter](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L61-L89)
- [Sample subset assertion](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_filter.py#L182-L193)

## 9. precursor isolation purity threshold during aggregation: TMT purity filter

For TMT data with a purity column and a supplied threshold, to_peptide sets a strict greater-than condition. Preparation applies it to quantification and returns the identification table separately. The documentation describes this contract. The neutral proposed label describes a rollup-specific restriction on PSM quantification contributions, distinct from the existing general identification score row.

- [Threshold](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L94-L110)
- [Masking quantification](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L828-L857)
- [Documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L95-L97)

Protein rollup counts distinct stripped sequences in `count_stripped_peptide` and places the identification table in protein `.var`. That gives the generic filter a column for a minimum-peptide condition. If decoys are present, the default decoy aggregation lacks that column and the documented decoy column requirement applies. [Protein and decoy aggregations](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L615-L626), [Protein feature table](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L292-L331), [Decoy column requirement](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L137-L146)

# Not run

- No msmu code, tests, examples or documentation build were executed. Generated API pages were checked through their source documentation only.
- The Codex harness version and exact serving model identifier were unavailable in the supplied environment.
