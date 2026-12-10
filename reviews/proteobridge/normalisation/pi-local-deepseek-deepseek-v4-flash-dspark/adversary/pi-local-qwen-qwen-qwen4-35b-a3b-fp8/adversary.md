---
title: "proteobridge — Normalisation: adversary review"
author: "Adversary reviewer (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteobridge
  part: normalisation
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: NRM-STD-DOC
      outcome: "confirmed"
      reason: "No normalisation method exists in any of the three components, and apb2 states normalisation stays with downstream packages. See 1."
    - criterion: NRM-UNB-LABELS
      outcome: "confirmed"
      reason: "No normalisation step exists in which group labels could enter; the only abundance-normalisation traces are recorded vendor settings. See 2."
    - criterion: NRM-PRV-RAW
      outcome: "confirmed"
      reason: "No normalised output is produced by the tool, so there is no raw/normalised pair of its own to keep. See 3."
    - criterion: NRM-STD-TEST
      outcome: "confirmed"
      reason: "There is no normalisation method to test, and no test in the three components asserts an intensity-normalisation result. See 4."
  feature_checks: []
  not_run:
    - "The report's five feature rows all carry status \"not found\" and the report lists no new features, so there was no found feature or new feature to check; per the skill, \"not found\" rows are not checked. I did independently confirm that none of the five methods appears anywhere in the three components, but that confirmation is not recorded as a feature check."
    - "The tool identifier \"proteobridge\" appears in no cloned file (my own case-insensitive search over all three components returned nothing), so I could not check whether the umbrella project \"proteobridge\" covers further components beyond the three given. The prompt names apb2, apb-fasta and apb-catalog; apb2's README names a fourth project, apb-export, which writes APB2 results out for msmu, prolfqua and others, and apb-studio, neither of which was given and neither of which I cloned."
    - "I did not run any of the tool's code, install it, or run its tests, so I confirm only what the source, documentation and tests state at the pinned commits."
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

- Components cloned: apb2 at `5d66eaa34d14fdcaf41c24f6d0b52debf821dd17`, apb-fasta at `2581d05ed7ca405c5a1bdfb0ea76614c36b63fca`, apb-catalog at `3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc`; each `git rev-parse HEAD` returned the pinned SHA.
- Session read: the session (pi JSONL, 38 tool calls) shows the reviewer read `qpda-review/SKILL.md`, `references/partlist.md`, `references/report-template.md`, `references/standards/general.md` and `references/standards/eda.md`; cloned the three components and checked their HEADs; ran `ls` and `find` over the three trees; ran `grep -ril "proteobridge" src/`; read the three READMEs and `src/apb2/docs/index.md`; ran case-insensitive greps for `normaliz|normalis`, `quantile|variance.?stabil|zscore|z-score|standardiz|centering`, `log2|log1p|TMM|median.?center|mean.?center|rank.?normal`, `\.scale|normalize\(|standardscale|def .*normal` over `src/*/src`, over `src/*/docs` and over `src/*/tests`; ran `nl -ba` on `search_parameters/model.py` (175-215), `layer_representation.py` (1-60), `uninformative.py` (150-185), `apb-catalog/docs/sets.md` (40-66), and on `apb2/README.md` (65-72) and `apb2/docs/index.md` (178-183); then wrote and re-read `report.md`. No file in any component was written or executed. The only non-inspection commands were harness and self-check ones: `pi --version`, `date`, `env | grep`, and three YAML parses of the reviewer's own `report.md` with `python3` and `ruby`. The tool itself was never installed or executed, so the session shows no ground-rule violation.
- Prompt check: "passed: the session's first user message equals the rendered prompt".

# Headline

All four verdicts are confirmed: at the pinned commits neither apb2, apb-fasta nor apb-catalog contains, documents or tests any intensity normalisation, and apb2's README states explicitly that "normalization, aggregation and statistics stay with the packages above", so `not claimed` is the right verdict for all four criteria. Every one of the five evidence links was opened by the review session and each cited range says what the report claims. The report lists no found features and no new features, so there are no feature claims to check; I nevertheless found no trace of any of the five named methods in the three components. No prompt-instruction text was found in any component, and no verdict was disputed.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| NRM-STD-DOC | not claimed | confirmed | No method to document; apb2 README line 69 says normalisation stays with downstream packages. See 1. |
| NRM-UNB-LABELS | not claimed | confirmed | No normalisation step; the only abundance-normalisation traces are parsed vendor settings and catalog labels. See 2. |
| NRM-PRV-RAW | not claimed | confirmed | The tool produces no normalised matrix; the `normalization` qualifier describes vendor columns. See 3. |
| NRM-STD-TEST | not claimed | confirmed | No method to test, and no test asserts an intensity-normalisation result. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| — | not checked | The report's five feature rows are all `not found` and `new_features` is empty, so the skill has nothing to check. See 5. |

# Details

## 1. NRM-STD-DOC: no normalisation method to document, and the boundary statement is real

I opened both cited ranges. `apb2/README.md:69` reads verbatim "It only converts, so normalization, aggregation and statistics stay with the packages above", which is the sentence the report quotes. `apb2/docs/index.md:181-182` reads "Conversion does not perform sample annotation, FASTA annotation, protein inference, or ProteoBench scoring. Run those operations explicitly after conversion." The session shows both files were opened (a `read` of each README and of `docs/index.md`, then `nl -ba` over the exact cited ranges), so no verdict rests on an unopened link.

One small over-reading, which does not change the verdict: `docs/index.md:181` does not name normalisation. The report's phrasing — "normalisation is not among the operations performed" — is an inference from a list that omits it, whereas the README sentence names it outright. Since the README sentence carries the verdict on its own, the verdict stands.

I searched all three components independently for the criterion's subject matter and found none: `grep -rniE "log2|log1p|TMM|median.?centr|mean.?centr|rank.?normal|variance.?stab|z.?score|standardiz"` over `src/apb2/src`, `src/apb-fasta/src` and `src/apb-catalog/src` returns nothing. Every hit for `normaliz|normalis` in the source trees is either identifier/sequence normalisation (`apb2/annotation/matching/core.py`, `apb2/parserV2/vendor_params/parsers/shared/unimod.py`), a recorded vendor setting (`search_parameters/model.py`, `parsers/peaks.py`, `parsers/spectronaut.py`, `parsers/wombat.py`), or performance commentary about modification normalisation (`src/apb2/documentation/benchmarks/`). None is an intensity transformation. Confirmed.

- [apb2 README, "It only converts, so normalization, aggregation and statistics stay with the packages above"](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L69)
- [apb2 docs index, the list of operations conversion does not perform](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/index.md#L181-L182)

## 2. NRM-UNB-LABELS: no normalisation step for group labels to enter

I opened the cited range. `src/apb2/parserV2/search_parameters/model.py:186-188` declares `abundance_normalization_ions: str | bool | None` with the docstring "The abundance normalization setting as the software reports it: its text, or a Boolean where the file holds an on/off switch." That is exactly what the report says: a stored setting, not an applied transformation. The session shows the reviewer ran `nl -ba` over lines 175-215 of this file, so the link was opened.

I traced the two producers the report names. `src/apb2/parserV2/vendor_params/parsers/peaks.py:178` reads the setting with `_setting(lines, "Normalization Method:", "Normalization:")` and `src/apb2/parserV2/vendor_params/parsers/spectronaut.py:239` with `settings_value(lines, "Cross-Run Normalization:")`; both only populate the field. `parsers/wombat.py:50,109` does the same for WOMBAT's `normalization_method`. Nothing consumes the field to scale anything: a search of the three source trees for the field name returns only its declaration, its key listing and these four assignments. There is therefore no group-aware scaling claim to account for. Confirmed.

- [apb2 search-parameter model, `abundance_normalization_ions` records the software's own setting](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/search_parameters/model.py#L186-L188)
- [apb2 PEAKS parameter parser, reading the vendor's own setting as text](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_params/parsers/peaks.py#L178)

## 3. NRM-PRV-RAW: no normalised output of the tool's own, and the qualifier is descriptive

I opened the cited range. `src/apb-catalog/docs/sets.md:57-59` defines the `normalization` qualifier with the values `none` ("The software never normalizes this column"), `run_setting` ("The column carries whatever cross-run normalization the run's settings chose, possibly none, as DIA-NN's Normalised columns do") and `unknown` ("The evidence does not establish it"). Lines 43-46 and 9 make the same point in prose: the set records "whether the software normalizes it across runs". The session shows `nl -ba` over lines 40-66 of this file. The report's reading — descriptive metadata about a vendor column, not a tool operation — is what the text says. Confirmed.

I checked the one place where a reviewer might find a counter-argument, and it supports rather than refutes the verdict: apb2 does retain several abundance layers at once, and `src/apb2/docs/result_io.md:85` and `src/apb2/docs/rule-based.md:354` both note that "several raw, normalized, MS1, MS2, LFQ, iBAQ, or peak-based layers may therefore share `abundance`". Those are layers the vendor software already produced; apb2 carries them through unchanged, which is consistent with performing no normalisation of its own. apb-fasta is likewise a verifier: its three documented operations are FASTA sequence verification, merging FASTA protein annotations, and adding sequence-derived peptide properties, and `peptide_properties.py` contains no abundance, intensity, median, quantile or normalisation term at all.

- [apb-catalog sets.md, the `normalization` qualifier describes the source column](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/docs/sets.md#L57-L59)
- [apb-catalog sets.md, the set's stated purpose: whether the software normalizes the layer](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/docs/sets.md#L43-L46)
- [apb2 result_io.md, raw and normalized vendor layers share the `abundance` role](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L85)

## 4. NRM-STD-TEST: no method to test, and no test asserts one

I opened the cited range. `src/apb2/parserV2/parse_quant/io/layer_representation.py:25-27` gives `OBSERVATION_SUMMARY_LIMIT`, `QUANTILE_SAMPLE_LIMIT = 100_000` and `QUARTILE_INTERPOLATION = "linear"`, and the module docstring at lines 1-5 reads "Bounded summaries of already encoded APB2 matrix layers." The file's quantile use is at lines 250-258, where `values.quantile(probability, ...)` builds `first_quartile`/`median`/`third_quartile` summary columns; nothing is written back to the intensity values. The report's claim that these quantiles "describe layer values in the scientific representation" and are not an intensity normalisation is correct. The cited range shows only the three constants rather than the computation, so the citation is weaker than it could be (lines 250-258 would carry the claim directly), but it does not contradict anything. The session shows `nl -ba` over lines 1-60 of this file and over `uninformative.py:150-185`.

I searched the test trees myself for a normalisation-method test and found none: the `normaliz|normalis` hits under `src/apb2/tests`, `src/apb-fasta/tests` and `src/apb-catalog/tests` are all about mass-spec basename key normalisation (`test_annotation.py:393,420,440,498`), sequence-contract modification normalisation (`test_sequence_contract.py`), PEAKS's `Normalized_Area` vendor layer being carried through (`test_peaks_conversion.py:87-124`), HDF5 axis dtype normalisation (`test_writers.py:940`), or vendor parameter fixture data. No test asserts a transformed intensity value against a known result, so there is nothing for NRM-STD-TEST to attach to. Confirmed.

- [apb2 layer_representation.py, bounded summaries of already encoded layers](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/layer_representation.py#L1-L5)
- [apb2 layer_representation.py, the quantile computation is a summary statistic](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/layer_representation.py#L250-L258)

## 5. Features: nothing to check, and the five `not found` rows survive my own search

The report's `qpda.features` list contains five entries, all with status `not found`, and `qpda.new_features` is empty. Per the skill I check only entries with status `found` and every new feature, so there are no feature checks to record; the table row above records that. I did not go looking for new defects, and the report's `defects` list is empty, which I found consistent with what I saw.

For the record, my own searches found no trace of any of the five named methods in the three components at the pinned commits: no user-selectable normalisation option, no median or mean centring, no quantile alignment of samples (the only `quantile` calls are column summaries), no variance-stabilising transform (no log transform appears anywhere in `src/apb2/src`), and no robust or z-score scaling (`src/apb-fasta/src` and `src/apb-catalog/src` return nothing for any of `median`, `quantile`, `scale`, `z-score`, `standardiz` or `variance-stab`). So had these rows been checkable, they would not have been false claims.

# Not run

- See the `not_run` list in the YAML header: the feature rows were not checked because none is `found`; the umbrella project's possible further components (notably apb-export and apb-studio, named in apb2's and apb-catalog's READMEs but not given in the prompt) were not cloned or checked; and nothing was installed or executed, so all confirmation is from source, documentation and tests at the pinned commits.