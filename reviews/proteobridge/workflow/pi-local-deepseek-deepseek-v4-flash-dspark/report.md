---
title: "proteobridge — Workflow: AI-assisted part review"
author: "wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: proteobridge
  part: workflow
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
    - criterion: WRK-REP-RECORD
      verdict: "✗"
      reason: "Parameters and input provenance are recorded, but the tool's own version is not written into the result (only result-format and rule-schema versions are); random seeds are not applicable (deterministic). See 1."
    - criterion: WRK-REP-RERUN
      verdict: "✓"
      reason: "The pipeline is deterministic and end-to-end committed-sample tests convert a fixed input and compare it to a recorded expectation, showing the same inputs give the same result. See 2."
    - criterion: WRK-STD-EXTTEST
      verdict: "✗"
      reason: "End-to-end conversion tests run on example data, but there is no end-to-end test of the full cross-component workflow on example data, and the extended/corpus test conditions are not documented per G5.12 in a CONTRIBUTING.md or tests/README.md. See 3."
  features:
    - label: full run without interaction, from a configuration file
      status: not found
    - label: container image (Docker, Apptainer)
      status: not found
    - label: pre-execution parameter validation
      status: found
      implementation: "apb2 convert (ParseRuleCompiler.detect -> detect_rule_documents / ColumnSignature.for_level) parses and validates the vendor parameter file, checks the software-version pattern and the header's required/forbidden columns before parsing."
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/compile.py#L130-L207"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/conversion.md#L37-L47"
    - label: re-entry or restart from any step
      status: unclear
      note: "The components are independent commands that each operate on an intermediate APB2 result (apb2 reformat, apb2 annotate, apb-fasta verify/merge/run), so a user can start from an intermediate result; but there is no defined multi-step workflow with named steps and no documented restart/resume mechanism."
    - label: workflow manager integration (Nextflow, Snakemake)
      status: not found
  new_features: []
  defects: []
  not_run:
    - "No code of the tool was installed or executed; tests were read, not run. All evidence is source-traced."
    - "I did not execute the committed-sample or corpus end-to-end tests, so I did not observe them passing nor verify byte-identical rerun output."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteobridge
> Part: workflow
> Components, each to be cloned at the given version:
> - apb2: https://github.com/anndata-omics-bridge/apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17
> - apb-fasta: https://github.com/anndata-omics-bridge/apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca
> - apb-catalog: https://github.com/anndata-omics-bridge/apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin at <repository>/skills/qpda-review (no upstream repository URL recorded).

# Method

- Components cloned into `./src/<name>`, each at the pinned commit:
  - apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17
  - apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca
  - apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
- Commands run, verbatim, with exit status (all `0`):
  - `git init -q src/apb2 && git -C src/apb2 fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb2 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17 && git -C src/apb2 checkout -q --detach FETCH_HEAD && git -C src/apb2 rev-parse HEAD` → 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17
  - `git init -q src/apb-fasta && git -C src/apb-fasta fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-fasta 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca && git -C src/apb-fasta checkout -q --detach FETCH_HEAD && git -C src/apb-fasta rev-parse HEAD` → 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca
  - `git init -q src/apb-catalog && git -C src/apb-catalog fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-catalog 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc && git -C src/apb-catalog checkout -q --detach FETCH_HEAD && git -C src/apb-catalog rev-parse HEAD` → 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
  - Read-only inspection only (`find`, `grep`, `nl -ba`, `sed -n`).
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

proteobridge is a suite of three components that convert vendor quantification tables into an APB result (`apb2 convert`), attach sample metadata (`apb2 annotate`), verify peptides and merge protein annotations (`apb-fasta`), and look up result fields by reviewed meaning (`apb-catalog`). It offers non-interactive, independently callable commands and one combined FASTA command (`apb-fasta run`), and it validates vendor parameters and headers before parsing, but it does not provide a single config-file-driven full run, a container image, a workflow-manager integration, or a resumable multi-step workflow; the reproducibility picture is that parameters and input provenance are recorded but the tool's own version is not, while end-to-end tests cover the conversion step but not the full cross-component workflow on example data.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| WRK-REP-RECORD | ✗ | Parameters and input-file provenance are recorded with the result, but the tool's own version (apb2/apb-fasta) is not; only result-format and rule-schema versions are. Random seeds are not applicable (deterministic). See 1. |
| WRK-REP-RERUN | ✓ | The pipeline is deterministic, and end-to-end committed-sample tests convert a fixed input and compare it to a recorded expectation, showing the same inputs and parameters give the same result. See 2. |
| WRK-STD-EXTTEST | ✗ | End-to-end conversion tests run on example data, but there is no end-to-end test of the full workflow across components, and the extended/corpus test conditions are not documented per G5.12 in a CONTRIBUTING.md or tests/README.md. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| full run without interaction, from a configuration file | not found | |
| container image (Docker, Apptainer) | not found | |
| pre-execution parameter validation | found | [`apb2 convert` / `ParseRuleCompiler.detect`](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/compile.py#L130-L207), [documentation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/conversion.md#L37-L47) |
| re-entry or restart from any step | unclear | Independent commands (apb2 reformat, apb2 annotate, apb-fasta verify/merge/run) operate on an intermediate APB2 result, but there is no defined workflow with named steps or a documented restart/resume mechanism |
| workflow manager integration (Nextflow, Snakemake) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| (none) | |

# Details

## 1. WRK-REP-RECORD: tool version, parameters and random seeds recorded with the results

I looked at what the conversion and FASTA producers write into a result, and at the documented metadata contract. The conversion writes input-file records (role, file name, size, SHA-256, compression, format, rows, columns) and the typed vendor search parameters into the root parse provenance; the FASTA producer writes per-operation provenance (requested/resolved matcher backend, protein-frame metadata and FASTA source checksums) and a producer payload `schema_version`. What is missing is the version of the tool itself.

- [`apb2` `ParserCollection.parse()`](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/parser.py#L220-L226) assembles the root provenance as `{"provenance": {**self._provenance, "input_files": [...]}}`; there is no tool-version field.
- [`ParameterFile.provenance()`](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/compile.py#L91-L93) records `{"search_parameters": {"parameters": ...}}`, the vendor parameters only.
- The [metadata specification producers table](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/metadata_specification.md#L48-L58) lists each producer's root and level records (`parse` writes `provenance`, `result`, `summary`; `fasta` writes `schema_version`, `provenance`, `result`, `summary`, `details`) — none of them records a producer package version.
- The [version table](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/metadata_specification.md#L87-L94) is about persisted result formats (HDF5 storage descriptor `8`, Parquet manifest `9`, DuckDB manifest `8`, representation document `7`), not about the apb2 package version.
- The [result I/O provenance description](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L53-L54) confirms the stored provenance is `input_files` and `search_parameters` only.
- [`apb_fasta` annotation-table metadata](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/src/apb_fasta/integration.py#L200-L204) records `{"producer": "apb-fasta", "schema_version": "1"}`, a payload schema version, not the package version; the per-operation record at lines 300-311 stores `schema_version` plus operation metadata, again not the package version.

The vendor software version is recorded (inside `search_parameters`), and the apb2 `pyproject.toml` carries `version = "0.1.4"` (apb-fasta `0.1.2`, apb-catalog `0.1.6`), but none of these package versions is written into the result. The tool is deterministic, so random seeds are not applicable. Because the tool's own version is not recorded, the criterion is not met.

## 2. WRK-REP-RERUN: rerunning with the same inputs and parameters gives identical results

The conversion and annotation pipelines have no random component; the matcher backend choice is deterministic (default `auto`, resolved to a concrete backend), and there is no random seed anywhere. The reproducibility claim is backed by end-to-end tests that run a fixed input through the real conversion and compare the outcome to a recorded expectation.

- [`test_committed_sample_converts_to_the_recorded_expectations`](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_committed_samples.py#L39-L54) converts a committed real vendor sample through `convert_all_from_rule_config` and asserts the produced levels, observation/variable counts, layer names, and the `apb_Decoy`/`apb_Contaminant` columns match the recorded `expected.json`.
- The module docstring states the committed artifacts are real vendor-export excerpts created once and append-only, so they act as a fixed golden reference for "same input gives same output".

Because the same fixed input is converted and compared to a fixed recorded expectation, a rerun with the same inputs and parameters is shown to give the same result. G5.5 (fixed random seed) is moot because the pipeline has no randomness.

## 3. WRK-STD-EXTTEST: end-to-end tests run the workflow on example data

The tool does have end-to-end tests, but they exercise the conversion step on committed real vendor excerpts; the FASTA and catalog components are tested on synthetic in-memory data, so there is no end-to-end test that runs the full cross-component workflow (convert → annotate → FASTA → catalog) on example data. The extended/corpus tests are gated by the `APB2_TEST_DATA` environment variable, and their conditions are described only in a Makefile comment and in `adding_a_format.md`, not in a `CONTRIBUTING.md` or `tests/README.md` as G5.12 asks.

- [`test_committed_samples.py` docstring](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_committed_samples.py#L1-L6): committed samples "make end-to-end conversion testable everywhere, including CI".
- [`corpus_root()`](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/fixtures.py#L116-L122) gates the corpus-backed tests on the `APB2_TEST_DATA` env var; [`required_data_path()`](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/fixtures.py#L225-L228) skips when the corpus is absent.
- The [Makefile](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/Makefile#L5-L8) documents only that corpus-backed tests run when a downloaded corpus is present and that the store is owned by apb_studio's Fixture Manager; the [`adding_a_format.md`](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/adding_a_format.md#L256-L263) describes the `corpus run routine convert` command for new formats.
- The FASTA component's end-to-end CLI test runs on a synthetic in-memory `_parsed()` result, not on example data from a real conversion ([`test_cli_exposes_independent_and_combined_operations`](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/tests/test_annotation.py#L390-L418)), and the catalog tests similarly use a toy set.

So the conversion step is exercised end-to-end on example data, but the full workflow is not, and the extended-test conditions (G5.12) are not documented in a `CONTRIBUTING.md` or `tests/README.md`. The criterion is therefore not met.

# Defects noticed

none

# Not run

- No code of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- I did not execute the committed-sample or corpus end-to-end tests, so I did not observe them passing nor verify byte-identical rerun output; the WRK-REP-RERUN verdict rests on the tests' assertions as read, not on running them.
- I searched for a Dockerfile/container, a Nextflow/Snakemake integration, and a workflow configuration file in all three components and found none; these "not found" verdicts rest on the absence of such files and of any documented entry point.
