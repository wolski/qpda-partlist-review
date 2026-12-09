---
title: "prolfqua — Normalisation: adversary review"
author: "Witold Wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-08
qpda:
  schema: 1
  kind: adversary
  tool: prolfqua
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
      reason: "No primary reference for any normalisation method exists at the pinned commit; vsn, robscale, center_to_reference, subtract_offsets and log2 documentation and the vignette bibliography cite none. See 1."
    - criterion: NRM-UNB-LABELS
      outcome: "confirmed"
      reason: "transform_lfqdata() takes no group argument and every scaling, centring and offset operation is keyed by sample ID. See 2."
    - criterion: NRM-PRV-RAW
      outcome: "confirmed"
      reason: "Each method adds a new column to a copy of the long data and the tests and vignette show the original column is retained. See 3."
    - criterion: NRM-STD-TEST
      outcome: "confirmed"
      reason: "Tests compare against manual implementations and hand-computed values, with seed 1234 default in sim_lfq_data() and seed 42 in the centring fixture. See 4."
  feature_checks:
    - label: choice among several normalisation methods
      outcome: "confirmed"
      reason: "transform_lfqdata() offers six methods and prolfquapp routes processing_options$transform through ProteinDataPrep$transform_data(). See 5."
    - label: median or mean centring
      outcome: "confirmed"
      reason: "robscale centres each sample at its median; center_to_reference subtracts the per-sample reference median. See 6."
    - label: variance-stabilising normalisation
      outcome: "confirmed"
      reason: "method \"vsn\" applies vsn::justvsn() to the intensity matrix with a log2 fallback below two samples. See 7."
    - label: robust scaling (e.g. z-score with robust estimators)
      outcome: "confirmed"
      reason: ".apply_robscales() centres at the median and divides by MAD relative to the mean MAD. See 8."
    - label: external-calibrant offset subtraction
      outcome: "confirmed"
      reason: "subtract_offsets subtracts caller-supplied per-sample log2 offsets; the label is neutral and no existing row covers caller-supplied calibrant offsets. See 9."
  not_run:
    - "The reviewed report's two defects (the get_Transformer() examples and the prolfquapp \"quantile\" mentions) were spot-checked while verifying features but are not formally part of the adversary checks."
    - "Runtime behaviour of the vsn and preprocessCore paths was not exercised, mirroring the reviewed report; only source and tests were read."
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

- Components cloned: prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038, prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
- Session read: the session shows git clone/fetch of both components at the pinned commits, then read-only inspection: `read` of the qpda-review skill and its references, `R/transform_lfqdata.R`, `R/LFQDataTransformer.R`, `man/transform_lfqdata.Rd`, `R/prolfqua-package.R`, `R/simulate_LFQ_data.R`, `tests/testthat/test-transform_lfqdata.R`, `test-LFQData.R`, `test-centring.R`, `test-reference-implementations.R`, `vignettes/TransformingLFQData.Rmd`, `vignettes/prolfqua.bib`, `DESCRIPTION`, README, and prolfquapp `R/R6_AppConfiguration.R`, `R/R6_ProteinDataPrep.R`, `R/cmd_helpers.R`, plus `nl`/`sed`/`grep`/`rg`/`ls` over the same files; no tool code, tests or vignettes were executed (two `ruby -ryaml` and one `python3 -c` calls validated the report's own YAML). Every evidence file cited in the report was opened by the session.
- Prompt check: passed, "passed: the session's first user message equals the rendered prompt"

# Headline

All four verdicts are confirmed and all five checked features (four found, one proposed new) are confirmed; no false feature claims were found. I found no counter-evidence for the ✗ on NRM-STD-DOC: neither the roxygen docs, the generated man page, nor the vignette bibliography at the pinned commit cite a primary reference for any normalisation method.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| NRM-STD-DOC | ✗ | confirmed | Assumptions are documented, but no method carries a primary reference anywhere in the package docs or bibliography. See 1. |
| NRM-UNB-LABELS | ✓ | confirmed | No group/condition argument; all operations are keyed by sample ID. See 2. |
| NRM-PRV-RAW | ✓ | confirmed | New column added to a copy; original response retained, asserted in tests and shown in the vignette. See 3. |
| NRM-STD-TEST | ✓ | confirmed | Wrapper-vs-manual tests, hand-computed offsets, spike-in recovery, fixed seeds (1234 default, 42 in the centring fixture). See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| choice among several normalisation methods | confirmed | Six methods in transform_lfqdata(); prolfquapp routes processing_options$transform via transform_data(). See 5. |
| median or mean centring | confirmed | robscale median-centres; center_to_reference subtracts the per-sample reference median. See 6. |
| variance-stabilising normalisation | confirmed | "vsn" maps to vsn::justvsn() on the intensity matrix. See 7. |
| robust scaling (e.g. z-score with robust estimators) | confirmed | .apply_robscales() divides by MAD relative to mean MAD. See 8. |
| external-calibrant offset subtraction (new) | confirmed | Caller-supplied per-sample log2 offsets subtracted in a new column; neutral label, not covered by an existing row. See 9. |

# Details

## 1. NRM-STD-DOC: no primary reference for any normalisation method

The docs describe each method and its assumptions (`R/transform_lfqdata.R` L6-L28, mirrored in `man/transform_lfqdata.Rd` L33-L48), including the "Centring and contrasts" section. I searched the whole package for a primary reference for the normalisation methods: the vsn path only names `vsn::justvsn()` (R/transform_lfqdata.R L9, L104, L110; man page L37) with no citation to the VSN paper; robscale, center_to_reference, subtract_offsets and log2 cite nothing; the vignette bibliography (`vignettes/prolfqua.bib`) holds Goeminne2016, Suomi2017b, Smyth2004 (modelling), Wolski2023 (the package paper), Jung2005 and LiuHwang2007 (FDR planning) but no normalisation-method reference; `TransformingLFQData.Rmd` has no bibliography at all; the package glossary in `R/prolfqua-package.R` mentions normalisation once without references. The ✗ is right, and the srrstats G1.0 claim at `R/prolfqua-package.R` L170-L171 does not change the fact that no method-level reference exists.

- [transform_lfqdata() method descriptions and assumptions](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L6-L28)
- [Man page, no references](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/transform_lfqdata.Rd#L33-L48)
- [Vignette bibliography without a normalisation reference](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/prolfqua.bib#L1-L64)

## 2. NRM-UNB-LABELS: no group labels used

`transform_lfqdata(lfqdata, method, reference, offsets)` (R/transform_lfqdata.R L54) takes no group or condition argument. I checked each operation: `.lfqdata_robscales()` splits by sample (L418-L423); `.scale_with_subset()` matches values to scales by sample name (L500-L502); `center_to_reference()` groups the reference by `sample_name` (L529-L537); `.match_sample_offsets()` aligns offsets to sample IDs (L271-L289). None consults a configured factor. I also checked prolfquapp: `ProteinDataPrep$transform_data()` calls `transform_lfqdata()` with only the method from `processing_options$transform` and no factor. The ✓ is right.

- [Signature without group argument](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L54-L59)
- [Per-sample medians and MADs](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L418-L423)
- [Offset matching by sample ID](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L271-L289)

## 3. NRM-PRV-RAW: unnormalised values kept alongside normalised ones

Every path adds a column rather than overwriting: `.scale_with_subset()` adds `<response>_subset_scaled` to `data_long()` (L496-L513); `subtract_sample_offsets()` adds `<response>_offset_adjusted` (L181-L192); `center_to_reference()` adds `centered_abundance_by_mean`/`centered_abundance_by_median` via left_join (L543-L551); the matrix path joins transformed values back onto the original long data (`.response_matrix_as_tibble()` L359-L366). The input object is cloned (`LFQDataTransformer$initialize` deep-clones, L108-L110) and `transform_lfqdata()` docs state the input is not changed (R/transform_lfqdata.R L3-L4). `test-LFQData.R` L227 asserts the original columns are identical after offset adjustment, and `TransformingLFQData.Rmd` L46 shows original and log2 columns from one table. The ✓ is right.

- [New column keeps the original](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L496-L513)
- [Test asserts original columns unchanged](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-LFQData.R#L227)

## 4. NRM-STD-TEST: correctness tested with fixed seeds

`test-transform_lfqdata.R` compares the wrapper to manual `LFQDataTransformer` calls for log2, none, robscale, robscale-with-reference, center_to_reference and subtract_offsets (L6-L54), and checks vsn output differs from plain log2 (L66-L80). `test-LFQData.R` L225 checks offsets against hand-computed values `c(8, 7, 12, NA, 6, 12)`. `test-centring.R` L3-L6 fixes seed 42 and L13-L39 tests the effect of centring on contrasts. `test-reference-implementations.R` L165-L189 recovers IonStar spike-in dilution ratios after robscale. `sim_lfq_data()` has `seed = 1234` default (R/simulate_LFQ_data.R L165-L173). All cited ranges show what the report says. The ✓ is right.

- [Wrapper vs. manual tests](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-transform_lfqdata.R#L6-L54)
- [Hand-computed offsets](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-LFQData.R#L220-L231)
- [Fixed seeds](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-centring.R#L1-L6)

## 5. choice among several normalisation methods: six methods, exported entry point

`transform_lfqdata()` matches `method` against `c("robscale", "vsn", "log2", "none", "center_to_reference", "subtract_offsets")` (R/transform_lfqdata.R L54-L59) and dispatches in the switch at L79-L96; the man page lists the same options (Rd L17-L18). In prolfquapp, `ProteinDataPrep$transform_data()` calls `prolfqua::transform_lfqdata(self$lfq_data, method = po$transform)` (R6_ProteinDataPrep.R L126-L128). The evidence and documentation links show what the label says.

- [Method dispatch](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L54-L97)
- [prolfquapp transform_data()](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_ProteinDataPrep.R#L126-L149)

## 6. median or mean centring: robscale and center_to_reference

`.apply_robscales()` subtracts per-sample medians (L455-L463); `robscale()` defaults to `preserve_mean = TRUE`, adding the mean of the medians back (L131-L134), so it is median centring with mean restoration. `center_to_reference()` subtracts the per-sample median (and mean) of reference features (L543-L551). The vignette table (L54-L57) documents both. Matches the label.

- [Median centring in robscale](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L455-L463)
- [Vignette table of operations](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L51-L59)

## 7. variance-stabilising normalisation: vsn method

`method = "vsn"` calls `.transform_vsn()` (R/transform_lfqdata.R L89, L103-L111), which checks that `vsn` is installed, warns and falls back to log2 below two samples, and otherwise applies `vsn::justvsn` via `intensity_matrix()` (L110). Documented in the man page (Rd L37-L38) and the vignette table. Matches the label. (The report did not mark this feature "found" via vsn references — that gap is already covered by the NRM-STD-DOC ✗.)

- [.transform_vsn()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L99-L111)

## 8. robust scaling: median/MAD z-score

`.apply_robscales()` centres by medians and divides by `mads / mean(mads)` (L455-L463), a robust z-score; `.lfqdata_robscales()` computes per-sample medians and MADs (L418-L423); the man page describes it (Rd L35-L36). Matches the label.

- [.apply_robscales()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L455-L463)

## 9. external-calibrant offset subtraction: proposed new row is not a duplicate

`subtract_sample_offsets()` (LFQDataTransformer.R L181-L192) subtracts caller-supplied, named log2 offsets per sample, matched by sample ID (`.match_sample_offsets()` L271-L289, which requires exactly the samples in the data); the vignette documents the external-calibrant use case (TransformingLFQData.Rmd L81-L98). The label is neutral. None of the existing part rows covers it: it is not median or mean centring (the offsets come from outside the data, not computed from the features), and the "choice among several normalisation methods" row is the PrePAIReD row about method selection, not a cover for individual methods — the other rows list individual methods. The proposal is legitimate.

- [subtract_sample_offsets()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L181-L192)
- [Vignette: external calibrants](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L81-L98)

# Not run

- The reviewed report's two defects (the `get_Transformer()` roxygen examples and the prolfquapp `"quantile"` mentions in `zipdir_name()`) were confirmed incidentally while checking features and verdicts, but formal defect checking is not part of the adversary checks; I did not verify every detail of either defect beyond the cited lines.
- Runtime behaviour of the vsn and preprocessCore paths was not exercised, mirroring the reviewed report; only source and tests were read.