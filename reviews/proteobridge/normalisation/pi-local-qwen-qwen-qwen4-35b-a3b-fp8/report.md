---
title: "proteobridge — Normalisation: AI-assisted part review"
author: "wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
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
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: NRM-STD-DOC
      verdict: "not claimed"
      reason: "The tool performs no normalisation; its README delegates normalisation to downstream packages. See 1."
    - criterion: NRM-UNB-LABELS
      verdict: "not claimed"
      reason: "No normalisation step exists, so no group labels can enter one. See 2."
    - criterion: NRM-PRV-RAW
      verdict: "not claimed"
      reason: "The tool does not normalise values itself, so the criterion has nothing to judge; it does retain the vendor's raw and normalised layers as converted data. See 3."
    - criterion: NRM-STD-TEST
      verdict: "not claimed"
      reason: "There is no normalisation method to test. See 4."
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
  defects: []
  not_run:
    - "The companion writer apb-export (anndata-omics-bridge/apb-export), mentioned in the apb2 README as the hand-off point to analysis packages, was not part of the prompt's components and was not cloned or reviewed."
    - "Nothing was installed or executed; all findings are source-traced from the three pinned components only."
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

- Components cloned: apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17, apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca, apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc (each `git rev-parse HEAD` matches the prompt's version).
- Commands run, verbatim, with their exit status:
  - `git init -q src/apb2 && git -C src/apb2 fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb2 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17 && git -C src/apb2 checkout -q --detach FETCH_HEAD` — exit 0
  - `git init -q src/apb-fasta && git -C src/apb-fasta fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-fasta 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca && git -C src/apb-fasta checkout -q --detach FETCH_HEAD` — exit 0
  - `git init -q src/apb-catalog && git -C src/apb-catalog fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-catalog 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc && git -C src/apb-catalog checkout -q --detach FETCH_HEAD` — exit 0
  - `git -C src/apb2 rev-parse HEAD; git -C src/apb-fasta rev-parse HEAD; git -C src/apb-catalog rev-parse HEAD` — exit 0
  - `ls src/apb2; ls src/apb-fasta; ls src/apb-catalog` — exit 0
  - `rg -ril "normalis|normaliz" src/apb2 src/apb-fasta src/apb-catalog` — exit 0
  - `rg -ril "quantile|median centring|median-centring|total ion|TIC|centering|centring|z-score|zscore" src/apb2/src src/apb-fasta/src src/apb-catalog/src` — exit 0
  - `rg -n -i "normalis|normaliz" src/apb2/src --type py -l` — exit 0
  - `rg -n -i "normali[sz]" src/apb2/src/apb2/cli/app.py src/apb2/src/apb2/cli/conversion.py src/apb2/src/apb2/cli/annotation.py src/apb2/src/apb2/parserV2/vendor_params/parsers/diann.py src/apb2/src/apb2/parserV2/parse_quant/contracts.py` — exit 0
  - `rg -n -i "sklearn|scipy\.stats|normalize\(|median\b" src/apb2/src src/apb-fasta/src src/apb-catalog/src --type py` — exit 0
  - `rg -n -i "normali[sz]" ...` and `grep -n ...` reads of README.md, docs/ and data CSVs in all three components (quoted inline where cited) — exit 0
  - `nl -ba src/apb2/src/apb2/parserV2/vendor_params/parsers/diann.py | sed -n '394,402p'` — exit 0
  - `date -u +%F` — exit 0
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

proteobridge does not offer a normalisation part. APB2 is a rules-driven converter from proteomics software outputs into AnnData/MuData and states explicitly that it "only converts, so normalization, aggregation and statistics stay with the packages above"; apb-fasta adds FASTA verification and annotation, and apb-catalog only catalogs, as metadata, whether an upstream column was normalised by the producing software and whether the method is known ("which method a run used is not cataloged"). No code in any component computes an intensity normalisation, so every criterion is "not claimed" and every feature row is "not found". What the tool does offer around this part is provenance: it preserves the vendor's raw and normalised layers side by side and records the run's normalisation setting, which is documentation of upstream normalisation, not normalisation by the tool.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| NRM-STD-DOC | not claimed | The tool performs no normalisation method; the README delegates it downstream. See 1. |
| NRM-UNB-LABELS | not claimed | No normalisation step exists, so group labels cannot enter one. See 2. |
| NRM-PRV-RAW | not claimed | Nothing is normalised by the tool; vendor raw and normalised layers are retained as converted data. See 3. |
| NRM-STD-TEST | not claimed | There is no normalisation method to test. See 4. |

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

## 1. NRM-STD-DOC: no method to document

I searched all three components for normalisation documentation and code (`rg -i "normalis|normaliz"` over source, docs and READMEs; searches for quantile, median centring, total-ion, z-score and related method names). The apb2 README describes APB2 as a converter only: "It only converts, so normalization, aggregation and statistics stay with the packages above", naming apb-export as the hand-off to msmu, ProteoPy, alphapepttools, prolfqua, MSstats, Perseus and QFeatures. apb-fasta's README lists its three operations (FASTA verification, annotation merge, peptide properties), none of them normalisation. The only code hits for "normalization" in apb2 are sequence/modification normalisation (`TokenRegexNormalizer` and siblings in `parse_quant/modifications.py`), identifier matching normalisation, and parsing of DIA-NN's own `--no-norm` run setting into recorded parameter data — none of which touches intensity values. apb-catalog documents the `normalization` qualifier as metadata: "Whether the producing software normalizes the value across runs; which method a run used is not cataloged." The criterion therefore has nothing to judge: the tool claims no normalisation method, hence none to document. Verdict: not claimed.

- [apb2 README: converter-only scope](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L69)
- [apb-fasta README: three operations](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/README.md#L10-L14)
- [apb-catalog qualifiers.csv: normalization qualifier](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/src/apb_catalog/data/qualifiers.csv#L2-L4)

## 2. NRM-UNB-LABELS: no step in which labels could enter

Because no normalisation computation exists in any component (see 1), the question of whether group labels enter the normalisation step does not arise. I traced the entry points that do handle values: the apb2 CLI converters and the parameter parsers. The parser for DIA-NN run settings records the run's normalisation choice as a label ("None" if `no-norm` was passed, otherwise "Cross-run normalization") without executing any normalisation, and it does not use experimental group labels. Verdict: not claimed.

- [apb2 diann.py: normalisation setting recorded, not performed](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_params/parsers/diann.py#L394-L402)
- [apb2 README: converter-only scope](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L69)

## 3. NRM-PRV-RAW: the tool normalises nothing, but keeps raw and normalised vendor layers apart

The criterion asks whether unnormalised values are kept alongside normalised ones. proteobridge never produces normalised values of its own, so the criterion concerns a capability the tool does not offer within this part: not claimed. For completeness: the tool's conversion does retain the producing software's raw and normalised columns side by side — several layers (raw, normalized, MS1, MS2, LFQ, iBAQ, peak-area) can share the `abundance` role in the result, and apb-catalog documents per column whether it was normalised (`none`, `run_setting`, `unknown`). This is faithful preservation of upstream provenance, not the tool's own raw/normalised pairing after its own normalisation step.

- [apb2 docs/rule-based.md: layers sharing the abundance role](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/rule-based.md#L354)
- [apb-catalog docs/sets.md: normalization qualifier values](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/docs/sets.md#L43-L46)

## 4. NRM-STD-TEST: no method to test

With no normalisation method implemented or claimed (see 1), there is nothing against which correctness could be tested. The test directories of the three components exercise parsing, conversion, annotation matching and catalog lookup; my searches found no test asserting a normalisation result. Verdict: not claimed.

- [apb2 README: converter-only scope](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L69)
- [apb-catalog qualifier_values.csv: normalization values](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/src/apb_catalog/data/qualifier_values.csv#L2-L4)

# Defects noticed

- none

# Not run

- The companion writer apb-export (anndata-omics-bridge/apb-export), named in the apb2 README as where analysis packages receive APB2 results, was not among the prompt's components and was not cloned or reviewed; a normalisation could in principle live there, but it is outside this review's scope.
- Nothing was installed or executed; the "Method" list covers the searches and reads performed. Behaviour of the tools at runtime was not checked, per the skill's rule that code is read, not run.