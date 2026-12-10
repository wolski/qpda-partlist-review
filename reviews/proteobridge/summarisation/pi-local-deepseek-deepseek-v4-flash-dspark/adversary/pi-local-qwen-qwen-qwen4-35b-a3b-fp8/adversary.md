---
title: "proteobridge — Summarisation: adversary review"
author: "Witold Wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteobridge
  part: summarisation
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: SUM-STD-DOC
      outcome: "confirmed"
      reason: "No component derives one quantification level from another, so there is no summarisation method to document. See 1."
    - criterion: SUM-UNB-LABELS
      outcome: "confirmed"
      reason: "The only numeric reduction in apb2 is duplicate-cell resolution inside one level; no summarisation step exists. See 2."
    - criterion: SUM-PRV-LINK
      outcome: "confirmed"
      reason: "Protein-level values are read from the vendor table; the rollup is done by apb-aggregate, outside the three pinned components. See 3."
    - criterion: SUM-STD-TEST
      outcome: "confirmed"
      reason: "MaxLFQ and top_n occur only as field qualifiers and vendor column names, never as an implemented method. See 4."
  feature_checks: []
  not_run:
    - "No tool code was installed or executed; the verdicts were checked only by reading source and documentation at the pinned commits."
    - "apb-aggregate (which apb-catalog's sets.md L12 names as owning the confidence-weighted rollups rlm_confidence_case and rlm_confidence_precision) was not cloned; it is not one of the three pinned components, so nothing about it could be checked."
    - "The rendered online documentation at anndata-omics-bridge.github.io was not fetched; only in-repository documentation was read."
    - "The report's five feature rows are all 'not found' and new_features is empty, so step 5 of the skill has nothing to check; the absence was verified only as supporting evidence for the verdicts, not as a separate feature check."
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

# Method

- Components cloned: apb2 at `5d66eaa34d14fdcaf41c24f6d0b52debf821dd17`, apb-fasta at `2581d05ed7ca405c5a1bdfb0ea76614c36b63fca`, apb-catalog at `3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc` (`git rev-parse HEAD` in each returns the pinned SHA)
- Session read: the reviewed session (pi JSONL) shows the reviewer read the qpda-review skill, `references/report-template.md`, `references/partlist.md` and `references/standards/general.md`; cloned the three components; then read or grepped `src/apb2/README.md`, `src/apb2/CHANGES.md`, `src/apb2/docs/conversion.md`, `src/apb2/docs/result_io.md`, `src/apb2/docs/metadata_specification.md`, `src/apb2/docs/architecture_converter.md`, `src/apb2/src/apb2/parserV2/parse_quant/{source_resolution,duplicates,operations}.py`, `src/apb2/tests/parserV2/test_alphadia_protein_level.py`, `src/apb2/tests/parserV2/test_rule_package.py`, `src/apb-fasta/README.md`, `src/apb-fasta/docs/workflow.md`, `src/apb-fasta/src/apb_fasta/{api.py,calculation/protein_groups.py}`, `src/apb-catalog/README.md`, `src/apb-catalog/docs/sets.md` and `src/apb-catalog/src/apb_catalog/anndata_catalog.py`; plus harness metadata probes (`env`, `date`, `git config`, `pi --version`). Every evidence link the report cites appears in that list; no tool code was installed or run.
- Prompt check: `passed: the session's first user message equals the rendered prompt`

# Headline

All four verdicts survive: I confirmed SUM-STD-DOC, SUM-UNB-LABELS, SUM-PRV-LINK and SUM-STD-TEST as "not claimed", with zero disputed verdicts and zero false feature claims (the report's five feature rows are all "not found" and it proposes no new feature, so step 5 has nothing to check). Every cited line range shows what the report says it shows, and the session shows the reviewer opened all of them. One thing the report left unsaid, and which does not change any verdict, is that apb-catalog's own set table names apb-aggregate's confidence-weighted rollups `rlm_confidence_case` and `rlm_confidence_precision` — robust-linear-model rollups that sit squarely on the "robust linear model per protein" feature row; apb-aggregate is not among the pinned components, so it stays out of scope.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| SUM-STD-DOC | not claimed | confirmed | Nothing in the three components rolls a lower level up to a higher one; apb2 README L69 says it "never derives one level from another". See 1. |
| SUM-UNB-LABELS | not claimed | confirmed | The only numeric reduction is `AggregateNumericDuplicates` inside one level; no group labels involved. See 2. |
| SUM-PRV-LINK | not claimed | confirmed | Protein values come from the vendor table; the rollup is apb-aggregate's, a different writer in apb2's metadata table. See 3. |
| SUM-STD-TEST | not claimed | confirmed | `MaxLFQ` and `top_n` appear only as field qualifiers and vendor column names, never as a method under test. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |

No entries to check: all five rows in the report are `"not found"` and `qpda.new_features` is empty, which the skill does not check. Their absence was independently corroborated while checking the verdicts (see 1–4).

# Details

## 1. SUM-STD-DOC: no summarisation method exists to document

The report's cited lines say what it claims. apb2 README L69 reads "It converts every level a tool's tables report, from fragment to gene, together with the tool's search settings, and never derives one level from another. It only converts, so normalization, aggregation and statistics stay with the packages above". apb-fasta README L10–L16 lists exactly three shipped operations — peptide verification, protein-group annotation merge, `add_peptide_properties` — and states "Protein inference with Prozor is the planned fourth operation". `src/apb_fasta/api.py` L41–L137 contains only `FastaAnnotationResult`, `FastaAnnotator` (`read`, `verify_peptides`, `merge_annotations`, `annotate`) and `add_peptide_properties`; no value rollup. apb2's docs repeat the boundary ("Conversion does not perform sample annotation, FASTA annotation, protein inference, or ProteoBench …" `docs/index.md` L181; "… run protein inference" `docs/result_io.md` L25). Searching all three source trees for `medpolish|median polish|top_?n|top3|lfq` and for `summaris|summariz|rollup` returns no implementation: the hits are vendor column names, field qualifiers and QC summaries. The verdict is therefore supported.

- [apb2 README L69](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L69)
- [apb-fasta README L10-L16](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/README.md#L10-L16)
- [apb-fasta api.py L41-L137](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/src/apb_fasta/api.py#L41-L137)

## 2. SUM-UNB-LABELS: the one reduction is not a summarisation

`duplicates.py` L111–L133 is `AggregateNumericDuplicates`, whose `resolve` groups the rows of a single `LongLayer` (`_cells`, which groups by `VAR_POS`/`OBS_POS`) and reduces the repeated cells of one measurement cell; `operations.py` L147 wires it as `"sum": AggregateNumericDuplicates(pl.Expr.sum)`. It works inside one level and touches no group or condition label. The other reductions I found in `src/apb2` (`uninformative.py` L129–L177, `io/layer_representation.py` L122–L236) compute per-layer statistics for empty-layer and representation reporting, not values that cross a level boundary, so the report's "only numeric aggregation … is duplicate-cell resolution" is imprecise at the margin but does not change the verdict: there is no summarisation step in which group labels could enter.

- [duplicates.py L111-L133](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/duplicates.py#L111-L133)
- [README L69](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L69)

## 3. SUM-PRV-LINK: protein values are read, the rollup is elsewhere

README L120 confirms the report's reading: MaxQuant "takes its protein group from proteinGroups.txt when present", and "The command performs conversion only; FASTA annotation and protein inference are not part of it." `CHANGES.md` L266 explains why ion levels now carry `Protein_IDs`: so that "apb-aggregate could not roll ions into the vendor protein level" is fixed — i.e. the rollup is performed by apb-aggregate. `docs/metadata_specification.md` L55 lists `aggregate | apb-aggregate` as its own producer row, next to `parse | apb2 conversion`, `fasta | apb-fasta` and `catalog.<catalogue> | apb-catalog`. `test_alphadia_protein_level.py` L50–L51 asserts only the shared identity column, with the docstring "Ions are assigned to the protein level's own key, so a rollup needs no name mapping". The one design element the report does not mention is the declared level hierarchy: `src/apb2/parserV2/vendor_parse_rules/schema/hierarchies.json` declares `lfq` as `…["peptide","ProForma_peptide"],["protein","protein_assignment"],…`, and `LevelHierarchy` documents it as "Levels run from fine to coarse". That records an identity ordering, not a value link from a summarised protein value to the peptides that produced it, so the criterion still has nothing to be claimed on. Confirmed.

- [README L120](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L120)
- [CHANGES.md L266](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/CHANGES.md#L266)
- [metadata_specification.md L55](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/metadata_specification.md#L55)
- [test_alphadia_protein_level.py L50-L51](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_alphadia_protein_level.py#L50-L51)

## 4. SUM-STD-TEST: `maxlfq` and `top_n` are qualifiers, not methods

`apb-catalog/docs/sets.md` L60–L64 defines the `aggregation` qualifier values (`none`, `sum`, `top_n`, `maxlfq`, `directlfq`, `unknown`) as descriptions of how the producing software obtained a column; `anndata_catalog.py` L124–L134 uses them only to disambiguate field names in `as_anndata`, e.g. `intensity_norm_settings[aggregation=maxlfq]`; `apb2/tests/parserV2/test_rule_package.py` L95–L96 lists `PG_Quantity`/`PG_MaxLFQ` as columns read from DIA-NN's protein table. The report's claim that apb-catalog tests confirm the same is true even though it cites no test link: `tests/test_catalog.py` L572 and `tests/test_api_pandas.py` L187–L188 assert that these qualifiers resolve to vendor-provided layers such as `PG_MaxLFQ`, and the reviewed session shows those lines in the reviewer's search output. No summarisation algorithm exists anywhere in the three components, so there is nothing to test against known results or the single-peptide and all-missing edge cases. Confirmed.

- [sets.md L60-L64](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/docs/sets.md#L60-L64)
- [anndata_catalog.py L124-L134](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/src/apb_catalog/anndata_catalog.py#L124-L134)
- [test_rule_package.py L95-L96](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_rule_package.py#L95-L96)

# Not run

- No tool code was installed or executed: dependencies were not installed, and no tests, scripts, examples or build were run. All checking was read-only inspection of the three clones at the pinned commits.
- apb-aggregate was not cloned or inspected: it is not one of the three pinned components, so the report's statement that it performs the rollups could not be verified. Note `apb-catalog/docs/sets.md` L12, which the report does not mention: "apb-aggregate: confidence-weighted rollups rlm_confidence_case and rlm_confidence_precision".
- The rendered online documentation (anndata-omics-bridge.github.io) was not fetched; only in-repository documentation at the pinned commits was read.
- The report's five `"not found"` feature rows and its empty `new_features` list are outside the skill's step 5, so they have no feature checks here.
- The report's Method section lists three chained `git` commands; the session shows the same commands with a `cd <run-dir> && mkdir -p src` prefix, plus additional harness-metadata probes (`env`, `date`, `git config`, `pi --version`, a `node`/`ruby`/`yq` availability check) that the report does not list. None of them runs tool code, so this is a reporting gap, not a scope violation.