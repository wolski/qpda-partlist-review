---
title: "proteobridge — transparency: AI-assisted part review"
author: "unattended operator (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: proteobridge
  part: transparency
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
    - criterion: TRN-PRV-VALUE
      verdict: "✗"
      reason: "Provenance is recorded per input file, per field and per count, but not per individual value; value-level changes during conversion leave no per-cell record. See 1."
    - criterion: TRN-PRV-STEP
      verdict: "✓"
      reason: "Each conversion and FASTA-annotation step records its input files (with sha256), search parameters, selected rule and resolved plan with the output. See 2."
    - criterion: TRN-STD-REPRO
      verdict: "not claimed"
      reason: "No publication performance claims by the tool appear in the reviewed repositories; the only cited publication describes the predecessor platform. See 3."
  features:
    - label: "per-value filtering and imputation provenance"
      status: "not found"
    - label: "automated per-step visual QC"
      status: "not found"
    - label: "analysis report (HTML or PDF)"
      status: "not found"
  new_features:
    - label: "machine-readable result representation (JSON sidecar) with provenance, roles and value summaries"
      implementation: "Every public result write publishes an adjacent `.apb.json` sidecar (`write_result_representation`, `project_result`)"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/json_representation.py#L72-L107"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L42-L56"
    - label: "field-level parse diagnostics record (dropped fields, disagreements, unreadable cells)"
      implementation: "Per-level `parse` record built by `ConversionEvidence.record` (provenance, result, summary)"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/conversion_record.py#L12-L40"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/conversion.md#L114-L121"
  defects: []
  not_run:
    - "The ProteoBench preprint (doi:10.64898/2025.12.09.692895) cited in apb2's README and CITATION.cff was not read, because the review's network access is limited to cloning the given components; TRN-STD-REPRO was judged from the in-repository citations only."
    - "The separate packages referenced in the documentation (apb-export, apb-proteobench, the ProteoBench platform repository) were not reviewed; they are not among the given components."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteobridge
> Part: transparency
> Components, each to be cloned at the given version:
> - apb2: https://github.com/anndata-omics-bridge/apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17
> - apb-fasta: https://github.com/anndata-omics-bridge/apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca
> - apb-catalog: https://github.com/anndata-omics-bridge/apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin at `<repository>/skills/qpda-review` (commit not recorded in the skill directory).

# Method

- Components cloned: apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17, apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca, apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc (each `git rev-parse HEAD` returned the pinned SHA).
- Commands run, verbatim, with their exit status:

```text
ls; pwd                                                                                                          exit 0
ls <skill references dir> <skill references dir>/standards                                                        exit 0
git init -q src/apb2 && git -C src/apb2 fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb2 5d66eaa... && git -C src/apb2 checkout -q --detach FETCH_HEAD && git -C src/apb2 rev-parse HEAD   exit 0
git init -q src/apb-fasta && git -C src/apb-fasta fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-fasta 2581d05... && git -C src/apb-fasta checkout -q --detach FETCH_HEAD && git -C src/apb-fasta rev-parse HEAD   exit 0
git init -q src/apb-catalog && git -C src/apb-catalog fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-catalog 3b6ab5e... && git -C src/apb-catalog checkout -q --detach FETCH_HEAD && git -C src/apb-catalog rev-parse HEAD   exit 0
ls src/apb2 src/apb-fasta src/apb-catalog                                                                          exit 0
find src/apb2/src src/apb2/documentation src/apb2/docs -type f | head -100                                         exit 0
rg -il "provenance|transparency|report" src/apb2/src src/apb2/docs src/apb2/README.md | head -40                   exit 0
rg -il "imput" src/apb2 src/apb-fasta src/apb-catalog | head                                                       exit 0
rg -il "qc\b|quality control|visual" src/apb2/src src/apb2/docs src/apb-fasta src/apb-catalog | head -20           exit 0
rg -il "html|pdf|report" src/apb2/src src/apb2/docs src/apb-fasta/src src/apb-catalog/src | head -30               exit 0
rg -in "imput" src/apb2/src/apb2/parserV2/vendor_parse_rules/documents/spectronaut/v21/rules.json | head; rg -in "imput" src/apb2/tests/parserV2/data/spectronaut/v21/header.txt | head -3   exit 0
rg -in "provenance|traceab|record" src/apb2/docs/*.md | head -50                                                   exit 0
rg -in "provenance|record|qc|visual" src/apb-fasta/README.md src/apb-fasta/docs 2>/dev/null | head -20; ls src/apb-fasta/docs src/apb-catalog/docs   exit 0
rg -n "input_files|sha256|search_parameters|rule_json|plan_json" src/apb2/src/apb2/parserV2/parse_quant -l         exit 0
rg -rn "sha256" src/apb2/src | head                                                                               exit 0
rg -n "\"rule_json\"|'rule_json'|rule_json" src/apb2/src/apb2/parserV2/parse_quant/parser.py src/apb2/src/apb2/parserV2/compile.py src/apb2/src/apb2/api.py   exit 1 (no matches)
rg -n "provenance" src/apb2/src/apb2/api.py | head -20; rg -n "search_parameters" src/apb2/src/apb2/api.py | head   exit 0
rg -rn --glob '*.py' "rule_json" src/apb2/src -l                                                                  exit 0
grep -n "rule_json\|plan_json\|provenance\|compiler" src/apb2/src/apb2/parserV2/parse_rule_facade.py | head -30    exit 0
grep -n "def record\|selected\|plan_json\|provenance" src/apb2/src/apb2/parserV2/parse_quant/plan_json.py | head -20   exit 0
rg -l "input_files|search_parameters|rule_json|sha256" src/apb2/tests | head; rg -l "uninformative|single_valued|effectively_empty|unknown_mod_tokens|unreadable" src/apb2/tests | head   exit 0
grep -n "input_files\|sha256\|search_parameters\|rule_json" src/apb2/tests/parserV2/test_conversion.py | head -20   exit 0
grep -n "def test" src/apb2/tests/parserV2/test_conversion_record.py | head -20                                    exit 0
grep -n "unreadable\|cell_count\|unknown_mod" src/apb2/src/apb2/parserV2/parse_quant/parser.py | head -20           exit 0
grep -n "drop\|remove\|incomplete" src/apb2/src/apb2/parserV2/parse_quant/decomposition.py | head -30               exit 0
grep -rn "dropped" src/apb2/src/apb2/parserV2/parse_quant/*.py | head -20                                          exit 1 (no matches)
grep -n "remove\|drop" src/apb2/src/apb2/parserV2/parse_quant/parser.py | head -20; grep -n "removes the row\|drops" src/apb2/docs/*.md | head   exit 0
rg -in "plot|figure|matplotlib|visuali" src/apb2/src -l | head; rg -in "plot|figure|matplotlib|visuali|qc" src/apb-fasta/src -l; rg -in "plot|figure|matplotlib|visuali|qc" src/apb-catalog/src -l   exit 0
rg -in "html|pdf" src/apb2/src -l; rg -in "html|pdf" src/apb-fasta/src src/apb-catalog/src -l                      exit 0
rg -in "plot|figure" src/apb2/src/apb2/parserV2/parse_quant/contracts.py src/apb2/src/apb2/annotation/compiler.py | head; grep -n "html\|plot\|figure" src/apb-catalog/src/apb_catalog/cli.py | head -20   exit 0
ls src/apb2/scripts; cat src/apb2/CITATION.cff                                                                     exit 0
rg -in "paper|preprint|publication|biorxiv|benchmark" src/apb2/docs/*.md src/apb2/README.md | head -20              exit 0
rg -n "provenance" src/apb-fasta/src -l; rg -n "checksum|sha256|version" src/apb-fasta/src/apb_fasta/*.py | head -20   exit 0
rg -n "tool|version" src/apb2/src/apb2/parserV2/parse_quant/io/json_representation.py | head -20                   exit 0
grep -rn "search_parameters\|provenance" src/apb2/src/apb2/parserV2/compile.py | head; grep -n "provenance\|search_parameters\|software" src/apb2/src/apb2/parserV2/parse_quant/operations.py | head -20   exit 0
grep -n "compiler\|detection\|software\b" src/apb2/src/apb2/parserV2/compile.py | sed -n '1,40p'                   exit 0
grep -n "provenance\|rule_json\|input_files\|sha256" src/apb2/tests/parserV2/io/test_formats.py | head -20         exit 0
grep -n "def test" src/apb2/tests/parserV2/test_uninformative.py | head; grep -n "uninformative_fields\|single_valued" src/apb2/tests/parserV2/test_uninformative.py | head   exit 0
rg -in "reproduc" src/apb2 src/apb-fasta src/apb-catalog -g '!*.json' -g '!*.csv' | head -15                       exit 0
grep -n "rule_json\|plan_json\|provenance\|compiler" src/apb2/src/apb2/parserV2/parse_rule_facade.py (read of L180-L219)   exit 0
grep -n "observation_relationships" src/apb2/src src/apb2/tests -l | head; rg -n "observation_relationships" src/apb2/src/apb2/parserV2/parse_quant/data/parsed.py | head -5   exit 0
rg -rn "rule_selection_method" src/apb2/docs src/apb2/src (with --glob filters)                                     exit 1 (no matches)
rg -n "importlib\|__version__\|version(" src/apb2/src/apb2/parserV2/parse_quant src/apb2/src/apb2/api.py | head; grep -rn "FORMAT_VERSION\s*=" src/apb2/src/apb2/parserV2/parse_quant/io/representation_schema.py src/apb2/src/apb2/parserV2/parse_quant/io/json_representation.py   exit 0
grep -n "It only converts" src/apb2/README.md; nl -ba src/apb2/src/apb2/parserV2/parse_quant/duplicates.py | sed -n '45,135p'   exit 0
nl -ba (line-numbered reads of every file cited below: conversion_record.py, source.py, value_parsing.py, parser.py, compile.py, parse_rule_facade.py, plan_json.py, integration.py, json_representation.py, duplicates.py, test_conversion.py, test_uninformative.py, docs/result_io.md, docs/conversion.md, docs/rule-based.md, apb-fasta docs/results.md, apb-catalog README.md)   exit 0
env | grep -i "^PI_" | head; pi --version 2>/dev/null | head -1                                                    exit 0
```

- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

proteobridge (apb2 plus apb-fasta and apb-catalog) is a rules-driven converter of proteomics software output to AnnData/MuData/Parquet/DuckDB; its transparency story is step-level provenance: every conversion records its input files with sha256 hashes, the typed search parameters, the authored rule and the resolved plan, and publishes a compact JSON sidecar describing the result. Step provenance is strong and tested (TRN-PRV-STEP ✓), but the recorded provenance stops at file, field and count granularity — individual values that are dropped or turned into missing during conversion are not traceable per value (TRN-PRV-VALUE ✗), there is no visual QC or HTML/PDF report (all three feature rows not found), and no publication reproduction code is claimed (TRN-STD-REPRO not claimed).

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TRN-PRV-VALUE | ✗ | Provenance is recorded per input file, per field and per count, not per individual value; value-level changes leave no per-cell record. See 1. |
| TRN-PRV-STEP | ✓ | Each conversion and annotation step records inputs (with sha256), search parameters, selected rule and resolved plan with the output. See 2. |
| TRN-STD-REPRO | not claimed | No publication performance claims by the tool in the reviewed repositories. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| per-value filtering and imputation provenance | not found | |
| automated per-step visual QC | not found | |
| analysis report (HTML or PDF) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| machine-readable result representation (JSON sidecar) with provenance, roles and value summaries | [`write_result_representation` / `project_result`](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/json_representation.py#L72-L107) |
| field-level parse diagnostics record (dropped fields, disagreements, unreadable cells) | [`ConversionEvidence.record`](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/conversion_record.py#L12-L40) |

# Details

## 1. TRN-PRV-VALUE: provenance is recorded per file, field and count — not per value

The tool claims transparency of its processing as a design feature: conversion records "every file it read" with hash and schema ([docs/result_io.md L75](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L75)), "the parse record lists the dropped ones" ([docs/conversion.md L114-L121](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/conversion.md#L114-L121)), and "APB2 records unresolved tokens in diagnostic metadata" ([docs/rule-based.md L340](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/rule-based.md#L340)). The tool itself neither filters nor imputes: it "only converts, so normalization, aggregation and statistics stay with the packages above" ([README L69](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L69)).

However, its conversion does change values, and those changes are not recorded per value. Numeric cells whose tokens cannot be parsed become missing, and the record keeps only an exact cell count, a distinct-token count and at most five example tokens — not which cells ([value_parsing.py L146-L169](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/value_parsing.py#L146-L169)). Rows whose final key stays incomplete are filtered out of both axes without any record of which rows left ([parser.py L390-L404](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/parser.py#L390-L404)), and duplicate rows are reduced by first/best/aggregate policies with no per-cell record of the discarded rows ([duplicates.py L58-L133](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/duplicates.py#L58-L133)). What the parse record does keep is field-level: dropped single-valued and empty fields with the values they held, disagreeing var columns, and unknown modification tokens ([conversion_record.py L12-L40](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/conversion_record.py#L12-L40)), tested in [test_uninformative.py L179-L215](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_uninformative.py#L179-L215). So the criterion's per-value history (observed, filtered, imputed) is not provided: the design lacks it, while offering a coarser field- and count-level record.

## 2. TRN-PRV-STEP: every processing step and its parameters are recorded with the output

The conversion records, in the root parse provenance of every output format:

- one record per input file read — role, base name, size, sha256 of the bytes, compression and format, plus for tables the full header and the data-row count before any filter ([source.py L91-L128](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/parameters/source.py#L91-L128)), merged into the root record at parse time ([parser.py L220-L227](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/parser.py#L220-L227));
- the typed search-parameter record parsed from the vendor parameter file(s) ([compile.py L91-L93](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/compile.py#L91-L93));
- the authored rule document as `rule_json` ([parse_rule_facade.py L627-L635](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_rule_facade.py#L627-L635)) and the resolved plan's selected entries as `plan_json` ([plan_json.py L37-L44](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/plan_json.py#L37-L44), documented at [docs/rule-based.md L271](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/rule-based.md#L271));
- observation-alignment decisions as `observation_relationships` parse provenance ([docs/conversion.md L146](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/conversion.md#L146), written in [parsed.py L1079](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/data/parsed.py#L1079)).

The documentation states the stored shape ([docs/result_io.md L75](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L75)) and the tests assert that the parameter file's sha256 and the typed parameter record land in both the stored result and the JSON sidecar, and that the parameter record survives every result format ([test_conversion.py L122-L160](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_conversion.py#L122-L160)). The companion component apb-fasta records each of its operations (peptide verification, protein annotation, peptide properties) under `fasta.provenance.<operation>` with source file names, checksums, ordinals and the resolved backend or package version, and refuses to re-record an operation ([integration.py L283-L311](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/src/apb_fasta/integration.py#L283-L311), [docs/results.md L64-L66](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/docs/results.md#L64-L66)). apb-catalog contributes no processing step of its own (it is a field-meaning lookup over results). Each processing step and its parameters are therefore recorded with the output.

## 3. TRN-STD-REPRO: no publication reproduction code claimed within the reviewed components

None of the three repositories makes a performance claim of its own in a publication that would require reproduction code under G1.5. apb2's `CITATION.cff` lists one reference — the ProteoBench preprint (doi:10.64898/2025.12.09.692895) — with the note "Preprint. APB's vendor parsing builds on this work" ([CITATION.cff L20-L26](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/CITATION.cff#L20-L26)), and the README describes apb2 as porting the predecessor platform's parsing infrastructure ([README L75](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L75)); the preprint's claims concern the ProteoBench platform, whose code lives in a separate repository not among the reviewed components. The `scripts/` directory holds development utilities only (rule bundling, formatting, test-sample generation). The performance figures in `docs/architecture_converter.md` are internal design notes, not publication claims, and no reproduction code for a paper ships in these repositories. The criterion therefore does not apply within the reviewed components; the preprint's own contents could not be checked (see Not run).

# Defects noticed

- none

# Not run

- The ProteoBench preprint (doi:10.64898/2025.12.09.692895) cited in apb2's README and CITATION.cff was not read, because the review's network access is limited to cloning the given components; TRN-STD-REPRO was judged from the in-repository citations only.
- The separate packages referenced in the documentation (apb-export, apb-proteobench, the ProteoBench platform repository, the online "APB Studio" and "Rules viewer" web apps) were not reviewed; they are not among the given components.