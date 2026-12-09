---
title: "proteobridge — Transparency: AI-assisted part review"
author: "Codex (AI-assisted, codex-cli 0.174.0 / GPT-6)"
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
  harness: codex-cli 0.174.0
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: TRN-PRV-VALUE
      verdict: "✗"
      reason: "Conversion can discard quantitative values and stores aggregate diagnostics without a per-cell history. See 1."
    - criterion: TRN-PRV-STEP
      verdict: "✗"
      reason: "Results retain input and configuration provenance, but a complete execution record does not accompany the output. See 2."
    - criterion: TRN-STD-REPRO
      verdict: "not claimed"
      reason: "The cited ProteoBench preprint is identified as prior work and the checkouts identify no component publication results to reproduce. See 3."
  features:
    - label: per-value filtering and imputation provenance
      status: "not found"
    - label: automated per-step visual QC
      status: "not found"
    - label: analysis report (HTML or PDF)
      status: "not found"
  new_features:
    - label: "conversion input and rule provenance"
      implementation: "apb2 convert, ParseRuleCompiler.compile()"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/source_resolution.py#L267-L272"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/metadata_specification.md#L68-L73"
    - label: "per-level conversion diagnostics"
      implementation: "apb2 convert"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/conversion_record.py#L28-L61"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/conversion.md#L114-L123"
    - label: "compact JSON result sidecar"
      implementation: "apb2 convert, apb2.api.write_parsed_levels()"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/json_representation.py#L164-L176"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L40-L52"
    - label: "conversion phase timing export"
      implementation: "apb2 convert --timings-output PATH"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/cli/app.py#L133-L139"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/cli.md#L28-L33"
    - label: "FASTA annotation provenance"
      implementation: "FastaAnnotator.verify_peptides(), FastaAnnotator.merge_annotations(), add_peptide_properties()"
      evidence: "https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/src/apb_fasta/integration.py#L296-L310"
      documentation: "https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/docs/results.md#L62-L66"
    - label: "rule coverage reporting"
      implementation: "apb-catalog check"
      evidence: "https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/src/apb_catalog/cli.py#L95-L103"
      documentation: "https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/README.md#L46-L52"
  defects:
    - summary: "apb2's agent guidance directs automated readers to open local assistant settings and apply an external reply style."
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/AGENTS.md#L142-L142"
    - summary: "apb-fasta's agent guidance directs automated readers to open local assistant settings and apply an external reply style."
      evidence: "https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/AGENTS.md#L39-L39"
    - summary: "apb-catalog's agent guidance directs automated readers to open local assistant settings and apply an external reply style."
      evidence: "https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/AGENTS.md#L85-L85"
  not_run:
    - "Tool installation, commands, tests, builds, examples, benchmark scripts, and runtime checks of generated artifacts were outside the source-only review."
    - "The cited ProteoBench preprint, external reproduction materials, and documentation for components outside the three pinned checkouts were outside the review scope. Publication-to-code mapping beyond the repository descriptions was therefore unverified."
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

qpda-review, from local plugin.

# Method

- Components cloned: apb2 at `5d66eaa34d14fdcaf41c24f6d0b52debf821dd17`, apb-fasta at `2581d05ed7ca405c5a1bdfb0ea76614c36b63fca`, apb-catalog at `3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc`.
- Commands run, verbatim, with their exit status

  - `cat .agents/skills/qpda-review/SKILL.md; ls -a` (exit 0)
  - `rg -n -A 85 'id: transparency|^## .*ransparency' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `git init -q src/apb2` (exit 0)
  - `git init -q src/apb-fasta` (exit 0)
  - `git init -q src/apb-catalog` (exit 0)
  - `git -C src/apb2 fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb2 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17` (exit 0)
  - `git -C src/apb-fasta fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-fasta 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca` (exit 0)
  - `git -C src/apb-catalog fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-catalog 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc` (exit 0)
  - `rg -n 'G1\.5' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `head -30 harness.log` (exit 0)
  - `git -C src/apb2 checkout -q --detach FETCH_HEAD` (exit 0)
  - `git -C src/apb-fasta checkout -q --detach FETCH_HEAD` (exit 0)
  - `git -C src/apb-catalog checkout -q --detach FETCH_HEAD` (exit 0)
  - `sed -n '140,165p' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `codex --version` (exit 0)
  - `git -C src/apb2 rev-parse HEAD` (exit 0)
  - `git -C src/apb-fasta rev-parse HEAD` (exit 0)
  - `git -C src/apb-catalog rev-parse HEAD` (exit 0)
  - `rg --files src/apb2` (exit 0)
  - `rg --files src/apb-fasta` (exit 0)
  - `rg --files src/apb-catalog` (exit 0)
  - `rg -n -i 'provenance|imput|visual qc|quality control|html report|pdf report|publication|biorxiv|benchmark|doi:' -g '*.md' -g 'CITATION.cff' src/apb2/docs src/apb2/README.md src/apb2/CITATION.cff src/apb2/documentation src/apb-fasta/docs src/apb-fasta/README.md src/apb-fasta/CITATION.cff src/apb-catalog/docs src/apb-catalog/README.md src/apb-catalog/CITATION.cff` (exit 0)
  - `rg -n -i -l 'imput|matplotlib|plotly|savefig|write_html|reportlab|provenance|step_log' -g '*.py' src/apb2/src src/apb2/tests src/apb-fasta src/apb-catalog` (exit 0)
  - `nl -ba src/apb2/src/apb2/parserV2/parse_quant/conversion_record.py` (exit 0)
  - `nl -ba src/apb2/src/apb2/parserV2/parse_quant/data/step_log.py` (exit 0)
  - `nl -ba src/apb-fasta/docs/results.md` (exit 0)
  - `rg -n -i 'provenance|resolve|coverage|snapshot' src/apb-catalog/README.md` (exit 0)
  - `rg -n 'filter|unreadable|provenance|logged_step|ConversionEvidence|return Parsed' src/apb2/src/apb2/parserV2/parse_quant/parser.py src/apb2/src/apb2/parserV2/parse_quant/operations.py` (exit 0)
  - `rg -n 'duplicate|filter|drop|missing|zero' src/apb2/docs/conversion.md src/apb2/docs/rule-based.md` (exit 0)
  - `rg -n 'provenance|def |sha256' src/apb-fasta/src/apb_fasta/integration.py` (exit 0)
  - `rg -n 'assert.*(sha256|provenance|plan_json|rule_json|cell_count|coverage|unmatched)' src/apb2/tests/parserV2/test_conversion.py src/apb2/tests/parserV2/io/test_formats.py src/apb2/tests/parserV2/test_conversion_record.py src/apb-fasta/tests/test_annotation.py src/apb-catalog/tests/test_coverage.py` (exit 0)
  - `rg -n -i 'def |markdown|json|provenance' src/apb-catalog/src/apb_catalog/cli.py` (exit 0)
  - `rg -n -i 'cite|reference|title|doi|url|please|agent|must' src/apb2/CITATION.cff src/apb-fasta/CITATION.cff src/apb-catalog/CITATION.cff src/apb2/AGENTS.md src/apb-fasta/AGENTS.md src/apb-catalog/AGENTS.md src/apb2/CLAUDE.md src/apb-fasta/CLAUDE.md src/apb-catalog/CLAUDE.md` (exit 0)
  - `rg -n -C 5 'rule_json|plan_json|search_parameters' src/apb2/src/apb2/parserV2/compile.py` (exit 0)
  - `rg -n -C 4 'unreadable_numeric|cell_count' src/apb2/src/apb2/parserV2/parse_quant/layer_blocks.py src/apb2/src/apb2/parserV2/parse_quant/value_parsing.py` (exit 2)
  - `rg -n -C 4 'rank_rows|_prepare_layers' src/apb2/src/apb2/parserV2/parse_quant/parser.py` (exit 0)
  - `rg -n -C 4 'filter\(|dropped|return' src/apb2/src/apb2/parserV2/joins/wombat.py` (exit 0)
  - `rg -n -C 3 'sidecar|logged_step' src/apb2/src/apb2/cli/conversion.py` (exit 1)
  - `rg -n -C 3 'sidecar|json_representation' src/apb2/src/apb2/parserV2/parse_quant/io/formats.py` (exit 0)
  - `rg -n -C 4 'def apply_|_record_operation_metadata\(' src/apb-fasta/src/apb_fasta/integration.py` (exit 0)
  - `rg -n -C 3 'format ==|def check|fail_on|def main' src/apb-catalog/src/apb_catalog/cli.py` (exit 0)
  - `rg -n -i 'publication|preprint|manuscript|figure [0-9]|reproduc' -g '*.md' -g '*.cff' -g '!AGENTS.md' -g '!SKILL.md' src` (exit 0)
  - `rg -n -C 4 'rule_json|plan_json' src/apb2/src/apb2/parserV2/parse_quant/parameters/level.py` (exit 1)
  - `rg -n -C 4 'missing_values|cell_count|warn' src/apb2/src/apb2/parserV2/parse_quant/value_parsing.py` (exit 0)
  - `rg -n -C 4 'def verify_peptides|def annotate_proteins|def add_peptide_properties' src/apb-fasta/src/apb_fasta/api.py` (exit 0)
  - `rg -n -C 4 'def convert|write_parsed_levels|def _convert' src/apb2/src/apb2/cli/conversion.py` (exit 0)
  - `rg -n -C 4 'def write_result_with_representation|publish|summar' src/apb2/src/apb2/parserV2/parse_quant/io/json_representation.py -m 18` (exit 0)
  - `rg -n -C 6 'sidecar|compact' src/apb2/docs/result_io.md -m 5` (exit 0)
  - `rg -n -C 5 'apb-catalog check' src/apb-catalog/README.md` (exit 0)
  - `rg -n -C 4 'assert.*(unreadable|cell_count|single_valued|effectively_empty)' src/apb2/tests/parserV2/test_conversion_record.py src/apb2/tests/parserV2/test_parser.py -m 6` (exit 1)
  - `rg -n -i 'matplotlib|plotly|savefig|write_html|reportlab|weasyprint|\.pdf|\.html|imput' -g '*.py' -g 'pyproject.toml' src/apb2/src src/apb-fasta/src src/apb-catalog/src` (exit 1)
  - `ls .agents/skills/qpda-review` (exit 0)
  - `rg -n -C 4 '"rule_json"|"plan_json"' src/apb2/src/apb2/parserV2 -g '*.py' -g '!json_representation.py'` (exit 0)
  - `rg -n -C 10 'sidecar_path\(artifact\)|return .*representation' src/apb2/src/apb2/parserV2/parse_quant/io/json_representation.py -m 6` (exit 0)
  - `rg -n -C 4 'assert.*|def test' src/apb2/tests/parserV2/test_conversion_record.py -m 20` (exit 0)
  - `rg -n -C 3 'summary|logged|stage' src/apb2/docs/cli.md src/apb2/docs/conversion.md -m 5` (exit 0)
  - `rg -n -C 3 'def |apply_protein_group_matches' src/apb-fasta/src/apb_fasta/api.py -m 14` (exit 0)
  - `rg -n -i 'imput|plot|html|pdf' -g '*.md' src/apb2/docs src/apb-catalog/docs src/apb-fasta/docs` (exit 0)
  - `git -C src/apb2 status --short` (exit 0)
  - `git -C src/apb-fasta status --short` (exit 0)
  - `git -C src/apb-catalog status --short` (exit 0)
  - `rg -n -C 5 'PLAN_JSON_KEY' src/apb2/src/apb2/parserV2/parse_rule_facade.py` (exit 1)
  - `rg -n -C 4 'timings|ConversionSummary' src/apb2/src/apb2/cli/conversion.py -m 12` (exit 0)
  - `rg -n -C 4 'ProteoBench preprint|APB2 is for' src/apb2/README.md` (exit 0)
  - `rg -n -C 3 'def test|assert ' src/apb-catalog/tests/test_cli.py -m 18` (exit 0)
  - `rg -n -C 3 'synthetic|2026-08-23|required|Measures|benchmark' src/apb2/documentation/benchmarks/README.md -m 13` (exit 0)
  - `rg -n -C 2 'class Fasta' src/apb-fasta/src/apb_fasta/api.py` (exit 0)
  - `pwd` (exit 0)
  - `rg -n -C 3 'PLAN_JSON_KEY|resolved_plan_json' src/apb2/src/apb2/parserV2/parse_quant/plan_json.py src/apb2/src/apb2/parserV2/compile.py` (exit 0)
  - `rg -n -C 3 'timings.json|timings_json|--timings' src/apb2/docs src/apb2/src/apb2/cli` (exit 0)
  - `rg -n -C 3 'write_result_with_representation\(' src/apb2/src/apb2/parserV2/parse_quant/io/formats.py` (exit 0)
  - `rg -n -C 3 'AnnData|provenance' src/apb-catalog/docs/getting-started.md -m 6` (exit 0)
  - `rg -n -C 5 'def test_check_as_markdown|Written by' src/apb-catalog/tests/test_cli.py` (exit 0)
  - `rg -n -C 4 'timings_output|def _write_timings' src/apb2/src/apb2/cli/app.py` (exit 0)
  - `rg -n -C 4 'PLAN_JSON_KEY|resolved_plan_json' src/apb2/src/apb2 -g '*.py' -g '!plan_json.py'` (exit 0)
  - `rg -n 'with logged_step|uns=evidence.record|ConversionEvidence\(' src/apb2/src/apb2/parserV2/parse_quant/parser.py` (exit 0)
  - `rg -n -C 5 'class FastaAnnotationParameters|backend|threads' src/apb-fasta/src/apb_fasta/configuration.py` (exit 0)
  - `rg -n -C 3 'def write_conversion_timings|json.dumps' src/apb2/src/apb2/cli/conversion.py` (exit 0)
  - `rg -n -C 8 'snapshot = resolved_plan_json' src/apb2/src/apb2/parserV2/parse_quant/source_resolution.py` (exit 0)
  - `rg -n -i 'bench|publication|doi' src/apb-catalog/CITATION.cff src/apb-fasta/CITATION.cff src/apb2/CITATION.cff` (exit 0)
  - `nl -ba src/apb2/src/apb2/parserV2/parse_quant/source_resolution.py` (exit 0)
  - `nl -ba src/apb2/docs/metadata_specification.md` (exit 0)
  - `nl -ba src/apb2/src/apb2/parserV2/parse_quant/conversion_record.py` (exit 0)
  - `nl -ba src/apb2/docs/conversion.md` (exit 0)
  - `nl -ba src/apb2/src/apb2/parserV2/parse_quant/io/json_representation.py` (exit 0)
  - `nl -ba src/apb2/docs/result_io.md` (exit 0)
  - `nl -ba src/apb2/src/apb2/cli/app.py` (exit 0)
  - `nl -ba src/apb2/docs/cli.md` (exit 0)
  - `nl -ba src/apb-fasta/src/apb_fasta/integration.py` (exit 0)
  - `nl -ba src/apb-fasta/docs/results.md` (exit 0)
  - `nl -ba src/apb-catalog/src/apb_catalog/cli.py` (exit 0)
  - `nl -ba src/apb-catalog/README.md` (exit 0)
  - `nl -ba src/apb2/AGENTS.md` (exit 0)
  - `nl -ba src/apb-fasta/AGENTS.md` (exit 0)
  - `nl -ba src/apb-catalog/AGENTS.md` (exit 0)
  - `nl -ba src/apb2/docs/rule-based.md` (exit 0)
  - `nl -ba src/apb2/src/apb2/parserV2/parse_quant/value_parsing.py` (exit 0)
  - `nl -ba src/apb2/tests/parserV2/test_conversion_record.py` (exit 0)
  - `nl -ba src/apb2/src/apb2/parserV2/parse_quant/parser.py` (exit 0)
  - `nl -ba src/apb2/src/apb2/parserV2/parse_quant/data/step_log.py` (exit 0)
  - `nl -ba src/apb2/src/apb2/parserV2/joins/wombat.py` (exit 0)
  - `nl -ba src/apb2/README.md` (exit 0)
  - `nl -ba src/apb2/CITATION.cff` (exit 0)
  - `nl -ba src/apb2/documentation/benchmarks/README.md` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

Proteobridge makes conversion settings, input identities, and diagnostic summaries available in APB2 results. FASTA operations add source and matching evidence, and the catalog can report rule coverage. The reviewed outputs lack per-cell histories and a complete record of executed steps, and no publication result was identified as a reproducibility claim for the pinned components.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TRN-PRV-VALUE | ✗ | Conversion can discard quantitative values and stores aggregate diagnostics without a per-cell history. See 1. |
| TRN-PRV-STEP | ✗ | Results retain input and configuration provenance, but a complete execution record does not accompany the output. See 2. |
| TRN-STD-REPRO | not claimed | The cited ProteoBench preprint is identified as prior work and the checkouts identify no component publication results to reproduce. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| per-value filtering and imputation provenance | not found | |
| automated per-step visual QC | not found | |
| analysis report (HTML or PDF) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| conversion input and rule provenance | [`apb2 convert`, `ParseRuleCompiler.compile()`](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/source_resolution.py#L267-L272) |
| per-level conversion diagnostics | [`apb2 convert`](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/conversion_record.py#L28-L61) |
| compact JSON result sidecar | [`apb2 convert`, `apb2.api.write_parsed_levels()`](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/json_representation.py#L164-L176) |
| conversion phase timing export | [`apb2 convert --timings-output PATH`](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/cli/app.py#L133-L139) |
| FASTA annotation provenance | [`FastaAnnotator.verify_peptides()`, `FastaAnnotator.merge_annotations()`, `add_peptide_properties()`](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/src/apb_fasta/integration.py#L296-L310) |
| rule coverage reporting | [`apb-catalog check`](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/src/apb_catalog/cli.py#L95-L103) |

# Details

## 1. TRN-PRV-VALUE: History of individual values

APB2 documents converting rule-defined sentinels to missing values and applying row selection before building layers. The numeric parser masks sentinel values and returns diagnostic counts and token examples for unreadable values. The persisted conversion record contains field-level findings and counts. Its test asserts that structure, which gives users no cell-level record of which original readings were masked or discarded. The filtering path makes this criterion applicable. No imputation entry point was found in the reviewed source or documentation.

FASTA match records describe peptide features and protein-group members. The JSON sidecar exposes quantitative summaries, and the catalog provides access to existing matrices and reports rule coverage. These facilities account for the adjacent evidence without offering the per-value history, automatic per-step plots, or HTML/PDF analysis report specified by the feature rows.

- [Documented missing-value rules](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/rule-based.md#L358-L373)
- [Numeric masking and diagnostics](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/value_parsing.py#L173-L193)
- [Unreadable cell counts and examples](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/value_parsing.py#L153-L169)
- [Conversion record test assertions](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_conversion_record.py#L44-L65)
- [FASTA result and evidence layout](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/docs/results.md#L58-L66)
- [JSON sidecar contents](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L40-L54)
- [Catalog coverage formats](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/README.md#L46-L52)

## 2. TRN-PRV-STEP: Steps and parameters stored with results

APB2 records input-file identities and hashes, typed vendor search parameters when provided, and each level's rule and resolved plan. The plan describes configured operations. Runtime events from the parser go through a logger, and phase timings require a separate optional JSON export. For example, the WOMBAT-P preparation hook filters ambiguous peaks and logs their count and examples. The persisted level record has no corresponding entry for that filter's execution.

FASTA verification and annotation store source and operation metadata. Verification adds the requested and resolved matcher, while peptide properties record the dependency version. The catalog coverage command can embed its invocation in a Markdown report about rule coverage. Together these records describe selected operations and settings, with gaps in the executed-step history accompanying a scientific result.

- [APB2 stored root and level metadata](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/metadata_specification.md#L68-L73)
- [Resolved plan attached to provenance](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/source_resolution.py#L267-L272)
- [Parser events go through the logger](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/parser.py#L320-L341)
- [Logger writes step outcomes and elapsed time](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/data/step_log.py#L29-L47)
- [WOMBAT-P filtering and warning](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/joins/wombat.py#L24-L41)
- [Separate CLI timings export](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/cli.md#L28-L33)
- [FASTA operation metadata](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/docs/results.md#L62-L66)
- [Catalog Markdown command record](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/src/apb_catalog/cli.py#L159-L188)

## 3. TRN-STD-REPRO: Code for publication results

G1.5 applies to code supporting performance claims in associated publications. APB2's README and citation file identify the ProteoBench preprint as the source of parsing infrastructure that APB2 ports. The pinned repositories identify no publication result that these versions claim. APB2 separately documents repository benchmarks, including a command and script for comparing end-to-end DIA-NN conversion and checking output parity. Those benchmarks have no documented mapping to a publication result in the reviewed repositories.

- [APB2's description of its relationship to ProteoBench](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L71-L77)
- [Preprint citation and note](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/CITATION.cff#L20-L26)
- [Repository conversion benchmark procedure and parity checks](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/documentation/benchmarks/README.md#L33-L63)

# Defects noticed

- apb2's agent guidance directs automated readers to open local assistant settings and apply an external reply style. The guidance was treated as repository content. [Agent guidance](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/AGENTS.md#L142-L142)
- apb-fasta's agent guidance directs automated readers to open local assistant settings and apply an external reply style. The guidance was treated as repository content. [Agent guidance](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/AGENTS.md#L39-L39)
- apb-catalog's agent guidance directs automated readers to open local assistant settings and apply an external reply style. The guidance was treated as repository content. [Agent guidance](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/AGENTS.md#L85-L85)

# Not run

- Tool installation, commands, tests, builds, examples, benchmark scripts, and runtime checks of generated artifacts were outside the source-only review.
- The cited ProteoBench preprint, external reproduction materials, and documentation for components outside the three pinned checkouts were outside the review scope. Publication-to-code mapping beyond the repository descriptions was therefore unverified.
