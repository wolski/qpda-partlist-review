---
title: "msmu — Summarisation: adversary review"
author: "wolski (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: msmu
  part: summarisation
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: Codex (version unavailable)
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: SUM-STD-DOC
      outcome: "disputed"
      reason: "The primary citations cover the matrix rollups only. See 1."
    - criterion: SUM-UNB-LABELS
      outcome: "confirmed"
      reason: "The three rollups group by feature identity and rank by intensity. See 2."
    - criterion: SUM-PRV-LINK
      outcome: "disputed"
      reason: "The retained group mapping omits which peptides contributed to each protein value. See 3."
    - criterion: SUM-STD-TEST
      outcome: "disputed"
      reason: "The reviewer never opened any of the four cited test assertion ranges. See 4."
  feature_checks:
    - label: "sum or top-N"
      outcome: "confirmed"
      reason: "The public rollups expose sum and intensity-based top-N selection. See 5."
    - label: "median polish or Tukey's median polish"
      outcome: "confirmed"
      reason: "The public matrix rollups dispatch to the documented Tukey median-polish implementation. See 6."
    - label: "peptide-level model without summarisation"
      outcome: "confirmed"
      reason: "The DE entry point fits feature-level models using the selected peptide modality directly. See 7."
    - label: "directLFQ rollup"
      outcome: "confirmed"
      reason: "The distinct and neutrally named DirectLFQ rollup has public dispatch and documentation. See 8."
  not_run:
    - "Runtime behavior and test execution were outside this source-only review."
    - "The Codex harness version and exact model variant were unavailable in the session metadata."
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

- Components cloned: msmu at `fafd424cfe6f96e45f34524878d6983b5c4d4d82` (v0.4.5).
- Session read: the pi session opened the review skill, part list, template and general standards. It ran `git clone`, `git rev-parse`, `git ls-remote` and later `git log` and `git status`. Repository reads and searches covered `README.md`, `msmu.py`, package initializers, `_summarise.py`, `_summarisation.py`, `_infer_protein.py`, `_dea.py`, the summarisation and DE guides, `docs/gen_ref_pages.py`, and the opening fixture and test-name matches of `test_preprocessing_summarisation.py`. The session also records file listings and searches, harness and environment checks, and report edits and YAML checks. The commands claimed in the report are present. The session records no installation or execution of msmu, its examples or tests.
- Prompt check: `passed: the session's first user message equals the rendered prompt`

# Headline

One verdict is confirmed and three are disputed. All four feature claims are confirmed, with zero false claims.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| SUM-STD-DOC | ✓ | disputed | The primary citations cover the matrix rollups only. See 1. |
| SUM-UNB-LABELS | ✓ | confirmed | The three rollups group by feature identity and rank by intensity. See 2. |
| SUM-PRV-LINK | ✓ | disputed | The retained group mapping omits which peptides contributed to each protein value. See 3. |
| SUM-STD-TEST | ✗ | disputed | The reviewer never opened any of the four cited test assertion ranges. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| sum or top-N | confirmed | The public rollups expose sum and intensity-based top-N selection. See 5. |
| median polish or Tukey's median polish | confirmed | The public matrix rollups dispatch to the documented Tukey median-polish implementation. See 6. |
| peptide-level model without summarisation | confirmed | The DE entry point fits feature-level models using the selected peptide modality directly. See 7. |
| directLFQ rollup | confirmed | The distinct and neutrally named DirectLFQ rollup has public dispatch and documentation. See 8. |

# Details

## 1. SUM-STD-DOC: Per-method references

The criterion says each method needs a primary reference and its assumptions. The documentation explains how median, mean and sum reduce each sample independently and gives primary references for median polish and DirectLFQ. G1.0 asks for at least one primary reference at software level, and the terminology is explained in line with G1.3. The cited section still gives no primary reference for any of the three column-wise reductions. The report acknowledges this and applies a weaker requirement than the part criterion.

- [Methods and assumptions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L18-L31)
- [References](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L253-L261)
- [Median-polish model and implementation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L325-L401)

## 2. SUM-UNB-LABELS: Grouping inputs

The public signatures have no condition or contrast parameter. Peptide rollup uses peptide identity, protein rollup uses `protein_group`, and the PTM aggregator uses `protein_site`. Ranking reads feature intensities across samples within those groups. The reviewer opened the cited source ranges.

- [Peptide rollup](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L40-L97)
- [Protein rollup](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L206-L290)
- [PTM signature](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L337-L346)
- [PTM grouping and aggregation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L638-L688)
- [Intensity ranking and mask](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L795-L806)

## 3. SUM-PRV-LINK: Membership and contributors

Protein inference records group membership and peptide type. `to_protein` filters for unique peptides and can mask all but the top-ranked peptides in its working data. It appends the new protein modality to the original copy and writes identification counts and scores. The retained `protein_group` join recovers group membership. It does not by itself identify the selected peptides, or which selected peptides supplied a given sample value when some measurements are missing. The cited code supports a link to the parent group, which is weaker than the report's claim about the peptides that produced each value.

- [Group and peptide type](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_infer_protein.py#L135-L142)
- [Shared-peptide filtering and top-N setup](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L229-L273)
- [Protein output](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L316-L333)
- [Protein identification fields](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L602-L626)
- [Rank mask applied to quantification](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L844-L857)

## 4. SUM-STD-TEST: Test evidence in the session

The session shows a read of lines 1–40 of the test file, a grep that printed test definition lines, and broader searches. It never shows a read of lines 60–72, 154–159, 160–180 or 284–313. The pinned source independently contains numerical assertions for the additive and R reference cases, an all-missing matrix, and a protein supported by one peptide. DirectLFQ has corresponding cases elsewhere in the same file. Searches for zero-sized matrices, empty inputs and rollup callers found no zero-length summarisation test. The source supports the reported G5.8a gap, but the missing reads require disputing the verdict.

- [Additive matrix assertions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_summarisation.py#L60-L72)
- [All-missing and R reference assertions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_summarisation.py#L154-L180)
- [Single-peptide assertion](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_summarisation.py#L284-L313)
- [DirectLFQ assertions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_summarisation.py#L315-L393)

## 5. sum or top-N: Aggregation and feature ranking

The YAML evidence shows the configured reduction is passed through to group aggregation, and the cited documentation explicitly names `sum` at all levels. The Markdown table's narrower implementation link opens at `to_protein` and does not show the other two entry points. Their signatures and calls independently verify the same options. The ranking code masks values outside the top N within each feature group before aggregation.

- [Public peptide options](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L40-L48)
- [Public protein options and ranking](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L206-L271)
- [Public PTM options and ranking](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L337-L346)
- [Group aggregation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L661-L688)
- [Top-N mask](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L795-L806)
- [Documented reductions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L18-L22)

## 6. median polish or Tukey's median polish: Median-polish dispatch

The cited implementation accepts the feature-by-sample matrix, selects comparable samples and calls the polishing routine. The registration and group dispatcher connect it to both public peptide rollup paths. The guide describes Tukey's additive model, median sweeps, and the log2 input requirement.

- [Implementation and registration](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L325-L410)
- [Group dispatch](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L661-L688)
- [Median-polish documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L24-L31)

## 7. peptide-level model without summarisation: Peptide model path

The cited signature accepts a modality, and the guide explicitly covers peptide abundance and says the selected modality supplies intensities. The implementation passes that modality to `DeaInputs.from_mudata` and dispatches those inputs to the statistical engine. The default limma path supports the feature label when given the required comparison arguments.

- [DE interface](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L341-L366)
- [Input selection and test dispatch](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L409-L441)
- [Peptide DE documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L3-L9)

## 8. directLFQ rollup: DirectLFQ implementation and feature scope

The cited worker wraps the DirectLFQ per-protein estimator. The matrix registry dispatches `directlfq` per group, and both `to_protein` and `to_ptm` expose it. The guide describes trace alignment and a per-sample median. The existing MaxLFQ row covers classical MaxLFQ, which uses pairwise ratios and least squares. None of the other rows covers the DirectLFQ algorithm.

- [DirectLFQ worker](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L95-L172)
- [Matrix method registry](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L404-L410)
- [Public protein options](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L206-L224)
- [Public PTM options](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L337-L346)
- [Method documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L24-L29)

# Not run

- Runtime behavior and test execution were outside this source-only review.
- The Codex harness version and exact model variant were unavailable in the session metadata.
