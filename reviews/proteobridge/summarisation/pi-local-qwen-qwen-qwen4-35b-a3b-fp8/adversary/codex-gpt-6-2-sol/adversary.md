---
title: "proteobridge — Summarisation: adversary review"
author: "Codex (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteobridge
  part: summarisation
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: Codex version unavailable
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: SUM-STD-DOC
      outcome: "confirmed"
      reason: "The documented entry points provide conversion, sequence annotation, and field lookup. See 1."
    - criterion: SUM-UNB-LABELS
      outcome: "confirmed"
      reason: "The documented workflows have no precursor-to-protein intensity roll-up that could use condition labels. See 2."
    - criterion: SUM-PRV-LINK
      outcome: "disputed"
      reason: "The cited PG.TopN line shows header detection only, leaving the claimed protein-layer mapping unsupported by that citation. See 3."
    - criterion: SUM-STD-TEST
      outcome: "disputed"
      reason: "The cited range contains a module docstring, and the session shows no test source read supporting the report’s test claim. See 4."
  feature_checks: []
  not_run:
    - "Runtime behavior was not checked. The tool, dependencies, tests, examples, and builds were not installed or executed."
    - "Downstream packages outside the three pinned components and a complete inventory of packaged vendor rules were not checked."
    - "The exact Codex harness version and model identifier were unavailable in the session context."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: proteobridge
> Part: summarisation
> Components, each to be cloned at the given version:
> - apb2: https://github.com/anndata-omics-bridge/apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17
> - apb-fasta: https://github.com/anndata-omics-bridge/apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca
> - apb-catalog: https://github.com/anndata-omics-bridge/apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17, apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca, apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc. All three detached HEADs matched the requested commits.
- Session read: The reviewer opened the review skill, part list, and report template. The three Git checkout commands returned the requested SHAs. The reviewer ran path listings and grep or ripgrep searches over the component sources, docs, READMEs, and changelogs. Direct reads covered apb2’s README, `duplicates.py`, and excerpts of `docs/index.md`, `docs/metadata_specification.md`, and `docs/rule-based.md`; apb-fasta’s README, `docs/index.md`, and `protein_groups.py`; and apb-catalog’s README and `docs/index.md`, `docs/sets.md`, and `docs/exporters.md`. Searches also returned excerpts from `operations.py`, `resolver.py`, and `anndata_catalog.py`. The session shows headers of all three `AGENTS.md` files and apb2’s `CLAUDE.md`. The reviewer queried harness metadata, wrote the report, tried Python and Ruby front-matter validation, succeeded on the third Ruby attempt, and checked Git status. The method’s command list abbreviates commands and several chained reads were plain `head` or `grep`, despite the claim of verbatim commands and line-numbered reads. The session shows no test-file read and no substantive read of the joins or decomposition code claimed in the report.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

Two verdicts are confirmed and two are disputed on evidence grounds, with zero false feature claims and no found or new features eligible for checking. The original session shows no installation or execution of the reviewed tool. All three repositories contain agent-facing contributor instructions, and the session shows no execution of their development commands.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| SUM-STD-DOC | not claimed | confirmed | The documented entry points provide conversion, sequence annotation, and field lookup. See 1. |
| SUM-UNB-LABELS | not claimed | confirmed | The documented workflows have no precursor-to-protein intensity roll-up that could use condition labels. See 2. |
| SUM-PRV-LINK | not claimed | disputed | The cited PG.TopN line shows header detection only, leaving the claimed protein-layer mapping unsupported by that citation. See 3. |
| SUM-STD-TEST | not claimed | disputed | The cited range contains a module docstring, and the session shows no test source read supporting the report’s test claim. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |

# Details

## 1. SUM-STD-DOC: Documented component boundaries

The session opened every file cited for this verdict and saw the cited text. APB2 documents conversion of vendor-supplied levels, APB FASTA lists sequence and annotation operations, and APB Catalog resolves existing fields. The duplicate-cell docstring describes grouping repeated values by feature and observation position. The grouping call is at line 55 and the numeric reduction at lines 110–133. FASTA also sums annotation counts, so the report’s blanket claim that duplicate resolution is the only sum is too broad. Those counts and the repeated-cell reduction leave the G1.0 and G1.3 applicability decision intact.

- [APB2 conversion boundary](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L61-L69)
- [Conversion CLI](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L115-L120)
- [FASTA operations](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/README.md#L10-L16)
- [FASTA operation descriptions](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/docs/index.md#L9-L17)
- [Lookup of existing fields](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/docs/index.md#L3-L15)
- [Repeated-cell design](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/duplicates.py#L9-L24)
- [Grouping implementation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/duplicates.py#L53-L55)
- [Numeric reduction](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/duplicates.py#L110-L133)
- [FASTA member count](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/src/apb_fasta/calculation/matching.py#L312-L327)

## 2. SUM-UNB-LABELS: Sample labels and protein-group identifiers

The session saw all three cited passages. APB Catalog can expose the group and subject associated with a run. FASTA group annotation uses reported protein accessions, and APB2 converts each vendor-reported level. These uses of group information provide no evidence of a condition-dependent protein intensity calculation.

- [Independent conversion of vendor levels](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L69)
- [Protein-group member annotations](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/docs/index.md#L9-L17)
- [Field lookup](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/docs/index.md#L3)
- [Sample group and subject fields](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/docs/sets.md#L16)

## 3. SUM-PRV-LINK: Protein-layer mapping citation

The reviewer opened the cited passages. The metadata table assigns `aggregate` and `provenance.lineage` to apb-aggregate, and the catalog names that package as a roll-up consumer. The cited APB2 line documents how `PG.TopN` identifies a DIA-NN rule variant from its header. The actual protein-layer mapping is in the v2 rule, which reads `PG.TopN` as `PG_TopN` and uses the shared-value repeated-cell policy. The original session shows no read of that mapping. APB2 also preserves vendor feature assignments, as the AlphaDIA test demonstrates. These describe feature membership and leave the underlying conclusion about per-value roll-up lineage intact.

- [Cited header-detection passage](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/rule-based.md#L34-L36)
- [Actual protein-layer source mapping](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/diann/v2/rules.json#L209-L226)
- [Metadata record producers](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/metadata_specification.md#L48-L58)
- [External roll-up consumer](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/docs/sets.md#L12)
- [Aggregation qualifiers for reported fields](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/docs/sets.md#L60-L65)
- [Preserved ion-to-protein identity](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_alphadia_protein_level.py#L50-L72)

## 4. SUM-STD-TEST: Test evidence missing from the review

The session opened `duplicates.py`, but the cited range describes repeated-cell policy and contains no test assertion. The session also provides no read of the separate test suite despite the method’s statement that tests were read. The pinned duplicate tests assert a known sum and all-missing behavior for one feature’s observation cell. Catalog tests assert that aggregation qualifiers select existing vendor columns. Those checks address conversion and field selection. The independent test inspection supports the underlying applicability judgment for G5.4, G5.8a, and G5.8c.

- [Cited policy docstring](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/duplicates.py#L9-L24)
- [Expected sums and all-missing cells](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_duplicates.py#L353-L383)
- [Vendor layer selection assertions](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/tests/test_catalog.py#L563-L573)

# Not run

- Runtime behavior was not checked. The tool, dependencies, tests, examples, and builds were not installed or executed.
- Downstream packages outside the three pinned components and a complete inventory of packaged vendor rules were not checked.
- The exact Codex harness version and model identifier were unavailable in the session context.
