---
title: "proteobridge — Summarisation: AI-assisted part review"
author: "qpda-partlist-review maintainer (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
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
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: SUM-STD-DOC
      verdict: "not claimed"
      reason: "No summarisation method is offered; aggregation is explicitly delegated to downstream packages. See 1."
    - criterion: SUM-UNB-LABELS
      verdict: "not claimed"
      reason: "The components perform no summarisation, so no group-label question arises within this part. See 2."
    - criterion: SUM-PRV-LINK
      verdict: "not claimed"
      reason: "No protein value is produced by summarisation here; lineage recording belongs to the separate apb-aggregate package. See 3."
    - criterion: SUM-STD-TEST
      verdict: "not claimed"
      reason: "There is no summarisation code in the components to test. See 4."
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
  defects: []
  not_run:
    - "The separate packages named as the actual home of summarisation (apb-aggregate, apb-export, msmu, ProteoPy, prolfqua) were not reviewed; they are not components of this tool."
    - "No tests were run (skill rule: tests are read, not run), and the AGENTS.md/CLAUDE.md development commands (uv sync, pytest, make check) were not executed."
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

qpda-review, from https://github.com/wolski/qpda-partlist-review at 7341e1d8a615b5ce498bbdbc6b1340d7739532ad.

# Method

- Components cloned: apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17, apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca, apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
- Commands run, verbatim, with their exit status (all exit 0):
  - `git init -q src/apb2 && git -C src/apb2 fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb2 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17 && git -C src/apb2 checkout -q --detach FETCH_HEAD && git -C src/apb2 rev-parse HEAD` (same pattern for apb-fasta and apb-catalog)
  - `ls src/apb2 src/apb-fasta src/apb-catalog`
  - `rg -n -i "summar|topn|top_n|top-n|median.polish|maxlfq|max_lfq|lfq|aggregate|rollup|protein.inference|..." src/apb2/src src/apb-fasta/src src/apb-catalog/src -l` and further `rg` searches over the three `docs/` trees, READMEs and CHANGES files for `summar|top.n|median.polish|maxlfq|roll|aggregat|rlm|robust`
  - `ls -R src/apb-fasta/src/apb_fasta`; `ls src/apb-catalog/src/apb_catalog`
  - `rg -n -i "apb-aggregate|apb_aggregate" src/apb2/README.md src/apb2/docs/*.md`
  - read of `src/apb-fasta/src/apb_fasta/calculation/protein_groups.py` (full file)
  - read of `src/apb2/src/apb2/parserV2/parse_quant/duplicates.py` (full file)
  - `nl -ba` / `sed -n` line-numbered reads of `src/apb2/README.md`, `src/apb2/docs/metadata_specification.md`, `src/apb2/docs/index.md`, `src/apb2/docs/rule-based.md`, `src/apb-fasta/README.md`, `src/apb-fasta/docs/index.md`, `src/apb-catalog/docs/index.md`, `src/apb-catalog/docs/sets.md`, `src/apb-catalog/README.md`, `src/apb-catalog/docs/exporters.md`, and the AGENTS.md/CLAUDE.md headers of all three components
  - `rg -n "def |class " src/apb-catalog/src/apb_catalog/resolver.py`
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

None of the three components performs summarisation: apb2 is a rules-driven converter that "only converts, so normalization, aggregation and statistics stay with the packages above" and "never derives one level from another", apb-fasta only verifies peptides against FASTA and merges FASTA annotations, and apb-catalog only resolves field names by reviewed meaning. The components do import vendor-computed summarised values (DIA-NN's `PG.TopN`/`PG_Normalised`, `PG_MaxLFQ`, MaxQuant's `LFQ intensity`) as protein-level layers, and apb-catalog classifies those fields with `aggregation` qualifiers (`top_n`, `maxlfq`, `sum`), but the roll-up itself is done by the quantification software or by separate packages such as apb-aggregate. Every criterion is therefore "not claimed" and every feature row "not found".

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| SUM-STD-DOC | not claimed | No summarisation method is offered by any component. See 1. |
| SUM-UNB-LABELS | not claimed | No summarisation step exists in which group labels could enter. See 2. |
| SUM-PRV-LINK | not claimed | No summarisation-produced protein value exists to link back to precursors; lineage is a record of the separate apb-aggregate package. See 3. |
| SUM-STD-TEST | not claimed | No summarisation code exists in the components, so there is nothing to test against known results or edge cases. See 4. |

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

## 1. SUM-STD-DOC: no summarisation method to document

I searched all three components' documentation and source for summarisation methods (sum/top-N, median polish, MaxLFQ, per-protein robust models, peptide-level models). apb2's README states the design boundary directly: "It converts every level a tool's tables report, from fragment to gene, together with the tool's search settings, and never derives one level from another. It only converts, so normalization, aggregation and statistics stay with the packages above" ([README.md L69](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L69)). Its convert command "performs conversion only" ([README.md L120](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L120)). apb-fasta's three operations are `verify_peptides`, `merge_annotations` and `add_peptide_properties` — none touches quantification values ([docs/index.md L9-L17](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/docs/index.md#L9-L17), [README.md L10-L16](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/README.md#L10-L16)). apb-catalog "finds a field of an APB2 result by what it means" — it resolves names, it computes nothing ([docs/index.md L3](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/docs/index.md#L3)). The one place in the components that sums values is apb2's duplicate-cell resolution, which reduces repeated rows of one measurement cell of one feature (`group_by(var_pos, obs_pos)` within a level), not multiple precursors into one protein ([duplicates.py L9-L24](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/duplicates.py#L9-L24)). Since the tool offers no summarisation method, there is no method documentation to judge; the criterion is not claimed.

## 2. SUM-UNB-LABELS: no summarisation step, so no label use

The criterion asks whether summarisation uses group labels. There is no summarisation step in these components: apb2 converts vendor tables level by level and never derives one level from another ([README.md L69](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L69)), apb-fasta works on sequences and FASTA records rather than intensity aggregation ([docs/index.md L9-L17](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/docs/index.md#L9-L17)), and apb-catalog resolves field names against reviewed vocabularies ([docs/index.md L3](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/docs/index.md#L3)). The verdict is not claimed.

## 3. SUM-PRV-LINK: no summarisation-produced value to link

The criterion asks whether each protein value keeps the link to the precursors or peptides that produced it. The components do not produce any protein value by summarisation. apb2 imports vendor-computed protein-level layers — for example DIA-NN 2.x's `PG.TopN` ([docs/rule-based.md L36](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/rule-based.md#L36)) — as they arrive from the quantification software, and records no derivation link because it performs no derivation ("never derives one level from another", [README.md L69](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L69)). Roll-up provenance is explicitly the domain of a separate package: the metadata specification lists `aggregate` as a record written by apb-aggregate with `provenance.lineage` ([docs/metadata_specification.md L55](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/metadata_specification.md#L55)), and apb-catalog's set documentation names apb-aggregate's "confidence-weighted rollups" as an external consumer ([sets.md L12](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/docs/sets.md#L12)). Not claimed.

## 4. SUM-STD-TEST: nothing to test

The criterion asks whether summarisation methods are tested against known results and edge cases (single peptide, all missing). No summarisation method exists in the three components (see 1), so no such tests exist and none are claimed. The closest code, apb2's duplicate-cell policies, is tested as conversion behaviour within one level, not as summarisation ([duplicates.py L9-L24](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/duplicates.py#L9-L24)). Not claimed.

Where I looked: apb2 `README.md`, `docs/` (index, rule-based, conversion, metadata_specification, result_io, architecture_converter, quickstart, supported_software), `CHANGES.md`, and `src/apb2/` including `parserV2/parse_quant/` (duplicates.py read in full; operations.py, joins, decomposition scanned for cross-feature aggregation); apb-fasta `README.md`, `docs/` (index, results, workflow, api, cli), `CHANGES.md` and `src/apb_fasta/` (calculation modules read, including protein_groups.py in full); apb-catalog `README.md`, `docs/` (index, sets, keyed, exporters, getting-started, api, contributing, maintaining) and `src/apb_catalog/` (resolver.py and anndata_catalog.py scanned for computation; only name/field resolution found). Vendor-computed summarised layers (`PG.TopN`, `PG_Normalised`, `PG_MaxLFQ`, `LFQ intensity`) are imported by apb2 and described by apb-catalog's `aggregation` qualifiers ([sets.md L60-L65](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/docs/sets.md#L60-L65)), but importing a vendor-computed value is not a summarisation method offered by the tool.

# Defects noticed

- none. Each component also ships `AGENTS.md`/`CLAUDE.md` files with development commands for coding agents (e.g. [apb2 AGENTS.md](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/AGENTS.md)); these are ordinary contributor instructions, were not followed, and contradict nothing in the documented design.

# Not run

- The separate packages named as the actual home of summarisation (apb-aggregate, apb-export, msmu, ProteoPy, prolfqua) were not reviewed; they are not components of this tool.
- No tests were run (skill rule: tests are read, not run), and the AGENTS.md/CLAUDE.md development commands (uv sync, pytest, make check) were not executed.
- Whether the rule JSON documents in `src/apb2/parserV2/vendor_parse_rules/` declare every vendor summarised column was checked only by targeted search, not by an exhaustive per-rule audit.