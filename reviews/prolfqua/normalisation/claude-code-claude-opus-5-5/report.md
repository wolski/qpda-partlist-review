---
title: "prolfqua — Normalisation: AI-assisted part review"
author: "unattended run, person accountable not named (AI-assisted, claude-code version not recorded / claude-opus-5-5)"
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
  harness: claude-code (version not recorded)
  model: claude-opus-5-5
  skill: qpda-review
  verdicts:
    - criterion: NRM-STD-DOC
      verdict: "✗"
      reason: "Every method is described operationally, and vsn has a primary reference in the prolfquapp report; robscale, center_to_reference and subtract_offsets have no primary reference, and the robscale assumption is not stated. See 1."
    - criterion: NRM-UNB-LABELS
      verdict: "✓"
      reason: "transform_lfqdata() takes no group labels; scales are per sample, over all features or a user-chosen reference set; the effect of per-sample shifts on contrasts is documented and tested. See 2."
    - criterion: NRM-PRV-RAW
      verdict: "✓"
      reason: "Normalised values go into a new response column next to the input column; prolfquapp keeps the raw LFQData and writes raw and normalised matrices. See 3."
    - criterion: NRM-STD-TEST
      verdict: "✗"
      reason: "subtract_offsets and the zero-MAD path are tested against known values with seeded fixtures; vsn and robscale are tested only for self-consistency or properties, not against known results. See 4."
  features:
    - label: "choice among several normalisation methods"
      status: "found"
      implementation: "prolfqua::transform_lfqdata(method = c('robscale','vsn','log2','none','center_to_reference','subtract_offsets')); prolfquapp processing_options$transform / CLI --norm (vsn, none, robscale)"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L54-L97"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L51-L59"
    - label: "median or mean centring"
      status: "found"
      implementation: "transform_lfqdata(method = 'robscale') centres each sample at its median (then scales); transform_lfqdata(method = 'center_to_reference') subtracts the per-sample median of reference features"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L496-L552"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L6-L28"
    - label: "quantile normalisation"
      status: "not found"
    - label: "variance-stabilising normalisation"
      status: "found"
      implementation: "transform_lfqdata(method = 'vsn') (vsn::justvsn on the intensity matrix); prolfquapp default transform 'vsn'"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L99-L111"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L9-L10"
    - label: "robust scaling (e.g. z-score with robust estimators)"
      status: "found"
      implementation: "transform_lfqdata(method = 'robscale'), optionally with reference = subset"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L496-L513"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L54-L55"
  new_features:
    - label: "normalisation to reference features (internal standards)"
      implementation: "transform_lfqdata(method = 'center_to_reference', reference = subset); transform_lfqdata(method = 'robscale', reference = subset); prolfquapp processing_options$internal"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L522-L583"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L61-L79"
    - label: "subtraction of user-supplied per-sample offsets (external calibrants)"
      implementation: "transform_lfqdata(method = 'subtract_offsets', offsets = ...)"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L181-L192"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L83-L83"
  defects:
    - summary: "prolfquapp report text says each reference protein's per-sample intensity is subtracted and the reference proteins become exactly 0; the code subtracts the per-sample median of the reference set, so with two or more reference proteins they are not 0"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L314-L318"
    - summary: "prolfquapp report text describes robscale as a z-score scaled by the average standard deviation giving equal mean and variance; the code centres by median and divides by relative MAD (robust estimators)"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L258-L266"
    - summary: "zipdir_name() documentation and example list 'quantile' as a transform method, but transform_lfqdata() rejects 'quantile'"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AppConfiguration.R#L175-L183"
    - summary: "LFQDataTransformer examples (noRd) still call the removed LFQData$get_Transformer(), including the only quantile-normalisation example"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L11-L94"
  not_run:
    - "No code was executed (by design): tests, vignettes and examples were read, not run."
    - "vsn::justvsn internals and its own tests were not reviewed; only prolfqua's call to it was read."
    - "prolfquapp end-to-end output files (XLSX, parquet) were not produced; their contents were traced from R6_DEAReportGenerator.R."
    - "Harness version could not be recorded from inside the session."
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

qpda-review, from local plugin (`.qpda-plugin/skills/qpda-review`) at commit unknown.

# Method

- Components cloned: prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038, prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
- Commands run, verbatim, with their exit status (all exit 0):
  - `git init -q src/prolfqua`; `git init -q src/prolfquapp`
  - `git -C src/prolfqua fetch -q --depth 1 https://github.com/fgcz/prolfqua 2e5aca0ad442a849670ff4ea53c08882c1c2f038`
  - `git -C src/prolfquapp fetch -q --depth 1 https://github.com/prolfqua/prolfquapp ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6`
  - `git -C src/prolfqua checkout -q --detach FETCH_HEAD`; `git -C src/prolfquapp checkout -q --detach FETCH_HEAD`
  - `git -C src/prolfqua rev-parse HEAD`; `git -C src/prolfquapp rev-parse HEAD`
  - `nl -ba src/prolfqua/R/transform_lfqdata.R`; `nl -ba src/prolfqua/R/LFQDataTransformer.R`
  - `nl -ba src/prolfqua/tests/testthat/test-transform_lfqdata.R`; `nl -ba src/prolfqua/tests/testthat/test-centring.R`; `nl -ba src/prolfquapp/R/R6_ProteinDataPrep.R`
  - line-numbered `sed -n` reads of `src/prolfqua/vignettes/TransformingLFQData.Rmd` (40–80), `src/prolfqua/tests/testthat/test-LFQData.R` (170–310), `src/prolfqua/tests/testthat/test-utilities-float.R` (20–40), `src/prolfquapp/vignettes/Grp2Analysis_V2_R6.qmd` (250–322), `src/prolfquapp/R/R6_DEAReportGenerator.R` (80–120), `src/prolfquapp/R/R6_AppConfiguration.R` (170–195), `src/prolfquapp/inst/application/CMD_MAKE_YAML.R` (8–16)
  - `grep -n`/`grep -rn` searches for normalisation, robscale, vsn, quantile, references (Huber), assumptions, `get_Transformer`, seeds and srr self-assessment rows; `cat` of `tests/testthat/_problems/test-transform_lfqdata-63.R`; ripgrep count over `src`
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

prolfqua normalises through one exported function, `transform_lfqdata()`. It offers robust median/MAD scaling (`robscale`, the default), `vsn`, log2 only, centring on reference features, and subtraction of user-supplied per-sample offsets. prolfquapp exposes `vsn` (its default), `robscale` and `none`, plus optional internal-standard centring. Normalisation never uses group labels, and raw values are kept next to the normalised ones. Primary references and stated assumptions are missing for most methods. vsn and robscale lack correctness tests against known results.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| NRM-STD-DOC | ✗ | Methods are described operationally, and vsn has a reference (in the prolfquapp report only); robscale, center_to_reference and subtract_offsets have no primary reference, and the robscale assumption is not stated. See 1. |
| NRM-UNB-LABELS | ✓ | No group labels enter normalisation; the effect of per-sample shifts on contrasts is documented and tested. See 2. |
| NRM-PRV-RAW | ✓ | A new response column is added next to the input column; prolfquapp keeps and writes the raw abundances. See 3. |
| NRM-STD-TEST | ✗ | Offsets and zero-MAD scaling are tested against known values; vsn and robscale are not. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| choice among several normalisation methods | found | [transform_lfqdata(method=)](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L54-L97), [prolfquapp --norm](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/CMD_MAKE_YAML.R#L9-L15), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L51-L59) |
| median or mean centring | found | [robscale / center_to_reference](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L496-L552), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L6-L28) |
| quantile normalisation | not found | |
| variance-stabilising normalisation | found | [transform_lfqdata("vsn")](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L99-L111), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L9-L10) |
| robust scaling (e.g. z-score with robust estimators) | found | [transform_lfqdata("robscale")](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L496-L513), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L54-L55) |

Quantile normalisation: `transform_lfqdata()` rejects `"quantile"` ([test](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-transform_lfqdata.R#L63-L63)). The only quantile code is a `preprocessCore` example in the unexported, `@noRd` `LFQDataTransformer` documentation, and that example calls a removed method (see Defects noticed). So no documented entry point offers it.

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| normalisation to reference features (internal standards) | [center_to_reference / robscale with reference](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L522-L583), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L61-L79) |
| subtraction of user-supplied per-sample offsets (external calibrants) | [subtract_sample_offsets](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L181-L192), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L83-L83) |

# Details

## 1. NRM-STD-DOC: methods described, references and assumptions mostly missing

The roxygen documentation of `transform_lfqdata()` and the TransformingLFQData vignette describe what each method computes:

- `robscale`: median centring, division by relative MAD, mean added back.
- `vsn`: `vsn::justvsn()`.
- `center_to_reference`: subtract the per-sample median of the reference features.
- `subtract_offsets`: subtract one given log2 offset per sample.

Neither the function documentation nor the prolfqua vignette gives a primary reference for any normalisation method; a grep for `Huber`/`references` found none. The VSN reference (HuberVSN2002) appears only in the prolfquapp report template, and only when `vsn` is selected. `robscale` has no reference.

On assumptions, the vignette asks users to pick reference proteins "expected to have stable amounts across samples". It does not state the assumption behind global `robscale` (that most features do not change between samples). The prolfquapp report warns that normalisation can amplify errors when many values are missing. That is a caveat, not a statement of the method's assumptions.

Verdict: half met. Every method is described, but primary references and assumptions are not documented for each one.

- [transform_lfqdata method descriptions](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L1-L42)
- [vignette method table and reference-protein guidance](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L51-L79)
- [prolfquapp report: VSN citation, robscale description](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L253-L275)

## 2. NRM-UNB-LABELS: no group labels used

`transform_lfqdata(lfqdata, method, reference, offsets)` has no factor or contrast argument, and its body never reads factors.

- `robscale` takes per-sample medians and MADs over all values of that sample (`.lfqdata_robscales` splits by sample only), or over a reference subset.
- `vsn` passes the whole feature × sample matrix to `justvsn`.
- `center_to_reference` groups by `sample_name` only.

prolfquapp calls `transform_lfqdata()` with only the configured method and, optionally, internal-standard IDs. The "Centring and contrasts" section documents that a per-sample shift changes a contrast by the difference of the groups' mean offsets. `test-centring.R` tests that statement, which covers user-supplied offsets that correlate with groups.

- [transform_lfqdata signature and dispatch](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L54-L97)
- [per-sample scales, sample-only split](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L418-L423)
- [Centring and contrasts section](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L22-L28)
- [test-centring.R](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-centring.R#L13-L39)
- [prolfquapp transform_data](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_ProteinDataPrep.R#L126-L149)

## 3. NRM-PRV-RAW: raw values kept

Every path writes the result into a new column and makes it the active response. The input column stays in `data_long()`:

- `.transform_work_intensity` adds `newcol`.
- `.scale_with_subset` adds `scaled_name`.
- `subtract_sample_offsets` adds `<response>_offset_adjusted`.
- `center_to_reference` adds `centered_abundance_by_*`.
- `.apply_to_response_matrix` (vsn) inner-joins the new column back onto `data_long()`.

Each step is also recorded with its method and arguments (`add_step("transform_lfqdata", ...)`). A test asserts that the original columns are unchanged after offsets. The vignette shows the input and output response columns side by side.

In prolfquapp, `ProteinDataPrep` keeps the raw `lfq_data` (renamed `abundance`) next to `lfq_data_transformed`. The XLSX result list contains `raw_abundances_matrix`, `normalized_abundances_matrix`, `stats_raw` and `stats_normalized`.

- [new column and record step](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L181-L192)
- [vsn result joined to long data](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L473-L484)
- [test: original columns preserved](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-LFQData.R#L224-L231)
- [vignette shows both columns](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L44-L46)
- [prolfquapp raw and normalised outputs](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L83-L116)

## 4. NRM-STD-TEST: known-result tests for some methods only

Tests against known values exist for:

- `subtract_sample_offsets`, on a hand-built table with expected values `c(8, 7, 12, NA, 6, 12)`.
- The zero-MAD path of `.apply_robscales`, with expected `c(-1, 0, 1)`.
- Group-wise offsets shifting contrasts by exactly 0.5 (`test-centring.R`, `seed = 42`).

Fixtures come from `sim_lfq_data()`, whose default is `seed = 1234`.

`robscale` is tested only for consistency: `transform_lfqdata` equals the internal transformer, and the mean of the medians is preserved. No test checks that per-sample medians become equal, or compares against hand-computed values.

`vsn` is tested only for being different from log2 (`expect_false(identical(...))`) and for the one-sample fallback. It is never compared with known output.

`center_to_reference` is compared only with the internal method, plus an error case.

Verdict: half met. Known-result tests with fixed seeds cover offsets and zero-MAD scaling, but not the two main normalisation methods.

- [test-transform_lfqdata.R](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-transform_lfqdata.R#L6-L80)
- [robscale property test](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-LFQData.R#L178-L201)
- [offsets known values](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-LFQData.R#L203-L232)
- [zero-MAD known values](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-utilities-float.R#L26-L34)
- [simulator default seed](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/simulate_LFQ_data.R#L165-L173)

# Defects noticed

- The prolfquapp report says each reference protein's per-sample intensity is subtracted, so that the reference proteins are "exactly 0". The code subtracts the per-sample **median** of the reference set ([code](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L529-L548)), so with two or more references the individual proteins are not 0 ([report text](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L314-L318)). The prolfqua vignette states it correctly: the reference *median* becomes 0.
- The prolfquapp report describes `robscale` as a z-score multiplied by the average standard deviation, giving "equal mean and variance". The code uses medians and relative MADs and adds back the mean of the medians ([report text](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L258-L266)).
- The `zipdir_name()` documentation and example list `"quantile"` as a transform method, but `transform_lfqdata()` rejects it ([docs](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AppConfiguration.R#L175-L183)).
- The `LFQDataTransformer` examples (`@noRd`) still call `LFQData$get_Transformer()`, which NEWS.md records as removed. This includes the only quantile-normalisation example ([code](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L11-L94)).
- The prolfqua repository contains `AGENTS.md`/`CLAUDE.md` with instructions addressed to AI coding agents (build, test, changelog rules). They were treated as material and not followed.

# Not run

- No code was executed (by design): tests, vignettes and examples were read, not run.
- `vsn::justvsn` internals and the vsn package's own tests were not reviewed; only prolfqua's call to it was read.
- prolfquapp end-to-end output files (XLSX, parquet) were not produced; their contents were traced from `R6_DEAReportGenerator.R`.
- The harness version could not be recorded from inside the session.
