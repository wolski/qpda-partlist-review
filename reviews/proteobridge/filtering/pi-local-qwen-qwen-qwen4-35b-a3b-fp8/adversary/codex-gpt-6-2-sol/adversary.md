---
title: "proteobridge — Filtering: adversary review"
author: "qpda unattended run, no human author named (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteobridge
  part: filtering
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: Codex version unavailable
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: FLT-STD-DOC
      outcome: "disputed"
      reason: "The CLI and guide document a sample filter by annotation membership and an optional Boolean field. See 1."
    - criterion: FLT-UNB-LABELS
      outcome: "disputed"
      reason: "The sample filter is in scope and accepts a caller-selected Boolean annotation field. See 2."
    - criterion: FLT-PRV-RECORD
      outcome: "disputed"
      reason: "The sample filter removes observation data and records coverage diagnostics without a complete recovery record. See 3."
    - criterion: FLT-STD-TEST
      outcome: "disputed"
      reason: "Sample-filter tests exist, and the reviewer saw the cited test declaration without its assertions. See 4."
  feature_checks: []
  not_run:
    - "Runtime behavior, including execution of tests, scripts, examples, and builds, was outside this source-only review."
    - "Sibling packages and rendered documentation sites were outside the pinned checkouts."
    - "Packaged vendor rule documents were searched selectively. A line-by-line audit of every vendor rule was not performed."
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

# Method

- Components cloned: apb2 at `5d66eaa34d14fdcaf41c24f6d0b52debf821dd17`, apb-fasta at `2581d05ed7ca405c5a1bdfb0ea76614c36b63fca`, and apb-catalog at `3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc`. Each checkout's HEAD matched its pin. Checked the linked source ranges against the Filtering part and general standards G1.0, G1.3, G5.4, G5.8a, and G5.8c.
- Session read: The recorded commands include `git init`, shallow `fetch`, detached `checkout`, `rev-parse`, `remote -v`, and `status --porcelain`. The reviewer used `pwd`, `ls`, `find`, `head`, `rg`, `grep`, `sed`, `nl`, and shell pipelines and command chains. Direct reads covered the original skill, part list, report template, general and EDA standards, apb2's `docs/{cli,index,sample_annotation}.md`, `src/apb2/api.py`, `src/apb2/annotation/application/policies.py`, `src/apb2/parserV2/joins/metamorpheus.py`, `src/apb2/parserV2/parse_quant/uninformative.py`, and part of `tests/parserV2/test_joins.py`. They also covered apb-fasta's `docs/{cli,results}.md` and `src/apb_fasta/api.py`, and part of apb-catalog's `docs/api.md`. Shell output exposed all three READMEs, selected apb2 changelog and rule lines, apb2 agent-file excerpts, and grep hits from the annotation test. The reviewer queried environment metadata, date, and `pi --version`, wrote `report.md`, and checked it with Python, Ruby, and a link-list pipeline using `grep`, `sort`, and `uniq`. The report's one-command-per-call and inspection-only account omits the compound calls and metadata and validation commands. Three YAML validation attempts failed before the final Ruby parse succeeded. The session shows no tool or dependency installation and no execution of the reviewed packages or their tests.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

Zero verdicts confirmed and four disputed because apb2 documents and implements sample removal before analysis through its annotation command. There were zero false feature claims among the report's found and new entries, since it supplied none. All three repositories contain coding-agent instructions in `AGENTS.md`, with `CLAUDE.md` files also present, and the review treated those files as evidence only.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| FLT-STD-DOC | not claimed | disputed | The CLI and guide document a sample filter by annotation membership and an optional Boolean field. See 1. |
| FLT-UNB-LABELS | not claimed | disputed | The sample filter is in scope and accepts a caller-selected Boolean annotation field. See 2. |
| FLT-PRV-RECORD | not claimed | disputed | The sample filter removes observation data and records coverage diagnostics without a complete recovery record. See 3. |
| FLT-STD-TEST | not claimed | disputed | Sample-filter tests exist, and the reviewer saw the cited test declaration without its assertions. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |

# Details

## 1. FLT-STD-DOC: Sample removal has a documented rule

The Filtering scope explicitly includes removing samples by other rules before analysis. The guide shows how to write a selected result using annotation membership as an allowlist and how to further restrict it using a Boolean field. The index calls this filtering, and the CLI help describes the Boolean option as a filter. The CLI's three-command inventory and the public API list cannot establish absence because the filter is an option of `annotate` and the exported `AnnotationCompiler` implements it. This is an in-scope sample filter outside the four named feature rows. The report's FASTA result citation at line 3 establishes deep replacement and input immutability. That line makes no statement about feature counts. The catalog lookup and MetaMorpheus q-value citations describe narrower capabilities and do not address annotation-based sample removal.

- [Sample allowlist and Boolean option](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/sample_annotation.md#L23-L35)
- [Documentation index calls the operation filtering](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/index.md#L83-L95)
- [CLI annotation options](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/cli.md#L50-L62)
- [Public API exports AnnotationCompiler](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/api.py#L57-L86)
- [FASTA result replacement semantics](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/docs/results.md#L1-L7)

## 2. FLT-UNB-LABELS: The filter consumes annotation membership and a Boolean mask

By default, drop mode uses membership in the matched annotation table. The compiler optionally intersects that mask with a user-named Boolean annotation column. The implementation has no automatic condition or contrast lookup. A caller can still supply a Boolean field encoding group membership, so the report's categorical dismissal of group labels is too broad. The cited policy wrapper delegates selection at lines 150–164. The actual inputs are visible in the selection classes and compiler. The MetaMorpheus join predicates concern vendor columns and do not determine the behavior of the sample filter.

- [Compiler builds the membership and Boolean selection](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/annotation/compiler.py#L122-L132)
- [Selection classes read the matching mask and configured Boolean column](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/annotation/application/policies.py#L58-L110)
- [MetaMorpheus vendor predicates](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/joins/metamorpheus.py#L21-L29)

## 3. FLT-PRV-RECORD: The filtered output carries coverage diagnostics

The sample guide explicitly documents subsetting. The cited policy wrapper computes selection masks and delegates. The actual subsetting is at lines 256–274, where the code retains selected observations, layer columns, and aligned metadata and pairwise data. The report is built from match coverage, corrections, and column names. Serialization preserves counts and examples, with no per-sample record of removals by the optional Boolean field or copy of the removed measurements. The source result and annotation file remain separate inputs. Their availability does not satisfy the requirement for every removal to be recorded with its rule and recoverable.

- [Documented effects on observation-aligned data](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/sample_annotation.md#L43-L54)
- [Application constructs the coverage report](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/annotation/application/policies.py#L209-L240)
- [Subsetting implementation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/annotation/application/policies.py#L256-L274)
- [Serialized report fields](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/annotation/application/policies.py#L331-L355)

## 4. FLT-STD-TEST: The pinned tests assert sample subsetting

The MetaMorpheus fixture asserts the two retained sequences, their intensities, and retention of a decoy, and the reviewer opened that test body. For sample filtering, the only returned excerpt of the cited test contains grep matches at lines 228 and 235. Thus the reviewer saw the linked declaration and a setup line, but never opened the cited test body or saw its assertions. The citation at line 228 alone cannot support the report's claim about tested behavior. The pinned body verifies retention of runs A and C, remapping of intensity columns, and subsetting of aligned tables. The following test also verifies rejection of a null Boolean for a matched observation. These tests make the criterion applicable, with full edge-case coverage a separate question.

- [MetaMorpheus fixture and assertions](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_joins.py#L149-L167)
- [Sample filter fixture and assertions](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/annotation/test_annotation.py#L228-L246)
- [Null Boolean annotation edge case](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/annotation/test_annotation.py#L249-L253)

# Not run

- Runtime behavior, including execution of tests, scripts, examples, and builds, was outside this source-only review.
- Sibling packages and rendered documentation sites were outside the pinned checkouts.
- Packaged vendor rule documents were searched selectively. A line-by-line audit of every vendor rule was not performed.
