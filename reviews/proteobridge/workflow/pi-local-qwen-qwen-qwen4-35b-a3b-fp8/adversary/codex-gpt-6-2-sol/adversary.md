---
title: "proteobridge — Workflow: adversary review"
author: "Codex (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteobridge
  part: workflow
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: Codex version unavailable
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: WRK-REP-RECORD
      outcome: "disputed"
      reason: "The stack-wide version claim overlooks the installed apb-catalog version persisted with resolution snapshots. See 1."
    - criterion: WRK-REP-RERUN
      outcome: "confirmed"
      reason: "The cited tests check one conversion or projection against expectations, and the documentation provides no full rerun comparison. See 2."
    - criterion: WRK-STD-EXTTEST
      outcome: "confirmed"
      reason: "Committed vendor samples exercise conversion through a persisted result in the test suite configured for CI. See 3."
  feature_checks:
    - label: "pre-execution parameter validation"
      outcome: "confirmed"
      reason: "The convert command rejects invalid options before dispatch and documents those failures. See 4."
    - label: "re-entry or restart from any step"
      outcome: "false claim"
      reason: "File handoffs work between compatible stages, but the claimed arbitrary chaining fails when the combined FASTA command repeats an operation. See 5."
  not_run:
    - "Tool installation, execution, tests, scripts, examples and builds were outside the inspection scope."
    - "CI outcomes and execution against the external vendor corpus were not verified. The workflow and corpus skip logic were inspected statically."
    - "The Codex harness version and exact model identifier were not exposed in the session context."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: proteobridge
> Part: workflow
> Components, each to be cloned at the given version:
> - apb2: https://github.com/anndata-omics-bridge/apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17
> - apb-fasta: https://github.com/anndata-omics-bridge/apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca
> - apb-catalog: https://github.com/anndata-omics-bridge/apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17, apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca, apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc.
- Session read: The pi tool calls and results show the three pinned checkouts via `git init`, `fetch`, `checkout` and `rev-parse`. The reviewer opened the review skill, part list, report template, general standards and all three READMEs. Shell reads used `ls`, `find`, `grep`, `sed`, `nl`, `head` and `wc` to inspect apb2 CLI, conversion, detection, provenance and representation code, its workflow and metadata docs, vendor parser and join code, the conversion, CLI, integration, fixture and representation tests, the Makefile and CI workflow. The reviewer inspected apb-fasta CLI, API, integration and results code, workflow and results docs and annotation test excerpts. The apb-catalog inspection chiefly listed and searched sources, docs, tests and CI. The report’s supposedly verbatim command list abbreviates commands and omits, among others, the committed-sample test read, the Python read of FragPipe’s `expected.json`, and the Python and Ruby checks of report YAML. The session also records `date`, an environment query, `pi --version`, and report writes, edits and reads. No run or installation of a reviewed tool is visible.
- Prompt check: “passed: the session's first user message equals the rendered prompt”

# Headline

Two verdicts are confirmed, one is disputed, and one of the two found feature claims is false as written. The original session shows no installation or execution of a reviewed tool, and all three repositories contain agent-facing instructions in `AGENTS.md`, including development and test commands.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| WRK-REP-RECORD | ✗ | disputed | The stack-wide version claim overlooks the installed apb-catalog version persisted with resolution snapshots. See 1. |
| WRK-REP-RERUN | ✗ | confirmed | The cited tests check one conversion or projection against expectations, and the documentation provides no full rerun comparison. See 2. |
| WRK-STD-EXTTEST | ✓ | confirmed | Committed vendor samples exercise conversion through a persisted result in the test suite configured for CI. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| pre-execution parameter validation | confirmed | The convert command rejects invalid options before dispatch and documents those failures. See 4. |
| re-entry or restart from any step | false claim | File handoffs work between compatible stages, but the claimed arbitrary chaining fails when the combined FASTA command repeats an operation. See 5. |

# Details

## 1. WRK-REP-RECORD: catalog snapshots contain the installed package version

The APB2 metadata contract and conversion test substantiate the input digests and typed vendor parameters. The vendor version field is optional. The tested root record and listed persistence-format versions provide no apb2 package version. The cited FASTA line records the dependency version specifically for peptide properties, while FASTA verification and protein annotation have their own source and settings provenance.

The report’s stack-wide explanation is too broad. The documented catalog snapshot path attaches a JSON record to a result and persists it across formats. The snapshot constructor includes a producer whose version comes from installed `apb-catalog` package metadata. The original session did not inspect that code. The missing converter and FASTA annotator package versions can still support a negative judgment on complete workflow provenance.

- [APB2 conversion provenance contract](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/metadata_specification.md#L64-L73)
- [Optional vendor software version](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/search_parameters/model.py#L115-L125)
- [FASTA provenance by operation](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/docs/results.md#L62-L66)
- [Installed catalog producer version](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/src/apb_catalog/snapshot.py#L21-L38)
- [Catalog snapshot construction](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/src/apb_catalog/catalog.py#L271-L281)
- [Documented snapshot persistence](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/docs/api.md#L182-L191)

## 2. WRK-REP-RERUN: fixture expectations omit rerun identity

The reviewer opened the projection test and the committed-sample test and used a Python file read to display the exact FragPipe JSON cited. The projection test calls `project_result` once. The sample test calls conversion once per fixture and compares observation and variable counts and layer names with recorded expectations. Those checks exercise reproducible aspects of the output. I found no workflow-level test or documented procedure that runs the same inputs and parameters again and compares the results. G5.5 addresses fixed seeds in correctness tests. The inspected workflow sources show deterministic sampling for sidecar statistics and no random seed requirement for that operation.

- [Single representation projection](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/io/test_json_representation.py#L187-L204)
- [Single conversion and fixture comparison](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_committed_samples.py#L39-L64)
- [FragPipe expected dimensions and layers](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/data/fragpipe/expected.json#L6-L17)
- [Documented deterministic sampling](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L48-L50)

## 3. WRK-STD-EXTTEST: committed-sample conversion is in the CI suite

The session shows reads or targeted searches for all six cited files. The committed-sample test converts real vendor-export excerpts, reopens the generated H5MU and checks declared fields and flag types. The DIA-NN test exercises the command implementation and reads its output. CI configures pytest across Linux, macOS and Windows. The corpus fixtures skip when the local export is absent, and the fixtures and Makefile document how the corpus is supplied. This supports the criterion and the opt-in execution pattern in G5.10. The corpus setup documentation covers part of G5.12, with resource and runtime requirements unspecified in the cited material.

The report also credits both downstream components with CLI tests on synthetic APB2 artifacts. The FASTA command test does use a synthetic persisted artifact. The cited review session only listed catalog test files and their names. The catalog CLI tests inspected here exercise catalog coverage and field metadata, so they provide no evidence of a single integration test that takes the vendor sample through conversion, annotation and lookup.

- [End-to-end conversion and persisted output assertions](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_committed_samples.py#L39-L72)
- [DIA-NN command test](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_cli.py#L99-L111)
- [CI test matrix](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/.github/workflows/quality.yml#L39-L67)
- [Opt-in corpus location](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/fixtures.py#L1-L7)
- [Corpus skip diagnostic](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/fixtures.py#L223-L228)
- [FASTA CLI artifact test](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/tests/test_annotation.py#L391-L418)
- [Catalog CLI coverage test](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/tests/test_cli.py#L41-L48)

## 4. pre-execution parameter validation: conversion options are checked before dispatch

The cited CLI checks reject an already-suffixed output, an existing timings path and a missing selection option on the packaged-rule route. The docs list the corresponding exit codes. Packaged-rule detection checks the version pattern when version evidence is available. The invalid-parameters test checks exit status, while the entry point itself establishes the ordering of the option checks. The FASTA commands also check the target before reading inputs, and validate the supplied input before writing.

- [Pre-dispatch conversion checks](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/cli/app.py#L73-L114)
- [Documented exit behavior](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/cli.md#L66-L71)
- [Version admission for packaged rules](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/detect_document.py#L215-L226)
- [FASTA target checks](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/src/apb_fasta/cli.py#L96-L100)

## 5. re-entry or restart from any step: FASTA chaining has operation prerequisites

The APB2 evidence and README establish reformatting from a persisted result. The independent FASTA commands also accept persisted results, and the two distinct operations can be composed in either order. The report goes further by asserting all three FASTA commands can be chained in any order. The combined `run` always starts with peptide verification and then merges annotations. Repeating an applied operation is explicitly refused, so `run` cannot pick up after a completed verification and execute only the outstanding merge. The cited FASTA documentation range shows how to load a written result, and the later documentation shows composition of distinct operations. The narrower intermediate-file handoff is real.

- [Documented reformat from a persisted result](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L122-L130)
- [Combined FASTA CLI dispatch](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/src/apb_fasta/cli.py#L69-L93)
- [Combined FASTA operation order](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/src/apb_fasta/api.py#L124-L127)
- [Distinct FASTA operations compose in reverse order](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/tests/test_annotation.py#L232-L239)
- [Documented rejection of repeated operations](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/docs/results.md#L64-L66)

# Not run

- Tool installation, execution, tests, scripts, examples and builds were outside the inspection scope.
- CI outcomes and execution against the external vendor corpus were not verified. The workflow and corpus skip logic were inspected statically.
- The Codex harness version and exact model identifier were not exposed in the session context.
