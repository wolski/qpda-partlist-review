---
title: "proteobridge — Technical-effect correction: adversary review"
author: "Witold Wolski (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteobridge
  part: technical_effects
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: Codex version unavailable
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: TEC-STD-DOC
      outcome: "confirmed"
      reason: "The documented workflows offer no technical-effect method requiring a primary reference and assumptions. See 1."
    - criterion: TEC-UNB-BIOLOGY
      outcome: "confirmed"
      reason: "The blocking references describe downstream metadata use, and the reviewed workflows do not fit a correction or inference model. See 2."
    - criterion: TEC-PRV-RAW
      outcome: "confirmed"
      reason: "The documented conversion and annotation paths produce no technical-effect-corrected matrix to pair with the input. See 3."
    - criterion: TEC-STD-TEST
      outcome: "confirmed"
      reason: "The test and source evidence shows no technical-effect correction method to test against a known effect. See 4."
  feature_checks: []
  not_run:
    - "Component code, builds, examples, and tests were not run under the skill’s read-only rule."
    - "The Codex harness version and exact model identifier were unavailable in the session metadata exposed to this review."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: proteobridge
> Part: technical_effects
> Components, each to be cloned at the given version:
> - apb2: https://github.com/anndata-omics-bridge/apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17
> - apb-fasta: https://github.com/anndata-omics-bridge/apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca
> - apb-catalog: https://github.com/anndata-omics-bridge/apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned and verified at detached HEADs:
  - apb2 at `5d66eaa34d14fdcaf41c24f6d0b52debf821dd17`
  - apb-fasta at `2581d05ed7ca405c5a1bdfb0ea76614c36b63fca`
  - apb-catalog at `3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc`
- Session read:
  - The reviewer opened the qpda-review skill, part list, report template, relevant ranges of the general standards, all three READMEs, and apb2’s `docs/index.md`, `docs/conversion.md`, and `docs/cli.md`. Search output also exposed passages from the API and converter architecture docs.
  - The reviewer used `pwd`, `ls`, `env`, `find`, `grep`, `xargs`, `head`, `nl`, and `sed` for inventory and inspection. Numbered excerpts covered the cited ranges, the apb2 parsed-result and annotation models, the annotation test, and the catalog CSV. Searches also returned excerpts from the CLI, storage readers, and serialization tests. The report lists `rg`, but the session shows `grep` and no `rg` invocation.
  - Three Git command chains initialized, fetched, checked out, and printed the requested HEADs. A final `git status --porcelain` check showed clean checkouts. The reviewer queried the pi version and date, wrote and reread the report, and checked its YAML with Ruby after Python could not import PyYAML.
- Prompt check: “passed: the session's first user message equals the rendered prompt”

# Headline

All four verdicts were confirmed and none were disputed. There were zero false feature claims across zero found or new features. Each repository contains an agent-directed `AGENTS.md`, which was treated as repository data, and the review session shows no installation or execution of the components.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TEC-STD-DOC | not claimed | confirmed | The documented workflows offer no technical-effect method requiring a primary reference and assumptions. See 1. |
| TEC-UNB-BIOLOGY | not claimed | confirmed | The blocking references describe downstream metadata use, and the reviewed workflows do not fit a correction or inference model. See 2. |
| TEC-PRV-RAW | not claimed | confirmed | The documented conversion and annotation paths produce no technical-effect-corrected matrix to pair with the input. See 3. |
| TEC-STD-TEST | not claimed | confirmed | The test and source evidence shows no technical-effect correction method to test against a known effect. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |

# Details

## 1. TEC-STD-DOC: documented scope

G1.0 calls for a primary literature reference and G1.3 for unambiguous statistical terminology. The reviewer opened all three cited ranges. The apb2 README delegates normalization and statistics to other packages, the CLI reference lists conversion, reformatting and sample annotation, and the CLI source registers those commands. The index passage accurately lists operations separate from conversion. The apb-fasta README describes verification and annotation, and apb-catalog documents field lookup. Searches for correction, drift and model terminology across the three components found no documented technical-effect method with references or assumptions to assess.

- [apb2 README, scope of conversion](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L69)
- [apb2 CLI reference](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/cli.md#L3-L9)
- [apb2 documentation index](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/index.md#L181-L182)
- [apb-fasta operations](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/README.md#L6-L16)

## 2. TEC-UNB-BIOLOGY: blocking metadata

The reviewer opened both cited ranges and the catalog rows for `subject` and `BioReplicate`. Those rows describe fields recognized by prolfquapp, consistent with the catalog README’s field-lookup scope. The apb2 index describes post-conversion operations. No correction or model fit was found on the documented paths, so neither protection of biological differences nor correction-related degrees of freedom applies.

- [apb-catalog field lookup](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/README.md#L6)
- [apb-catalog downstream blocking metadata](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/src/apb_catalog/data/catalog.csv#L406-L407)
- [apb2 documentation index](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/index.md#L181-L182)

## 3. TEC-PRV-RAW: converted measurements

The session shows the reviewer opened README lines 69 and 120. Both describe conversion, and the conversion guide separately confirms that the documented MaxQuant observation alignment retains measurement values and order. Imported vendor values and attached sample metadata provide no evidence that a reviewed component generates a correction and must retain its original alongside it.

- [apb2 README, processing scope](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L69)
- [apb2 README, conversion options and scope](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L120)
- [apb2 conversion guide, observation alignment](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/conversion.md#L144)

## 4. TEC-STD-TEST: known-effect tests

G5.4 concerns correctness on fixed data and G5.6 concerns recovery of known properties. The reviewer opened both cited ranges. Searches of source, docs, and tests found no documented correction whose expected output could be tested. The annotation test with a `batch` column checks whether reannotation leaves earlier metadata untouched. The report’s list of `batch` occurrences is incomplete. Its own search also surfaced storage batching, and the pinned Parquet reader uses that term for chunks of rows. These occurrences leave the criterion verdict supported.

- [apb2 CLI reference](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/cli.md#L3-L9)
- [apb2 README, processing scope](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L69)
- [apb2 reannotation test](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/annotation/test_annotation.py#L616-L630)
- [apb2 Parquet reader, row batching](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/parquet_reader.py#L232-L243)

# Not run

- Component code, builds, examples, and tests were not run under the skill’s read-only rule.
- The Codex harness version and exact model identifier were unavailable in the session metadata exposed to this review.
