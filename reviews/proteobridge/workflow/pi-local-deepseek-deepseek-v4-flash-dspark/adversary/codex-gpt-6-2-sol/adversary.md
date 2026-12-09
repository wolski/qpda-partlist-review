---
title: "proteobridge — Workflow: adversary review"
author: "wolski (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteobridge
  part: workflow
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: Codex (version unavailable)
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: WRK-REP-RECORD
      outcome: "confirmed"
      reason: "The result metadata records vendor parameters and schema versions but omits the producing package versions. See 1."
    - criterion: WRK-REP-RERUN
      outcome: "disputed"
      reason: "The cited test runs one conversion and compares a summary, leaving result identity across runs unestablished. See 2."
    - criterion: WRK-STD-EXTTEST
      outcome: "confirmed"
      reason: "The closest cross-component example test runs conversion, annotation and catalog lookup with simulated FASTA output. See 3."
  feature_checks:
    - label: pre-execution parameter validation
      outcome: "confirmed"
      reason: "The parameter-backed CLI path parses and validates vendor parameters before quantitative parsing. See 4."
  not_run:
    - "Runtime behavior, test pass status and equality of rerun outputs were not independently checked because the skill requires static inspection."
    - "The corpus was not fetched or run because the skill requires static inspection of the pinned repositories."
    - "The exact Codex harness version and model deployment ID were unavailable in the session metadata."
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

- Components cloned: apb2 at `5d66eaa34d14fdcaf41c24f6d0b52debf821dd17`, apb-fasta at `2581d05ed7ca405c5a1bdfb0ea76614c36b63fca`, and apb-catalog at `3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc`. Each detached HEAD matched the requested commit.
- Session read: the pi tool calls and results show successful pinned Git checkouts, repository inventories and searches, source and documentation reads, and report-only writes and validation.
  - Review materials opened: the review skill, part list, report template, general standards and generated `report.md`.
  - apb2 files opened: `README.md`, `CONTRIBUTING.md`, `Makefile`, `.github/workflows/quality.yml`, and `docs/{index,cli,conversion,metadata_specification,result_io,adding_a_format,quickstart}.md`. Source reads covered `cli/app.py`, `parserV2/{compile,detect_document}.py`, `parserV2/parse_quant/{parser,conversion_record}.py`, and its `io/{json_representation,anndata_writer,metadata}.py`. The session also opened `tests/parserV2/{test_committed_samples,test_integration,test_cli,fixtures}.py` and `tests/parserV2/io/test_json_representation.py`.
  - apb-fasta files opened: `README.md`, `docs/{workflow,index,cli,api}.md`, `src/apb_fasta/{api,cli,integration}.py` and `tests/{test_api,test_annotation}.py`. The catalog reads opened `README.md` and `docs/getting-started.md` and searched test names. The reviewer also searched package versions, configuration, containers, workflow engines, reproducibility, corpus gating and cross-component references.
  - The shell calls used Git for the checkouts and commands such as `find`, `grep`, `nl`, `sed` and `cat` for inspection. They also queried the date, environment and pi version, then ran Python and Ruby checks on `report.md`. Every cited file was opened in the session. The report's read-only summary omits the harness queries and report checks. No call installed or executed proteobridge.
- Prompt check: “passed: the session's first user message equals the rendered prompt”

# Headline

Two verdicts are confirmed and one is disputed. The single found feature is confirmed, with zero false feature claims. All three repositories contained coding-agent instructions in `AGENTS.md` and `CLAUDE.md`, which were treated as repository text.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| WRK-REP-RECORD | ✗ | confirmed | The result metadata records vendor parameters and schema versions but omits the producing package versions. See 1. |
| WRK-REP-RERUN | ✓ | disputed | The cited test runs one conversion and compares a summary, leaving result identity across runs unestablished. See 2. |
| WRK-STD-EXTTEST | ✗ | confirmed | The closest cross-component example test runs conversion, annotation and catalog lookup with simulated FASTA output. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| pre-execution parameter validation | confirmed | The parameter-backed CLI path parses and validates vendor parameters before quantitative parsing. See 4. |

# Details

## 1. WRK-REP-RECORD: Producer package versions

The session opened every cited source and documentation range. APB2 feeds typed vendor search parameters into the compiled parser and merges that provenance with input-file records. The metadata specification identifies producer payloads and their independently versioned schemas. The result I/O passage locates the two root parse provenance records without defining the entire metadata contract. The FASTA annotation table and operation record carry a producer name or schema identifier. The peptide-properties operation also records the installed `protein-fasta` dependency version, while the result still omits the `apb-fasta` package version. A search through the producer source found no persisted APB2 package version. This omission is sufficient for the negative verdict.

- [Root parse provenance](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/parser.py#L220-L226)
- [Vendor parameters](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/compile.py#L91-L93)
- [Provenance passed into the parser collection](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/compile.py#L387-L392)
- [Producer metadata contracts](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/metadata_specification.md#L48-L58)
- [Persisted format versions](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/metadata_specification.md#L87-L94)
- [Result I/O provenance](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L53-L54)
- [FASTA table metadata](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/src/apb_fasta/integration.py#L200-L204)
- [FASTA operation metadata](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/src/apb_fasta/integration.py#L300-L311)
- [Dependency version in peptide-properties provenance](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/src/apb_fasta/integration.py#L230-L253)

## 2. WRK-REP-RERUN: One conversion and selected assertions

The reviewer opened the committed-sample test. Its cited lines 39–54 read the expected JSON and call conversion once. The assertions after the cited range compare the observation and variable counts and layer names with that JSON. They separately require the flags to be Boolean and non-null and check declared column and layer names. These checks can pass with different flag values or different quantitative matrices. The FASTA composition test compares selected annotation outputs from the combined and separate calls, which supplies narrower evidence for that step. I found no test or documented procedure establishing identical results across a second workflow run with the same inputs and parameters. G5.5 addresses fixed seeds in correctness tests and supplies no evidence of equality here.

- [One committed-sample conversion](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_committed_samples.py#L39-L54)
- [Summary and output checks](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_committed_samples.py#L56-L72)
- [Combined versus separate FASTA operations](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/tests/test_annotation.py#L185-L205)

## 3. WRK-STD-EXTTEST: Cross-component coverage and the corpus gate

The reviewer opened every linked range. The committed excerpts test APB2 conversion. The FASTA CLI test loads a serialized synthetic APB2 result and exercises its operations against a fixture FASTA. The catalog documentation tests come closer to covering the full workflow than the report suggests. Their example fixture runs real APB2 conversion and sample annotation against a synthetic DIA-NN report, then fabricates the FASTA output tables and operation records before catalog lookup. Synthetic example data can satisfy the criterion. The missing execution of FASTA in that chain sustains the negative verdict.

The corpus tests use the same pytest suite and are gated by `APB2_TEST_DATA`, a store index and an available export. G5.12 gives `CONTRIBUTING.md` and `tests/README.md` as examples of where to document prerequisites. APB2's contributing guide points to the format-development guide, and the Makefile and changelog document the default store and skipping behavior. The absence of a dedicated section in either named file does not independently establish the reported G5.12 shortfall.

- [Committed conversion examples](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_committed_samples.py#L1-L6)
- [Corpus store gate](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/fixtures.py#L116-L122)
- [Skip when no matching export exists](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/fixtures.py#L225-L228)
- [Makefile corpus default](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/Makefile#L5-L8)
- [Format verification instructions](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/adding_a_format.md#L256-L263)
- [Contributing guide pointer](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/CONTRIBUTING.md#L27-L31)
- [Corpus setup in the changelog](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/CHANGES.md#L394-L401)
- [FASTA CLI test](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/tests/test_annotation.py#L390-L418)
- [Real APB2 conversion and annotation of synthetic report](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/tests/doc_results.py#L107-L112)
- [Simulated FASTA result](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/tests/doc_results.py#L134-L174)
- [Use of that fixture in catalog examples](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/tests/test_docs_examples.py#L95-L112)

## 4. pre-execution parameter validation: Packaged conversion

The reviewer opened both cited ranges. On the packaged parameter-file route, the CLI builds the compiler before invoking the quantitative parser. The cited compiler range checks the level request, calls `ParameterFile.read` and dispatches rule detection. The reader converts grammar, JSON and model-validation errors to conversion errors. Detection filters candidate rules by the vendor version when a version is available. The report compresses two paths into one implementation description. Parameter-backed detection passes `KnownParameters` to level selection, while `ColumnSignature.for_level` belongs to the column-backed route and applies the declared parameter-free header signature there. The conversion docs describe the vendor, header and requested-level checks and the failure conditions.

- [CLI dispatch and processing order](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/cli/conversion.py#L175-L197)
- [Parameter reader and validation error handling](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/compile.py#L63-L89)
- [Pre-parse rule detection](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/compile.py#L130-L207)
- [Parameter-backed version screening](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/detect_document.py#L219-L235)
- [Column-backed selection](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/detect_document.py#L255-L272)
- [Parameter-free column signature](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/detect_document.py#L90-L115)
- [Conversion documentation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/conversion.md#L37-L47)

# Not run

- Runtime behavior, test pass status and equality of rerun outputs were not independently checked because the skill requires static inspection.
- The corpus was not fetched or run because the skill requires static inspection of the pinned repositories.
- The exact Codex harness version and model deployment ID were unavailable in the session metadata.
