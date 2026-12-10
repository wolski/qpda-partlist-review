---
title: "proteobridge — Differential expression: adversary review"
author: "Codex (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteobridge
  part: differential_expression
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: Codex (version unavailable)
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: DEA-STD-SPEC
      outcome: "confirmed"
      reason: "APB2 documents input readers for downstream analysis and exposes no differential-expression model. See 1."
    - criterion: DEA-STD-OUTPUT
      outcome: "confirmed"
      reason: "The documented outputs are converted quantification tables and field lookups with no fitted differential-expression results. See 2."
    - criterion: DEA-UNB-MULTIPLE
      outcome: "disputed"
      reason: "The cited range labeled as all three APB2 workflows omits annotation. See 3."
    - criterion: DEA-PRV-INPUT
      outcome: "confirmed"
      reason: "The cited line records compiler provenance and the documented workflows produce no differential-expression result to trace. See 4."
    - criterion: DEA-STD-TEST
      outcome: "confirmed"
      reason: "The documented operations and test inventory reveal no differential-expression model to validate. See 5."
    - criterion: DEA-UNC-REPORT
      outcome: "disputed"
      reason: "The sole cited range lists four conversion exclusions and says nothing about differential-expression uncertainty. See 6."
  feature_checks: []
  not_run:
    - "The tool, dependencies, tests, scripts, examples, and builds were not installed or run under the source-only skill."
    - "Hosted services, downstream tools, and external plugins were outside the pinned components and were not inspected."
    - "The Codex harness version and exact model deployment ID were unavailable in the supplied metadata. The header records the harness and model family."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: proteobridge
> Part: differential_expression
> Components, each to be cloned at the given version:
> - apb2: https://github.com/anndata-omics-bridge/apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17
> - apb-fasta: https://github.com/anndata-omics-bridge/apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca
> - apb-catalog: https://github.com/anndata-omics-bridge/apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: apb2 at `5d66eaa34d14fdcaf41c24f6d0b52debf821dd17`, apb-fasta at `2581d05ed7ca405c5a1bdfb0ea76614c36b63fca`, apb-catalog at `3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc`. Each detached HEAD matched its requested SHA.
- Session read: all 66 JSONL records. The reviewer opened the review skill, part list, and report template, and the session contains no reads of the standards files.
  - The reviewer initialized, fetched, checked out, and ran `git rev-parse HEAD` for each component, then used `ls` and `find` to inventory repository, source, and test paths.
  - The reviewer used `rg`, with `head` and sometimes `grep`, to search for differential expression, statistical terms and imports, downstream-tool references, and test names or contents. The keyword searches used pipelines. The recorded empty results do not establish the standalone `rg` exit 1 values listed in the report. The combined `fold|coefficient|log2` search covered apb-fasta and apb-catalog source only, while the report described it as covering all three source trees.
  - The reviewer opened `src/apb2/docs/index.md` with the read tool, then displayed selected numbered ranges and retrieved line 119 with `rg -n`. The reviewer displayed numbered excerpts of `src/apb2/README.md`, `src/apb-fasta/README.md`, and `src/apb-catalog/README.md`, and the start of `src/apb2/src/apb2/annotation/prolfquapp.py`. All cited ranges appeared in session output. Test inspection consisted of directory listings and keyword searches, with no direct reads of individual test files.
  - The reviewer used `env`, `date`, and a `grep` of pi's package metadata for attribution, wrote and edited `report.md`, and read back its front matter. A Python command intended to parse that front matter failed because PyYAML was missing. The session shows no tool installation, test execution, or execution of reviewed source.
- Prompt check: `passed: the session's first user message equals the rendered prompt`

# Headline

Four verdicts were confirmed and two were disputed because their citations did not show the claimed evidence. There were zero false feature claims and no found or new features to check. All three repositories contain `AGENTS.md` instructions directing agents to read user-local Claude settings and follow their reply style, which this review treated as repository data.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| DEA-STD-SPEC | not claimed | confirmed | APB2 documents input readers for downstream analysis and exposes no differential-expression model. See 1. |
| DEA-STD-OUTPUT | not claimed | confirmed | The documented outputs are converted quantification tables and field lookups with no fitted differential-expression results. See 2. |
| DEA-UNB-MULTIPLE | not claimed | disputed | The cited range labeled as all three APB2 workflows omits annotation. See 3. |
| DEA-PRV-INPUT | not claimed | confirmed | The cited line records compiler provenance and the documented workflows produce no differential-expression result to trace. See 4. |
| DEA-STD-TEST | not claimed | confirmed | The documented operations and test inventory reveal no differential-expression model to validate. See 5. |
| DEA-UNC-REPORT | not claimed | disputed | The sole cited range lists four conversion exclusions and says nothing about differential-expression uncertainty. See 6. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |

# Details

## 1. DEA-STD-SPEC: downstream model specification

The reviewer opened all three cited ranges. The index describes migrating vendor input readers for downstream analysis, and the README explains the common parser and its downstream consumers. The index's conversion-scope note lists four specific exclusions. The README explicitly assigns statistics to downstream packages, and the pinned conversion path compiles rules, parses, groups, and writes results. RE1.0, RE1.4, and RE4.4 concern a fitted model's specification and assumptions, which these workflows do not offer.

- [Downstream reader motivation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/index.md#L26-L31)
- [Conversion scope note](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/index.md#L181-L182)
- [Common parser and its consumers](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L53-L57)
- [Downstream statistical analysis](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L65-L69)
- [Conversion implementation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/cli/conversion.py#L188-L214)

## 2. DEA-STD-OUTPUT: converted quantification outputs

Both cited ranges were displayed in the session. The APB2 format table documents persisted quantification data, and the catalog README describes looking up existing fields such as `Q_Value`. The conversion implementation counts observations and variables per level for its summary. RE4.2, RE4.3, and RE4.5 concern fitted coefficients, confidence intervals, and observations submitted to a model. The report's assertion that its search found only catalog vocabulary is too broad. Session hits also include APB2 source, and identification FDR is represented in vendor search parameters.

- [Field lookup by reviewed meaning](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/README.md#L6)
- [Result formats](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/index.md#L174-L182)
- [Output writing and level counts](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/cli/conversion.py#L212-L232)

## 3. DEA-UNB-MULTIPLE: truncated workflow citation

The reviewer opened both cited ranges. The FASTA README supports its three operations. The APB2 range at lines 40–49 shows conversion and reformatting, and the claimed third workflow starts at line 51. The full workflow block and annotation implementation support the underlying absence of differential-expression testing. The annotation entry point attaches sample data and writes the result, with no contrast tests or multiplicity adjustment.

- [FASTA operations](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/README.md#L10-L16)
- [Range cited in the report](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/index.md#L40-L49)
- [Complete workflow block](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/index.md#L40-L54)
- [Annotation workflow implementation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/cli/annotation.py#L30-L51)

## 4. DEA-PRV-INPUT: compiler provenance

The full-file read and the numbered search both showed line 119. It describes typed vendor parameters and software detection retained on the compiler. The documented API calls compiled parsing and writes the parsed result. These trace the conversion inputs and workflow. No differential-expression result, contrast, or model appears along that path.

- [Compiler provenance](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/index.md#L119)
- [Documented compile, parse, and write workflow](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/index.md#L121-L139)

## 5. DEA-STD-TEST: model validation outside the part offered

The reviewer displayed both cited README ranges. The FASTA API implements sequence verification, protein annotation, and sequence-derived peptide properties. The catalog API offers semantic lookup and coverage. APB2 exposes conversion, reformatting, and sample annotation. The session's test directory inventory and my independent search of Python tests found no differential-expression model tests. RE7.0, RE7.1, and G5.6 address exact relationships and parameter recovery for a model offered by the tool.

- [FASTA operation scope](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/README.md#L10-L16)
- [Catalog scope](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/README.md#L6)
- [FASTA verification and annotation entry points](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/src/apb_fasta/api.py#L81-L141)
- [Catalog public API](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/src/apb_catalog/api.py#L20-L30)
- [APB2 workflows](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/index.md#L40-L54)

## 6. DEA-UNC-REPORT: citation does not address uncertainty

The reviewer opened lines 181–182. The two lines name sample annotation, FASTA annotation, protein inference, and ProteoBench scoring as operations outside conversion. They do not establish the report's claim about standard errors, degrees of freedom, or confidence intervals. The README's explicit placement of statistics downstream and the catalog's example of looking up vendor confidence fields support the narrower conclusion that the documented workflows offer no differential-expression uncertainty estimates.

- [Only range cited in the report](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/index.md#L181-L182)
- [Statistics handled by downstream packages](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L65-L69)
- [Confidence field lookup](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/README.md#L33-L44)

# Not run

- The tool, dependencies, tests, scripts, examples, and builds were not installed or run under the source-only skill.
- Hosted services, downstream tools, and external plugins were outside the pinned components and were not inspected.
- The Codex harness version and exact model deployment ID were unavailable in the supplied metadata. The header records the harness and model family.
