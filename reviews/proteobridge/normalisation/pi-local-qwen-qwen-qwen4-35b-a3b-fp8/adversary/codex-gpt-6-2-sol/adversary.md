---
title: "proteobridge — Normalisation: adversary review"
author: "wolski (AI-assisted, Codex CLI 0.174.0 / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteobridge
  part: normalisation
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: Codex CLI 0.174.0
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: NRM-STD-DOC
      outcome: "confirmed"
      reason: "The pinned documentation and entry points support a converter with no cross-sample intensity normalisation method. See 1."
    - criterion: NRM-UNB-LABELS
      outcome: "confirmed"
      reason: "The DIA-NN parser records a vendor setting and the documented conversion has no intensity normalisation step. See 2."
    - criterion: NRM-PRV-RAW
      outcome: "disputed"
      reason: "The criterion asks whether unnormalised values are kept alongside normalised ones, and APB2 documents and implements this for paired vendor inputs. See 3."
    - criterion: NRM-STD-TEST
      outcome: "confirmed"
      reason: "The cited evidence was opened, and the relevant tests cover imported layers or summaries rather than an intensity normalisation algorithm. See 4."
  feature_checks: []
  not_run:
    - "Runtime behaviour was outside the source-only review. No component code, dependencies, tests, scripts, examples or builds were installed or executed."
    - "apb-export and downstream analysis packages are outside the three pinned components."
    - "The original review session does not show test files being opened or the statistical standards being read. Its assertion that tests were read cannot be verified from that session."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: proteobridge
> Part: normalisation
> Components, each to be cloned at the given version:
> - apb2: https://github.com/anndata-omics-bridge/apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17
> - apb-fasta: https://github.com/anndata-omics-bridge/apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca
> - apb-catalog: https://github.com/anndata-omics-bridge/apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: apb2 at `5d66eaa34d14fdcaf41c24f6d0b52debf821dd17`, apb-fasta at `2581d05ed7ca405c5a1bdfb0ea76614c36b63fca`, apb-catalog at `3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc`. Each detached HEAD matched the requested commit.
- Session read: The pi log shows direct reads of the review skill, part list and report template, plus one write to `report.md`. The commands below show the source files inspected through shell output. Several commands were shortened in the report's supposedly verbatim list, omitting output filters and some searches. The log shows no test-file reads, despite the report's claim, and no tool installation or execution. The final two commands only checked the report's YAML.
  - `git init -q src/apb2 && git -C src/apb2 fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb2 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17 && git -C src/apb2 checkout -q --detach FETCH_HEAD`
  - `git init -q src/apb-fasta && git -C src/apb-fasta fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-fasta 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca && git -C src/apb-fasta checkout -q --detach FETCH_HEAD`
  - `git init -q src/apb-catalog && git -C src/apb-catalog fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-catalog 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc && git -C src/apb-catalog checkout -q --detach FETCH_HEAD`
  - `git -C src/apb2 rev-parse HEAD; git -C src/apb-fasta rev-parse HEAD; git -C src/apb-catalog rev-parse HEAD`
  - `ls src/apb2; echo ---; ls src/apb-fasta; echo ---; ls src/apb-catalog`
  - `rg -ril "normalis|normaliz" src/apb2 src/apb-fasta src/apb-catalog | head -60`
  - `rg -ril "quantile|median centring|median-centring|total ion|TIC|centering|centring|z-score|zscore" src/apb2/src src/apb-fasta/src src/apb-catalog/src | head -30`
  - `rg -n "normalis|normaliz" src/apb2/README.md src/apb2/docs -i | head -40`
  - `rg -n -i "normali[sz]" src/apb2/src --type py -l | head -20`
  - `rg -n -i "normali[sz]" src/apb-fasta/src src/apb-catalog/src --type py -l`
  - `rg -n -i "normali[sz]" src/apb2/src/apb2/parserV2/parse_quant/plan_json.py src/apb2/src/apb2/parserV2/parse_quant/source_resolution.py src/apb2/src/apb2/parserV2/parse_rule_facade.py | head -30`
  - `rg -n -i "normali[sz]" src/apb2/src/apb2/annotation/sdrf.py src/apb2/src/apb2/annotation/matching/core.py src/apb2/src/apb2/parserV2/parse_quant/fragments.py src/apb2/src/apb2/parserV2/parse_quant/modifications.py | head -30`
  - `rg -n -i "QUANTILE|quartile" src/apb2/src/apb2/parserV2/parse_quant/io/layer_representation.py | head; echo ---; rg -rn --no-heading -i "quartile|quantile" src/apb2/docs | head -20`
  - `head -40 src/apb2/README.md; echo =====; head -30 src/apb-fasta/README.md; echo =====; head -30 src/apb-catalog/README.md`
  - `rg -n -i "sklearn|scipy\.stats|normalize\(|median\b" src/apb2/src src/apb-fasta/src src/apb-catalog/src --type py | grep -vi "median_" | head -30`
  - `grep -n "" src/apb2/README.md | sed -n '60,72p'`
  - `grep -n "normalisation" src/apb-catalog/src/apb_catalog/data/qualifiers.csv; echo ---; grep -n "header\|abundance_alpha,normalisation" src/apb-catalog/src/apb_catalog/data/qualifier_values.csv | head; echo ---; grep -rn "normalisation" src/apb-catalog/docs | head -15`
  - `grep -n -i "normali[sz]" src/apb2/docs/index.md src/apb2/docs/rule-based.md | head -20; echo ---; grep -rn "intensity_norm_settings\|normalized" src/apb2/docs/result_io.md | head -10`
  - `grep -n "abundance_alpha,normalisation" src/apb-catalog/src/apb_catalog/data/qualifiers.csv src/apb-catalog/src/apb_catalog/data/qualifier_values.csv src/apb-catalog/src/apb_catalog/data/sets.csv 2>/dev/null | head; echo ---; head -3 src/apb-catalog/src/apb_catalog/data/qualifiers.csv; echo ---; grep -rn "normalisation" src/apb-catalog/docs/ src/apb-catalog/README.md | head`
  - `grep -n "normalization" src/apb-catalog/src/apb_catalog/data/qualifiers.csv; echo ---; grep -n "normalization" src/apb-catalog/src/apb_catalog/data/qualifier_values.csv; echo ---; grep -n "normaliz" src/apb-catalog/src/apb_catalog/data/sets.csv; echo ---; grep -rn -i "normaliz" src/apb-catalog/docs | head -10`
  - `grep -n "three independent operations\|verify that\|merge FASTA\|add sequence-derived" src/apb-fasta/README.md | head`
  - `env | grep -i "^PI_" | sort`
  - `grep -m1 '"version"' <home>/.local/share/fnm/node-versions/v24.11.1/installation/lib/node_modules/@earendil-works/pi-coding-agent/package.json; grep -n "normalization\|normalis" src/apb2/docs/index.md | head -5; grep -c "" src/apb-catalog/src/apb_catalog/data/qualifier_values.csv`
  - `rg -n -i "normali[sz]" src/apb2/src/apb2/cli* src/apb2/src/apb2 --type py -l | xargs grep -ln "def .*normal\|--normal" 2>/dev/null; rg -rn "def |click|argparse|@app" src/apb2/src/apb2 -l --type py | xargs rg -l -i "cli" | head`
  - `ls src/apb2/src/apb2/`
  - `rg -n -i "normali[sz]" src/apb2/src/apb2/cli/app.py src/apb2/src/apb2/cli/conversion.py src/apb2/src/apb2/cli/annotation.py src/apb2/src/apb2/parserV2/vendor_params/parsers/diann.py src/apb2/src/apb2/parserV2/parse_quant/contracts.py | head`
  - `nl -ba src/apb2/src/apb2/parserV2/vendor_params/parsers/diann.py | sed -n '394,402p'`
  - `date -u +%F`
  - Python YAML check of `report.md` failed because `yaml` was unavailable.
  - Ruby YAML check of `report.md` succeeded.
- Prompt check: “passed: the session's first user message equals the rendered prompt”

# Headline

Three verdicts were confirmed and one was disputed. There were zero false feature claims because the report listed no found or new features. All three repositories contain agent-directed instructions in `AGENTS.md`, including requests to load a local output style, which were treated as repository data.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| NRM-STD-DOC | not claimed | confirmed | The pinned documentation and entry points support a converter with no cross-sample intensity normalisation method. See 1. |
| NRM-UNB-LABELS | not claimed | confirmed | The DIA-NN parser records a vendor setting and the documented conversion has no intensity normalisation step. See 2. |
| NRM-PRV-RAW | not claimed | disputed | The criterion asks whether unnormalised values are kept alongside normalised ones, and APB2 documents and implements this for paired vendor inputs. See 3. |
| NRM-STD-TEST | not claimed | confirmed | The cited evidence was opened, and the relevant tests cover imported layers or summaries rather than an intensity normalisation algorithm. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |

# Details

## 1. NRM-STD-DOC: No intensity normalisation method to document

G1.0 and G1.3 concern primary references and clear statistical terminology. APB2 documents conversion and delegates downstream analysis. APB FASTA documents sequence and annotation operations. The catalog qualifier describes what the producing software did. Searches across the pinned source and tests found no implementation that makes intensities comparable across samples. The report's list of source hits is incomplete: APB2 also records other vendors' settings, including Wombat, MetaMorpheus, PEAKS and Spectronaut. This leaves the documentation verdict intact. The session returned the relevant text from each cited file.

- [APB2 conversion scope](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L61-L69)
- [APB FASTA operations](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/README.md#L10-L14)
- [Catalog qualifier definition](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/src/apb_catalog/data/qualifiers.csv#L2-L4)
- [Vendor setting field](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/search_parameters/model.py#L186-L188)

## 2. NRM-UNB-LABELS: Vendor setting recorded during conversion

The original session printed the cited parser range and the README line. The parser assigns the text `None` or `Cross-run normalization` to `abundance_normalization_ions` according to the vendor command line. The public API exposes parameter parsing, rule compilation and result I/O. The setting assignment takes no experimental group labels and performs no scaling. The documented workflow has no group-aware intensity normalisation step.

- [DIA-NN command-line settings](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_params/parsers/diann.py#L388-L402)
- [APB2 public API](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/api.py#L57-L85)
- [APB2 conversion scope](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L69)

## 3. NRM-PRV-RAW: Raw and normalised vendor values can coexist

The cited rule documentation and catalog notes were surfaced in the session, including the lines that describe shared abundance roles and per-column normalisation metadata. The criterion says “Unnormalised values are kept alongside normalised ones” and puts no condition on who computed the normalised values. APB2's DIA-NN 2.x rule maps `Precursor.Quantity` and `Precursor.Normalised` into distinct abundance layers, and the result documentation describes retaining both. The catalog test asserts separate lookups for the two DIA-NN layers and expects no raw intensity for PEAKS when the vendor provides only a normalised layer. The report's own preservation finding therefore undermines its verdict. Preservation depends on both columns being available and retained.

- [Shared roles and separate measurement layers](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/rule-based.md#L352-L356)
- [Per-column normalisation status](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/docs/sets.md#L43-L46)
- [Retention of abundance layers](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L81-L89)
- [DIA-NN precursor layer mappings](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/diann/v2/rules.json#L67-L77)
- [Lookup of upstream raw and normalised layers](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/tests/test_catalog.py#L540-L549)

## 4. NRM-STD-TEST: Tests cover conversion, lookup and summaries

G5.4 checks statistical algorithms against expected outputs and G5.5 specifies fixed seeds for correctness tests. The session returned both the converter-only README passage and the catalog's qualifier values. Neither claims an intensity normalisation method. The pinned APB2 quantile test compares descriptive statistics to NumPy, while the catalog test checks layer lookup for values supplied by DIA-NN. Searches of the three test trees did not surface a test of an intensity normalisation algorithm. The reviewer claimed to have read tests, but the session contains no test-file reads or test-directory searches. That method claim is unsupported. The cited evidence was read and the verdict is independently supported.

- [APB2 conversion scope](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L69)
- [Vendor normalisation qualifier values](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/src/apb_catalog/data/qualifier_values.csv#L2-L4)
- [Descriptive statistics in the layer representation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/layer_representation.py#L123-L168)
- [Tests for descriptive statistics](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/io/test_json_representation.py#L755-L772)

# Not run

- Runtime behaviour was outside the source-only review. No component code, dependencies, tests, scripts, examples or builds were installed or executed.
- apb-export and downstream analysis packages are outside the three pinned components.
- The original review session does not show test files being opened or the statistical standards being read. Its assertion that tests were read cannot be verified from that session.
