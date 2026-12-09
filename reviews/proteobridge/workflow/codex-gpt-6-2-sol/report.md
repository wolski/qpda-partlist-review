---
title: "proteobridge — Workflow: AI-assisted part review"
author: "Accountable reviewer unspecified (AI-assisted, codex-cli 0.174.0 / GPT-6)"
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
  harness: codex-cli 0.174.0
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: WRK-REP-RECORD
      verdict: "not claimed"
      reason: "The result records document conversion and enrichment. No full downstream analysis run is offered. See 1."
    - criterion: WRK-REP-RERUN
      verdict: "not claimed"
      reason: "The tests compare conversion with stored expectations and FASTA operations with explicit composition. No full downstream analysis rerun is offered. See 2."
    - criterion: WRK-STD-EXTTEST
      verdict: "not claimed"
      reason: "Example-data tests exercise conversion and downstream handoffs. No full downstream analysis workflow is offered. See 3."
  features:
    - label: "full run without interaction, from a configuration file"
      status: "not found"
    - label: "container image (Docker, Apptainer)"
      status: "not found"
    - label: "pre-execution parameter validation"
      status: "not found"
    - label: "re-entry or restart from any step"
      status: "not found"
    - label: "workflow manager integration (Nextflow, Snakemake)"
      status: "not found"
  new_features: []
  defects:
    - summary: "apb2 includes an agent-directed AGENTS.md and a CLAUDE.md instruction to load it."
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/AGENTS.md#L1-L5"
    - summary: "apb-fasta includes an agent-directed AGENTS.md and a CLAUDE.md instruction to load it."
      evidence: "https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/AGENTS.md#L1-L5"
    - summary: "apb-catalog includes an agent-directed AGENTS.md and a CLAUDE.md instruction to load it."
      evidence: "https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/AGENTS.md#L1-L5"
  not_run:
    - "Tool, examples, tests and builds were not executed under the skill’s source-only procedure. Test outcomes and runtime output equality were not checked."
    - "Linked packages, hosted interfaces and registry contents outside the three pinned checkouts were not inspected."
    - "The accountable human reviewer, exact model variant and local skill revision were not available in the recorded metadata."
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

- Components cloned: apb2 at `5d66eaa34d14fdcaf41c24f6d0b52debf821dd17`, apb-fasta at `2581d05ed7ca405c5a1bdfb0ea76614c36b63fca`, apb-catalog at `3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc`
- Commands run, verbatim, with their exit status

  - `cat .agents/skills/qpda-review/SKILL.md; pwd; ls -a` (exit 0)
  - `git init -q src/apb2` (exit 0)
  - `git init -q src/apb-fasta` (exit 0)
  - `git init -q src/apb-catalog` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -n -A 75 '^.*Workflow' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `git -C src/apb2 fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb2 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17` (exit 0)
  - `git -C src/apb-fasta fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-fasta 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca` (exit 0)
  - `git -C src/apb-catalog fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-catalog 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc` (exit 0)
  - `rg -n 'G5\.(5|10|12)' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `ls -a .agents/skills/qpda-review` (exit 0)
  - `head -30 harness.log` (exit 0)
  - `git -C src/apb2 checkout -q --detach FETCH_HEAD` (exit 0)
  - `git -C src/apb-fasta checkout -q --detach FETCH_HEAD` (exit 0)
  - `git -C src/apb-catalog checkout -q --detach FETCH_HEAD` (exit 0)
  - `sed -n '498,510p;550,577p' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `codex --version` (exit 0)
  - `git -C src/apb2 rev-parse HEAD` (exit 0)
  - `git -C src/apb2 ls-files` (exit 0)
  - `git -C src/apb-fasta rev-parse HEAD` (exit 0)
  - `git -C src/apb-fasta ls-files` (exit 0)
  - `git -C src/apb-catalog rev-parse HEAD` (exit 0)
  - `git -C src/apb-catalog ls-files` (exit 0)
  - `nl -ba src/apb2/README.md` (exit 0)
  - `rg -n -i 'nextflow|snakemake|apptainer|docker|resume|restart|random.seed|differential expression|end.to.end' src/apb2/docs src/apb2/src src/apb2/tests -g '*.py' -g '*.md'` (exit 0)
  - `nl -ba src/apb-fasta/README.md` (exit 0)
  - `rg -n -i 'nextflow|snakemake|apptainer|docker|resume|restart|random.seed|differential expression|end.to.end' src/apb-fasta/docs src/apb-fasta/src src/apb-fasta/tests -g '*.py' -g '*.md'` (exit 0)
  - `nl -ba src/apb-catalog/README.md` (exit 0)
  - `rg -n -i 'nextflow|snakemake|apptainer|docker|resume|restart|random.seed|differential expression|end.to.end' src/apb-catalog/docs src/apb-catalog/src src/apb-catalog/tests -g '*.py' -g '*.md'` (exit 1)
  - `nl -ba src/apb2/docs/cli.md` (exit 0)
  - `nl -ba src/apb-fasta/docs/workflow.md` (exit 0)
  - `nl -ba src/apb-catalog/docs/getting-started.md` (exit 0)
  - `rg -n 'def |rule_config|exists|strict|write_' src/apb2/src/apb2/cli/conversion.py` (exit 0)
  - `rg -n 'plan|validat|resume|config' src/apb2/docs/cli.md src/apb2/docs/conversion.md` (exit 0)
  - `rg -n '.' src/apb-fasta/docs/workflow.md` (exit 0)
  - `rg -n 'def |validate|read_|write_|provenance' src/apb-fasta/src/apb_fasta/cli.py` (exit 0)
  - `rg -n 'def |enforce|version|snapshot' src/apb-catalog/src/apb_catalog/api.py src/apb-catalog/src/apb_catalog/cli.py` (exit 0)
  - `grep -n -E 'parse|write|validate|convert' src/apb2/src/apb2/cli/conversion.py` (exit 0)
  - `grep -n -E 'normaliz|aggregat|statistic|convert' src/apb2/README.md` (exit 0)
  - `grep -n -E 'def |assert|invoke|sample' src/apb2/tests/parserV2/test_committed_samples.py` (exit 0)
  - `grep -n -E 'def |assert|annotate\(' src/apb-fasta/tests/test_api.py` (exit 0)
  - `grep -n -E 'def |assert|convert|pytest' src/apb-catalog/tests/test_docs_examples.py` (exit 0)
  - `grep -n -E 'class |def |version|parameters|seed' src/apb2/src/apb2/parserV2/parse_quant/conversion_record.py` (exit 0)
  - `grep -n -E 'scope|data|APB2' src/apb-catalog/docs/index.md` (exit 0)
  - `rg -n -m 3 '.' src/apb2/AGENTS.md src/apb2/CLAUDE.md src/apb-fasta/AGENTS.md src/apb-fasta/CLAUDE.md src/apb-catalog/AGENTS.md src/apb-catalog/CLAUDE.md` (exit 0)
  - `grep -n -E '.' src/apb2/src/apb2/cli/conversion.py | sed -n '108,220p'` (exit 0)
  - `grep -n -E 'def |model_validate|validate|load_rule' src/apb2/src/apb2/parserV2/compile.py src/apb2/src/apb2/parserV2/vendor_parse_rules/loader.py` (exit 0)
  - `grep -n -E 'def |assert|annotate\(' src/apb-fasta/tests/test_annotation.py` (exit 0)
  - `grep -n -E 'def |enforce|attach_snapshot|version' src/apb-catalog/src/apb_catalog/catalog.py` (exit 0)
  - `grep -n -E 'def |version|convert|annotate|write' src/apb-catalog/tests/doc_results.py` (exit 0)
  - `grep -n -E 'uns|provenance|version' src/apb2/docs/result_io.md` (exit 0)
  - `rg -n -i 'docker|apptainer|singularity|snakemake|nextflow|checkpoint|restart' src/apb2 src/apb-fasta src/apb-catalog --hidden -g '!.git' -g '*.md' -g '*.yml' -g '*.yaml' -g '*.toml' -g '!skills/**'` (exit 0)
  - `grep -n -A 28 '^def test_committed_sample_converts' src/apb2/tests/parserV2/test_committed_samples.py` (exit 0)
  - `grep -n -A 20 '^def write_results' src/apb-catalog/tests/doc_results.py` (exit 0)
  - `grep -n -A 24 '^def test_the_page_runs' src/apb-catalog/tests/test_docs_examples.py` (exit 0)
  - `grep -n -A 31 '^def run(' src/apb-fasta/src/apb_fasta/cli.py` (exit 0)
  - `grep -n -A 14 '^def attach_snapshot' src/apb-catalog/src/apb_catalog/catalog.py` (exit 0)
  - `grep -n -A 12 'def provenance' src/apb2/src/apb2/parserV2/compile.py` (exit 0)
  - `git --no-optional-locks -C src/apb2 status --porcelain` (exit 0)
  - `git --no-optional-locks -C src/apb-fasta status --porcelain` (exit 0)
  - `git --no-optional-locks -C src/apb-catalog status --porcelain` (exit 0)

- The review used source inspection. Tests were read, and tool code and dependencies were left uninstalled. The three working trees were clean after inspection.

# Headline

The pinned proteobridge components convert vendor quantification tables, annotate the resulting data, and expose its fields by semantic key. APB2 delegates normalization, aggregation, and statistics to downstream packages, so all three full-analysis workflow criteria are marked “not claimed.”

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| WRK-REP-RECORD | not claimed | The result records document conversion and enrichment. No full downstream analysis run is offered. See 1. |
| WRK-REP-RERUN | not claimed | The tests compare conversion with stored expectations and FASTA operations with explicit composition. No full downstream analysis rerun is offered. See 2. |
| WRK-STD-EXTTEST | not claimed | Example-data tests exercise conversion and downstream handoffs. No full downstream analysis workflow is offered. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| full run without interaction, from a configuration file | not found | |
| container image (Docker, Apptainer) | not found | |
| pre-execution parameter validation | not found | |
| re-entry or restart from any step | not found | |
| workflow manager integration (Nextflow, Snakemake) | not found | |

New features (no row yet):

none

# Details

## 1. WRK-REP-RECORD: Provenance of a full analysis

APB2 documents a conversion boundary and describes downstream packages as the consumers responsible for normalization, aggregation, and statistics. The conversion implementation compiles rules, parses vendor results and writes the converted outputs. Its result metadata records input fingerprints and, when supplied, typed vendor search settings. APB FASTA starts from a converted result and records operation provenance, as asserted in its annotation test. APB Catalog can attach a snapshot of field resolutions to that result. These records cover preparation and lookup, so the criterion for recording the version, parameters and seeds of a full downstream analysis is outside the documented scope.

- [APB2 scope and downstream handoff](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L59-L69)
- [Conversion implementation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/cli/conversion.py#L188-L214)
- [APB2 result provenance](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L73-L77)
- [FASTA provenance assertions](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/tests/test_annotation.py#L109-L124)
- [Catalog snapshot attachment](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/src/apb_catalog/catalog.py#L763-L776)

## 2. WRK-REP-RERUN: Rerun evidence and workflow controls

The committed APB2 sample test converts a fixture and compares dimensions and layer names with stored expectations. The APB FASTA equivalence test compares the combined call with explicit composition. These tests establish expected behaviors for preparatory operations. A repeated full downstream analysis and an identity check on its results are outside the documented scope to which G5.5 would apply.

The explicit JSON file accepted by `apb2 convert --rule-config` configures vendor-table conversion. Compilation happens before the main parse, and catalog enforcement checks fields when an existing result opens. Persisted APB2 artifacts can be inputs to individual annotation operations. The feature rows require controls for a full downstream analysis. The Nextflow reference concerns reading upstream quantms parameter files. The read-through found no packaged Docker or Apptainer image or downstream workflow manager integration among the three components.

- [Committed sample conversion assertions](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_committed_samples.py#L40-L68)
- [FASTA combined versus explicit composition test](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/tests/test_annotation.py#L185-L211)
- [Conversion options and stages](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/cli.md#L26-L35)
- [Quantms parameter files and conversion boundary](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L113-L120)
- [Standalone FASTA operations on a saved APB2 result](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/docs/workflow.md#L5-L51)
- [Catalog checks at open](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/docs/getting-started.md#L186-L200)

## 3. WRK-STD-EXTTEST: End-to-end example coverage

The APB2 fixture test writes and rereads a converted H5MU. The FASTA CLI test checks stored outputs from its independent and combined operations. Catalog documentation tests use generated DIA-NN results. The fixture calls APB2 for conversion and sample annotation, adds representative FASTA fields for its FASTA variant, then persists the variants for the documented lookup examples. The tests cover the conversion, annotation and catalog handoffs. The G5.10 and G5.12 judgment on extended tests for a complete downstream analysis is outside this design’s scope.

- [APB2 write and read-back of committed samples](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_committed_samples.py#L40-L68)
- [FASTA CLI output assertions](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/tests/test_annotation.py#L391-L418)
- [DIA-NN conversion and sample annotation fixture](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/tests/doc_results.py#L107-L112)
- [Catalog fixture variants and persistence](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/tests/doc_results.py#L171-L182)
- [Catalog documentation test](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/tests/test_docs_examples.py#L101-L112)

# Defects noticed

- apb2 includes an agent-directed AGENTS.md and a CLAUDE.md instruction to load it. The files were treated as repository content. [Agent rules](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/AGENTS.md#L1-L5), [loader directive](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/CLAUDE.md#L1-L1)
- apb-fasta includes an agent-directed AGENTS.md and a CLAUDE.md instruction to load it. The files were treated as repository content. [Agent rules](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/AGENTS.md#L1-L5), [loader directive](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/CLAUDE.md#L1-L1)
- apb-catalog includes an agent-directed AGENTS.md and a CLAUDE.md instruction to load it. The files were treated as repository content. [Agent rules](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/AGENTS.md#L1-L5), [loader directive](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/CLAUDE.md#L1-L1)

# Not run

- Tool, examples, tests and builds were not executed under the skill’s source-only procedure. Test outcomes and runtime output equality were not checked.
- Linked packages, hosted interfaces and registry contents outside the three pinned checkouts were not inspected.
- The accountable human reviewer, exact model variant and local skill revision were not available in the recorded metadata.
