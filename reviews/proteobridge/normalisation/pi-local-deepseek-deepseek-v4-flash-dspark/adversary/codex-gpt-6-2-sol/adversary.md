---
title: "proteobridge — Normalisation: adversary review"
author: "Adversary reviewer (AI-assisted, Codex / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteobridge
  part: normalisation
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: Codex
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: NRM-STD-DOC
      outcome: "confirmed"
      reason: "The documented workflow delegates intensity normalisation to downstream packages. See 1."
    - criterion: NRM-UNB-LABELS
      outcome: "confirmed"
      reason: "The cited field stores a vendor setting, and the documented workflow has no group-aware intensity normalisation step. See 2."
    - criterion: NRM-PRV-RAW
      outcome: "disputed"
      reason: "APB2's DIA-NN rule retains raw and vendor-normalised layers together, contradicting the report's rationale. See 3."
    - criterion: NRM-STD-TEST
      outcome: "disputed"
      reason: "The cited lines define constants and omit the quantile computation and its use in the summary. See 4."
  feature_checks: []
  not_run:
    - "Runtime verification was outside the skill's ground rules. No component was installed, built, or run, and no tests were executed."
    - "The exact Codex harness version and deployment model ID were unavailable in the provided session metadata."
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

# Method

- Components cloned: `apb2` at `5d66eaa34d14fdcaf41c24f6d0b52debf821dd17`, `apb-fasta` at `2581d05ed7ca405c5a1bdfb0ea76614c36b63fca`, and `apb-catalog` at `3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc`. Each local HEAD matched its pin.
- Session read: The reviewer opened the review skill, part list, report template, general and EDA standards, all three component READMEs, the APB2 docs index, and the finished report. Shell output shows numbered excerpts from the APB2 README and docs index, the search-parameter model, `layer_representation.py`, `uninformative.py`, and the catalog's `docs/sets.md`. The session also shows a targeted `grep` of `protein_groups.py` and search excerpts from source, docs, and tests. The reviewer used `git init`, `fetch`, `checkout`, and `rev-parse` for each checkout, then used `ls`, `find`, `grep`, `head`, `nl`, and `sed` for inspection. The four searches listed in the report and all five cited excerpts appear in the session. The reviewer also queried skill and harness metadata, wrote `report.md`, attempted YAML validation in Python and Ruby, obtained a successful Ruby parse, and extracted the report's URLs with `grep`.
- Prompt check: “passed: the session's first user message equals the rendered prompt”

# Headline

Two verdicts are confirmed and two are disputed. There were zero false feature claims among zero found or new feature entries. The reviewer opened every cited passage, and the session records no installation or execution of the reviewed tool.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| NRM-STD-DOC | not claimed | confirmed | The documented workflow delegates intensity normalisation to downstream packages. See 1. |
| NRM-UNB-LABELS | not claimed | confirmed | The cited field stores a vendor setting, and the documented workflow has no group-aware intensity normalisation step. See 2. |
| NRM-PRV-RAW | not claimed | disputed | APB2's DIA-NN rule retains raw and vendor-normalised layers together, contradicting the report's rationale. See 3. |
| NRM-STD-TEST | not claimed | disputed | The cited lines define constants and omit the quantile computation and its use in the summary. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |

# Details

## 1. NRM-STD-DOC: documented conversion scope

The README explicitly delegates normalisation to downstream packages. The docs index line enumerates other operations outside conversion, so the README supplies the direct evidence for normalisation. The FASTA component documents verification, annotation, and peptide properties, and the catalog documents semantic lookup. Searches across the three components surfaced source-column descriptions, vendor settings, identifiers and sequence handling, and statistical summaries. I found no intensity normalisation method to assess under G1.0 and G1.3. The session shows both APB2 passages in numbered output.

- [APB2 README](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L69)
- [APB2 docs index](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/index.md#L181-L182)
- [FASTA operations](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/README.md#L6-L16)
- [Catalog scope](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/README.md#L6)

## 2. NRM-UNB-LABELS: vendor setting metadata

The cited declaration records the setting as text or a Boolean, so the report's description as text alone is incomplete. The session shows that the reviewer opened the declaration. The vendor parser occurrences populate the setting and the documented conversion workflow delegates intensity scaling. I found no scaling step in which group labels could affect the result.

- [Vendor normalisation setting field](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/search_parameters/model.py#L186-L188)

## 3. NRM-PRV-RAW: source layers can coexist

The reviewer opened the cited catalog vocabulary, which classifies vendor columns by normalisation status. APB2 also documents retaining raw and normalised abundance layers in the same result. Its DIA-NN 1.7 protein rule maps `PG.Normalised` to the primary layer and `PG.Quantity` to a separate abundance layer. The catalog classifies the latter as unnormalised and the former as dependent on the vendor's run settings. The report's categorical claim that no raw/normalised pair exists is therefore unsupported. Applying the criterion only to normalisation computed by these components could still make it inapplicable.

- [Catalog normalisation vocabulary](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/docs/sets.md#L57-L59)
- [APB2 result layer roles](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L81-L89)
- [DIA-NN protein abundance layers](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/diann/v1_7/rules.json#L215-L230)

## 4. NRM-STD-TEST: quantile citation omits the computation

The reviewer opened the cited range, which declares observation and quantile limits and the interpolation mode. The actual quantile calculation is in `_quartiles`, and the quantitative representation returns summary statistics. The search results and documented scope are consistent with the absence of an intensity normalisation method requiring correctness tests under G5.4 or G5.5. The verdict is disputed because the cited range does not demonstrate the claimed behaviour.

- [Cited constants](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/layer_representation.py#L25-L27)
- [Quantitative summary output](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/layer_representation.py#L159-L169)
- [Quartile computation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/layer_representation.py#L250-L255)

# Not run

- Runtime verification was outside the skill's ground rules. No component was installed, built, or run, and no tests were executed.
- The exact Codex harness version and deployment model ID were unavailable in the provided session metadata.
