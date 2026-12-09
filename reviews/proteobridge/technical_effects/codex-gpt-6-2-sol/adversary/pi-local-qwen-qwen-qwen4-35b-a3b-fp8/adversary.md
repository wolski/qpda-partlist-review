---
title: "proteobridge — Technical-effect correction: adversary review"
author: "Wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteobridge
  part: technical_effects
  reviewed_report:
    harness: Codex, version unavailable
    model: GPT-6
  harness: "pi 1.8.0"
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: TEC-STD-DOC
      outcome: "confirmed"
      reason: "The documented workflows are convert/reformat/annotate, FASTA operations and field lookup; no correction method is documented anywhere. See 1."
    - criterion: TEC-UNB-BIOLOGY
      outcome: "confirmed"
      reason: "Annotation joins metadata and subsets layers without any correction fit or inference model. See 2."
    - criterion: TEC-PRV-RAW
      outcome: "confirmed"
      reason: "The tools import and resolve vendor-reported raw and normalized layers; they generate no corrected matrix, so there are no uncorrected/corrected pairs to compare. See 3."
    - criterion: TEC-STD-TEST
      outcome: "confirmed"
      reason: "The tests assert conversion, subsetting and lookup of reported values; with no correction method there is no known-effect correctness test to assess. See 4."
  feature_checks: []
  not_run:
    - "Runtime behavior and test outcomes: none of the tool's code, tests or scripts was executed, per the skill's read-only discipline."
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

- Components cloned: apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17, apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca, apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
- Session read: the session (Codex JSONL, 126 records) shows the reviewer read the qpda-review SKILL.md and report template, cloned the three components at the pinned SHAs, then read or searched: apb2 docs/index.md, cli/app.py, tests/parserV2/test_conversion.py, docs/sample_annotation.md, apb-fasta README.md, apb-catalog README.md, apb-catalog docs/getting-started.md, standards/general.md (G1.0, G1.3, G5.4, G5.6), the partlist technical_effects section, annotation policies.py, parsed.py, tests/annotation/test_annotation.py, apb-catalog tests/test_retention_time.py, DIA-NN v2 rules.json, all three AGENTS.md files, and repo-wide regex searches for combat/batch/drift/covariate/loess terms (several returning nothing); finally it wrote report.md, validated its YAML and checked git status. Every command in the report's Method list appears in the session. Nothing was installed or executed beyond git and text inspection.
- Prompt check: passed — "passed: the session's first user message equals the rendered prompt" (input/prompt_check.txt)

# Headline

All four verdicts are confirmed: at the pinned commits the three components offer no technical-effect correction method, and every evidence link the report cites shows the code and documentation it claims, with none left unopened by the review session. The report's three defects about machine-local "output style" instructions in the AGENTS.md files of all three repositories are also accurate as cited (apb2 AGENTS.md L140-142, apb-fasta L37-39, apb-catalog L83-85). No false feature claims: all three feature rows are "not found" and my own searches found no correction capability.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TEC-STD-DOC | not claimed | confirmed | Documented workflows are convert/reformat/annotate (apb2), FASTA verify/annotate/properties (apb-fasta) and field lookup (apb-catalog); no correction method with reference or assumptions is documented. See 1. |
| TEC-UNB-BIOLOGY | not claimed | confirmed | Annotation hstacks matched columns and renumbers subset layer cells; no fit, model term or downstream test exists. See 2. |
| TEC-PRV-RAW | not claimed | confirmed | Vendor raw and normalized columns map to separate layers and are resolvable by key; no APB-corrected matrix is produced, so the criterion has nothing to judge. See 3. |
| TEC-STD-TEST | not claimed | confirmed | The cited tests assert conversion presence, subsetting fidelity and retrieval of original values; no correction method exists to test against known technical effects. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| (none to check) | — | All three report feature entries have status "not found" and new_features is empty; per the skill, not-found entries are not checked. My own repo-wide searches for batch-correction, combat, covariate and drift methods likewise found no implementation, consistent with the statuses. |

# Details

## 1. TEC-STD-DOC: no documented correction method

Checked apb2/docs/index.md L33-54: the "Choose an interface" section lists exactly three workflows (convert, reformat, annotate), matching the CLI commands found in src/apb2/cli/app.py (`convert`, `reformat`, `annotate`). apb-fasta/README.md L6-16 lists three operations (FASTA verification, protein-group annotation, sequence-derived properties) plus a planned Prozor inference step. apb-catalog/README.md L33-44 and docs/getting-started.md L232-239 describe field lookup by key, including normalization qualifiers that *describe* what upstream software did, not a method apb-catalog applies. No documentation in any component documents a technical-effect correction method, so there is no primary reference or assumption set for G1.0/G1.3 to assess. Confirmed.

- [APB2 workflow overview](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/index.md#L33-L54)
- [APB-FASTA operations](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/README.md#L6-L16)
- [APB Catalog field lookup](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/README.md#L33-L44)
- [Normalization qualifiers for existing layers](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/docs/getting-started.md#L232-L239)

## 2. TEC-UNB-BIOLOGY: metadata attachment without a correction fit

policies.py L256-283 shows `_annotated_level` hstacking the matched annotation columns onto `level.obs.frame`, filtering by `selected`, and renumbering kept rows in each layer's cells — pure table surgery, no estimation. parsed.py L533-540 shows the `obsm` slot documented with an example `sample_covariates` frame holding a batch column; the report correctly characterizes this as an illustration of storage, and my search of apb2/apb-fasta/apb-catalog source found no code that fits any model against such a table. test_annotation.py L228-246 asserts drop/boolean selection subsets the obs frame, layer columns and obsm/obsp values with original intensities preserved (obs_1 = [3.0, 13.0]). No correction fit, no degrees of freedom, no inference model: the verdict is confirmed.

- [Sample annotation and layer subsetting](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/annotation/application/policies.py#L257-L283)
- [Example of batch metadata in the parsed data structure](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/data/parsed.py#L533-L540)
- [Annotation test for selected observations and their original intensities](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/annotation/test_annotation.py#L228-L246)

## 3. TEC-PRV-RAW: vendor layers recorded, nothing corrected

The DIA-NN v2 rule (rules.json L55-78) maps `Precursor.Normalised` and `Precursor.Quantity` (plus Ms1 columns) to separate abundance-role layers, with `Precursor_Normalised` as the primary layer. The catalog's getting-started table L232-239 shows `layers.get("intensity")` resolving raw fields and `intensity_norm_settings` resolving run-normalized fields, with `UnresolvedField` raised where normalization status is unknown. These layers record what upstream software produced; no component generates a technical-effect corrected matrix, so the "uncorrected alongside corrected" requirement has no subject. The report's characterization is accurate; confirmed.

- [DIA-NN v2 source-to-layer mapping](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/diann/v2/rules.json#L55-L78)
- [Catalog lookup of raw and normalized intensities](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/docs/getting-started.md#L232-L239)

## 4. TEC-STD-TEST: tests cover import, subsetting and retrieval only

test_conversion.py L692-697 (cited; the assertions sit at L695-697) asserts the converted DIA-NN result contains the `Ms1_Normalised` layer — a conversion-presence check, not a correctness test of any correction. test_annotation.py L228-246 asserts subsetting keeps original intensities. test_retention_time.py L57-65 asserts `DataCatalog.get("retention_time")` returns the original reported minutes unchanged. My repo-wide search for batch/correct/combat/loess/drift/covariate-related tests and code found none (only the catalog's descriptive qualifier CSVs about upstream normalization). With no correction method, G5.4 and G5.6 have nothing to assess; confirmed.

- [Vendor-normalized layer conversion assertions](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_conversion.py#L692-L697)
- [Sample annotation assertions](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/annotation/test_annotation.py#L228-L246)
- [Retention-time lookup assertions](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/tests/test_retention_time.py#L57-L65)

# Not run

- Runtime behavior and test outcomes: I did not install or execute any of the tool's code, tests, scripts or builds, per the skill's read-only discipline; all verification is source inspection at the pinned commits.