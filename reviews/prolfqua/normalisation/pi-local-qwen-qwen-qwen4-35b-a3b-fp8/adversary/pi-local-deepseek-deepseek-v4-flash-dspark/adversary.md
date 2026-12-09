---
title: "prolfqua — Normalisation: adversary review"
author: "unattended qpda adversary run (no person named in the prompt) (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-08
qpda:
  schema: 1
  kind: adversary
  tool: prolfqua
  part: normalisation
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: NRM-STD-DOC
      outcome: "confirmed"
      reason: "The per-method mechanism and scale assumptions are documented, but no primary reference accompanies robust scaling, internal-standard centring or offset correction; only vsn has one, and only in the prolfquapp report vignette. See 1."
    - criterion: NRM-UNB-LABELS
      outcome: "confirmed"
      reason: "No normalisation entry point takes a group or factor label; the scales are per sample or from a reference subset, and the effect of a per-sample shift on contrasts is documented and tested. See 2."
    - criterion: NRM-PRV-RAW
      outcome: "confirmed"
      reason: "Each path appends a new response column and keeps the prior response column in the returned object; the offset test pins the raw column surviving, and prolfquapp keeps the raw object alongside. See 3."
    - criterion: NRM-STD-TEST
      outcome: "confirmed"
      reason: "Offsets, robust scaling and centring have known-value tests, but the vsn path is only smoke-tested (transformed flag, differs from log2, one-sample fallback), so the criterion is not met for the methods as a whole. See 4."
  feature_checks:
    - label: choice among several normalisation methods
      outcome: "confirmed"
      reason: "transform_lfqdata() exposes six methods and prolfquapp exposes none/vsn/robscale through its YAML, make_DEA_config_R6() and --normalization. See 5."
    - label: median or mean centring
      outcome: "confirmed"
      reason: "robscale() centres each sample at its median and adds the overall mean of the medians back, with preserve_mean exposing the choice. See 6."
    - label: variance-stabilising normalisation
      outcome: "confirmed"
      reason: "transform_lfqdata(., 'vsn') applies vsn::justvsn() with a log2 fallback and warning below two samples, and the documentation describes it. See 7."
    - label: robust scaling (e.g. z-score with robust estimators)
      outcome: "confirmed"
      reason: "robscale/robscale_subset centre by median and scale by MAD relative to the mean MAD, from all features or a reference subset. See 8."
    - label: "internal-standard (reference protein) centring"
      outcome: "confirmed"
      reason: "center_to_reference() subtracts the reference-feature median per sample, is reachable via transform_lfqdata() and processing_options$internal, and no existing row covers it. See 9."
    - label: "correction by per-sample offsets from external calibrants"
      outcome: "confirmed"
      reason: "subtract_sample_offsets() subtracts a named per-sample log2 offset, is reachable via transform_lfqdata(), and no existing row covers it. See 10."
  not_run:
    - "The tool's code was never executed; the numerical behaviour of the methods and the values asserted by the tests were read from the source, not reproduced."
    - "The prolfquapp Quarto reports were inspected for normalisation text only; their rendering and the full set of printed normalisation parameters were not verified."
    - "Whether written artefacts (SummarizedExperiment assays, Parquet export) carry both raw and normalised columns was judged from the code that builds them, not by opening any artefact."
    - "The session's cited evidence was not re-opened line by line for every range; each range was checked in the local clone with nl -ba against the cited anchor, and the cited files were all opened by the reviewer."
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

# Method

- Components cloned: prolfqua at `2e5aca0ad442a849670ff4ea53c08882c1c2f038`, prolfquapp at `ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6` (both rev-parse HEAD confirm the SHAs)
- Session read: the reviewer ran only `git`, `ls`, `nl -ba`, `grep`, `cat`, `head`, `sed -n`, `wc` and `python`/`ruby` YAML parses of `report.md`. It opened `R/transform_lfqdata.R`, `R/LFQDataTransformer.R`, `man/transform_lfqdata.Rd`, `vignettes/TransformingLFQData.Rmd`, `DESCRIPTION`, `NAMESPACE`, `NEWS.md`, `inst/CITATION`, `R/prolfqua-package.R`, `tests/testthat/test-transform_lfqdata.R`, `test-centring.R`, `test-reference-implementations.R`, `test-LFQData.R`, `test-utilities-float.R`, `test-variance_explained.R`, `README.Rmd`, and on the prolfquapp side `R/R6_ProteinDataPrep.R`, `R/R6_AppConfiguration.R`, `tests/testthat/test-ProteinDataPrep.R`, `man/zipdir_name.Rd`, `man/make_DEA_config_R6.Rd`, `man/ProcessingOptions.Rd`, `vignettes/Grp2Analysis_V2_R6.qmd`, `vignettes/bibliography.bib`, `inst/application/CMD_DEA_CD.R`, `NEWS.md`.
- Prompt check: passed — `passed: the session's first user message equals the rendered prompt`
- Nothing was installed or executed; no tool code was run.

# Headline

All four verdicts of the checked report are confirmed: the two ✗ verdicts (NRM-STD-DOC, NRM-STD-TEST) are supported by the absence of per-method primary references for robust scaling / internal-standard centring / offset correction and by the vsn path being only smoke-tested, and the two ✓ verdicts (NRM-UNB-LABELS, NRM-PRV-RAW) are supported by the absence of group-label inputs and by the raw response column being kept alongside the normalised one. All four found features and both proposed new features are confirmed against the pinned code, with no false feature claims and no duplicate new-feature rows. The report's three noticed defects (removed `get_Transformer()`, stale `"quantile"` in zipdir_name docs, mean-centred column not selectable) are all accurate. I found no counter-evidence to any verdict; the only imperfection is a minor prose misattribution in section 4 (the preserve_mean/offsets-on-contrasts assertion lives in `test-centring.R`, not `test-transform_lfqdata.R`), which does not affect any outcome.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| NRM-STD-DOC | ✗ | confirmed | Per-method mechanism and scale assumptions are documented, but no primary reference accompanies robust scaling, internal-standard centring or offset correction; only vsn has one, and only in the prolfquapp report vignette. See 1. |
| NRM-UNB-LABELS | ✓ | confirmed | No normalisation entry point takes a group or factor label; scales come per sample or from a reference subset, and the effect of a per-sample shift on contrasts is documented and tested. See 2. |
| NRM-PRV-RAW | ✓ | confirmed | Each path appends a new response column and keeps the prior response column; the offset test pins the raw column surviving, and prolfquapp keeps the raw object. See 3. |
| NRM-STD-TEST | ✗ | confirmed | Offsets, robust scaling and centring have known-value tests, but vsn is only smoke-tested (transformed flag, differs from log2, one-sample fallback). See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| choice among several normalisation methods | confirmed | Six methods in `transform_lfqdata()`; prolfquapp exposes none/vsn/robscale via YAML, `make_DEA_config_R6()` and `--normalization`. See 5. |
| median or mean centring | confirmed | `robscale()` centres per sample at its median and adds the overall mean of the medians back; `preserve_mean` exposes the choice. See 6. |
| variance-stabilising normalisation | confirmed | `transform_lfqdata(., "vsn")` applies `vsn::justvsn()` with a log2 fallback and warning below two samples, and is documented. See 7. |
| robust scaling (e.g. z-score with robust estimators) | confirmed | `robscale`/`robscale_subset` centre by median and scale by MAD relative to the mean MAD, from all features or a reference subset. See 8. |
| internal-standard (reference protein) centring | confirmed | `center_to_reference()` subtracts the reference-feature median per sample, reachable via `transform_lfqdata()` and `processing_options$internal`; no existing row covers it. See 9. |
| correction by per-sample offsets from external calibrants | confirmed | `subtract_sample_offsets()` subtracts a named per-sample log2 offset, reachable via `transform_lfqdata()`; no existing row covers it. See 10. |

# Details

## 1. NRM-STD-DOC: assumptions documented, primary references missing

I re-read the roxygen block and the generated `.Rd` of `transform_lfqdata()`. It documents per-method mechanism and scale (`"robscale"` log2 then centre by median and scale by MAD with the overall mean added back; `"vsn"` matrix variance-stabilisation with a log2 fallback below two samples; `"log2"`, `"none"`, `"center_to_reference"`, `"subtract_offsets"`), states which methods expect untransformed intensities, and has a "Centring and contrasts" section. The vignette adds the offset modelling assumption ("The caller is responsible for establishing that the external measurement tracks a multiplicative effect shared by the features in that sample", line 96) and the internal-standard section. None of these carry a primary reference. `vignettes/prolfqua.bib` holds Goeminne2016, Suomi2017b, Smyth2004, Wolski2023prolfqua, Jung2005 and LiuHwang2007 — none are references for robust scaling, internal-standard centring or offset correction. The package-level G1.0 note (prolfqua-package.R lines 170-171) cites only the package citation and the FDR power-analysis references. The vsn reference (Huber et al. 2002) exists only on the prolfquapp side: `Grp2Analysis_V2_R6.qmd` line 268 prints `[@HuberVSN2002]` and `bibliography.bib` lines 373-380 resolve it. So G1.3 is met for the selectable methods but G1.0 per-method is not, which supports the ✗.

- [transform_lfqdata.R#L1-L48](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L1-L48)
- [transform_lfqdata.Rd#L33-L58](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/transform_lfqdata.Rd#L33-L58)
- [prolfqua-package.R#L169-L174](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/prolfqua-package.R#L169-L174)
- [Grp2Analysis_V2_R6.qmd#L253-L277](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L253-L277)
- [bibliography.bib#L373-L380](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/bibliography.bib#L373-L380)

## 2. NRM-UNB-LABELS: no group label enters normalisation

`transform_lfqdata(lfqdata, method, reference, offsets)` has no factor, condition or contrast argument. `.lfqdata_robscales()` (LFQDataTransformer.R lines 418-423) splits the long response by sample only, and `.scale_with_subset()` takes scales from a reference subset. `center_to_reference()` groups by `sample_name` (line 530), not by a group label; `subtract_sample_offsets()` uses named sample IDs. On the prolfquapp side `transform_data()` selects the method from `po$transform` and, with `processing_options$internal`, restricts the reference to named protein IDs (`x[[1]] %in% internal`), not group labels. The tool documents and tests the consequence of a per-sample shift: the "Centring and contrasts" section (lines 22-31) and `test-centring.R` (lines 13-38) assert that `preserve_mean` changes `avg_abundance` but leaves estimate/std.error/statistic/p-value equal, that a common offset of 3 shifts `avg_abundance` by 3 and leaves estimates unchanged, and that a per-group offset moves only the corresponding contrast. This confirms the ✓.

- [transform_lfqdata.R#L54-L97](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L54-L97)
- [LFQDataTransformer.R#L412-L423](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L412-L423)
- [test-centring.R#L13-L38](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-centring.R#L13-L38)
- [R6_ProteinDataPrep.R#L124-L149](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_ProteinDataPrep.R#L124-L149)

## 3. NRM-PRV-RAW: raw column kept next to the normalised one

`.transform_work_intensity()` appends `<func>_<response>` to the long data (lines 302-330); `.scale_with_subset()` appends `<response>_subset_scaled` (lines 496-513); `.apply_to_response_matrix()` joins the transformed matrix back onto `data_long()` (lines 473-484); `center_to_reference()` left-joins reference summaries and keeps both centred columns (lines 522-552). `LFQDataTransformer$initialize()` deep-clones the input (line 109), and `transform_lfqdata()` documents that `lfqdata` is not changed. `test-LFQData.R` lines 203-232 pin this for the offset path: after `subtract_sample_offsets(c(B = -2, A = 1))` the adjusted column is `c(8, 7, 12, NA, 6, 12)` and `adjusted[names(data)]` is identical to the input table. On the prolfquapp side `transform_data()` renames the pre-normalisation response to `abundance` and keeps it as `lfq_data`, makes the normalised object `lfq_data_transformed`, and `build_deanalyse()` passes both on (`lfq_raw` and the normalised object). Confirms the ✓.

- [LFQDataTransformer.R#L291-L330](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L291-L330)
- [LFQDataTransformer.R#L466-L484](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L466-L484)
- [test-LFQData.R#L203-L232](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-LFQData.R#L203-L232)
- [R6_ProteinDataPrep.R#L197-L209](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_ProteinDataPrep.R#L197-L209)

## 4. NRM-STD-TEST: known-value tests for most methods, none for vsn

`test-LFQData.R` lines 203-232 expects `c(8, 7, 12, NA, 6, 12)` for the offset path; `test-utilities-float.R` lines 26-33 checks `.apply_robscales()` on a fixed matrix with a near-zero MAD against `c(-1, 0, 1)` and the warning; `test-transform_lfqdata.R` lines 6-64 checks facade equivalence, per-sample offset subtraction, reference requirement, the rejection of `"quantile"` (line 63) and the `center_to_reference` missing-reference error; `test-ProteinDataPrep.R` lines 88-97 expects `c(-1, -1, -1, 1, 1, 1, 6, 5, 4)`. Randomness is seeded: `test-variance_explained.R` line 135 uses `withr::local_seed(1)`, and the vignette's null-split passes `seed = 1` (lines 130, 163). The vsn path is only smoke-tested: `test-transform_lfqdata.R` lines 66-80 skip when vsn is absent, assert `is_transformed()` and that the result differs from the log2 result, and check the one-sample fallback warning — no comparison against a known result, a stored reference or an independent implementation. This supports the ✗. (Prose note: the report's section 4 groups the "preserve_mean/offsets leave contrasts intact" assertion under `test-transform_lfqdata.R`, but that assertion lives in `test-centring.R`; the misattribution does not change the outcome, since the known-value and smoke-test claims it relies on are all accurate.)

- [test-LFQData.R#L203-L232](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-LFQData.R#L203-L232)
- [test-utilities-float.R#L26-L33](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-utilities-float.R#L26-L33)
- [test-transform_lfqdata.R#L66-L80](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-transform_lfqdata.R#L66-L80)
- [test-variance_explained.R#L133-L146](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-variance_explained.R#L133-L146)

## 5. choice among several normalisation methods

`transform_lfqdata()` accepts `c("robscale", "vsn", "log2", "none", "center_to_reference", "subtract_offsets")` (lines 54-97). On the prolfquapp side `make_DEA_config_R6(Normalization = c("none", "vsn", "robscale"))` sets `pop$transform` (R6_AppConfiguration.R lines 443, 467), `read_BF_yamlR6()` reads `par$'3|Normalization'` into `pop$transform` (line 510), and `CMD_DEA_CD.R` defines `--normalization` (lines 44-48) and sets `GRP2$processing_options$transform` (lines 157-162). `transform_data()` applies it via `transform_lfqdata(self$lfq_data, method = po$transform)` (R6_ProteinDataPrep.R lines 124-128). Documentation: `man/transform_lfqdata.Rd` lines 17-18 and `man/make_DEA_config_R6.Rd` lines 13-36. Confirmed.

- [transform_lfqdata.R#L54-L97](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L54-L97)
- [R6_AppConfiguration.R#L440-L467](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AppConfiguration.R#L440-L467)
- [CMD_DEA_CD.R#L44-L48](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/CMD_DEA_CD.R#L44-L48)

## 6. median or mean centring

`robscale(preserve_mean = TRUE, colname = "transformedIntensity")` (lines 131-134) calls `robscale_subset(self$lfq, preserve_mean, colname)`, which via `.scale_with_subset()` centres each value at its sample median and adds `mean(scales$medians)` back when `preserve_mean` is TRUE (lines 502-508). `.apply_robscales()` does the same for the matrix path (lines 455-463). `preserve_mean = FALSE` centres at zero. Documentation: `man/transform_lfqdata.Rd` lines 35-36 and `vignettes/TransformingLFQData.Rmd` lines 53-55. The label "median or mean centring" is satisfied by the median centring on offer. Confirmed.

- [LFQDataTransformer.R#L126-L134](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L126-L134)
- [LFQDataTransformer.R#L455-L463](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L455-L463)
- [transform_lfqdata.Rd#L35-L36](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/transform_lfqdata.Rd#L35-L36)

## 7. variance-stabilising normalisation

`.transform_vsn()` (lines 103-111) checks for vsn, warns and log2-transforms when there are fewer than two samples, and otherwise applies `LFQDataTransformer$new(lfqdata)$intensity_matrix(.func = vsn::justvsn)$lfq`. `transform_lfqdata(lfqdata, "vsn")` dispatches there (line 89). Documentation: `man/transform_lfqdata.Rd` lines 37-38 and `Grp2Analysis_V2_R6.qmd` lines 267-268. Confirmed.

- [transform_lfqdata.R#L99-L111](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L99-L111)
- [transform_lfqdata.Rd#L37-L38](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/transform_lfqdata.Rd#L37-L38)

## 8. robust scaling (e.g. z-score with robust estimators)

`robscale_subset()` (lines 142-156) calls `.scale_with_subset()`, which centres each value at its sample median and divides by `scales$mads / mean(scales$mads)` (lines 496-513); `.robscales()` (lines 387-410) computes the medians and MADs. With `reference = subset` the medians and MADs come from the reference features; without, from all features. Documentation: `man/transform_lfqdata.Rd` lines 35-36 and `vignettes/TransformingLFQData.Rmd` lines 54-55. (The cited range L136-L156 and L387-L410 shows the method and the scale computation; the exact "relative to the mean MAD" division lives in `.scale_with_subset()`/`.apply_robscales()`, so the cited anchors slightly under-specify the formula, but the feature exists and does what the label says.) Confirmed.

- [LFQDataTransformer.R#L136-L156](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L136-L156)
- [LFQDataTransformer.R#L387-L410](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L387-L410)
- [LFQDataTransformer.R#L496-L513](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L496-L513)

## 9. internal-standard (reference protein) centring

`transform_lfqdata(., "center_to_reference", reference = subset)` dispatches to `center_to_reference()` (lines 92-94, 162-171), which calls `center_to_reference_cfg()` → `center_to_reference()`, subtracting the reference-feature median per sample and stopping on samples without a finite reference (lines 522-552). The prolfquapp side reaches it via `processing_options$internal` (R6_ProteinDataPrep.R lines 130-142; documented at `man/ProcessingOptions.Rd` lines 51-53). The label is neutral and no existing normalisation row (method choice, median/mean centring, quantile, vsn, robust scaling) covers reference-protein centring, so it is a genuine new feature, not a duplicate. Confirmed.

- [transform_lfqdata.R#L92-L94](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L92-L94)
- [LFQDataTransformer.R#L516-L552](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L516-L552)
- [ProcessingOptions.Rd#L51-L53](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/man/ProcessingOptions.Rd#L51-L53)

## 10. correction by per-sample offsets from external calibrants

`subtract_sample_offsets(offsets)` validates and aligns the named offsets (`.match_sample_offsets()`, lines 271-289) and subtracts them from the active log2 response into a new `<response>_offset_adjusted` column (lines 181-192). `transform_lfqdata(., "subtract_offsets", offsets = ...)` dispatches there (line 95). Documentation: `vignettes/TransformingLFQData.Rmd` lines 81-98, including the assumption that the external measurement tracks a multiplicative effect. The label is neutral and no existing row covers offset-based correction from calibrants, so it is a genuine new feature, not a duplicate. Confirmed.

- [LFQDataTransformer.R#L173-L192](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L173-L192)
- [LFQDataTransformer.R#L266-L289](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L266-L289)
- [TransformingLFQData.Rmd#L81-L98](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L81-L98)

# Not run

- The tool's code was never executed, so the numerical behaviour of the normalisation methods, the `vsn` path (`vsn` is in `Suggests`) and the values asserted by the tests were read from the source, not reproduced.
- The prolfquapp Quarto reports were inspected for normalisation text only; their rendering and the full set of normalisation parameters they print were not verified.
- Whether written artefacts (SummarizedExperiment assays, Parquet export) carry both raw and normalised columns was judged from the code that builds them, not by opening any artefact.
- Each cited evidence range was checked in the local clone with `nl -ba` against the cited anchors rather than being re-opened in full; the session's cited files were all opened by the reviewer, so no verdict was disputed on "evidence never opened" grounds.
