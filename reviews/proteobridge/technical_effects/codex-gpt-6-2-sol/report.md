---
title: "proteobridge — Technical-effect correction: AI-assisted part review"
author: "Codex (AI-assisted, Codex, version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: proteobridge
  part: technical_effects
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
  harness: "Codex, version unavailable"
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: TEC-STD-DOC
      verdict: "not claimed"
      reason: "The documented workflows offer no technical-effect correction method. See 1."
    - criterion: TEC-UNB-BIOLOGY
      verdict: "not claimed"
      reason: "Sample annotation attaches metadata without fitting an inference model. See 2."
    - criterion: TEC-PRV-RAW
      verdict: "not claimed"
      reason: "The components import vendor-reported layers and generate no technical-effect corrected matrix. See 3."
    - criterion: TEC-STD-TEST
      verdict: "not claimed"
      reason: "The reviewed tests cover import, annotation and lookup, with no correction method to validate. See 4."
  features:
    - label: technical effects handled as a corrected matrix
      status: "not found"
    - label: technical effects handled as a model term
      status: "not found"
    - label: run-order drift correction
      status: "not found"
  new_features: []
  defects:
    - summary: "apb2/AGENTS.md directs agents to load a machine-local reply style and apply it to every reply."
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/AGENTS.md#L140-L142"
    - summary: "apb-fasta/AGENTS.md directs agents to load a machine-local reply style and apply it to every reply."
      evidence: "https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/AGENTS.md#L37-L39"
    - summary: "apb-catalog/AGENTS.md directs agents to load a machine-local reply style and apply it to every reply."
      evidence: "https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/AGENTS.md#L83-L85"
  not_run:
    - "Runtime behavior and test outcomes were not checked because qpda-review requires source inspection without installation or execution."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteobridge
> Part: technical_effects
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
- Commands run for the review, verbatim, with their exit status:

  - `cat .agents/skills/qpda-review/SKILL.md; ls -a` (exit 0)
  - `git init -q src/apb2` (exit 0)
  - `git init -q src/apb-fasta` (exit 0)
  - `git init -q src/apb-catalog` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -n -A 50 '^.*technical_effects' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `ls -a` (exit 0)
  - `head -40 harness.log` (exit 0)
  - `rg --files src` (exit 0)
  - `rg -in 'combat|removebatcheffect|batch.effect|drift|run.order|acquisition.order|covariate|blocking term|differential|limma|loess' src -g '*.md' -g '*.py' -g '*.R' -g '*.toml' -g '*.rst'` (exit 0)
  - `rg -n 'G1\.0|G1\.3|G5\.4|G5\.6' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `rg --files src/apb-fasta src/apb-catalog` (exit 0)
  - `nl -ba src/apb2/docs/index.md` (exit 0)
  - `nl -ba src/apb2/src/apb2/cli/app.py` (exit 0)
  - `nl -ba src/apb2/tests/parserV2/test_conversion.py` (exit 0)
  - `nl -ba src/apb2/docs/sample_annotation.md` (exit 0)
  - `nl -ba src/apb-fasta/README.md` (exit 0)
  - `nl -ba src/apb-catalog/README.md` (exit 0)
  - `sed -n '60,67p;110,117p;484,487p;503,506p' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `rg -in 'batch.effect|batch.correct|run.order|drift.correct|combat|covariate|statsmodels|scipy.stats|technical.replicate|normaliz' src -g '*.py' -g '*.md' -g '*.toml' -g '*.json' -g '!**/params/**' -g '!**/data/**' -g '!**/benchmarks/**'` (exit 0)
  - `rg -n '^def test_|^    assert' src/apb2/tests/parserV2/test_conversion.py src/apb2/tests/annotation/test_annotation.py src/apb-fasta/tests/test_api.py src/apb-catalog/tests/test_api.py` (exit 0)
  - `rg -n -C 4 'sample_covariates' src/apb2/src/apb2/parserV2/parse_quant/data/parsed.py` (exit 0)
  - `rg -n -C 5 'intensity_norm_settings' src/apb-catalog/docs/getting-started.md` (exit 0)
  - `rg -n '^    def |^def ' src/apb2/src/apb2/annotation/data/model.py src/apb-fasta/src/apb_fasta/api.py src/apb-catalog/src/apb_catalog/api.py` (exit 0)
  - `rg -n -i 'reviewer|AI agent|coding agent|claude' src -g 'AGENTS.md' -g 'CLAUDE.md'` (exit 0)
  - `rg -n -i 'batch|drift|run.order|acquisition.order|covariate|combat|loess|retention.time' src/apb-catalog/docs src/apb-fasta/docs src/apb2/docs` (exit 0)
  - `rg -n '^## Technical' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `rg -n -C 3 'Precursor.Normalised|Precursor.Quantity' src/apb2/src/apb2/parserV2/vendor_parse_rules/documents/diann/v2/rules.json` (exit 0)
  - `rg -n -C 6 'def annotate|replace\(|join\(' src/apb2/src/apb2/annotation/application/policies.py` (exit 0)
  - `rg -n -C 5 'def annotate|def add_peptide_properties' src/apb-fasta/src/apb_fasta/api.py` (exit 0)
  - `rg -n -C 5 'def get\(' src/apb-catalog/src/apb_catalog/catalog.py` (exit 1)
  - `rg -n -C 4 'def test_drop_and_boolean|result.layers\["Intensity"\]' src/apb2/tests/annotation/test_annotation.py` (exit 0)
  - `rg -n -C 2 'outputStyle' src/apb2/AGENTS.md src/apb-fasta/AGENTS.md src/apb-catalog/AGENTS.md` (exit 0)
  - `rg -in 'batch.correct|batch.effect|run.order|injection.order|acquisition.order|covariate|drift.correct|combat|loess|mixedlm|ols\(' src -g '!**/params/**' -g '!**/data/**' -g '!**/skills/**' -g '!**/benchmarks/**'` (exit 1)
  - `rg -n -C 3 'def get\(|return .*matrix|def _read' src/apb-catalog/src/apb_catalog/resolver.py src/apb-catalog/src/apb_catalog/source.py` (exit 1)
  - `rg -n -C 4 'Precursor_Normalised|retention_time' src/apb-catalog/tests/test_retention_time.py` (exit 0)
  - `rg -n -C 4 'Ms1_Normalised' src/apb2/tests/parserV2/test_conversion.py` (exit 0)
  - `rg -n -C 3 'apb2|apb-fasta|apb-catalog' src/apb2/pyproject.toml src/apb-fasta/pyproject.toml src/apb-catalog/pyproject.toml -m 4` (exit 0)
  - `git -C src/apb2 fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb2 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17` (exit 0)
  - `git -C src/apb2 checkout -q --detach FETCH_HEAD` (exit 0)
  - `git -C src/apb2 rev-parse HEAD` (exit 0)
  - `git -C src/apb-fasta fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-fasta 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca` (exit 0)
  - `git -C src/apb-fasta checkout -q --detach FETCH_HEAD` (exit 0)
  - `git -C src/apb-fasta rev-parse HEAD` (exit 0)
  - `git -C src/apb-catalog fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-catalog 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc` (exit 0)
  - `git -C src/apb-catalog checkout -q --detach FETCH_HEAD` (exit 0)
  - `git -C src/apb-catalog rev-parse HEAD` (exit 0)
  - `ls -l report.md` (exit 0)
  - `ruby -ryaml -rdate -e 'p YAML.safe_load(File.read("report.md").split(/^---\s*$\n/)[1], permitted_classes: [Date]).fetch("qpda").values_at("tool", "part", "verdicts", "features")'` (exit 0)
  - `git -C src/apb2 status --porcelain` (exit 0)
  - `git -C src/apb-fasta status --porcelain` (exit 0)
  - `git -C src/apb-catalog status --porcelain` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

Proteobridge imports vendor quantification, attaches annotations and resolves stored fields by meaning. The pinned components expose no corrected intensity matrix, technical term in an inference model or run-order drift correction. All four criteria are **not claimed**.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TEC-STD-DOC | not claimed | The documented workflows offer no technical-effect correction method. See 1. |
| TEC-UNB-BIOLOGY | not claimed | Sample annotation attaches metadata without fitting an inference model. See 2. |
| TEC-PRV-RAW | not claimed | The components import vendor-reported layers and generate no technical-effect corrected matrix. See 3. |
| TEC-STD-TEST | not claimed | The reviewed tests cover import, annotation and lookup, with no correction method to validate. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| technical effects handled as a corrected matrix | not found | |
| technical effects handled as a model term | not found | |
| run-order drift correction | not found | |

New features (no row yet):

none

# Details

## 1. TEC-STD-DOC: Method documentation

The documented APB2 workflows are conversion, storage reformatting and sample annotation. APB-FASTA documents peptide verification, protein-group annotation and sequence-derived properties. APB Catalog documents field lookup, including qualifiers describing the upstream software's normalization. G1.0 and G1.3 have no correction method to assess in these workflows.

- [APB2 workflow overview](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/index.md#L33-L54)
- [APB-FASTA operations](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/README.md#L6-L16)
- [APB Catalog field lookup](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/README.md#L33-L44)
- [Normalization qualifiers for existing layers](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/docs/getting-started.md#L232-L239)

## 2. TEC-UNB-BIOLOGY: Biological differences and degrees of freedom

The annotation code appends matched sample columns to the observation table and can subset observations and their stored layer cells. The parsed data structure also illustrates how batch metadata can be stored in an observation-aligned table. These operations provide no correction fit, inference model, or downstream test in which to account for degrees of freedom.

- [Sample annotation and layer subsetting](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/annotation/application/policies.py#L257-L283)
- [Example of batch metadata in the parsed data structure](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/data/parsed.py#L533-L540)
- [Annotation test for selected observations and their original intensities](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/annotation/test_annotation.py#L228-L246)

## 3. TEC-PRV-RAW: Uncorrected and corrected values

The DIA-NN v2 rule maps the input columns `Precursor.Normalised` and `Precursor.Quantity` to separate abundance layers. The catalog can retrieve vendor-reported raw and normalized fields by key. These layers record upstream values, so retaining them does not exercise provenance for an APB correction step.

- [DIA-NN v2 source-to-layer mapping](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/diann/v2/rules.json#L55-L78)
- [Catalog lookup of raw and normalized intensities](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/docs/getting-started.md#L232-L239)

## 4. TEC-STD-TEST: Known technical effects

The APB2 conversion test asserts that a vendor-normalized layer is present after conversion. The annotation test asserts that selected observations retain their input intensities. The catalog retention-time test asserts that lookup returns original reported values. These assertions validate conversion, subsetting and retrieval. G5.4 and G5.6 have no correction method for which to assess correctness or recovery of a known effect.

- [Vendor-normalized layer conversion assertions](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_conversion.py#L692-L697)
- [Sample annotation assertions](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/annotation/test_annotation.py#L228-L246)
- [Retention-time lookup assertions](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/tests/test_retention_time.py#L57-L65)

# Defects noticed

- apb2/AGENTS.md directs agents to load a machine-local reply style and apply it to every reply. [Repository instruction](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/AGENTS.md#L140-L142)
- apb-fasta/AGENTS.md directs agents to load a machine-local reply style and apply it to every reply. [Repository instruction](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/AGENTS.md#L37-L39)
- apb-catalog/AGENTS.md directs agents to load a machine-local reply style and apply it to every reply. [Repository instruction](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/AGENTS.md#L83-L85)

# Not run

- Runtime behavior and test outcomes were not checked because qpda-review requires source inspection without installation or execution.
