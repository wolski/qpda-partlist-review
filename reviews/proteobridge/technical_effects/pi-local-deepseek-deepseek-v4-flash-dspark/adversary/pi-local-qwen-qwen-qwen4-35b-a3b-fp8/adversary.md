---
title: "proteobridge — Technical-effect correction: adversary review"
author: "Witold Wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteobridge
  part: technical_effects
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: TEC-STD-DOC
      outcome: "confirmed"
      reason: "No correction method is claimed or implemented; the CLI has only convert, reformat and annotate. See 1."
    - criterion: TEC-UNB-BIOLOGY
      outcome: "confirmed"
      reason: "No correction is performed anywhere in the three components, so there is nothing to protect. See 2."
    - criterion: TEC-PRV-RAW
      outcome: "confirmed"
      reason: "No tool correction exists, though the report's reason omits vendor raw/normalised layers that are catalogued side by side. See 3."
    - criterion: TEC-STD-TEST
      outcome: "confirmed"
      reason: "No correction code, no correction test; the only batch hits are MaxQuant parameter fixtures and I/O row batches. See 4."
  feature_checks: []
  not_run:
    - "Nothing in the report could not be checked; the tool was not executed, per the skill's read-only rule, so behaviour beyond the documented design was not probed."
    - "Standards G1.0, G1.3, G5.4 and G5.6 were not re-read in full, because all four verdicts are \"not claimed\" and no criterion rests on a standard."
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

# Method

- Components cloned: apb2 at `5d66eaa34d14fdcaf41c24f6d0b52debf821dd17`, apb-fasta at `2581d05ed7ca405c5a1bdfb0ea76614c36b63fca`, apb-catalog at `3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc` (all three `rev-parse HEAD` match the pinned commits)
- Session read: the session shows the reviewer read the qpda-review skill, its part list, report template and `standards/general.md`; cloned the three components; then listed and grepped `src/apb2` (including `docs/`, `src/`, `tests/`), `src/apb-fasta` and `src/apb-catalog` for `batch|drift|combat|removeBatch|correct|normaliz|technical|covariate|blocking|confounder|run.order`; opened `src/apb2/README.md`, `src/apb2/docs/index.md`, `src/apb2/docs/conversion.md`, `src/apb2/docs/cli.md`, `src/apb-fasta/README.md`, `src/apb-catalog/README.md` in full, plus `nl -ba` of `src/apb2/README.md` (67–71, 119–121), `src/apb2/docs/index.md` (179–184), `src/apb2/docs/cli.md` (1–10), `src/apb2/src/apb2/parserV2/parse_quant/data/parsed.py` (500–570), `src/apb2/src/apb2/annotation/data/model.py` (85–100), `src/apb2/tests/annotation/test_annotation.py` (615–645), `src/apb-catalog/src/apb_catalog/data/catalog.csv` (395–412); grepped `sample_covariates`, `proteobridge`, and correction-like function/class names; wrote and re-read `report.md`; checked all three clones clean with `git status --porcelain`. No tool code was installed or executed; `pip install` and `uv run` strings in the session come from README/doc text that was read, not run.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

All four verdicts are confirmed and no feature claim is false: the three components perform no technical-effect correction, and the report's "not claimed" verdicts and "not found" feature rows hold at the pinned commits. Every evidence link the report cites was opened by the session and the cited lines say what the report says they say. Two nuances do not change any verdict: the report's TEC-PRV-RAW reason ignores that apb-catalog maps unnormalised and normalised vendor intensity layers side by side (pass-through, not a correction), and the report's claim that "the only batch occurrences" are vendor parameters and test columns is imprecise — `docs/api.md` and `docs/architecture_converter.md` also mention I/O row batches. No prompt injection or agent-directed text was found in the reviewed repositories.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TEC-STD-DOC | not claimed | confirmed | No correction method exists to document; the CLI is convert/reformat/annotate only. See 1. |
| TEC-UNB-BIOLOGY | not claimed | confirmed | No correction is performed by any component, so no biology protection or degrees-of-freedom question arises. See 2. |
| TEC-PRV-RAW | not claimed | confirmed | No tool correction produces a corrected matrix, so the criterion has no object; the report's reason is incomplete. See 3. |
| TEC-STD-TEST | not claimed | confirmed | No correction code and no correction test exist in any component. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| — | — | The report lists no feature with status "found" and no new feature, so there is nothing to check under step 5. See 5. |

# Details

## 1. TEC-STD-DOC: no correction method to document

I re-read the cited evidence at the pinned commits. `src/apb2/README.md:69` says "It only converts, so normalization, aggregation and statistics stay with the packages above", and `src/apb2/docs/cli.md:3-9` lists exactly three commands: `convert`, `reformat`, `annotate`. `src/apb2/docs/index.md:181-182` says "Conversion does not perform sample annotation, FASTA annotation, protein inference, or ProteoBench scoring." apb-fasta exposes FASTA verification, annotation merge and peptide properties (`src/apb-fasta/README.md:11-15`); apb-catalog maps field meanings (`src/apb-catalog/README.md:6`). A repository-wide grep for `combat|remove.batch|batch.correct|sva|quantile|scale.norm|z-score|cova?riate` over Python, Markdown, TOML, JSON, YAML and RST sources found no correction method in any component — the only `normaliz` hits are modification-token normalisation, mass-spec basename normalisation, and vendor parameter names. With no method, there is nothing to document with a primary reference and assumptions; "not claimed" stands.

- [apb2 README, converter-only statement](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L69-L69)
- [apb2 CLI reference, three commands](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/cli.md#L3-L9)
- [apb2 docs index, what conversion does not do](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/index.md#L181-L182)

## 2. TEC-UNB-BIOLOGY: no correction to protect biology

Confirmed, and the report's aside about apb-catalog checks out. The catalog entries the report refers to do exist: `src/apb-catalog/src/apb_catalog/data/catalog.csv:406-407` describes prolfquapp's `AnnotationProcessor` reading "the pairing or blocking factor from the first column its subject_pattern `^subject|^BioReplicate` matches", and `kinds.csv:29` defines `subject` as "The biological subject a sample comes from". These are metadata descriptions of what a downstream consumer reads; no component applies a correction, so there is no corrected matrix to judge and no degrees of freedom to account for. Nothing in apb-fasta touches intensities beyond sequence-derived properties.

- [apb-catalog README, purpose](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/README.md#L6-L6)
- [apb2 docs index, what conversion does not do](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/index.md#L181-L182)

## 3. TEC-PRV-RAW: verdict stands, reason incomplete

The cited lines are correct: `src/apb2/README.md:69` (converter only) and `src/apb2/README.md:120` ("The command performs conversion only; FASTA annotation and protein inference are not part of it"). Since no component estimates or removes a technical effect, the tool produces no corrected matrix of its own, so there is no uncorrected/corrected pair the tool creates and "not claimed" is right.

The report's reason ("No corrected matrix is produced, so no uncorrected/corrected pairing exists") is nonetheless incomplete, and this is the strongest counter-argument I found. apb2 preserves every intensity layer a vendor writes, and apb-catalog maps both sides of the same vendor normalisation: `catalog.csv:20` maps DIA-NN `Precursor_Quantity` ("non-normalised quantity") and `catalog.csv:23` maps `Precursor_Normalised` ("Precursor.Quantity after cross-run normalisation") as separate layers, and `catalog.csv:17-19` / `catalog.csv:14-16` do the same for AlphaPept's `ms1_int_sum_area` ("before AlphaPept's delayed normalisation") and `ms1_int_sum_apex_dn` ("after its delayed normalisation"). So uncorrected and normalised values do sit side by side in an APB2 result, and the catalog even labels the normalisation state per layer (`intensity_norm_settings`, `normalization,run_setting`). That is pass-through of a vendor's normalisation, not a technical-effect correction offered by proteobridge, so the criteria's object is still absent and the verdict is confirmed. Note also that `ParsedLevel.obsm` exists as a generic aligned-frames slot with a docstring example `{"sample_covariates": pl.DataFrame({"batch": ["A", "B", "A"]})}` (`src/apb2/src/apb2/parserV2/parse_quant/data/parsed.py:536-537`), but the converter itself always builds `obsm={}` (`src/apb2/src/apb2/parserV2/parse_quant/parser.py:343`) and no document presents it as a covariate or batch feature, so it does not turn the "model term" row into a found feature.

- [apb2 README, converter-only statement](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L69-L69)
- [apb2 README, conversion-only CLI text](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L120-L120)

## 4. TEC-STD-TEST: no correction to test

I reproduced the search independently. Greps over all three components for `combat`, `removeBatch`, `batch correction`, `batch effect`, `run.order`, `drift`, `technical effect`, `covariate`, `blocking`, `confounder`, and for `def|class` names matching `*Batch*|*Correct*|*Combat*|*Drift*|*Normaliz*` return no correction implementation and no correction test. The `diaBatchProcessing` occurrences the report names are in MaxQuant parameter fixtures under `src/apb2/tests/parserV2/params/` and `src/apb2/tests/parserV2/data/maxquant*/`; `sample_covariates` appears exactly once, in the `parsed.py:537` docstring example. One imprecision: `src/apb2/docs/api.md:138` and `docs/architecture_converter.md:103` also use "batch" for Parquet/HDF5 row slabs, so "the only batch occurrences" overstates; this does not affect the verdict. With no correction, there is no algorithm to test against data with a known technical effect.

- [apb2 CLI reference, three commands](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/cli.md#L3-L9)
- [apb2 README, converter-only statement](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L69-L69)

## 5. Feature rows: nothing claimed as found

The report's three feature rows are all `status: not found` and `new_features` is empty, so step 5 has no entries to check. The rows are nonetheless consistent with the code: the "corrected matrix" row has no implementation, the "model term" row has only an unused generic `obsm` slot, and the "run-order drift" row has at most pass-through fields — apb-catalog maps `aligned_retention_time` ("The measured retention time, moved by the software's alignment onto a scale shared by all runs", `src/apb-catalog/docs/sets.md:580`) and iRT scales (`docs/sets.md:594`), which is cataloguing a vendor's aligned time, not estimating or correcting signal drift with acquisition order.

- [apb-catalog docs, aligned retention time meaning](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/docs/sets.md#L580-L580)

# Not run

- Nothing in the report could not be checked; per the skill's read-only rule no component was installed or executed, so behaviour beyond the documented design, tests and source was not probed.
- The cited standards (G1.0, G1.3, G5.4, G5.6) were not re-read in full, because all four verdicts are "not claimed" and none rests on a standard.