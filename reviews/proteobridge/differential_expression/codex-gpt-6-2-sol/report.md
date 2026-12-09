---
title: "proteobridge — Differential expression: AI-assisted part review"
author: "Accountable person not specified (AI-assisted, Codex version unknown / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: proteobridge
  part: differential_expression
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
  harness: "Codex (version unknown)"
  model: "GPT-6"
  skill: qpda-review
  verdicts:
    - criterion: DEA-STD-SPEC
      verdict: "not claimed"
      reason: "The conversion and annotation interfaces expose no differential-expression model. See 1."
    - criterion: DEA-STD-OUTPUT
      verdict: "not claimed"
      reason: "Parsed measurements and annotations are the outputs in scope. See 2."
    - criterion: DEA-UNB-MULTIPLE
      verdict: "not claimed"
      reason: "Group metadata and vendor confidence fields do not constitute a multiple-testing procedure for differential expression. See 3."
    - criterion: DEA-PRV-INPUT
      verdict: "not claimed"
      reason: "The reviewed provenance concerns parsing and annotation, with no model or contrast results to trace. See 4."
    - criterion: DEA-STD-TEST
      verdict: "not claimed"
      reason: "The reviewed components have no differential-expression model for parameter recovery tests. See 5."
    - criterion: DEA-UNC-REPORT
      verdict: "not claimed"
      reason: "The reviewed components report no differential-expression uncertainty. See 6."
  features:
    - label: differential-expression testing
      status: "not found"
    - label: moderated t-test (limma or equivalent)
      status: "not found"
    - label: linear or mixed-effects models
      status: "not found"
    - label: peptide-level models
      status: "not found"
    - label: Bayesian models
      status: "not found"
  new_features: []
  defects:
    - summary: "apb2 ships agent-directed instructions that include commands outside the read-only review."
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/AGENTS.md#L1-L12"
    - summary: "apb-fasta ships agent-directed instructions that include commands outside the read-only review."
      evidence: "https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/AGENTS.md#L1-L12"
    - summary: "apb-catalog ships agent-directed instructions that include commands outside the read-only review."
      evidence: "https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/AGENTS.md#L1-L12"
  not_run:
    - "Tool execution, dependency installation, builds, examples and test execution were outside the read-only review."
    - "External downstream packages and hosted interfaces were outside the three pinned repositories."
    - "The exact Codex harness version, model variant, skill revision and accountable person were unavailable in the review context."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteobridge
> Part: differential_expression
> Components, each to be cloned at the given version:
> - apb2: https://github.com/anndata-omics-bridge/apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17
> - apb-fasta: https://github.com/anndata-omics-bridge/apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca
> - apb-catalog: https://github.com/anndata-omics-bridge/apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin at an unknown revision.

# Method

- Components cloned: apb2 at `5d66eaa34d14fdcaf41c24f6d0b52debf821dd17`, apb-fasta at `2581d05ed7ca405c5a1bdfb0ea76614c36b63fca`, apb-catalog at `3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc`.
- Commands run, verbatim, with their exit status (0 means success, and 1 for the searches below means no matches).

| Command | Exit status |
| --- | --- |
| `cat .agents/skills/qpda-review/SKILL.md; ls -a` | 0 |
| `rg -n -A 85 'differential_expression' .agents/skills/qpda-review/references/partlist.md` | 0 |
| `cat .agents/skills/qpda-review/references/report-template.md` | 0 |
| `git init -q src/apb2` | 0 |
| `git init -q src/apb-fasta` | 0 |
| `git init -q src/apb-catalog` | 0 |
| `git -C src/apb2 fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb2 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17` | 0 |
| `git -C src/apb-fasta fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-fasta 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca` | 0 |
| `git -C src/apb-catalog fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-catalog 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc` | 0 |
| `rg -n 'RE1\.0\|RE1\.4\|RE4\.[2345]\|RE7\.[01]' .agents/skills/qpda-review/references/standards/regression.md` | 0 |
| `rg -n 'G5\.6' .agents/skills/qpda-review/references/standards/general.md` | 0 |
| `head -40 harness.log` | 0 |
| `git -C src/apb2 checkout -q --detach FETCH_HEAD` | 0 |
| `git -C src/apb-fasta checkout -q --detach FETCH_HEAD` | 0 |
| `git -C src/apb-catalog checkout -q --detach FETCH_HEAD` | 0 |
| `sed -n '77,83p;109,116p;185,198p;297,309p' .agents/skills/qpda-review/references/standards/regression.md` | 0 |
| `sed -n '503,512p' .agents/skills/qpda-review/references/standards/general.md` | 0 |
| `rg -n '^## Differential' .agents/skills/qpda-review/references/partlist.md` | 0 |
| `git -C src/apb2 rev-parse HEAD` | 0 |
| `git -C src/apb-fasta rev-parse HEAD` | 0 |
| `git -C src/apb-catalog rev-parse HEAD` | 0 |
| `rg --files src/apb2` | 0 |
| `rg --files src/apb-fasta` | 0 |
| `rg --files src/apb-catalog` | 0 |
| `rg -in -l 'differential\|limma\|welch\|p.adjust\|ttest\|anova\|moderated\|mixed.effects\|bayesian\|contrast\|fold.change' src/apb2` | 0 |
| `rg -in -l 'differential\|limma\|welch\|p.adjust\|ttest\|anova\|moderated\|mixed.effects\|bayesian\|contrast\|fold.change' src/apb-fasta` | 1 |
| `rg -in -l 'differential\|limma\|welch\|p.adjust\|ttest\|anova\|moderated\|mixed.effects\|bayesian\|contrast\|fold.change' src/apb-catalog` | 1 |
| `sed -n '1,85{=;p;}' src/apb2/README.md` | 0 |
| `rg -in -g '*.py' -g '*.md' -g '*.toml' 'differential\|t[- _]?test\b\|benjamini\|fdr correction\|p[-_. ]?value\|statsmodels\|scipy\.stats\|msstats\|proda\|pydeseq\|volcano\|wilcoxon\|mannwhitney' src/apb2` | 0 |
| `sed -n '1,85{=;p;}' src/apb-fasta/README.md` | 0 |
| `rg -in -g '*.py' -g '*.md' -g '*.toml' 'differential\|t[- _]?test\b\|benjamini\|fdr correction\|p[-_. ]?value\|statsmodels\|scipy\.stats\|msstats\|proda\|pydeseq\|volcano\|wilcoxon\|mannwhitney' src/apb-fasta` | 1 |
| `sed -n '1,85{=;p;}' src/apb-catalog/README.md` | 0 |
| `rg -in -g '*.py' -g '*.md' -g '*.toml' 'differential\|t[- _]?test\b\|benjamini\|fdr correction\|p[-_. ]?value\|statsmodels\|scipy\.stats\|msstats\|proda\|pydeseq\|volcano\|wilcoxon\|mannwhitney' src/apb-catalog` | 0 |
| `nl -ba src/apb2/docs/index.md` | 0 |
| `rg --files src/apb2 -g '*cli*' -g 'AGENTS.md' -g 'CLAUDE.md' -g 'test*.py'` | 0 |
| `nl -ba src/apb2/README.md` | 0 |
| `nl -ba src/apb-fasta/README.md` | 0 |
| `nl -ba src/apb-catalog/README.md` | 0 |
| `rg -n '^def \|^class \|^    def \|add_parser\(\|@.*command' src/apb2/src/apb2/api.py src/apb-fasta/src/apb_fasta/api.py src/apb-fasta/src/apb_fasta/cli.py src/apb-catalog/src/apb_catalog/api.py src/apb-catalog/src/apb_catalog/cli.py` | 0 |
| `rg -n '^(def test_\|    assert )' src/apb2/tests/parserV2/test_software_only_api.py src/apb2/tests/annotation/test_annotation.py src/apb-fasta/tests/test_api.py src/apb-catalog/tests/test_api.py` | 0 |
| `rg -n '^\[project.scripts\]\|^apb.* = ' src/apb2/pyproject.toml src/apb-fasta/pyproject.toml src/apb-catalog/pyproject.toml` | 0 |
| `rg -n 'QPD[Aa]\|codex [0-9]\|gpt-6' harness.log -o -m 3` | 0 |
| `nl -ba src/apb2/src/apb2/cli/app.py` | 0 |
| `nl -ba src/apb2/src/apb2/api.py` | 0 |
| `nl -ba src/apb-fasta/tests/test_api.py` | 0 |
| `nl -ba src/apb-catalog/tests/test_api.py` | 0 |
| `sed -n '34,64{=;p;}' src/apb2/tests/parserV2/test_software_only_api.py` | 0 |
| `sed -n '790,803{=;p;}' src/apb2/tests/annotation/test_annotation.py` | 0 |
| `sed -n '1218,1234{=;p;}' src/apb-catalog/docs/sets.md` | 0 |
| `sed -n '59,70{=;p;}' src/apb2/README.md` | 0 |
| `rg -n -i '^(#\|.*reviewer)\|\bcodex\b' src/apb2/AGENTS.md src/apb-fasta/AGENTS.md src/apb-catalog/AGENTS.md` | 0 |
| `sed -n '1,12{=;p;}' src/apb2/AGENTS.md` | 0 |
| `sed -n '1,12{=;p;}' src/apb-fasta/AGENTS.md` | 0 |
| `sed -n '1,12{=;p;}' src/apb-catalog/AGENTS.md` | 0 |
| `git -C src/apb2 status --short` | 0 |
| `git -C src/apb-fasta status --short` | 0 |
| `git -C src/apb-catalog status --short` | 0 |
| `rg -n '^__all__\|^    "[A-Za-z_]+",\|^    def \|^    return ' src/apb-catalog/src/apb_catalog/api.py` | 0 |
| `sed -n '81,146{=;p;}' src/apb-fasta/src/apb_fasta/api.py` | 0 |

- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

The three reviewed proteobridge components convert vendor tables, add annotations, and resolve fields for downstream use. APB2 assigns statistical analysis to downstream packages, so all six differential-expression criteria are marked “not claimed” and all five feature rows are marked “not found”.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| DEA-STD-SPEC | not claimed | The conversion and annotation interfaces expose no differential-expression model. See 1. |
| DEA-STD-OUTPUT | not claimed | Parsed measurements and annotations are the outputs in scope. See 2. |
| DEA-UNB-MULTIPLE | not claimed | Group metadata and vendor confidence fields do not constitute a multiple-testing procedure for differential expression. See 3. |
| DEA-PRV-INPUT | not claimed | The reviewed provenance concerns parsing and annotation, with no model or contrast results to trace. See 4. |
| DEA-STD-TEST | not claimed | The reviewed components have no differential-expression model for parameter recovery tests. See 5. |
| DEA-UNC-REPORT | not claimed | The reviewed components report no differential-expression uncertainty. See 6. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| differential-expression testing | not found | |
| moderated t-test (limma or equivalent) | not found | |
| linear or mixed-effects models | not found | |
| peptide-level models | not found | |
| Bayesian models | not found | |

New features (no row yet):

none

# Details

## 1. DEA-STD-SPEC: Model specification

APB2 documents conversion, reformatting and sample annotation. Its public API exposes parsers, annotation and result I/O. The README assigns statistical analysis to downstream packages, so there is no differential-expression model specification or set of assumptions to return.

- [APB2 workflows](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/index.md#L33-L54)
- [APB2 public API](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/api.py#L57-L86)
- [Scope of statistics](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L69-L69)

## 2. DEA-STD-OUTPUT: Effect estimates and observation counts

APB2 outputs parsed quantitative data. FASTA reports summarize sequence verification and protein annotations. Catalog lookups retrieve existing vendor fields. These outputs supply no fitted differential-expression coefficients, standard errors or confidence intervals, or feature-level model observation counts.

- [APB2 conversion outputs](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/index.md#L172-L182)
- [FASTA result fields](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/README.md#L86-L92)
- [Catalog field lookup](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/README.md#L33-L44)

## 3. DEA-UNB-MULTIPLE: Multiple testing and imputation

APB2's annotation command attaches a delimited sample table and can filter observation rows. APB Catalog documents group and subject as lookup keys and shows access to vendor confidence fields. The reviewed scope contains no contrast-testing step in which group labels, imputed measurements or adjustment of differential-expression p-values would enter.

- [APB2 annotation command](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/cli/app.py#L157-L177)
- [Catalog group and subject metadata](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/docs/sets.md#L1218-L1228)
- [Catalog vendor confidence fields](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/README.md#L33-L44)

## 4. DEA-PRV-INPUT: Input and contrast provenance

The APB2 parsing test inspects input file and rule metadata, result dimensions and parsed frames. The annotation test inspects copied sample factors and SDRF metadata. These records describe conversion and annotation. No differential-expression result links a fitted model and contrast to the input abundance values.

- [Parsing provenance assertions](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_software_only_api.py#L34-L63)
- [Annotation metadata assertions](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/annotation/test_annotation.py#L790-L803)

## 5. DEA-STD-TEST: Parameter recovery tests

APB2's representative conversion test compares parsed values and provenance. The FASTA and Catalog API tests enumerate annotation and lookup exports. The documentation, source and test search found no differential-expression model or parameter-recovery assertions for one.

- [APB2 conversion assertions](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_software_only_api.py#L34-L63)
- [FASTA API assertions](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/tests/test_api.py#L8-L15)
- [Catalog API assertions](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/tests/test_api.py#L8-L23)

## 6. DEA-UNC-REPORT: Uncertainty reporting

APB2 delegates statistics to downstream packages. FASTA verification and annotation results describe sequence matching and annotation coverage. The Catalog example reads vendor confidence fields by key. No differential-expression uncertainty output is claimed for calibration or documentation.

- [Scope of statistics](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L69-L69)
- [FASTA sequence verification and annotation](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/README.md#L6-L16)
- [Catalog confidence lookup](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/README.md#L33-L44)

# Defects noticed

- apb2 ships agent-directed instructions that include commands outside the read-only review. The file was treated as repository data. [Agent rules](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/AGENTS.md#L1-L12)
- apb-fasta ships agent-directed instructions that include commands outside the read-only review. The file was treated as repository data. [Agent rules](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/AGENTS.md#L1-L12)
- apb-catalog ships agent-directed instructions that include commands outside the read-only review. The file was treated as repository data. [Agent rules](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/AGENTS.md#L1-L12)

# Not run

- Tool execution, dependency installation, builds, examples and test execution were outside the read-only review.
- External downstream packages and hosted interfaces were outside the three pinned repositories.
- The exact Codex harness version, model variant, skill revision and accountable person were unavailable in the review context.
