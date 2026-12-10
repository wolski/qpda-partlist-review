---
title: "proteobridge — Summarisation: adversary review"
author: "Witold Wolski (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteobridge
  part: summarisation
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: Codex version unavailable
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: SUM-STD-DOC
      outcome: "confirmed"
      reason: "The documented entry points convert vendor results, annotate sequences or resolve existing fields. See 1."
    - criterion: SUM-UNB-LABELS
      outcome: "confirmed"
      reason: "Duplicate-cell reduction stays within one measurement level, and the documented conversion provides no rollup. See 2."
    - criterion: SUM-PRV-LINK
      outcome: "disputed"
      reason: "The cited test range ends at the docstring and omits the assertions it is cited to support. See 3."
    - criterion: SUM-STD-TEST
      outcome: "disputed"
      reason: "The cited ranges show qualifier documentation, an API docstring and expected layer names, with no test assertions. See 4."
  feature_checks: []
  not_run:
    - "Tool and test execution were outside the source-only review."
    - "apb-aggregate and the rendered documentation were outside the three pinned checkouts."
    - "The current Codex build number was unavailable in the supplied run metadata."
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

- Components cloned: apb2 at `5d66eaa34d14fdcaf41c24f6d0b52debf821dd17`, apb-fasta at `2581d05ed7ca405c5a1bdfb0ea76614c36b63fca`, apb-catalog at `3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc`.
- Session read: The reviewer opened the review skill, report template, part list and general standards. Git initialized, shallow-fetched, checked out and verified the three pins. The reviewer used `find` and `ls` for inventories, `cat` for all three READMEs, apb2's `duplicates.py` and apb-fasta's `protein_groups.py`, and `nl -ba` with `sed` for apb2's `README.md`, `CHANGES.md`, `conversion.md`, `result_io.md`, `architecture_converter.md`, `metadata_specification.md`, `source_resolution.py`, `operations.py`, `duplicates.py`, `test_alphadia_protein_level.py` and `test_rule_package.py`; apb-fasta's `README.md`, `workflow.md` and `api.py`; and apb-catalog's `sets.md` and `anndata_catalog.py`. Searches with `rg`, `grep` and `head` covered code, rule declarations, docs and tests. The reviewer also checked pi metadata, the date and Git author settings, wrote and reread `report.md`, listed its evidence URLs, attempted YAML validation with Python, Ruby and Node, and checked Git status. The reported checkout operations and SHAs are present in the session. The session shows no installation or execution of the reviewed tool or its tests.
- Prompt check: “passed: the session's first user message equals the rendered prompt”

# Headline

Two verdicts were confirmed and two were disputed on the cited test evidence. There were zero false feature claims among eligible entries because the report listed no found or new features. The session shows source inspection and report validation attempts, with no tool installation or execution.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| SUM-STD-DOC | not claimed | confirmed | The documented entry points convert vendor results, annotate sequences or resolve existing fields. See 1. |
| SUM-UNB-LABELS | not claimed | confirmed | Duplicate-cell reduction stays within one measurement level, and the documented conversion provides no rollup. See 2. |
| SUM-PRV-LINK | not claimed | disputed | The cited test range ends at the docstring and omits the assertions it is cited to support. See 3. |
| SUM-STD-TEST | not claimed | disputed | The cited ranges show qualifier documentation, an API docstring and expected layer names, with no test assertions. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |

# Details

## 1. SUM-STD-DOC: documented entry points

The reviewer opened every cited file. apb2 documents conversion of each reported quantification level and leaves cross-level aggregation to downstream packages. apb-fasta exposes sequence verification, protein-group annotation and peptide properties. apb-catalog's aggregation qualifiers describe the provenance of existing fields. These operations supply no summarisation method to document under G1.0 or G1.3.

- [apb2 conversion scope](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L69)
- [FASTA operations](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/README.md#L10-L16)
- [FASTA API cited by the report](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/src/apb_fasta/api.py#L41-L137)
- [Aggregation qualifiers](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/docs/sets.md#L60-L64)

## 2. SUM-UNB-LABELS: reduction of repeated cells

The reviewer opened both cited ranges. The numeric reducer resolves repeated rows for a single measurement cell. Its input is a layer and its reduction applies to the values claiming that cell. The documented conversion does not roll one quantification level into another, so the group-label criterion has no summarisation step to assess.

- [Conversion scope](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L69)
- [Numeric duplicate-cell reduction](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/duplicates.py#L111-L133)

## 3. SUM-PRV-LINK: shared identity and value lineage

The reviewer opened all four cited files. The conversion documentation describes vendor input and the metadata specification assigns rollup lineage to apb-aggregate. The change log documents an input relationship through a shared protein key. That relationship lets downstream code group ions and does not establish which ions produced each imported protein value. The cited test range contains the function declaration and docstring only. The assertions at lines 68–72 check roles, the protein key and assignment membership, and include a FASTA accession role check. The session output stops at line 70 for this test. The underlying scope supports the report's verdict, but its cited range does not show the assertions it describes.

- [Vendor conversion entry point](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L120)
- [Protein assignment and downstream rollup](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/CHANGES.md#L266)
- [Metadata producers](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/metadata_specification.md#L50-L57)
- [Cited test declaration and docstring](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_alphadia_protein_level.py#L50-L51)
- [Test assertions](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_alphadia_protein_level.py#L66-L72)

## 4. SUM-STD-TEST: field resolution and abundance-role tests

The reviewer opened every cited file. The catalog code range is an `as_anndata` docstring and the apb2 range lists expected abundance layer names. apb2's consuming assertion checks the declaration's abundance-role tags and does not compare converted numeric values. The catalog's actual test asserts name resolution for both qualifiers in `test_catalog.py`, a file the session does not show the reviewer opening for inspection. These checks concern pre-existing fields. They supply no correctness or edge-case tests for a rollup under G5.4, G5.8a or G5.8c, but the report's links do not show the specific test behavior it invokes.

- [Qualifier definitions](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/docs/sets.md#L60-L64)
- [Cited API docstring](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/src/apb_catalog/anndata_catalog.py#L124-L134)
- [Actual qualifier lookups](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/tests/test_catalog.py#L563-L573)
- [Cited expected protein and gene layer names](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_rule_package.py#L95-L96)
- [Abundance-role assertion](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_rule_package.py#L327-L338)

# Not run

- Tool and test execution were outside the source-only review.
- apb-aggregate and the rendered documentation were outside the three pinned checkouts.
- The current Codex build number was unavailable in the supplied run metadata.
