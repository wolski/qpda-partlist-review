---
title: "prolfqua — Normalisation: AI-assisted part review"
author: "Witold Wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: prolfqua
  part: normalisation
  components:
    - name: prolfqua
      repository: https://github.com/fgcz/prolfqua
      version: 2e5aca0ad442a849670ff4ea53c08882c1c2f038
      commit: 2e5aca0ad442a849670ff4ea53c08882c1c2f038
    - name: prolfquapp
      repository: https://github.com/prolfqua/prolfquapp
      version: ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
      commit: ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: NRM-STD-DOC
      verdict: "✗"
      reason: "Each normalisation method is described with its assumptions, but none carries a primary reference from the literature (vsn names vsn::justvsn() without a source; robscale, center_to_reference and subtract_offsets cite none); only the package-level Wolski et al. (2023) reference is present. See 1."
    - criterion: NRM-UNB-LABELS
      verdict: "✓"
      reason: "The normalisation entry points take no group/condition factor; scaling, centring and offsets are computed per sample by sample ID. See 2."
    - criterion: NRM-PRV-RAW
      verdict: "✓"
      reason: "transform_lfqdata() returns a new LFQData whose response is the normalised column and leaves the input unchanged; the original response column is retained alongside the new one in data_long(). See 3."
    - criterion: NRM-STD-TEST
      verdict: "✓"
      reason: "The methods are tested for correctness against manual/reference implementations and known values, with fixed seeds (sim_lfq_data default 1234, explicit 42). See 4."
  features:
    - label: choice among several normalisation methods
      status: "found"
      implementation: "transform_lfqdata(lfqdata, method = ...) with methods \"robscale\", \"vsn\", \"log2\", \"none\", \"center_to_reference\", \"subtract_offsets\"; in prolfquapp via processing_options$transform and ProteinDataPrep$transform_data()"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L54-L97"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/transform_lfqdata.Rd#L17-L18"
    - label: median or mean centring
      status: "found"
      implementation: "transform_lfqdata(lfqdata, \"robscale\") centres each sample at its median and scales by MAD; transform_lfqdata(lfqdata, \"center_to_reference\", reference = ...) subtracts the per-sample median of reference features"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L7-L14"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L54-L57"
    - label: quantile normalisation
      status: "unclear"
      note: "Code can apply quantile normalisation through the internal LFQDataTransformer$intensity_matrix(.func = preprocessCore::normalize.quantiles) hook (preprocessCore is in Suggests), and the roxygen example documents it. But LFQDataTransformer is internal (@noRd, not in NAMESPACE), the example calls a non-existent get_Transformer() method, and the exported transform_lfqdata() rejects \"quantile\" (test-transform_lfqdata.R line 63). No documented user-facing entry point; I could not decide between a supported capability and a broken example."
      implementation: "LFQDataTransformer$intensity_matrix(.func = preprocessCore::normalize.quantiles)"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L61-L70"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L61-L70"
    - label: variance-stabilising normalisation
      status: "found"
      implementation: "transform_lfqdata(lfqdata, \"vsn\") -> vsn::justvsn() on the intensity matrix (log2-only with a warning below two samples)"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L89-L110"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/transform_lfqdata.Rd#L37-L38"
    - label: robust scaling (e.g. z-score with robust estimators)
      status: "found"
      implementation: "transform_lfqdata(lfqdata, \"robscale\") centres each sample at its median and divides by its MAD relative to the mean MAD (optionally from a reference subset)"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L455-L463"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/transform_lfqdata.Rd#L35-L36"
  new_features:
    - label: external-calibrant offset subtraction
      implementation: "transform_lfqdata(lfqdata, \"subtract_offsets\", offsets = ...) -> LFQDataTransformer$subtract_sample_offsets()"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L181-L192"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L81-L98"
  defects:
    - summary: "The LFQDataTransformer roxygen examples call lfqcopy$get_Transformer() (and lfqdata2$get_Transformer()), but LFQData has no get_Transformer() method, so the documented quantile-normalisation example cannot run as written."
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L17-L90"
    - summary: "prolfquapp's zipdir_name() documents and exemplifies \"quantile\" as a transform, but transform_lfqdata() rejects \"quantile\" and make_DEA_config_R6() only allows \"none\", \"vsn\", \"robscale\"."
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AppConfiguration.R#L175-L184"
  not_run:
    - "Nothing was installed or executed. Tests, vignettes, man pages and source were read only. No files in the cloned repositories were modified."
    - "The vsn and quantile methods depend on the optional Suggests packages vsn and preprocessCore; their runtime behaviour was not exercised (only source and tests read)."
    - "The documented LFQDataTransformer examples were not run, so I could not confirm empirically that the get_Transformer() calls fail; the absence of the method was established by reading the LFQData public methods."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: prolfqua
> Part: normalisation
> Components, each to be cloned at the given version:
> - prolfqua: https://github.com/fgcz/prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038
> - prolfquapp: https://github.com/prolfqua/prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from https://github.com/wolski/qpda-partlist-review at 2c63b1af1b4dad75cfd023c2ca8f2d67ddba5f95.

# Method

- Components cloned: prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038, prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6.
- Commands run, verbatim, with their exit status:
  - `git init -q src/prolfqua && git -C src/prolfqua fetch -q --depth 1 https://github.com/fgcz/prolfqua 2e5aca0ad442a849670ff4ea53c08882c1c2f038 && git -C src/prolfqua checkout -q --detach FETCH_HEAD && git -C src/prolfqua rev-parse HEAD` → exit 0, `2e5aca0ad442a849670ff4ea53c08882c1c2f038`
  - `git init -q src/prolfquapp && git -C src/prolfquapp fetch -q --depth 1 https://github.com/prolfqua/prolfquapp ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6 && git -C src/prolfquapp checkout -q --detach FETCH_HEAD && git -C src/prolfquapp rev-parse HEAD` → exit 0, `ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6`
  - Read-only inspection commands: `ls`, `grep`, `rg`, `nl -ba`, `sed -n`.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

prolfqua offers normalisation through `transform_lfqdata()`, a single exported entry point whose `method` argument selects robust scaling (`robscale`), variance-stabilising normalisation (`vsn`), log2, no normalisation, reference-centring (`center_to_reference`) and external-calibrant offsets (`subtract_offsets`). The methods are documented with their assumptions and tested with fixed seeds, and they operate per sample without group labels; the main gap is that the individual methods carry no primary literature reference, and quantile normalisation is only reachable through an internal, non-exported hook whose documented example cannot run as written.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| NRM-STD-DOC | ✗ | Methods are described with assumptions, but none carries a primary reference; only the package-level Wolski et al. (2023) reference is present. See 1. |
| NRM-UNB-LABELS | ✓ | Normalisation takes no group labels; scaling, centring and offsets are per sample. See 2. |
| NRM-PRV-RAW | ✓ | Unnormalised values stay alongside the normalised column in the returned LFQData. See 3. |
| NRM-STD-TEST | ✓ | Correctness tested against manual/reference implementations and known values with fixed seeds. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| choice among several normalisation methods | found | [transform_lfqdata()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L54-L97), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/transform_lfqdata.Rd#L17-L18) |
| median or mean centring | found | [transform_lfqdata() "robscale"/"center_to_reference"](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L7-L14), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L54-L57) |
| quantile normalisation | unclear | Code can apply it via the internal `intensity_matrix(.func = preprocessCore::normalize.quantiles)` hook, but the documented example calls a non-existent `get_Transformer()` and `transform_lfqdata()` rejects `"quantile"`; see note in the YAML. |
| variance-stabilising normalisation | found | [transform_lfqdata() "vsn"](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L89-L110), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/transform_lfqdata.Rd#L37-L38) |
| robust scaling (e.g. z-score with robust estimators) | found | [.apply_robscales()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L455-L463), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/transform_lfqdata.Rd#L35-L36) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| external-calibrant offset subtraction | [transform_lfqdata() "subtract_offsets"](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L181-L192) |

# Details

## 1. NRM-STD-DOC: methods are documented with assumptions but not with primary references

The normalisation methods are documented in `transform_lfqdata()`: the `method` argument lists the options and the description spells out each method's behaviour and the assumptions it makes (vsn and log2 expect untransformed intensities and warn on transformed ones; robscale, none, center_to_reference and subtract_offsets work on log2 data; a per-sample shift moves every feature of a sample by the same amount, so a contrast changes only by the difference of the group offsets). This is also mirrored in the generated man page.

What is missing is a primary reference for each method. `"vsn"` names the `vsn::justvsn()` function but cites no published source (e.g. the VSN paper); `"robscale"`, `"center_to_reference"`, `"subtract_offsets"` and `"log2"` cite none. The only primary reference in the package is the overall methodology paper, Wolski et al. (2023), declared for G1.0 and present in the vignette bibliography. The vignette bibliography contains references for the modelling methods (Smyth 2004, Goeminne 2016, Suomi 2017) but none for the normalisation methods.

- [transform_lfqdata() documentation of methods and assumptions](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L6-L28)
- [Generated man page details](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/transform_lfqdata.Rd#L33-L48)
- [G1.0 declaration: package citation and bibliography hold the primary reference](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/prolfqua-package.R#L170-L171)
- [Vignette bibliography: no normalisation-method reference](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/prolfqua.bib#L33-L42)

## 2. NRM-UNB-LABELS: normalisation does not use group labels

The exported entry point `transform_lfqdata(lfqdata, method = "robscale", reference = NULL, offsets = NULL)` takes no group or condition argument. The underlying operations work per sample: robust scales are the median and MAD of each sample; subset scaling matches values to a sample by sample ID; reference centring groups the reference by the sample column; and offset matching aligns offsets to sample IDs. None of them consults a configured factor such as `group_`.

- [transform_lfqdata() signature: no group argument](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L54-L59)
- [Per-sample medians/MADs split by sample](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L418-L423)
- [Subset scaling matches values to sample IDs](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L500-L502)
- [Reference centring groups by sample](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L529-L537)
- [Offset matching aligns to sample IDs, not groups](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L280-L288)

## 3. NRM-PRV-RAW: unnormalised values are kept alongside normalised ones

`transform_lfqdata()` returns a new `LFQData` whose response is the normalised column and leaves its input unchanged; the original response column remains in the long table next to the new column. Robust scaling writes a new column and keeps the original response; reference centring adds `centered_abundance_by_mean`/`centered_abundance_by_median` to the same rows; offset subtraction adds `<response>_offset_adjusted`; the matrix hook joins the transformed values back onto the original `data_long()`. A test asserts the original columns are preserved, and the vignette displays both the original and the normalised response from the same table.

- [transform_lfqdata() returns a new LFQData, input unchanged](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L3-L4)
- [Subset scaling adds a column, keeping the original response](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L496-L513)
- [Offset subtraction adds a column, keeping the original](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L181-L190)
- [Reference centring adds columns, keeping the original](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L543-L551)
- [Test: original columns unchanged after offset adjustment](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-LFQData.R#L227)
- [Vignette shows original and normalised responses in one table](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L46)

## 4. NRM-STD-TEST: correctness tested against known results with fixed seeds

The wrapper `transform_lfqdata()` is tested against the equivalent manual `LFQDataTransformer` calls for log2, none, robscale, robscale-with-reference, centre-to-reference and subtract-offsets. The sample-offset path is checked against hand-computed values, and centring is tested for its effect on contrasts. A spike-in experiment (IonStar) exercises `robscale` and verifies that known dilution ratios are recovered after aggregation. The test data come from `sim_lfq_data()`, which fixes a seed (default 1234), and the centring fixture uses seed 42.

- [Wrapper vs. manual implementation tests](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-transform_lfqdata.R#L6-L54)
- [Sample offsets checked against known values](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-LFQData.R#L225)
- [Effect of centring on contrasts](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-centring.R#L13-L39)
- [IonStar spike-in fold changes recovered after robscale](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-reference-implementations.R#L167-L183)
- [sim_lfq_data() fixed seed default](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/simulate_LFQ_data.R#L163-L173)
- [Centring fixture uses seed 42](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-centring.R#L3-L6)

# Defects noticed

- The `LFQDataTransformer` roxygen examples call `lfqcopy$get_Transformer()` (and `lfqdata2$get_Transformer()`), but `LFQData` defines no `get_Transformer()` method; the documented quantile-normalisation example (lines 61-70) therefore cannot run as written.
  - [LFQDataTransformer examples](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L17-L90)
- prolfquapp's `zipdir_name()` documents and exemplifies `"quantile"` as a transform, but `transform_lfqdata()` rejects `"quantile"` and `make_DEA_config_R6()` only allows `"none"`, `"vsn"`, `"robscale"`.
  - [zipdir_name() docstring/examples](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AppConfiguration.R#L175-L184)
  - [transform_lfqdata() rejects "quantile"](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-transform_lfqdata.R#L63)
  - [make_DEA_config_R6() Normalization options](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AppConfiguration.R#L443)

# Not run

- Nothing was installed or executed. Tests, vignettes, man pages and source were read only. No files in the cloned repositories were modified.
- The `vsn` and quantile methods depend on the optional Suggests packages `vsn` and `preprocessCore`; their runtime behaviour was not exercised (only source and tests read).
- I did not run the documented `LFQDataTransformer` examples, so I could not confirm empirically that the `get_Transformer()` calls fail; the absence of the method was established by reading the `LFQData` public methods.
