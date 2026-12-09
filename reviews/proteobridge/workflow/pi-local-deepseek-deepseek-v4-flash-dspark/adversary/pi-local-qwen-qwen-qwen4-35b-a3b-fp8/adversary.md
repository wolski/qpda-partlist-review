---
title: "proteobridge — Workflow: adversary review"
author: "wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteobridge
  part: workflow
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: WRK-REP-RECORD
      outcome: "confirmed"
      reason: "No package version is written into any result; the cited provenance code and docs say exactly what the report claims. See 1."
    - criterion: WRK-REP-RERUN
      outcome: "confirmed"
      reason: "The cited committed-sample test converts a fixed input and compares to a recorded expectation, and no randomness exists in the sources. See 2."
    - criterion: WRK-STD-EXTTEST
      outcome: "disputed"
      reason: "The ✗ rests partly on a defect (G5.12 documentation gap) rather than on the design; G5.10/G5.12 end-to-on-example-data tests exist and skip with diagnostics, and no cross-component run on real example data exists anywhere in the suite. See 3."
  feature_checks:
    - label: pre-execution parameter validation
      outcome: "confirmed"
      reason: "ParseRuleCompiler.detect and the column-signature check exist at the pinned commit and run before parsing, as documented. See 4."
  not_run:
    - "Tests were not executed (read-only ground rule); the WRK-REP-RERUN confirmation rests on reading the test's assertions, as the report itself states."
    - "Whether any external artifact (e.g. a container registry image or a workflow-manager pipeline outside the repositories) provides a container image or workflow-manager integration could not be checked; only the three pinned repositories were inspected."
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

# Method

- Components cloned: apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17, apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca, apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc (each verified with `git rev-parse HEAD` after checkout)
- Session read: the pi session (225 lines) shows the reviewer read the qpda-review skill, part list and standards, cloned all three components, and ran only read-only inspection (`find`, `grep`, `nl -ba`, `sed -n`, `read`) over the READMEs, docs (conversion.md, result_io.md, metadata_specification.md, adding_a_format.md, quickstart.md, cli docs), CONTRIBUTING.md, Makefile, pyproject.toml, the CLI entry points, the provenance/compile/detect/parse sources, the committed-sample and fixtures test code, the apb-fasta CLI and integration sources, and catalog test files. No tool code was installed or run. Every evidence link cited in the report was opened by the session; two cited documentation ranges (`conversion.md#L37-L47`) were opened only in a final verification pass at the end of the session, and I re-opened them.
- Prompt check: "passed: the session's first user message equals the rendered prompt" (quoted from input/prompt_check.txt)

# Headline

All three verdicts were re-verified against the pinned commits and the session. WRK-REP-RECORD (✗) and WRK-REP-RERUN (✓) are confirmed: no package version reaches any result record, and the committed-sample golden test plus the absence of any randomness support the rerun claim. WRK-STD-EXTTEST (✗) is disputed as out of scope: the report's own evidence shows end-to-end tests run on example data and extended/corpus tests are gated by a flag and skip with diagnostics (G5.10/G5.11a behaviour), and the part of the verdict that says the full workflow is untested is true only by absence in this three-component snapshot — the verdict rests on a documentation defect and on components outside this part, which belongs in the report's Defects list. The one found feature (pre-execution parameter validation) is a confirmed, non-false claim. No instructions directed at reviewers or AI agents were found in the repositories.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| WRK-REP-RECORD | ✗ | confirmed | Root provenance holds `input_files` and `search_parameters` only; greps for any package-version write into results find none, and the version table in the metadata spec is about persisted formats. See 1. |
| WRK-REP-RERUN | ✓ | confirmed | `test_committed_sample_converts_to_the_recorded_expectations` converts a fixed committed sample and compares to `expected.json`; a source-wide grep finds no RNG or seed. See 2. |
| WRK-STD-EXTTEST | ✗ | disputed | The cited evidence shows the tool does run end-to-end tests on example data and gates extended/corpus tests by flag with clean skips; the ✗ rests on a G5.12 documentation defect and on the absence of a cross-component workflow, out of scope per the discipline rule. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| pre-execution parameter validation | confirmed | `ParseRuleCompiler.detect` parses the parameter file and raises `ConversionError` on grammar failure, and the column signature rejects/forbids header columns before parsing; the docs cite this behaviour. See 4. |

# Details

## 1. WRK-REP-RECORD: no tool version in the results

I re-checked every cited range with `nl -ba`. `parser.py:220-226` assembles `{"provenance": {**self._provenance, "input_files": [...]}}`; `compile.py:91-93` records only `{"search_parameters": {"parameters": ...}}`; `source_resolution.py:271` adds only the plan snapshot to the provenance. The producers table (`metadata_specification.md:48-58`) and the version table (`metadata_specification.md:85-94`, HDF5 descriptor `8`, Parquet `9`, DuckDB `8`, representation `7`) confirm that only result-format and payload-schema versions are documented; `result_io.md:53-54` limits stored provenance to `input_files` and `search_parameters`. In apb-fasta, `integration.py:200-204` records `{"producer": "apb-fasta", "schema_version": "1"}` and `integration.py:296-311` records `schema_version` plus per-operation metadata — no package version. A grep for `importlib.metadata`, `tool_version`, `apb2_version`, `__version__` across `src/` finds no code writing a package version into a result. Package versions (apb2 0.1.4, apb-fasta 0.1.2, apb-catalog 0.1.6) exist only in `pyproject.toml`. The report's ✗ and its reasoning hold at the pinned commits.

- [parser.py provenance assembly](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/parser.py#L220-L226)
- [compile.py ParameterFile.provenance](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/compile.py#L91-L93)
- [metadata_specification.md producers and versions](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/metadata_specification.md#L48-L94)
- [result_io.md provenance](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L53-L54)
- [integration.py annotation-table metadata](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/src/apb_fasta/integration.py#L200-L204)
- [integration.py operation provenance](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/src/apb_fasta/integration.py#L296-L311)

## 2. WRK-REP-RERUN: deterministic pipeline with a golden committed-sample test

The cited test exists as described: `test_committed_sample_converts_to_the_recorded_expectations` (`test_committed_samples.py:39-72`) runs `convert_all_from_rule_config` on a committed real vendor excerpt and asserts the produced per-level counts and layer names equal the recorded `expected.json`, plus declared column names and the `apb_Decoy`/`apb_Contaminant` flags. The module docstring (lines 1-6) states the artifacts are real vendor exports created once and append-only — a fixed golden reference. A source-wide grep across all three components for `random`, `seed`, `shuffle`, RNG usage finds no stochastic component (the only hits are vendor vocabulary like "random-RT" peaks and a deterministic bounded-sampling helper); apb-fasta's matcher backend default `auto` is resolved deterministically in `configuration.py:11`. G5.5 (fixed seed) is moot since there is no randomness. As the report itself notes under Not run, this rests on reading the test, not running it, which matches the read-only ground rule.

- [test_committed_samples.py](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_committed_samples.py#L1-L72)
- [apb-fasta configuration.py matcher backend default](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/src/apb_fasta/configuration.py#L11)

## 3. WRK-STD-EXTTEST: verdict rests on a defect and on out-of-scope absence

The criterion reads "End-to-end tests run the workflow on example data. Standards: G5.10, G5.12." The report's own cited evidence, which I verified at the pinned commits, shows: (a) `test_committed_samples.py` docstring says the committed samples "make end-to-end conversion testable everywhere, including CI" — so an end-to-end test on example data exists and runs in the regular suite; (b) `corpus_root()` (`fixtures.py:116-122`) gates corpus-backed extended tests on `APB2_TEST_DATA` — the flag-gated common framework G5.10 asks for; (c) `required_data_path()` (`fixtures.py:223-228`) skips with the diagnostic "set APB2_TEST_DATA" — the G5.11a behaviour; (d) no cross-component (convert → annotate → FASTA → catalog) test on real example data exists in the three pinned components, which is true, but the part list's workflow part covers three criteria, only one of which requires a workflow run on example data, and a single command that would drive all components is not part of this tool snapshot (apb-aggregate/apb-export producers appear in the metadata spec but are outside these repositories). The report's own reasons for the ✗ are: "no end-to-end test of the full cross-component workflow on example data" and "extended/corpus test conditions are not documented per G5.12 in a CONTRIBUTING.md or tests/README.md". The second is a documentation defect (CONTRIBUTING.md exists but never mentions `APB2_TEST_DATA`; the corpus conditions appear only in a Makefile comment and `adding_a_format.md`), and the first is an absence-based judgment about a workflow this three-component snapshot does not define as a single run. Per the skill's scope rule, a verdict resting on a defect or on absence beyond the documented entry points is disputed and the underlying issues belong in the report's Defects noticed list, which the report left empty.

- [fixtures.py corpus_root](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/fixtures.py#L115-L122)
- [fixtures.py required_data_path skip](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/fixtures.py#L223-L228)
- [Makefile corpus comment](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/Makefile#L5-L8)
- [adding_a_format.md corpus verify](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/adding_a_format.md#L254-L263)

## 4. pre-execution parameter validation: found feature verified

The implementation exists at the pinned commit and matches the label. `ParseRuleCompiler.detect` (`compile.py:130-207`) validates the requested levels, reads and parses the parameter file (`ParameterFile.read`, which raises `ConversionError` on grammar failures at `compile.py:78-84`) and resolves rules via `detect_rule_documents` before any parsing; the software-version pattern check (`_pattern_admits`, `detect_document.py:548-552`) and the header check (`detect_document.py:100-130`: required columns must be present, forbidden columns must be absent, else `RuleNotApplicable`; missing search-parameter evidence raises `RuleUnavailableError`) all run before the table is parsed. The documentation link `docs/conversion.md#L37-L47` describes exactly this: `--software` mismatches are errors with no fallback, ambiguity is reported explicitly, and "Version, header and requested-level checks still apply"; conversion "fails explicitly" when the file does not identify one rule. This is pre-execution parameter validation in the sense of the part-list row (checks before processing begins), applied to the vendor input parameters of the conversion entry point.

- [compile.py ParseRuleCompiler.detect](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/compile.py#L130-L207)
- [detect_document.py column-signature check](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/detect_document.py#L100-L130)
- [conversion.md software and check documentation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/conversion.md#L37-L47)

# Not run

- Tests were not executed (read-only ground rule); the WRK-REP-RERUN confirmation rests on reading the test's assertions, as the report itself states.
- Whether any external artifact (e.g. a container registry image or a workflow-manager pipeline outside the repositories) provides a container image or workflow-manager integration could not be checked; only the three pinned repositories were inspected.