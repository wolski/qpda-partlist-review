---
title: "proteobridge — Technical-effect correction: adversary review"
author: "Codex (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteobridge
  part: technical_effects
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: Codex (version unavailable)
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: TEC-STD-DOC
      outcome: "confirmed"
      reason: "The documented entry points offer no technical-effect correction method. See 1."
    - criterion: TEC-UNB-BIOLOGY
      outcome: "confirmed"
      reason: "The cited batch covariate is an example of stored metadata and the suite offers no correction or inferential model using it. See 2."
    - criterion: TEC-PRV-RAW
      outcome: "confirmed"
      reason: "APB2 imports vendor-corrected values alongside raw values without performing the correction itself. See 3."
    - criterion: TEC-STD-TEST
      outcome: "confirmed"
      reason: "The tests that mention adjusted values cover conversion or field lookup, with no correction algorithm to validate. See 4."
  feature_checks: []
  not_run:
    - "Tool code, tests, examples and builds were outside the read-only review procedure."
    - "Rendered online documentation was outside the pinned-source review. The committed source documentation was inspected."
    - "The exact Codex harness version and model build identifier were unavailable."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteobridge
> Part: technical_effects
> Components, each to be cloned at the given version:
> - apb2: https://github.com/anndata-omics-bridge/apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17
> - apb-fasta: https://github.com/anndata-omics-bridge/apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca
> - apb-catalog: https://github.com/anndata-omics-bridge/apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17, apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca, and apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc.
- Session read:
  - Lines 6–17 show `ls`, `pwd`, a reference-directory listing, and reads of the review skill, part list, report template, and general, EDA and regression standards.
  - Lines 18–21 show three Git fetches and detached checkouts with the requested HEADs printed.
  - Lines 22–38 show repository and package listings, `head` reads of the three READMEs, `rg` searches for correction and batch terms, covariates, modeling, normalization and related documentation, and a direct read of `parsed.py` from line 520 for 40 lines. The searches used output limits and one used a text exclusion filter that the report's supposedly verbatim command list omits. All-tree searches exposed some test-path matches. The log shows no dedicated test-tree search or direct reads of test bodies.
  - Lines 39–45 show numbered reads of all three READMEs and of the apb2 API exports, plus definition searches across the three packages. All five cited files were opened and their cited ranges were visible.
  - Lines 46–51 show a pi environment and version query, the report write, and an attempted YAML parse that was skipped because PyYAML was unavailable. The record shows no tool or dependency installation and no execution of the tool or its tests.
- Prompt check: “passed: the session's first user message equals the rendered prompt”

# Headline

Four verdicts confirmed, zero disputed, and zero false feature claims. All three repositories contain agent-directed instructions in their `AGENTS.md` files, including commands to install dependencies or run tests, which were treated as repository content.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TEC-STD-DOC | not claimed | confirmed | The documented entry points offer no technical-effect correction method. See 1. |
| TEC-UNB-BIOLOGY | not claimed | confirmed | The batch covariate example shows stored metadata. See 2. |
| TEC-PRV-RAW | not claimed | confirmed | APB2 preserves a vendor-supplied raw and corrected pair without performing the correction. See 3. |
| TEC-STD-TEST | not claimed | confirmed | Tests cover upstream values as inputs to conversion or lookup. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |

# Details

## 1. TEC-STD-DOC: Documented entry points

The session opened each cited range. The apb2 README and API exports support the report's description of conversion, annotation and result I/O. The apb-fasta range also lists sequence-derived peptide properties, which the report omits from its summary. The apb-catalog range describes lookup by reviewed meaning. Searches across the pinned source and documentation for batch effects, acquisition-order drift, smoothing, normalization and model covariates found no method within this part that would require a primary reference or documented assumptions under G1.0 and G1.3.

- [apb2 README](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L8-L10)
- [apb2 API exports](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/api.py#L57-L86)
- [apb-fasta README](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/README.md#L6-L16)
- [apb-catalog README](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/README.md#L6)

## 2. TEC-UNB-BIOLOGY: Batch metadata

The reviewer directly read the cited range. Line 537 is a class-body comment illustrating an optional `obsm` frame called `sample_covariates`. The report calls it a docstring example and uses it to illustrate metadata storage. Neither the example nor the public analysis paths show a fitted batch term, an adjustment using group labels, or degrees of freedom spent on a correction.

- [ParsedLevel measurement and metadata fields](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/data/parsed.py#L533-L540)

## 3. TEC-PRV-RAW: Vendor-supplied raw and corrected layers

The report's claim that no corrected matrix is ever produced is too broad. Its own session search surfaced the changelog entry for DIA-NN 1.7. The pinned rule declares separate layers sourced from `Fragment.Quant.Raw` and `Fragment.Quant.Corrected`, with the raw layer primary. This is preservation of upstream values during conversion. The verdict holds for the scoped criterion, which concerns retaining raw values alongside adjustments made by the reviewed tool.

- [DIA-NN 1.7 fragment measurement layers](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/diann/v1_7/rules.json#L151-L165)

## 4. TEC-STD-TEST: Correction tests

The original session's searches included test paths, but their results do not substantiate the report's claim that tests were read. Independent searches in all three test trees and inspection of the closest candidates support the verdict. The catalog test distinguishes DIA-NN's existing normalized and unnormalized layers by lookup key. The corrected retention-time case checks the mapping of a vendor column. Neither test estimates or removes a known technical effect, as would be required for a correction correctness or recovery test under G5.4 and G5.6.

- [Catalog abundance lookup test](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/tests/test_catalog.py#L540-L549)
- [Catalog retention-time lookup test](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/tests/test_retention_time.py#L144-L156)

# Not run

- Tool code, tests, examples and builds were outside the read-only review procedure.
- Rendered online documentation was outside the pinned-source review. The committed source documentation was inspected.
- The exact Codex harness version and model build identifier were unavailable.
