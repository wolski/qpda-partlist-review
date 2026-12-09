---
title: "proteobridge — Transparency: AI-assisted part review"
author: "Witold E. Wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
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
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: TRN-PRV-VALUE
      verdict: "not claimed"
      reason: "The tool is a converter that neither filters nor imputes values and records no per-value history. See 1."
    - criterion: TRN-PRV-STEP
      verdict: "✓"
      reason: "The converter records each processing step's rule, plan, preparation and inputs, plus the search parameters, with the output. See 2."
    - criterion: TRN-STD-REPRO
      verdict: "not claimed"
      reason: "No associated publication of the tool makes performance claims that would need reproduction code. See 3."
  features:
    - label: per-value filtering and imputation provenance
      status: "not found"
    - label: automated per-step visual QC
      status: "not found"
    - label: analysis report (HTML or PDF)
      status: "not found"
  new_features:
    - label: per-step provenance recording
      implementation: "apb2 convert / ParserCollection.parse() root and per-level parse records"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/parser.py#L220-L227"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/metadata_specification.md#L64-L73"
    - label: machine-readable result summary
      implementation: "apb2.api.write_parsed_levels() / apb2.api.sidecar_path() (the .apb.json sidecar)"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/formats.py#L122-L163"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L42-L56"
  defects:
    - summary: "Two shipped benchmark scripts no longer run yet their historical results are still presented in the benchmarks README."
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/documentation/benchmarks/README.md#L3"
  not_run:
    - "External publications about the tool beyond those referenced inside the repositories could not be consulted (network limited to cloning the three repositories)."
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

qpda-review, from local plugin (skill file at `<repository>/skills/qpda-review/SKILL.md`).

# Method

- Components cloned:
  - apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17
  - apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca
  - apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
- Commands run, verbatim, with their exit status (all exit 0):
  - `git init -q src/apb2 && git -C src/apb2 fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb2 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17 && git -C src/apb2 checkout -q --detach FETCH_HEAD`
  - `git init -q src/apb-fasta && git -C src/apb-fasta fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-fasta 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca && git -C src/apb-fasta checkout -q --detach FETCH_HEAD`
  - `git init -q src/apb-catalog && git -C src/apb-catalog fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-catalog 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc && git -C src/apb-catalog checkout -q --detach FETCH_HEAD`
  - `git -C src/apb2 rev-parse HEAD` → `5d66eaa34d14fdcaf41c24f6d0b52debf821dd17`
  - `git -C src/apb-fasta rev-parse HEAD` → `2581d05ed7ca405c5a1bdfb0ea76614c36b63fca`
  - `git -C src/apb-catalog rev-parse HEAD` → `3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc`
  - Read-only inspection: `find`, `ls`, `nl -ba`, `rg`, `grep`.
- Nothing of the tool was installed or executed; tests and benchmark scripts were read, never run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

proteobridge is a rules-driven converter that turns proteomics software output into AnnData/MuData (apb2), with optional FASTA verification and annotation (apb-fasta) and a meaning-based field catalog (apb-catalog). For transparency, apb2 records the processing steps and their parameters with every output — the rule, the resolved plan, the input files with hashes, and the typed search parameters — and writes a compact machine-readable `.apb.json` sidecar. The part does not offer per-value filtering/imputation provenance, per-step visual QC, or an HTML/PDF analysis report, so those features are not found; the corresponding value-history criterion is not claimed because the converter neither filters nor imputes values.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TRN-PRV-VALUE | not claimed | The converter neither filters nor imputes values and records no per-value history. See 1. |
| TRN-PRV-STEP | ✓ | Each processing step's rule, plan, preparation and inputs, plus search parameters, are recorded with the output. See 2. |
| TRN-STD-REPRO | not claimed | No associated publication of the tool makes performance claims that would need reproduction code. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| per-value filtering and imputation provenance | not found | |
| automated per-step visual QC | not found | |
| analysis report (HTML or PDF) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| per-step provenance recording | [apb2 convert / ParserCollection.parse()](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/parser.py#L220-L227), [documentation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/metadata_specification.md#L64-L73) |
| machine-readable result summary | [write_parsed_levels() / sidecar_path()](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/formats.py#L122-L163), [documentation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L42-L56) |

# Details

## 1. TRN-PRV-VALUE: per-value history

The criterion asks whether the output records each value's history (observed, filtered, imputed). apb2 is a converter: it reads a vendor quantification table and writes an AnnData/MuData (or Parquet/DuckDB) result, and it does not filter or impute individual values. The README states that "It only converts, so normalization, aggregation and statistics stay with the packages above" ([README.md](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L69)).

What the tool does record about a level is field- and count-level, not per-value. The conversion record carries `unknown_mod_tokens`, `layer_diagnostics.unreadable_numeric` (a cell count, distinct-token count and up to five example tokens), `uninformative_fields` (single-valued and effectively-empty columns/layers left out), and `var_disagreements` ([conversion_record.py](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/conversion_record.py#L14-L65)). Unreadable numeric cells are counted and sampled, not recorded per value ([value_parsing.py](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/value_parsing.py#L182-L201)).

The sidecar representation explicitly excludes matrix cells and complete observation/variable rows, so it is not a per-value record either ([result_io.md](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L52)). Because the tool never filters or imputes values and records no per-value history, the criterion concerns a capability the tool does not offer in this part.

## 2. TRN-PRV-STEP: processing steps and parameters recorded with the output

The converter records the processing steps and their parameters with the result. At the root `parse` record, `provenance.input_files` holds one record per input file (role, base name, size, sha256, compression, format, and for tables nrows/ncols/columns), and `provenance.search_parameters.parameters` holds the typed search parameters ([metadata_specification.md](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/metadata_specification.md#L64-L73)).

The root `input_files` is assembled in the parser ([parser.py](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/parser.py#L220-L227)), the typed parameters come from `ParameterFile.provenance()` ([compile.py](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/compile.py#L91-L93)), and the per-level `parse` record carries `rule_json`, `plan_json`, `input_preparation` and `sample_annotation_matching` ([parse_rule_facade.py](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_rule_facade.py#L627-L635), [source_resolution.py](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/source_resolution.py#L227-L271), [prepare_source.py](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/prepare_source.py#L133-L140)). The result_io page confirms the input-file and search-parameter records are exposed in the sidecar at `root.apb.parse.provenance.input_files` and `.search_parameters` ([result_io.md](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L54)).

apb-fasta records the same way: each operation writes `schema_version`, per-operation `provenance`, a `result`, a `summary` and `details` ([integration.py](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/src/apb_fasta/integration.py#L296-L311)), including the FASTA sources' base names and checksums ([integration.py](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/src/apb_fasta/integration.py#L266-L280)). The metadata specification lists the `fasta` producer's fields (schema_version, provenance per operation, result, summary, details) ([metadata_specification.md](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/metadata_specification.md#L50-L58)). The criterion is met.

## 3. TRN-STD-REPRO: code to reproduce publication results

G1.5 asks that software include all code necessary to reproduce results which form the basis of performance claims made in associated publications. The repositories reference no publication of the tool itself that makes performance claims: the CITATION.cff and README point to the ProteoBench preprint, which is about ProteoBench, and to the WOMBAT-P paper, which is about WOMBAT-P ([README.md](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L75), [CITATION.cff](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/CITATION.cff#L25-L27)). With no associated publication making performance claims, the criterion concerns a capability the tool does not claim here.

The repository does ship benchmark scripts and recorded results in `documentation/benchmarks/`, but two of them no longer run and the README states so explicitly: the `long_table_conversion.py` section times a module (`parse_quant/table_conversion.py`) that no longer exists, and `parser_v2_stages.py` no longer runs because its import of `RawLayerTable` fails ([benchmarks/README.md](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/documentation/benchmarks/README.md#L3)). These historical results are not tied to a publication, so they do not change the verdict.

# Defects noticed

- The repository ships `documentation/benchmarks/parser_v2_stages.py` and `documentation/benchmarks/long_table_conversion.py`, which import symbols/modules that no longer exist (`RawLayerTable`, `parse_quant/table_conversion.py`), so they no longer run, while their historical results remain displayed in the benchmarks README. The README acknowledges this ("Two sections below are historical..."). See [benchmarks/README.md](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/documentation/benchmarks/README.md#L3), [parser_v2_stages.py](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/documentation/benchmarks/parser_v2_stages.py#L35-L36).

# Not run

- External publications about the tool beyond those referenced inside the repositories could not be consulted; the network was used only to clone the three repositories.
- The tool's own code, tests and benchmark scripts were read but never executed, per the review ground rules, so the breakage of the two benchmark scripts is reported as read from the code and the README, not from running them.
