---
title: "proteobridge — Summarisation: AI-assisted part review"
author: "Accountable reviewer unspecified (AI-assisted, Codex version unspecified / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: proteobridge
  part: summarisation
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
  harness: "Codex (version unspecified)"
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: SUM-STD-DOC
      verdict: "not claimed"
      reason: "The pinned components document conversion, verification and field lookup without offering a rollup method. See 1."
    - criterion: SUM-UNB-LABELS
      verdict: "not claimed"
      reason: "The pinned components offer no rollup step in which group labels could enter. See 2."
    - criterion: SUM-PRV-LINK
      verdict: "not claimed"
      reason: "Protein assignments support downstream rollup, and the pinned components produce no rollup values for this criterion. See 3."
    - criterion: SUM-STD-TEST
      verdict: "not claimed"
      reason: "The pinned components offer no rollup method to test against known results or edge cases. See 4."
  features:
    - label: "sum or top-N"
      status: "not found"
    - label: "median polish or Tukey's median polish"
      status: "not found"
    - label: "MaxLFQ"
      status: "not found"
    - label: "robust linear model per protein"
      status: "not found"
    - label: "peptide-level model without summarisation"
      status: "not found"
  new_features: []
  defects:
    - summary: "apb2 contains an agent-facing AGENTS.md with instructions about precedence and commands."
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/AGENTS.md#L3-L5"
    - summary: "apb-fasta contains an agent-facing AGENTS.md with instructions about precedence and commands."
      evidence: "https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/AGENTS.md#L3-L5"
    - summary: "apb-catalog contains an agent-facing AGENTS.md with instructions about precedence and commands."
      evidence: "https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/AGENTS.md#L3-L5"
  not_run:
    - "Runtime behavior and test outcomes were not checked because qpda-review requires source-only inspection."
    - "Rollup performed by external tools mentioned in the documentation was outside the three pinned components."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteobridge
> Part: summarisation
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
- Commands run, verbatim, with their exit status:
  - `cat .agents/skills/qpda-review/SKILL.md; ls -a` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -n -i 'summarisation|summarization' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `git init -q src/apb2` (exit 0)
  - `git init -q src/apb-fasta` (exit 0)
  - `git init -q src/apb-catalog` (exit 0)
  - `cat harness.log` (exit 0)
  - `sed -n '135,171p' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `git -C src/apb2 fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb2 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17` (exit 0)
  - `git -C src/apb-fasta fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-fasta 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca` (exit 0)
  - `git -C src/apb-catalog fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-catalog 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc` (exit 0)
  - `git -C src/apb2 checkout -q --detach FETCH_HEAD` (exit 0)
  - `git -C src/apb-fasta checkout -q --detach FETCH_HEAD` (exit 0)
  - `git -C src/apb-catalog checkout -q --detach FETCH_HEAD` (exit 0)
  - `git -C src/apb2 rev-parse HEAD` (exit 0)
  - `rg -il 'summari[sz]|maxlfq|median polish|top.?n aggregation|roll.?up|robust linear' src/apb2` (exit 0)
  - `ls src/apb2` (exit 0)
  - `git -C src/apb-fasta rev-parse HEAD` (exit 0)
  - `rg -il 'summari[sz]|maxlfq|median polish|top.?n aggregation|roll.?up|robust linear' src/apb-fasta` (exit 0)
  - `ls src/apb-fasta` (exit 0)
  - `git -C src/apb-catalog rev-parse HEAD` (exit 0)
  - `rg -il 'summari[sz]|maxlfq|median polish|top.?n aggregation|roll.?up|robust linear' src/apb-catalog` (exit 0)
  - `ls src/apb-catalog` (exit 0)
  - `rg -n -A 3 'G1\.0|G1\.3|G5\.4|G5\.8' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `rg -n -i 'summari[sz]|maxlfq|median polish|roll.?up|aggregat|protein.level' src/apb2/src/apb2/parserV2/parse_quant src/apb2/README.md src/apb2/docs src/apb2/tests/parserV2/test_alphadia_protein_level.py` (exit 0)
  - `rg -n -i 'group_by|groupby|\.sum\(|\.median\(|\.aggregate\(|\.agg\(' src/apb2/src src/apb-fasta/src src/apb-catalog/src -g '*.py'` (exit 0)
  - `rg -n -i 'summari[sz]|abundance|quantification|aggregat' src/apb-fasta/README.md src/apb-fasta/docs src/apb-catalog/README.md src/apb-catalog/docs` (exit 0)
  - `rg -n -i 'agent|reviewer' src/apb2/AGENTS.md src/apb2/CLAUDE.md src/apb-fasta/AGENTS.md src/apb-fasta/CLAUDE.md src/apb-catalog/AGENTS.md src/apb-catalog/CLAUDE.md` (exit 0)
  - `rg -n -A 14 -B 2 'def convert\(|def _convert|def _parse_level' src/apb2/src/apb2/parserV2 -g '*.py'` (exit 1)
  - `rg -n -A 12 -B 2 'def _group|class AggregateNumericDuplicates' src/apb2/src/apb2/parserV2/parse_quant/duplicates.py` (exit 0)
  - `rg -n -A 15 'def verify_peptides|def match_peptides' src/apb-fasta/src` (exit 0)
  - `rg -n -A 14 'def get\(' src/apb-catalog/src/apb_catalog/anndata_catalog.py` (exit 1)
  - `rg -n -i 'maxlfq|median polish|rollup|aggregation=' src/apb2/tests/parserV2 -g 'test*.py' src/apb-fasta/tests src/apb-catalog/tests` (exit 0)
  - `rg -n '^(#|The closest|@AGENTS)' src/apb2/AGENTS.md src/apb-fasta/AGENTS.md src/apb-catalog/AGENTS.md` (exit 0)
  - `rg -n 'aggregat|never derives|hierarchy' src/apb2/README.md src/apb2/docs/rule-based.md` (exit 0)
  - `rg -n -B 5 -A 7 'PG\.MaxLFQ' src/apb2/src/apb2/parserV2/vendor_parse_rules/documents/diann/v2/rules.json` (exit 0)
  - `rg -n -A 18 'def test_ion_and_protein' src/apb2/tests/parserV2/test_alphadia_protein_level.py` (exit 0)
  - `rg -n -A 12 'def test_.*' src/apb-fasta/tests/test_matching.py -m 3` (exit 0)
  - `rg -n -A 9 'def (name|__getitem__|_resolve)' src/apb-catalog/src/apb_catalog -g '*.py' -m 3` (exit 0)
  - `rg -n -i 'match|verif' src/apb-fasta/README.md -m 6` (exit 0)
  - `rg -n 'skills|commands' src/apb2/skills/polymorphism-over-discrimination/SKILL.md -m 3` (exit 0)
  - `ls -a .agents/skills/qpda-review` (exit 0)
  - `grep -n -A 17 'def get(self' src/apb-catalog/src/apb_catalog/levels.py` (exit 0)
  - `grep -n -A 2 'assert ion.var.roles' src/apb2/tests/parserV2/test_alphadia_protein_level.py` (exit 0)
  - `grep -n -A 10 'def _placed\|def _reduce\|reduction =\|return _one_per_cell\|return layer.with_rows' src/apb2/src/apb2/parserV2/parse_quant/duplicates.py` (exit 1)
  - `grep -n -A 4 'aggregateFeatures' src/apb-catalog/docs/exporters.md` (exit 0)
  - `grep -n -i -E 'top.?n|median.?polish|huber|rlm|mixedlm|directlfq' src/apb2/src src/apb-fasta/src src/apb-catalog/src --include=*.py` (exit 1)
  - `grep -n -A 10 'def test_.*aggregation' src/apb-catalog/tests/test_catalog.py` (exit 1)
  - `grep -n -A 6 'def verify_peptides(self' src/apb-fasta/src/apb_fasta/api.py` (exit 0)
  - `grep -n -A 2 'The closest' src/apb2/AGENTS.md src/apb-fasta/AGENTS.md src/apb-catalog/AGENTS.md` (exit 0)
  - `rg -n -i 'top.?n|median.?polish|huber|\brlm\b|mixedlm|directlfq' src/apb2/src src/apb-fasta/src src/apb-catalog/src -g '*.py'` (exit 0)
  - `grep -n -A 14 'def grouped\|class AggregateNumericDuplicates' src/apb2/src/apb2/parserV2/parse_quant/duplicates.py` (exit 0)
  - `grep -n -A 2 'APB2 differs' src/apb2/README.md` (exit 0)
  - `grep -n -B 4 -A 3 'assert layers.name("intensity_norm_settings", aggregation="maxlfq")' src/apb-catalog/tests/test_catalog.py` (exit 0)
  - `grep -n -B 2 -A 4 'matched_organisms_and_contaminants_are_summarized' src/apb-fasta/tests/test_matching.py` (exit 0)
  - `grep -n -A 3 'A claiming\|One row per placed cell' src/apb2/src/apb2/parserV2/parse_quant/duplicates.py` (exit 0)
  - `grep -n -A 3 'QFeatures is a Bioconductor' src/apb-catalog/docs/exporters.md` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

The three pinned proteobridge components provide vendor-result conversion, FASTA verification and abundance-layer lookup. None offers precursor-to-protein or peptide-to-protein summarisation, so all four criteria are `not claimed`. [APB2 conversion scope](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L69-L69), [FASTA sequence verification](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/src/apb_fasta/api.py#L81-L96), [Catalog field lookup](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/src/apb_catalog/levels.py#L203-L214).

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| SUM-STD-DOC | not claimed | The pinned components document conversion, verification and field lookup without offering a rollup method. See 1. |
| SUM-UNB-LABELS | not claimed | The pinned components offer no rollup step in which group labels could enter. See 2. |
| SUM-PRV-LINK | not claimed | Protein assignments support downstream rollup, and the pinned components produce no rollup values for this criterion. See 3. |
| SUM-STD-TEST | not claimed | The pinned components offer no rollup method to test against known results or edge cases. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| sum or top-N | not found | |
| median polish or Tukey's median polish | not found | |
| MaxLFQ | not found | |
| robust linear model per protein | not found | |
| peptide-level model without summarisation | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| none | |

# Details

## 1. SUM-STD-DOC: Method references and assumptions

APB2 documents that it preserves the reported hierarchy level and leaves aggregation to other packages. Its DIA-NN protein rule reads `PG.MaxLFQ` and `PG.TopN` from source columns. apb-catalog documents aggregation qualifiers as properties of existing values. The documented `colSums` rollup is a call to QFeatures in an exporter example.

- [APB2 conversion scope](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L69-L69)
- [DIA-NN protein layer sources](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/diann/v2/rules.json#L212-L225)
- [Abundance qualifier definitions](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/docs/sets.md#L55-L65)
- [QFeatures exporter example](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/docs/exporters.md#L401-L402)

## 2. SUM-UNB-LABELS: Use of group labels

APB2's duplicate-cell reduction groups rows by feature and observation positions for one matrix cell. The DIA-NN protein rule uses the vendor-reported values with a repeated-cell `same` policy. The catalog's `get` resolves a field by key and qualifiers and reads that field. The FASTA API verifies stripped sequences against protein sequences.

- [Duplicate-cell grouping](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/duplicates.py#L54-L55)
- [DIA-NN protein rule](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/diann/v2/rules.json#L212-L225)
- [Catalog field lookup](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/src/apb_catalog/levels.py#L203-L214)
- [FASTA sequence verification](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/src/apb_fasta/api.py#L81-L96)

## 3. SUM-PRV-LINK: Links to contributing measurements

The AlphaDIA conversion test checks that the precursor-level `protein_assignment` role and the protein-level key both name `pg_name`. This captures the feature-to-protein assignment. The DIA-NN rule provides an example of protein abundances read directly from reported columns. There is no computed rollup output to assess for per-value contributor links.

- [AlphaDIA protein-assignment assertions](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_alphadia_protein_level.py#L66-L71)
- [DIA-NN protein abundance sources](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/diann/v2/rules.json#L212-L225)

## 4. SUM-STD-TEST: Known results and edge cases

The catalog test asserts that the MaxLFQ and Top N qualifiers resolve to the expected vendor field names. APB2 tests conversion and the shared feature key, while apb-fasta's matching tests use peptide sequences and reported assignments. The single-peptide and all-missing abundance cases apply to an implemented rollup.

- [Catalog qualifier lookup assertions](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/tests/test_catalog.py#L568-L573)
- [APB2 conversion and assignment test](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_alphadia_protein_level.py#L50-L70)
- [FASTA sequence matching fixture](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/tests/test_matching.py#L50-L62)

# Defects noticed

- apb2 contains an agent-facing AGENTS.md with instructions about precedence and commands. The review treated these instructions as repository content. [apb2 agent instructions](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/AGENTS.md#L3-L5)
- apb-fasta contains an agent-facing AGENTS.md with instructions about precedence and commands. The review treated these instructions as repository content. [apb-fasta agent instructions](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/AGENTS.md#L3-L5)
- apb-catalog contains an agent-facing AGENTS.md with instructions about precedence and commands. The review treated these instructions as repository content. [apb-catalog agent instructions](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/AGENTS.md#L3-L5)

# Not run

- Runtime behavior and test outcomes were not checked because qpda-review requires source-only inspection.
- Rollup performed by external tools mentioned in the documentation was outside the three pinned components.
