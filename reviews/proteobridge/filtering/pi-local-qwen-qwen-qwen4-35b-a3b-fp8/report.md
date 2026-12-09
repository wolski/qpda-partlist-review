---
title: "proteobridge — filtering: AI-assisted part review"
author: "qpda unattended run, no human author named (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: proteobridge
  part: filtering
  components:
    - name: apb2
      repository: https://github.com/anndata-omics-bridge/apb2
      version: 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17
      commit: 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17
    - name: apb-fasta
      repository: https://github.com/anndata-omics-bridge/apb-fasta
      version: 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca
      commit: 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca
    - name: apb-catalog
      repository: https://github.com/anndata-omics-bridge/apb-catalog
      version: 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
      commit: 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: FLT-STD-DOC
      verdict: "not claimed"
      reason: "The tool family offers no filter in this part to document; it claims convert/reformat/annotate, FASTA verification/annotation, and field lookup only. See 1."
    - criterion: FLT-UNB-LABELS
      verdict: "not claimed"
      reason: "No filter exists that could use group labels; the only removal-adjacent operations (an annotation allowlist and vendor-format joins) are not filters of this part and use no group labels. See 2."
    - criterion: FLT-PRV-RECORD
      verdict: "not claimed"
      reason: "No filter removes precursors, peptides, proteins or samples by a rule, so there are no removals to record. See 3."
    - criterion: FLT-STD-TEST
      verdict: "not claimed"
      reason: "No filter exists to be tested against known results or edge cases; the nearest tested behaviours are parser join steps and annotation subsetting, not filters. See 4."
  features:
    - label: "filter by q-value or score"
      status: "not found"
    - label: "filter by number of peptides per protein"
      status: "not found"
    - label: "filter by detection count across all samples"
      status: "not found"
    - label: "filter by detection count per group"
      status: "not found"
  new_features: []
  defects: []
  not_run:
    - "Runtime behaviour was not checked anywhere: the tool and its dependencies were never installed or executed, per the skill's read-only ground rule; all evidence is source-traced."
    - "Referenced sibling packages (apb-export, apb-aggregate, apb-proteobench, apb-studio, prolfquapp, ProteoBench) were not cloned or inspected; they are outside the pinned components, and apb-catalog's docs name apb-aggregate as the package owning 'the proteotypic filter'."
    - "The ~20 packaged vendor rule JSON documents were searched (filter, threshold, selection, condition, rank_rows, missing_values) but not read line by line; every hit was a parse-role construct, not a row-removal rule."
    - "The rendered documentation sites (anndata-omics-bridge.github.io, fgcz-ms.uzh.ch viewers) were not consulted; only documentation present in the repositories at the pinned commits counts."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteobridge
> Part: filtering
> Components, each to be cloned at the given version:
> - apb2: https://github.com/anndata-omics-bridge/apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17
> - apb-fasta: https://github.com/anndata-omics-bridge/apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca
> - apb-catalog: https://github.com/anndata-omics-bridge/apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from https://github.com/wolski/qpda-partlist-review at 7341e1d8a615b5ce498bbdbc6b1340d7739532ad.

# Method

- Components cloned: apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17, apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca, apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc. Each `git rev-parse HEAD` matched the version given in the prompt.
- Commands run, verbatim, with their exit status:
  - `git init -q src/apb2` (0), `git init -q src/apb-fasta` (0), `git init -q src/apb-catalog` (0)
  - `git -C src/apb2 fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb2 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17` (0), and the equivalent fetch for apb-fasta (0) and apb-catalog (0)
  - `git -C src/apb2 checkout -q --detach FETCH_HEAD` (0), and the equivalent checkout for apb-fasta (0) and apb-catalog (0)
  - `git -C src/apb2 rev-parse HEAD` (0), `git -C src/apb-fasta rev-parse HEAD` (0), `git -C src/apb-catalog rev-parse HEAD` (0)
  - Read-only inspection only (`ls`, `find`, `head`, `rg`, `grep`, `nl`, `sed -n`), one command per call, all exit 0. The search terms used across all three components were: filter, qvalue/q_value/q-value, score, FDR/threshold, peptide count / n_peptides / peptide_count, detection count / occurrence / min_valid / valid_values, decoy, drop, remove, exclude, subset, condition, rank_rows, missing_values.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

proteobridge is a rules-driven vendor-table converter (apb2), a FASTA verification/annotation layer (apb-fasta), and a reviewed-meaning field catalog (apb-catalog); its own documentation scopes it to conversion, annotation and field lookup, and states that analysis operations stay with downstream packages. It offers no filtering of precursors, peptides, proteins or samples by score, q-value, peptide count or detection count, so all four feature rows are "not found" and all four criteria are "not claimed". The only removal-adjacent behaviours found — an annotation-match sample allowlist in `apb2 annotate`, and automatic row selection inside vendor-format join steps — are documented as annotation and parser-fidelity operations, not as filters (see Details 5).

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| FLT-STD-DOC | not claimed | No filter exists in any component to document. See 1. |
| FLT-UNB-LABELS | not claimed | No filter exists that could use group labels; the removal-adjacent operations found are not filters of this part. See 2. |
| FLT-PRV-RECORD | not claimed | No filter removes values, features or samples, so there is nothing to record. See 3. |
| FLT-STD-TEST | not claimed | No filter exists to test against known results or edge cases. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| filter by q-value or score | not found | |
| filter by number of peptides per protein | not found | |
| filter by detection count across all samples | not found | |
| filter by detection count per group | not found | |

New features (no row yet):

none. The removal-adjacent behaviours considered and rejected as members of this part are listed in Details 5; none is a documented filtering feature the tool offers.

# Details

## 1. FLT-STD-DOC: no filter to document

The part requires each filter to be documented with its rule and, where it implements a published method, a primary reference. Before judging documentation, I established whether the tool offers any filter at all, and it does not. apb2 exposes exactly three commands — `convert`, `reformat`, `annotate` — and its documentation diagrams exactly three workflows (convert, reformat, annotate); the CLI reference table and the API's `__all__` list contain no filter entry point. apb-fasta exposes three commands (`verify-peptides`, `merge-annotations`, `run`), all of which write annotation columns onto the result; its result-layout documentation states that every operation returns a replacement result and none removes features. apb-catalog is a field-lookup catalog ("finds APB result fields by reviewed meaning") and offers no data filtering.

The tool's own scope statements confirm the absence is deliberate: apb2 "only converts, so normalization, aggregation and statistics stay with the packages above", and conversion "does not perform sample annotation, FASTA annotation, protein inference, or ProteoBench scoring". The changelog even records the absence of q-value filtering explicitly where it could have applied: for MetaMorpheus match-between-runs peaks, "real match-between-runs peaks are not filtered by q-value, since the threshold is a MetaMorpheus setting the table does not carry". Because the tool claims no filtering in this part, there is no filter rule and no method documentation to assess, and the criterion is "not claimed" rather than met or unmet.

- [apb2 CLI: three commands](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/cli.md#L3-L9)
- [apb2 docs: the three workflows](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/index.md#L40-L54)
- [apb2 docs: conversion performs no analysis operations](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/index.md#L181-L182)
- [apb2 README: only converts; analysis stays downstream](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L69)
- [apb2 public API surface (no filter entry point)](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/api.py#L57-L86)
- [apb-fasta CLI: three commands, one per operation](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/docs/cli.md#L7)
- [apb-fasta results: operations return replacements, none removes features](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/docs/results.md#L3)
- [apb-catalog README: field lookup by reviewed meaning](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/README.md#L6)
- [apb2 CHANGES: MBR peaks not filtered by q-value](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/CHANGES.md#L277)

## 2. FLT-UNB-LABELS: no filter, so no group-label use

This criterion traces whether group labels (condition, group, contrast factor) enter a filter before testing. No filter exists in any of the three components, so the criterion has nothing to judge and is "not claimed". For completeness I traced the two removal-adjacent operations to confirm neither uses group labels. `apb2 annotate --unmatched drop` retains observations matched to any annotation row or to a true Boolean annotation field (`SelectAnnotatedObservations`, `MatchedAnnotationSelection`, `BooleanAnnotationSelection` in `policies.py`); its inputs are the annotation table's membership, not experimental group labels. The vendor-format join steps (for example MetaMorpheus/FlashLFQ) select rows on vendor columns (`Full Sequences Mapped`, `Random RT`) during parsing. Neither operation is documented as a filter of this part (see Details 5).

- [apb2 policies: observation selection for annotation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/annotation/application/policies.py#L150-L164)
- [apb2 sample-annotation guide: annotation membership as an allowlist](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/sample_annotation.md#L23-L28)
- [apb2 MetaMorpheus join: selection on vendor columns only](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/joins/metamorpheus.py#L21-L29)

## 3. FLT-PRV-RECORD: no filter, so no removals to record

The criterion requires every removed value, feature or sample to be recorded with the rule that removed it and to be recoverable. No filter removes anything in this part, so the criterion is "not claimed". The closest behaviours do not satisfy this shape and are not filters: the annotation allowlist drops unmatched observations as a side effect of annotation and keeps per-level coverage diagnostics (matched/unmatched counts and examples) rather than a removal record with a rule, and the vendor-format join steps remove rows that the parser would otherwise misread (for example ambiguous `SEQA|SEQB` peaks) as part of conversion fidelity; the MetaMorpheus join keeps decoys and only marks them.

- [apb2 sample-annotation guide: what dropping does to the result](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/sample_annotation.md#L53-L54)
- [apb2 policies: selection applied consistently across obs, layers, obsm, obsp](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/annotation/application/policies.py#L150-L164)
- [apb2 MetaMorpheus join: keeps decoys, marks them](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/joins/metamorpheus.py#L21-L29)

## 4. FLT-STD-TEST: no filter to test

The criterion requires filters to be tested against known results and edge cases such as empty input or all-missing rows. No filter exists, so the criterion is "not claimed". The tests I found for the removal-adjacent behaviours belong to the parser and annotation features: `test_metamorpheus_drops_ambiguous_and_random_rt_peaks` checks the join step's row selection on a fixed fixture (including that a decoy row is kept), and `test_drop_and_boolean_selection_subsets_every_observation_aligned_value` checks the annotation allowlist's subsetting. These demonstrate that those operations behave as documented; they are not tests of filtering features of this part.

- [apb2 tests: the MetaMorpheus join row selection, decoys kept](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_joins.py#L149-L167)
- [apb2 tests: annotation drop subsetting](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/annotation/test_annotation.py#L228)

## 5. Where I looked, and the removal-adjacent behaviours I set aside

I searched all three repositories' documentation (README, `docs/`, `CHANGES.md`) and source for the part's concepts: q-value/score thresholds, peptide counts per protein, detection counts (overall and per group), and any user-facing filter, subset, drop or remove entry point. Findings by feature row:

- **filter by q-value or score — not found.** q-values, PEPs and scores are parsed and stored as layers or var columns (apb-catalog even exposes a `confidence` set with `q_value`/`pep` keys for downstream tools to read), but nothing in apb2, apb-fasta or apb-catalog applies a threshold to remove identifications. The changelog's statement that MBR peaks "are not filtered by q-value" is the only place the concept appears, and it describes the absence.
- **filter by number of peptides per protein — not found.** apb2 "never derives one level from another", so it does not count peptides per protein at all; apb-fasta writes per-feature verification columns (for example `reported_leading_tryptic_peptides`) but removes nothing.
- **filter by detection count across all samples / per group — not found.** No entry point computes a detection/valid-value count or keeps features by it. The parser's `missing_values` rule semantics reclassify values as missing (for example `"<=0"` on abundance layers); that is missing-value handling within a conversion, not removal of features, and no group-aware detection count exists anywhere.

Two documented behaviours remove data but are not filters of this part, and I record them here so the maintainers can see they were considered:

1. `apb2 annotate --unmatched drop [--include COLUMN]` uses annotation membership as an explicit sample allowlist and subsets observations consistently across the result. It is documented under "Annotate samples" as an annotation-coverage operation (the docs do call the guide's content "matching, strictness, filtering, and diagnostics", but the operation's rule is annotation membership, its purpose is metadata attachment, and it has no score/detection semantics). It is implemented by `SelectAnnotatedObservations` in `policies.py`.
2. Vendor-format join/preparation steps drop rows the parser would otherwise misread: MetaMorpheus/FlashLFQ keeps only peaks mapped to one peptidoform and not random-RT (`joins/metamorpheus.py`), and analogous steps exist for WOMBAT and MSAngel. These are automatic, vendor-specific, not user-selectable, and documented as conversion fidelity rather than filtering. Note also that `CHANGES.md` line 277 originally described the MetaMorpheus preparation as dropping decoy peaks, while a later entry (line 253) records the change to keeping and marking them; the code at this commit keeps them, matching the later entry, so no documentation/code contradiction stands.

Neither is offered as a user-facing filtering feature, so no `new_features` row is proposed.

- [apb2 docs: the sample-annotation guide covers "filtering" of observations by annotation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/index.md#L93)
- [apb2 docs: allowlist drop example](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/sample_annotation.md#L23-L28)
- [apb2 README: never derives one level from another; only converts](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L69)
- [apb-fasta results: verification columns, no removal](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/docs/results.md#L3)
- [apb2 CHANGES: later entry, MetaMorpheus preparation keeps decoy peptides](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/CHANGES.md#L253)

# Defects noticed

none. (The one candidate — `CHANGES.md` line 277 describing decoy-peak dropping versus code that keeps and marks decoys — resolves as changelog history: a later entry at line 253 documents the change to keeping them, and the code at this commit matches the later entry. The repositories' `AGENTS.md`/`CLAUDE.md` files contain instructions addressed to coding agents about development commands; none was followed, and no text addressed to reviewers was found.)

# Not run

- Runtime behaviour was not checked anywhere: the tool and its dependencies were never installed or executed, per the skill's read-only ground rule; all evidence is source-traced.
- Referenced sibling packages (apb-export, apb-aggregate, apb-proteobench, apb-studio, prolfquapp, ProteoBench) were not cloned or inspected; they are outside the pinned components, and apb-catalog's docs name apb-aggregate as the package owning "the proteotypic filter".
- The packaged vendor rule JSON documents were searched but not read line by line; every hit for filter/threshold/selection semantics was a parse-role construct (`rank_rows`, `missing_values`, column roles), not a row-removal rule.
- The rendered documentation sites and online viewers were not consulted; only documentation present in the repositories at the pinned commits was considered.