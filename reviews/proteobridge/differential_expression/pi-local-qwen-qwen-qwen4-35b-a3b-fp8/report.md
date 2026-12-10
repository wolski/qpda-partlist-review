---
title: "proteobridge — Differential expression: AI-assisted part review"
author: "QPDA review process (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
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
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: DEA-STD-SPEC
      verdict: "not claimed"
      reason: "The tool performs no differential-expression testing; its documentation places DE in downstream tools. See 1."
    - criterion: DEA-STD-OUTPUT
      verdict: "not claimed"
      reason: "No DE results of any kind are produced, so there are no coefficients, standard errors or observation counts to document. See 2."
    - criterion: DEA-UNB-MULTIPLE
      verdict: "not claimed"
      reason: "No test statistics or imputed values enter a test in this tool; multiple testing is not performed. See 3."
    - criterion: DEA-PRV-INPUT
      verdict: "not claimed"
      reason: "There are no DE results to link to a model, contrast or input values. See 4."
    - criterion: DEA-STD-TEST
      verdict: "not claimed"
      reason: "No statistical model exists in any component, so there is nothing to test for parameter recovery. See 5."
    - criterion: DEA-UNC-REPORT
      verdict: "not claimed"
      reason: "The tool reports no uncertainty of any kind; it converts, annotates and catalogs quantification tables. See 6."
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
  defects: []
  not_run:
    - "The tool's code was never installed or executed, per the review skill; all evidence is source-traced."
    - "The hosted documentation sites (anndata-omics-bridge.github.io) and the downstream tools named in the documentation (prolfquapp, apb-export, ProteoBench) were not inspected; they are outside the pinned components."
    - "Online services (rules viewer, APB Studio, APB Export) linked from the READMEs were not checked; only repository content counts as evidence."
    - "The YAML front matter was checked by eye; no YAML parser was available in this environment to parse it programmatically."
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

qpda-review, from local plugin (`<repository>/skills/qpda-review`); commit not recorded.

# Method

- Components cloned: apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17, apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca, apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc (each `git rev-parse HEAD` matched the pinned version)
- Commands run, verbatim, with their exit status:
  - `git init -q src/apb2 && git -C src/apb2 fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb2 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17 && git -C src/apb2 checkout -q --detach FETCH_HEAD && git -C src/apb2 rev-parse HEAD` — exit 0
  - `git init -q src/apb-fasta && git -C src/apb-fasta fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-fasta 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca && git -C src/apb-fasta checkout -q --detach FETCH_HEAD && git -C src/apb-fasta rev-parse HEAD` — exit 0
  - `git init -q src/apb-catalog && git -C src/apb-catalog fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-catalog 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc && git -C src/apb-catalog checkout -q --detach FETCH_HEAD && git -C src/apb-catalog rev-parse HEAD` — exit 0
  - `ls src/apb2 src/apb-fasta src/apb-catalog` — exit 0
  - `rg -il "differential|limma|contrast|t_test|ttest|bayes|effect_size|fold.?change|log2fc" src/apb2/src src/apb2/docs src/apb2/documentation src/apb2/tests ...` (and the analogous searches over apb-fasta and apb-catalog, plus `p_value|fdr|hypothesis|regress|variance|statistic`, `scipy|numpy|stats|sklearn|patsy|formula`) — exit 0 (rg exit 1 on the apb-fasta/apb-catalog source search, meaning no matches)
  - `nl -ba` reads of `src/apb2/docs/index.md`, `src/apb2/README.md`, `src/apb-fasta/README.md`, `src/apb-catalog/README.md` — exit 0
  - `rg -iln "differential|t_test|contrast|moderat" src/apb2/tests src/apb-fasta/tests src/apb-catalog/tests` (excluding vendor fixtures) — exit 1, no matches
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

Proteobridge is a data-bridge stack, not a statistical analysis tool: apb2 converts vendor quantification outputs into AnnData/MuData/Parquet/DuckDB, apb-fasta verifies and annotates against a FASTA database, and apb-catalog maps result fields by reviewed meaning. Differential expression appears only as motivation — the documentation states that DE readers are maintained by downstream tools such as prolfquapp and that one rules-driven parser is intended to serve them. No component contains any entry point for testing abundance differences, fitting models, or reporting effect sizes, so the part is not offered and every criterion is "not claimed".

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| DEA-STD-SPEC | not claimed | No DE model specification exists in the tool. See 1. |
| DEA-STD-OUTPUT | not claimed | No DE results are produced. See 2. |
| DEA-UNB-MULTIPLE | not claimed | No testing or imputation occurs in this tool. See 3. |
| DEA-PRV-INPUT | not claimed | No DE results to link back to model, contrast or inputs. See 4. |
| DEA-STD-TEST | not claimed | No statistical model to test. See 5. |
| DEA-UNC-REPORT | not claimed | No uncertainty is reported. See 6. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| differential-expression testing | not found | |
| moderated t-test (limma or equivalent) | not found | |
| linear or mixed-effects models | not found | |
| peptide-level models | not found | |
| Bayesian models | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| none | |

# Details

## 1. DEA-STD-SPEC: model specification not claimed

I searched the source trees (`src/`), documentation (`docs/`, `README.md`, `documentation/`) and tests of all three components for differential-expression entry points and statistical modelling. The only occurrence of "differential expression" in any repository is in apb2's documentation index, where it is cited as motivation: existing vendor-specific readers for DE analysis are maintained by prolfquapp, and APB2 plans to absorb those *readers* (input parsing), not the analysis. The tool's own scope statement says conversion performs no downstream analysis beyond its listed operations. There is therefore no model specification to document or return.

- [apb2 docs/index.md — DE as motivation for the reader work](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/index.md#L26-L31)
- [apb2 docs/index.md — conversion scope](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/index.md#L181-L182)
- [apb2 README.md — statement of need: readers for downstream analysis packages](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L53-L57)

## 2. DEA-STD-OUTPUT: no DE results produced

The components' outputs are parsed quantification tables (AnnData/MuData/Parquet/DuckDB), FASTA annotations, and field-meaning lookups. A search for `p_value`, `fdr`, `hypothesis`, `regress`, `statistic`, `fold`, `coefficient`, `log2` over `src/` of all three repositories found only catalog vocabulary describing *vendor-reported* q-values and intensity normalisation flags (e.g. apb-catalog's `confidence_alpha` set documenting DIA-NN/AlphaDIA q-values) — descriptions of input columns, not computed results. No code produces coefficients, standard errors, confidence intervals or per-feature observation counts.

- [apb-catalog README.md — field lookup by reviewed meaning](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/README.md#L6-L6)
- [apb2 docs/index.md — supported result formats are converted tables](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/index.md#L174-L182)

## 3. DEA-UNB-MULTIPLE: no testing or imputation in this part

Multiple testing and the influence of imputed values concern test statistics produced by DE testing. Neither apb2 (parsing/conversion/annotation), apb-fasta (FASTA verification and sequence-derived peptide properties) nor apb-catalog (catalog lookups) computes any test statistic; the group/condition fields the catalog vocabulary knows about (`obs_annotation_alpha` group, subject) are annotation columns passed through for downstream consumers, not inputs to a test in this tool. The criterion does not apply.

- [apb-fasta README.md — the three operations offered](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/README.md#L10-L16)
- [apb2 docs/index.md — the three workflows: convert, reformat, annotate](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/index.md#L40-L49)

## 4. DEA-PRV-INPUT: no DE results to trace

Each DE result would need to link to the model, contrast and input values that produced it. Since no DE results exist, there is nothing to link. apb2 does record provenance of parsing (vendor parameters, software detection) for the converted tables, but that is provenance of conversion, not of differential-expression inference.

- [apb2 docs/index.md — vendor parameters and software detection retained at parse time](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/index.md#L119-L119)

## 5. DEA-STD-TEST: no model to test

I searched all test directories of the three components (`src/apb2/tests`, `src/apb-fasta/tests`, `src/apb-catalog/tests`) for DE or statistical-model tests; none exist. The tests cover parsing rules, annotation matching, FASTA verification and catalog lookups. There is no statistical model whose exactness or parameter recovery could be tested.

- [apb-fasta README.md — operations listed, none statistical](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/README.md#L10-L16)
- [apb-catalog README.md — catalog scope](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/README.md#L6-L6)

## 6. DEA-UNC-REPORT: no uncertainty reported

The tool reports no standard errors, degrees of freedom or confidence intervals anywhere; its outputs are converted tables, annotations and catalog lookups. The q-values and confidence-related fields it catalogs are vendor-reported identification confidences described as-is, not uncertainty from inference this tool performs.

- [apb2 docs/index.md — conversion does not perform downstream operations](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/index.md#L181-L182)

# Defects noticed

- none

# Not run

- The tool's code was never installed or executed, per the review skill; all evidence is source-traced.
- The hosted documentation sites (anndata-omics-bridge.github.io for apb-fasta and apb-catalog, fgcz-ms.uzh.ch viewers) were not inspected; only repository content at the pinned commits counts as evidence.
- The downstream tools named in the documentation (prolfquapp, prolfquappPTMreaders, apb-export, ProteoBench) were not inspected, as they are outside the pinned components given for this review.