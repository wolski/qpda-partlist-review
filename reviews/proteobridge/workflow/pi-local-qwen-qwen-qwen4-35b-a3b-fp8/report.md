---
title: "proteobridge — Workflow: AI-assisted part review"
author: "qpda review operator (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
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
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: WRK-REP-RECORD
      verdict: "✗"
      reason: "Parameters, input-file digests and the vendor software version are recorded with results, but the tools' own versions and any random seed are not. See 1."
    - criterion: WRK-REP-RERUN
      verdict: "✗"
      reason: "No test or documented procedure shows a rerun with the same inputs gives identical results, although the design contains no stochastic step. See 2."
    - criterion: WRK-STD-EXTTEST
      verdict: "✓"
      reason: "End-to-end conversion tests run the full workflow on committed vendor samples in CI, with corpus-backed extended tests gated by an environment flag. See 3."
  features:
    - label: "full run without interaction, from a configuration file"
      status: "unclear"
      implementation: "apb2 convert (non-interactive CLI command)"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/cli/app.py#L45-L114"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/quickstart.md#L42-L53"
      note: "A full run is non-interactive, but it is driven by command-line options, not a configuration file. The only file that configures a run, --rule-config, is a parse-rule document describing a vendor table, not an analysis configuration; no mechanism was found that carries run parameters in a config file."
    - label: "container image (Docker, Apptainer)"
      status: "not found"
    - label: "pre-execution parameter validation"
      status: "found"
      implementation: "apb2 convert pre-checks (option, parameter-file and rule-version validation before any conversion); apb-fasta commands validate target and inputs before writing"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/cli/app.py#L73-L114"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/cli.md#L66-L71"
    - label: "re-entry or restart from any step"
      status: "found"
      implementation: "apb2 reformat; apb2 annotate; apb-fasta verify-peptides / merge-annotations / run, each taking a persisted APB2 result as input"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/cli/app.py#L146-L154"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L122-L130"
    - label: "workflow manager integration (Nextflow, Snakemake)"
      status: "not found"
  new_features: []
  defects: []
  not_run:
    - "Nothing was installed or executed; all tests, scripts and examples were read, not run, per the review skill."
    - "The corpus-backed extended tests (APB2_TEST_DATA) were not exercised; only their gating and skip logic were read, and the corpus itself is not part of the repositories."
    - "Whether CI runs pass was not checked; only the workflow definitions were read."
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

qpda-review, from local plugin.

# Method

- Components cloned: apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17, apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca, apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
- Commands run, verbatim, with their exit status:

```text
ls -la; pwd                                                              (0)
grep -n -i "workflow" <skill>/references/partlist.md | head -50         (0)
sed -n '200,245p' <skill>/references/partlist.md                        (0)
git init -q src/apb2 && git -C src/apb2 fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb2 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17 && git -C src/apb2 checkout -q --detach FETCH_HEAD && git -C src/apb2 rev-parse HEAD   (0)
git init -q src/apb-fasta && git -C src/apb-fasta fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-fasta 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca && git -C src/apb-fasta checkout -q --detach FETCH_HEAD && git -C src/apb-fasta rev-parse HEAD   (0)
git init -q src/apb-catalog && git -C src/apb-catalog fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-catalog 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc && git -C src/apb-catalog checkout -q --detach FETCH_HEAD && git -C src/apb-catalog rev-parse HEAD   (0)
ls src/apb2 src/apb-fasta src/apb-catalog                                (0)
find src/apb2 -type f -name "*.md" | head -30; find src/apb-fasta -maxdepth 2 -type f | head -40   (0)
find src/apb2/src -type d | head -40; find src/apb-fasta/src -type f -name "*.py" | head; find src/apb-catalog/src -type f -name "*.py" | head -20   (0)
grep -rn -i -l "nextflow|snakemake|docker|singularity|apptainer|container" src/apb2 ... (with -E alternation)   (0)
grep -rn -i "seed|random|deterministic|rerun|re-run" src/apb2/src src/apb2/docs src/apb-fasta/src src/apb-catalog/src   (0)
grep -rn -i "docker|singularity|apptainer|container" src/apb2/docs src/apb2/README.md src/apb2/CHANGES.md src/apb-fasta/docs src/apb-catalog/docs   (0)
grep -rn -i "nextflow|snakemake" src/apb2/docs src/apb2/src src/apb-fasta src/apb-catalog   (0)
find src/apb2/src/apb2/cli -type f; ls src/apb2/tests; find src/apb2 -iname "*docker*" -o -iname "*container*" -o -iname "Dockerfile*"   (1, no matches for the find)
find src/apb-fasta -iname "*docker*" | grep -v .git; find src/apb-catalog -iname "*docker*" | grep -v .git; grep -rn -i "config" src/apb2/src/apb2/cli   (0)
grep -rn "version|provenance|apb_version|tool_version|__version__" src/apb2/src/apb2/parserV2/parse_quant/io/*.py src/apb2/src/apb2/api.py   (0)
grep -rn "importlib|__version__|metadata.version|package_version|apb2_version" src/apb2/src   (0)
grep -rn "rule_json|plan_json" src/apb2/src/apb2/parserV2/parse_quant/io/*.py src/apb2/src/apb2/parserV2/parse_quant/data/*.py   (0)
grep -rn "provenance|schema_version" src/apb2/src/apb2/parserV2/parse_quant/io/records.py ... ; sed -n '1,80p' records.py | nl -ba   (0)
sed -n '1,160p' json_representation.py | nl -ba                         (0)
sed -n '100,160p' representation_schema.py | nl -ba -v100               (0)
grep -rn -i "version" src/apb2/src/apb2/parserV2/parse_quant/io/metadata.py; grep -rn -i "version" src/apb2/docs/result_io.md   (0)
grep -rn "software.*version|vendor_version|software_version|detection.version" ...   (0)
sed -n '1,80p' plan_json.py | nl -ba                                    (0)
grep -rn -i "deterministic|same result|identical|reproducib" src/apb2/docs src/apb2/README.md src/apb2/CHANGES.md   (0)
grep -rn "schema_version" src/apb2/src/... ; grep -rn "schema_version" src/apb-fasta/src   (0)
grep -rn -i "deterministic|reproduc|same output|byte-for-byte|identical output" tests   (0)
ls src/apb2/tests/parserV2 src/apb2/tests/parserV2/io; ls src/apb2/tests/annotation   (0)
grep -rln "def test" src/apb2/tests | head -40                          (0)
grep -n "def test|corpus|example|test data|subprocess|main(" src/apb2/tests/parserV2/test_cli.py; wc -l test_cli.py   (0)
grep -n "def test|class " src/apb2/tests/parserV2/test_integration.py; sed -n '1,60p' test_integration.py | nl -ba   (0)
sed -n '1,100p' test_cli.py | nl -ba                                    (0)
sed -n '99,180p' test_cli.py | nl -ba -v99                              (0)
sed -n '1,60p' fixtures.py | nl -ba; grep -n fixtures.py ...            (0)
grep -rn "APB2_TEST_DATA" src/apb2 ... -l; grep -n APB2_TEST_DATA CONTRIBUTING.md Makefile; find .github workflows; ls .github   (0)
grep -rn -i "extended|corpus|test data" src/apb2/CONTRIBUTING.md; sed -n '1,50p' CONTRIBUTING.md | nl -ba   (0)
sed -n '1,40p' Makefile | nl -ba                                        (0)
grep -rn "APB2_TEST_DATA" fixtures.py                                   (0)
grep -rn "def test" src/apb-fasta/tests/test_api.py src/apb-fasta/tests/test_annotation.py; grep -rn "subprocess|cli|main(" src/apb-fasta/tests   (0)
grep -n "version|schema_version|provenance" src/apb-fasta/src/apb_fasta/calculation/results.py; sed -n '1,50p' apb-fasta cli.py | nl -ba   (0)
grep -rn -i "provenance|record" src/apb-fasta/docs/results.md; sed -n '1,60p' results.md | nl -ba   (0)
grep -rn "provenance|schema_version|fasta_sha|sha256|tool_version|apb_fasta_version|version" results.py (no output)   (0)
sed -n '1,80p' src/apb-fasta/docs/workflow.md | nl -ba                  (0)
ls src/apb-fasta/tests src/apb-catalog/tests; grep -rln "def test" ...  (0)
nl -ba src/apb-fasta/src/apb_fasta/integration.py | sed -n '180,230p'; ... '290,330p'   (0)
grep -rn "protein_fasta_version|checksum|backend" apb_fasta api/calculation   (0)
grep -rn "def _operation_metadata|peptide_verification" integration.py; grep -rn "protein_fasta" apb_fasta   (0)
nl -ba integration.py | sed -n '227,282p'                               (0)
grep -rn -i "config file|configuration file|.yaml|.yml|toml|.ini" docs  (0)
sed -n '455,478p' test_cli.py | nl -ba -v455                            (0)
sed -n '1,60p' docs/quickstart.md | nl -ba                              (0)
ls src/apb2/scripts src/apb-catalog/scripts; grep nextflow|snakemake|docker|apptainer|singularity apb-catalog   (0)
nl -ba src/apb2/tests/parserV2/test_conversion.py | sed -n '107,165p'   (0)
grep -n "software_version|software_name|class Parameters" model.py; sed -n '1,40p' model.py | nl -ba   (0)
nl -ba test_json_representation.py | sed -n '240,300p' (twice, with different windows)   (0)
nl -ba src/apb2/docs/cli.md | sed -n '1,80p'                            (0)
grep -n "Reformat|reformat|annotate|mismatches and ambiguity" src/apb2/README.md; grep -n "verify-peptides|merge-annotations|apb-fasta run|## CLI" src/apb-fasta/README.md   (0)
nl -ba src/apb2/README.md | sed -n '120,142p'; nl -ba src/apb-fasta/README.md | sed -n '72,96p'   (0)
nl -ba src/apb-fasta/src/apb_fasta/api.py | sed -n '148,162p'; nl -ba fixtures.py | sed -n '114,130p'; ... '220,232p'   (0)
grep -n "pytest|test|APB2_TEST_DATA|matrix|runs-on" src/apb2/.github/workflows/quality.yml; grep -rn -i "config" conversion.md   (0)
ls src/apb-fasta/.github/workflows src/apb-catalog/.github/workflows; grep "pytest|test" workflows   (0)
date +%F; env | grep -i "^PI_" | head                                   (0)
pi --version                                                            (0)
```

- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

The proteobridge stack converts proteomics tool outputs into APB2 results (apb2), verifies and annotates them against FASTA (apb-fasta), and queries result fields by reviewed meaning (apb-catalog); the "workflow" here is the convert → annotate/verify chain driven by CLI commands, with every stage consuming the previous stage's persisted result. Provenance recording is strong on inputs, vendor parameters and rules, and end-to-end tests on committed vendor samples run in CI, so the extended-test criterion is met. The two REP criteria fail: neither the tools' own versions nor a rerun-identity demonstration is provided, and there is no container image, configuration-file run, or workflow-manager integration.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| WRK-REP-RECORD | ✗ | Parameters, input digests and vendor software version are recorded; the tools' own versions and any random seed are not. See 1. |
| WRK-REP-RERUN | ✗ | No test or documented procedure shows identical results on rerun, though no stochastic step exists. See 2. |
| WRK-STD-EXTTEST | ✓ | End-to-end tests run the workflow on committed vendor samples in CI; extended corpus tests are flag-gated and skip cleanly. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| full run without interaction, from a configuration file | unclear | Full non-interactive runs exist via [apb2 convert](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/cli/app.py#L45-L114) ([docs](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/quickstart.md#L42-L53)), but run parameters come from command-line options, not a configuration file; `--rule-config` is a parse-rule document, not an analysis configuration. |
| container image (Docker, Apptainer) | not found | |
| pre-execution parameter validation | found | [apb2 convert pre-checks](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/cli/app.py#L73-L114), [rule-version admission](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/detect_document.py#L215-L226), [apb-fasta target checks](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/src/apb_fasta/cli.py#L96-L100) ([docs](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/cli.md#L66-L71)) |
| re-entry or restart from any step | found | [apb2 reformat](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/cli/app.py#L146-L154), [apb-fasta commands on a persisted result](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/src/apb_fasta/cli.py#L22-L93) ([docs](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L122-L130)) |
| workflow manager integration (Nextflow, Snakemake) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| none | |

# Details

## 1. WRK-REP-RECORD: parameters and inputs are recorded, the tools' own versions are not

The conversion result carries a rich parse provenance. The root record's `provenance.input_files` holds one record per input file with role, file name, size, SHA-256 of the on-disk bytes, compression and format, and `provenance.search_parameters.parameters` holds the typed parameter record when a parameter file is read; this is tested: a conversion stores the parameter file once at the root, with its SHA-256 and a round-trippable `Parameters` record that survives every result format. Each level's `parse.provenance` additionally stores `rule_json` and `plan_json`. The typed parameter record includes the vendor software's name and version, so the version of the tool that *produced the input* is recorded. apb-fasta records its own operation provenance too: FASTA source file names and checksums, the resolved matcher backend, and the installed `protein_fasta` version.

What is missing is the version of the tools doing the work. The sidecar and stored records version the *persisted formats* (representation `7`, HDF5 descriptor `8`, Parquet manifest `9`), and apb-fasta versions its FASTA schema (`schema_version: "1"`), but I found no code that writes the apb2 or apb-fasta package version into a result; the only `importlib`/version lookups in the sources concern packaged resources and the `protein_fasta` dependency. No random seed is recorded either — and none can be: a search for random/seed usage across the sources found only the MetaMorpheus input column `"Random RT"`, a vendor data field, so the tools have no stochastic step and the seed element is vacuous for them. The criterion asks for tool version, parameters and random seeds together; parameters are met thoroughly, tool version is not recorded, so the verdict is ✗.

- [RootParseProvenance and InputFileRecord schema](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/representation_schema.py#L109-L129)
- [Conversion records: input_files, search_parameters, rule_json, plan_json](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/metadata_specification.md#L64-L73)
- [Test: conversion records the parameter file once at the root, with sha256](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_conversion.py#L107-L142)
- [Parameters model carries software_name and software_version](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/search_parameters/model.py#L115-L125)
- [Sidecar versions the representation format only](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/json_representation.py#L40-L42)
- [Versions table lists persisted components, not tool versions](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/metadata_specification.md#L85-L94)
- [apb-fasta records FASTA source names and checksums](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/src/apb_fasta/integration.py#L257-L280)
- [apb-fasta records the protein_fasta version](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/src/apb_fasta/api.py#L157-L159)
- [The only "random" in the sources is a vendor data column](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/joins/metamorpheus.py#L21-L29)

## 2. WRK-REP-RERUN: determinism is plausible but undemonstrated

The criterion requires that rerunning with the same inputs and parameters gives identical results, "shown by a test or documented procedure". I found neither. No test runs the same conversion twice and compares the two results; the test named "deterministic" (`test_version_four_representation_is_structured_bounded_and_deterministic`) asserts the structure and contents of a single projection, not identity across runs. No documentation page describes a rerun or reproducibility procedure.

The design leans deterministic: the sidecar docstring calls the representation "compact, deterministic", and no stochastic computation appears in the sources (see detail 1 for the random/seed search). The committed-sample tests compare a conversion against recorded expectations in `expected.json`, which pins results across versions, but those expectations record only observations, variables and layer names — not values — so they do not demonstrate value-level rerun identity. G5.5 (fixed random seed in correctness tests) is vacuous here because the tools contain no random component, but the criterion's demonstration requirement is unmet, so the verdict is ✗.

- ["Compact, deterministic scientific representation" docstring](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/json_representation.py#L1-L5)
- [The "deterministic" representation test asserts one projection's structure](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/io/test_json_representation.py#L187-L204)
- [Committed-sample test compares against recorded expectations](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_committed_samples.py#L39-L64)
- [Recorded expectations cover dimensions and layers, not values](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/data/fragpipe/expected.json)

## 3. WRK-STD-EXTTEST: end-to-end tests on example data, extended tests flag-gated

End-to-end tests run the workflow on example data. `test_committed_samples.py` states its purpose — "Every packaged rule converts its committed sample to the recorded expectations … They make end-to-end conversion testable everywhere, including CI" — and runs the full `convert_all_from_rule_config` workflow on committed real vendor-export excerpts (about 500 rows per rule, under `tests/parserV2/data/<rule_key>/`), asserting the resulting levels, decoy/contaminant marking and declared names. The CLI is exercised end to end too: `test_cli.py` runs the `convert` command on a small table and on a committed DIA-NN sample, and the quality workflow runs `pytest` across three operating systems on every push. apb-fasta and apb-catalog operate on APB2 results rather than vendor files; their tests run the full command paths on synthetic APB2 results.

The corpus-backed extended tests follow G5.10/G5.11a: they live in the same pytest suite, are enabled by pointing `APB2_TEST_DATA` at a downloaded vendor corpus, and skip with a diagnostic ("no downloaded export for …; set APB2_TEST_DATA") when the corpus is absent, which the fixtures module documents as "the normal state of a fresh checkout and of CI". G5.12's description of the conditions exists in developer material — the Makefile comment explains that corpus-backed tests run when a downloaded corpus is present and where the store comes from — though it sits in the Makefile and module docstrings rather than CONTRIBUTING.md, and platform, memory and runtime expectations are not described. Since the cited standards are "should" recommendations and the criterion's core claim (end-to-end tests on example data) is clearly met, the verdict is ✓.

- [Committed-sample end-to-end test module docstring and test](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_committed_samples.py#L1-L72)
- [CLI tests: docstring and committed-sample conversion](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_cli.py#L1-L111)
- [Corpus tests skip cleanly without APB2_TEST_DATA](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/fixtures.py#L223-L228)
- [Fixtures docstring: the corpus is opt-in and skipping is normal in CI](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/fixtures.py#L1-L7)
- [Makefile documents the corpus store and its skip behaviour](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/Makefile#L5-L8)
- [CI runs the test suite on three operating systems](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/.github/workflows/quality.yml#L39-L67)

## 4. Feature: full run without interaction, from a configuration file — unclear

`apb2 convert` runs the whole conversion non-interactively from command-line options, and the quickstart documents a one-command full run on an example dataset; `apb-fasta run` likewise does verify-plus-annotate in one call. But no configuration file carries the run's parameters: the CLI takes paths and flags directly, and the only run-configuration file, `--rule-config`, is a schema-0.11 rule *document* describing how to parse a vendor table, not an analysis configuration. Because the code offers a full non-interactive run but only partly matches the row's "from a configuration file", the status is unclear.

- [convert command and its option checks](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/cli/app.py#L45-L114)
- [Quickstart: one-command non-interactive conversion](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/quickstart.md#L42-L53)
- [--rule-config is a rule document, per the CLI reference](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/cli.md#L21-L33)

## 5. Feature: container image (Docker, Apptainer) — not found

No Dockerfile, container definition, or Docker/Singularity/Apptainer reference exists in any of the three repositories at the checked-out commits; searches over sources, docs, Makefiles and CI workflows returned only unrelated uses of the word "container" (AnnData container, data containers). Installation is documented via pip/uv only.

## 6. Feature: pre-execution parameter validation — found

Before any conversion runs, `apb2 convert` checks the command's own parameters: it refuses an output basename that already carries the appended suffix and an existing `--timings-output` path (exit code 2), and requires `--params`, `--software`, or `--rule-config` before conversion starts (exit code 1). During rule detection the parsed parameter record's software version is admitted only against each rule's `software_version_pattern`, and invalid parameter files fail before any write — tested by `test_convert_invalid_parameters_fail`. The CLI reference documents the exit behaviour ("1: expected input, selection, parsing, result-format, or writing failure, including a convert without --params, --software or --rule-config"). apb-fasta validates before writing as well: `_require_new_target` rejects an output equal to or already existing as the source, and its workflow doc states that every failure "raise[s] FastaAnnotationError before any replacement result is constructed. Nothing is written on a partial application."

- [Output-suffix, timings and params/software checks before conversion](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/cli/app.py#L73-L114)
- [Software version admitted against the rule's version pattern](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/detect_document.py#L215-L226)
- [Test: invalid parameters fail before conversion](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_cli.py#L455-L474)
- [CLI reference: documented exit behaviour](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/cli.md#L66-L71)
- [apb-fasta: failures raise before any replacement result is constructed](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/docs/workflow.md#L66-L68)
- [apb-fasta target validation](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/src/apb_fasta/cli.py#L96-L100)

## 7. Feature: re-entry or restart from any step — found

Every stage of the documented pipeline consumes the previous stage's persisted result, so work can be re-entered at any intermediate step. `apb2 reformat` re-enters from a written result and changes only the storage format — "no vendor parsing or annotation runs" — and `apb2 annotate` attaches a sample table to any APB2 result format. On the apb-fasta side, `verify-peptides`, `merge-annotations` and `run` each take an existing APB2 result file (for example `input.h5mu`) as input and can be chained in any order, including starting from a result written by an earlier apb-fasta run. apb-catalog reads any persisted result for field queries. This is re-entry by file hand-off rather than a checkpoint/resume mechanism, but the row's scope — "restarts or re-enters the workflow from an intermediate step" — is met for the steps this toolchain defines.

- [reformat command](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/cli/app.py#L146-L154)
- [reformat_result reads and rewrites a persisted result without re-parsing](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/cli/conversion.py#L31-L42)
- [README: "Reformat a parsed result … no vendor parsing or annotation runs"](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L122-L130)
- [apb-fasta commands take a persisted result as input](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/src/apb_fasta/cli.py#L22-L93)
- [apb-fasta workflow: load a written result and chain operations](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/docs/workflow.md#L7-L15)

## 8. Feature: workflow manager integration (Nextflow, Snakemake) — not found

No Nextflow or Snakemake integration exists in any component. The only Nextflow references in the whole stack are on the input side: apb2 can read the params JSON that a *quantms* run (a Nextflow pipeline) writes as a vendor parameter file. That is parsing another tool's output, not offering workflow-manager integration for proteobridge itself.

- [quantms parser: the Nextflow params JSON is an input format](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_params/parsers/quantms.py#L34-L35)

# Defects noticed

- none

# Not run

- Nothing was installed or executed; all tests, scripts, examples and builds were read, not run, per the review skill.
- The corpus-backed extended tests were not exercised; only their `APB2_TEST_DATA` gating and skip logic were read, and the corpus itself is not part of the repositories.
- Whether CI jobs pass was not checked; only the workflow definitions were read.
- apb-catalog was searched for workflow features (container, workflow manager, config-file run, validation, rerun) and found to be a result-query tool without a run workflow; its internal behaviour beyond that scope was not reviewed.