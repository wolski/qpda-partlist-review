---
title: "proteobridge — Normalisation: AI-assisted part review"
author: "Codex (AI-assisted, Codex CLI, version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: proteobridge
  part: normalisation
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
  harness: "Codex CLI (version unavailable)"
  model: "GPT-6"
  skill: qpda-review
  verdicts:
    - criterion: NRM-STD-DOC
      verdict: "not claimed"
      reason: "The components provide no cross-sample intensity normalisation method to document. See 1."
    - criterion: NRM-UNB-LABELS
      verdict: "not claimed"
      reason: "The components provide no normalisation step in which to assess group-label use. See 2."
    - criterion: NRM-PRV-RAW
      verdict: "not claimed"
      reason: "APB2 retains separate raw and normalised vendor fields where supplied, but produces no normalised values of its own. See 3."
    - criterion: NRM-STD-TEST
      verdict: "not claimed"
      reason: "The relevant tests assert vendor-field lookup, with no normalisation algorithm in scope. See 4."
  features:
    - label: "choice among several normalisation methods"
      status: "not found"
    - label: "median or mean centring"
      status: "not found"
    - label: "quantile normalisation"
      status: "not found"
    - label: "variance-stabilising normalisation"
      status: "not found"
    - label: "robust scaling (e.g. z-score with robust estimators)"
      status: "not found"
  new_features: []
  defects:
    - summary: "The APB Catalog Sets overview lists two incorrect abundance keys."
      evidence: "https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/docs/sets.md#L42-L46"
    - summary: "APB2 ships a contributor skill containing agent-directed instructions to edit project guidance."
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/skills/directed-folder-imports/SKILL.md#L183-L189"
  not_run:
    - "Runtime conversion, catalog lookups and repository tests were not run because qpda-review requires source inspection only."
    - "Normalisation algorithms in vendor software and downstream packages were outside the pinned components."
    - "The harness version and exact model variant were unavailable in the review metadata."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteobridge
> Part: normalisation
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
  - ``/bin/zsh -lc 'cat .agents/skills/qpda-review/SKILL.md; ls -a'`` (exit 0)
  - ``/bin/zsh -lc 'cat .agents/skills/qpda-review/references/report-template.md'`` (exit 0)
  - ``/bin/zsh -lc 'rg --files --hidden -g AGENTS.md'`` (exit 1)
  - ``/bin/zsh -lc "rg -n -i 'normalisation' .agents/skills/qpda-review/references/partlist.md"`` (exit 0)
  - ``/bin/zsh -lc 'git init -q src/apb-fasta'`` (exit 0)
  - ``/bin/zsh -lc 'git init -q src/apb-catalog'`` (exit 0)
  - ``/bin/zsh -lc 'git init -q src/apb2'`` (exit 0)
  - ``/bin/zsh -lc 'git -C src/apb-fasta fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-fasta 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca'`` (exit 0)
  - ``/bin/zsh -lc 'git -C src/apb-catalog fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-catalog 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc'`` (exit 0)
  - ``/bin/zsh -lc 'git -C src/apb2 fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb2 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17'`` (exit 0)
  - ``/bin/zsh -lc 'git -C src/apb-catalog checkout -q --detach FETCH_HEAD'`` (exit 0)
  - ``/bin/zsh -lc 'git -C src/apb-catalog rev-parse HEAD'`` (exit 0)
  - ``/bin/zsh -lc 'git -C src/apb-fasta checkout -q --detach FETCH_HEAD'`` (exit 0)
  - ``/bin/zsh -lc 'git -C src/apb-fasta rev-parse HEAD'`` (exit 0)
  - ``/bin/zsh -lc 'git -C src/apb2 checkout -q --detach FETCH_HEAD'`` (exit 0)
  - ``/bin/zsh -lc 'git -C src/apb2 rev-parse HEAD'`` (exit 0)
  - ``/bin/zsh -lc 'head -30 harness.log'`` (exit 0)
  - ``/bin/zsh -lc "sed -n '56,95p' .agents/skills/qpda-review/references/partlist.md"`` (exit 0)
  - ``/bin/zsh -lc 'rg --files src'`` (exit 0)
  - ``/bin/zsh -lc "rg -in 'normali[sz]|quantile|vsn|scal(e|ing)|center(ing)?' src/apb2 src/apb-fasta src/apb-catalog -g '"'!*.lock'"' -g '"'!*.svg'"' -g '"'!*.json'"' -g '"'!*.csv'"' -g '"'!*.tsv'"' -g '"'!*.ipynb'"'"`` (exit 0)
  - ``/bin/zsh -lc "sed -n '56,90p' .agents/skills/qpda-review/references/partlist.md"`` (exit 0)
  - ``/bin/zsh -lc "rg -n 'version|model' harness.log -m 1 -o"`` (exit 0)
  - ``/bin/zsh -lc "rg --files src -g 'README*' -g '*quant*.py' -g '*lookup*.py' -g '*matrix*.py' -g '*cli*.py'"`` (exit 0)
  - ``/bin/zsh -lc "rg -in 'intensit.*normali[sz]|normali[sz].*intensit|quantile|variance.stabili|median.center|median.scal|total.ion|log2' src -g '*.py' -g '*.md' -g '*.toml'"`` (exit 0)
  - ``/bin/zsh -lc 'nl -ba src/apb2/README.md'`` (exit 0)
  - ``/bin/zsh -lc 'nl -ba src/apb-fasta/README.md'`` (exit 0)
  - ``/bin/zsh -lc "rg -n 'G1\\.0|G1\\.3|G5\\.4|G5\\.5' .agents/skills/qpda-review/references/standards/general.md"`` (exit 0)
  - ``/bin/zsh -lc 'nl -ba src/apb-catalog/README.md'`` (exit 0)
  - ``/bin/zsh -lc "rg -n -i 'ignore previous|ai reviewer|language model|prompt injection|agent instructions' src -g '*.md' -g '*.py'"`` (exit 0)
  - ``/bin/zsh -lc "rg -n 'def get\\(|def .*layer|layer\\[' src/apb-catalog/src src/apb2/src/apb2/parserV2/parse_quant -g '*.py'"`` (exit 0)
  - ``/bin/zsh -lc "rg -in 'normaliz|normalis|quantile|scal(e|ing)' src/apb-fasta -g '*.md' -g '*.py'"`` (exit 0)
  - ``/bin/zsh -lc "sed -n '60,66p;110,117p;484,507p' .agents/skills/qpda-review/references/standards/general.md"`` (exit 0)
  - ``/bin/zsh -lc "rg -n 'Precursor_Quantity|Precursor_Normalised' src/apb2/src -g '*.json'"`` (exit 0)
  - ``/bin/zsh -lc "rg -n '"'^.{0,200}item.started'"' harness.log -m 60"`` (exit 0)
  - ``/bin/zsh -lc "rg -n 'def |log|scale|median' src/apb2/src/apb2/parserV2/parse_quant/value_parsing.py src/apb-catalog/src/apb_catalog/levels.py src/apb-fasta/src/apb_fasta/api.py"`` (exit 0)
  - ``/bin/zsh -lc 'nl -ba src/apb2/src/apb2/parserV2/vendor_parse_rules/documents/diann/v2/rules.json'`` (exit 0)
  - ``/bin/zsh -lc "rg -n -A 24 'def _numeric_layer' src/apb2/src/apb2/parserV2/parse_quant/value_parsing.py"`` (exit 0)
  - ``/bin/zsh -lc "rg -n -A 20 -B 2 'def get\\(|def _matrix' src/apb-catalog/src/apb_catalog/levels.py"`` (exit 0)
  - ``/bin/zsh -lc "rg -n -A 12 -B 3 'def annotate\\(' src/apb-fasta/src/apb_fasta/api.py"`` (exit 0)
  - ``/bin/zsh -lc "rg -n -A 7 -B 4 'Add the concise rule' src/apb2/skills/directed-folder-imports/SKILL.md"`` (exit 0)
  - ``/bin/zsh -lc "rg -n -A 15 -B 4 'DIA-NN across runs|Each set lists its keys' src/apb-catalog/docs/getting-started.md"`` (exit 0)
  - ``/bin/zsh -lc "rg -n -A 8 'Keys name kind and normalization' src/apb-catalog/docs/sets.md"`` (exit 0)
  - ``/bin/zsh -lc "rg -n -A 44 -B 4 'def test_.*abundance|ion.name\\(\"intensity_norm_settings\"' src/apb-catalog/tests/test_catalog.py"`` (exit 0)
  - ``/bin/zsh -lc "rg -n -A 12 -B 4 'def _summary' src/apb2/src/apb2/parserV2/parse_quant/uninformative.py"`` (exit 0)
  - ``/bin/zsh -lc "rg -n -A 14 -B 3 'for .* in .*layers.items\\(' src/apb2/src/apb2/parserV2/parse_quant/io/anndata_writer.py"`` (exit 0)
  - ``/bin/zsh -lc "rg -n -A 13 -B 1 '### Vocabulary' src/apb-catalog/docs/sets.md -m 1"`` (exit 0)
  - ``/bin/zsh -lc "rg -in 'quantile.norm|median.norm|mean.norm|variance.stabili|robust.scal|standardscaler|normaliz(e|ation)_lfq|normalisation.factor' src -g '*.py' -g '*.md' -g '*.json' -g '*.ipynb' -g '"'!**/data/**'"' --max-columns 200"`` (exit 0)
  - ``/bin/zsh -lc "rg -o '\"id\":\"item_[0-9]+\",\"type\":\"command_execution\",\"command\":\"(?:\\\\.|["'^"'"\\\\])*\"|\"exit_code\":[0-9]+,\"status\":\"(?:completed|failed)\"' harness.log"`` (exit 0)
  - ``/bin/zsh -lc "rg -n -A 9 'def _masked' src/apb2/src/apb2/parserV2/parse_quant/value_parsing.py"`` (exit 0)
  - ``/bin/zsh -lc "rg -n 'intensity_norm_settings|intensity_norm_unknown' src/apb-catalog/docs/sets.md -m 5 --max-columns 250"`` (exit 0)
  - ``rg -o '"id":"item_[0-9]+","type":"command_execution","command":"(?:\\.|[^"\\])*"|"exit_code":[0-9]+,"status":"(?:completed|failed)"' harness.log`` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

The reviewed proteobridge components import and expose vendor-reported intensity layers, including raw and normalised values where the vendor supplies both. APB2 leaves cross-sample intensity normalisation to downstream packages, so all four criteria are “not claimed”.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| NRM-STD-DOC | not claimed | The components provide no cross-sample intensity normalisation method to document. See 1. |
| NRM-UNB-LABELS | not claimed | The components provide no normalisation step in which to assess group-label use. See 2. |
| NRM-PRV-RAW | not claimed | APB2 retains separate raw and normalised vendor fields where supplied, but produces no normalised values of its own. See 3. |
| NRM-STD-TEST | not claimed | The relevant tests assert vendor-field lookup, with no normalisation algorithm in scope. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| choice among several normalisation methods | not found | |
| median or mean centring | not found | |
| quantile normalisation | not found | |
| variance-stabilising normalisation | not found | |
| robust scaling (e.g. z-score with robust estimators) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| none | |

# Details

## 1. NRM-STD-DOC: Method references and assumptions

APB2 defines its scope as conversion and explicitly assigns normalisation to downstream analysis packages. APB Catalog documents keys for upstream abundance fields, and apb-fasta documents peptide verification, protein annotation and sequence-derived peptide properties. The source and documentation searches found no cross-sample intensity normalisation entry point to assess under G1.0 or G1.3.

- [APB2 conversion scope](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L63-L69)
- [Catalog abundance-key documentation](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/docs/getting-started.md#L230-L243)
- [APB FASTA operations](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/README.md#L6-L16)

## 2. NRM-UNB-LABELS: Group labels

The APB2 numeric reader extracts a value for each resolved observation–feature cell, masks declared missing values and validates numeric type. The catalog resolves a field reference and returns its stored matrix. FASTA annotation composes peptide verification and protein annotation. These paths provide no intensity-normalisation step in which to assess the use of experimental groups.

- [APB2 numeric layer reader](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/value_parsing.py#L172-L196)
- [Catalog field lookup](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/src/apb_catalog/levels.py#L203-L214)
- [Catalog matrix retrieval](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/src/apb_catalog/levels.py#L124-L130)
- [FASTA annotation entry point](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/src/apb_fasta/api.py#L124-L134)

## 3. NRM-PRV-RAW: Retention of raw values

The DIA-NN 2.x peptidoform-ion rules declare `Precursor_Quantity` and `Precursor_Normalised` as distinct vendor-sourced layers. The AnnData writer writes the primary matrix to `X` and the other retained layers to `layers`. The catalog exposes the two abundance meanings by separate keys when available. The PEAKS fixture illustrates that a vendor can supply only the normalised field. This is provenance for imported values. There is no normalisation transformation within the reviewed components whose own input and output could be assessed under this criterion.

- [DIA-NN 2.x abundance mappings](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/diann/v2/rules.json#L54-L84)
- [AnnData matrix writer](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/anndata_writer.py#L548-L554)
- [Catalog documentation for raw and run-setting intensity keys](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/docs/getting-started.md#L230-L243)
- [Catalog DIA-NN and PEAKS lookup assertions](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/tests/test_catalog.py#L540-L549)

## 4. NRM-STD-TEST: Correctness tests

The catalog test asserts that the DIA-NN keys resolve to the expected vendor layer names and that the raw key returns no field for the PEAKS fixture. APB2’s summary function uses quantiles, median and mean to describe an effectively empty layer. There is no normalisation algorithm in scope for a fixed-data correctness test under G5.4 or a fixed-seed test under G5.5.

- [Catalog abundance lookup assertions](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/tests/test_catalog.py#L540-L549)
- [APB2 descriptive summary](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/uninformative.py#L161-L173)
- [APB2 conversion scope](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L63-L69)

# Defects noticed

- The APB Catalog Sets overview names `normalized_intensity` and `intensity_unknown_normalization`. The key table and test assertions use `intensity_norm_settings` and `intensity_norm_unknown`. [Overview](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/docs/sets.md#L42-L46), [Key table](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/docs/sets.md#L74-L78), [Lookup tests](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/tests/test_catalog.py#L540-L560).
- APB2’s bundled contributor skill asks agents to edit project guidance. That instruction was treated as repository content during this review. [Contributor skill](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/skills/directed-folder-imports/SKILL.md#L183-L189).

# Not run

- Runtime conversion, catalog lookups and repository tests were not run because qpda-review requires source inspection only.
- Normalisation algorithms in vendor software and downstream packages were outside the pinned components.
- The harness version and exact model variant were unavailable in the review metadata.
