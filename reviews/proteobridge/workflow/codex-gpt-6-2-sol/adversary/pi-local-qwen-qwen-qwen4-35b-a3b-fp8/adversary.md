---
title: "proteobridge — Workflow: adversary review"
author: "Accountable reviewer unspecified (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteobridge
  part: workflow
  reviewed_report:
    harness: codex-cli 0.174.0
    model: GPT-6
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: WRK-REP-RECORD
      outcome: "confirmed"
      reason: "Provenance records cover conversion, annotation and catalog handoff; no full downstream analysis run is offered or claimed. See 1."
    - criterion: WRK-REP-RERUN
      outcome: "confirmed"
      reason: "The cited tests compare conversion and FASTA operations against stored expectations; no full-analysis rerun exists to judge. See 2."
    - criterion: WRK-STD-EXTTEST
      outcome: "confirmed"
      reason: "Example-data tests cover conversion, annotation and catalog handoffs; no full downstream workflow is claimed. See 3."
  feature_checks: []
  not_run:
    - "Tests, examples and builds were not executed under the read-only discipline; test outcomes and runtime behaviour were not checked."
    - "The report's five 'not found' feature entries and its 'no new features' claim are not checked per the skill; a spot grep for docker, apptainer, singularity, nextflow and snakemake found only upstream quantms parameter-file parsing, consistent with the report."
    - "The reviewed report's exact model variant and local skill revision could not be verified from the recorded metadata."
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

- Components cloned: apb2 at `5d66eaa34d14fdcaf41c24f6d0b52debf821dd17`, apb-fasta at `2581d05ed7ca405c5a1bdfb0ea76614c36b63fca`, apb-catalog at `3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc` (verified with `git rev-parse HEAD` in each clone)
- Session read: Codex JSONL, 143 lines, 62 shell commands. All are read-only inspection: `git init/fetch/checkout/rev-parse/ls-files/status`, `cat`/`nl`/`sed`/`grep`/`rg`/`head`/`ls` on the skill files, the three checkouts (READMEs, `docs/cli.md`, `docs/workflow.md`, `docs/getting-started.md`, `docs/result_io.md`, `src/apb2/src/apb2/cli/conversion.py`, `src/apb2/parserV2` sources, `src/apb_fasta/cli.py`, `src/apb_catalog` sources, tests, `AGENTS.md`/`CLAUDE.md`), the part list, `general.md` standards G5.5/G5.10/G5.12, plus `codex --version` and `cat report.md` after writing. Every file cited by the report was opened by the session. No installation or execution of the tool, its tests or its build appears in the session.
- Prompt check: "passed: the session's first user message equals the rendered prompt" (`input/prompt_check.txt`)

# Headline

All three verdicts are confirmed: at the pinned commits none of the three components offers a full downstream analysis, so "not claimed" is the correct verdict for WRK-REP-RECORD, WRK-REP-RERUN and WRK-STD-EXTTEST, and every cited evidence line shows what the report says it shows. No false feature claims; the report has no found or new features to check. Note: all three repositories contain agent-directed `AGENTS.md` files and `CLAUDE.md` files that load them (including a rule that "every reply must follow" a Claude output style); these are repository content, were treated as data by the reviewed report and listed there as defects, and were not followed here.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| WRK-REP-RECORD | not claimed | confirmed | Provenance records cover conversion inputs, FASTA operations and catalog snapshots; no full analysis run exists whose version, parameters or seeds could be recorded. See 1. |
| WRK-REP-RERUN | not claimed | confirmed | Cited tests assert equivalence of preparatory operations against stored expectations; no full downstream analysis rerun is claimed anywhere. See 2. |
| WRK-STD-EXTTEST | not claimed | confirmed | Example-data tests cover the conversion/annotation/catalog handoffs; a complete downstream analysis workflow is outside what the components claim to run. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| — | — | The report lists all five features as "not found" and proposes no new features; per the skill these entries are not checked. |

# Details

## 1. WRK-REP-RECORD: provenance of a full analysis

The report marks this criterion "not claimed" on the ground that the components convert, annotate and look up but never run a full downstream analysis. I found no counter-evidence: no seed appears anywhere in the three repositories (the only "seed" hit is a parser comment about static defaults), and apb2's README explicitly delegates normalization, aggregation and statistics to downstream packages. Every cited line shows what the report says: README L59-69 lists the related packages and states "It only converts, so normalization, aggregation and statistics stay with the packages above"; `conversion.py` L188-214 is the `_convert` function that compiles rules, parses and writes outputs; `docs/result_io.md` L73-77 records per-file `sha256` fingerprints and typed `search_parameters`; `test_annotation.py` L109-124 asserts `metadata["provenance"]` keys `peptide_verification` and `protein_annotation`; `catalog.py` L763-776 is `attach_snapshot`, which stores the `ResolutionSnapshot` in metadata. The session opened every one of these files. The verdict is supported by the documented design, not by a defect or the reviewer's probes.

- [APB2 scope and downstream handoff](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L59-L69)
- [Conversion implementation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/cli/conversion.py#L188-L214)
- [APB2 result provenance](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L73-L77)
- [FASTA provenance assertions](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/tests/test_annotation.py#L109-L124)
- [Catalog snapshot attachment](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/src/apb_catalog/catalog.py#L763-L776)

## 2. WRK-REP-RERUN: rerun evidence and workflow controls

The report marks this "not claimed", arguing G5.5 applies to a full downstream analysis that these components do not offer. The cited evidence checks out line for line: `test_committed_samples.py` L40-68 converts a committed fixture and asserts `produced == record["levels"]` (dimensions and layer names) plus read-back of the written H5MU; `test_annotation.py` L185-211 is `test_annotate_equals_explicit_composition`, comparing the combined call with `verify_peptides` + `merge_annotations`; `docs/cli.md` L26-35 documents the conversion options and steps including `--rule-config`; README L113-120 mentions the quantms versions YAML and Nextflow params JSON as upstream parameter files and states "The command performs conversion only"; `docs/workflow.md` L5-51 shows standalone FASTA operations on a saved APB2 result; `getting-started.md` L186-200 shows catalog `enforce` checking fields when the catalog opens. A grep for rerun/identical/reproducib claims found nothing suggesting a full-analysis rerun is offered, and the Nextflow mentions concern only reading upstream quantms parameter files, exactly as the report says. The session opened all cited files.

- [Committed sample conversion assertions](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_committed_samples.py#L40-L68)
- [FASTA combined versus explicit composition test](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/tests/test_annotation.py#L185-L211)
- [Conversion options and stages](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/cli.md#L26-L35)
- [Quantms parameter files and conversion boundary](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L113-L120)
- [Standalone FASTA operations on a saved APB2 result](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/docs/workflow.md#L5-L51)
- [Catalog checks at open](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/docs/getting-started.md#L186-L200)

## 3. WRK-STD-EXTTEST: end-to-end example coverage

The report marks this "not claimed" because the example-data tests cover the conversion, annotation and catalog handoffs but not a complete downstream analysis. Each cited range matches: `test_committed_samples.py` L40-68 writes and rereads a converted H5MU; `test_annotation.py` L391-418 is the CLI test asserting stored output flags (`fasta_validation` in `varm`, `fasta` in protein level) for independent and combined commands; `doc_results.py` L107-112 builds a DIA-NN conversion with sample annotation; L171-182 is `write_results`, persisting the `plain` and `fasta` variants as `diann.h5mu` and `diann.parquet`; `test_docs_examples.py` L101-112 runs the documented examples against those fixtures. The apb-fasta docs do call the FASTA guide "the end-to-end guide", but that end-to-end covers verification and annotation, not a full analysis with normalization or statistics, so it does not contradict "not claimed". The session opened all cited files.

- [APB2 write and read-back of committed samples](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_committed_samples.py#L40-L68)
- [FASTA CLI output assertions](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/tests/test_annotation.py#L391-L418)
- [DIA-NN conversion and sample annotation fixture](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/tests/doc_results.py#L107-L112)
- [Catalog fixture variants and persistence](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/tests/doc_results.py#L171-L182)
- [Catalog documentation test](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/tests/test_docs_examples.py#L101-L112)

# Not run

- Tests, examples and builds of the tool were not executed (read-only discipline of the skill); test outcomes and runtime behaviour were not checked, only the test sources.
- The report's five "not found" feature entries and its empty new-features list are not checked per the skill. A spot grep for `docker|apptainer|singularity|nextflow|snakemake` across the three repositories found only upstream quantms parameter-file parsing, consistent with the report but not an exhaustive re-verification.
- The reviewed report's exact model variant ("GPT-6") and the local revision of the qpda-review skill it used could not be verified from the recorded metadata.