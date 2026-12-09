---
title: "prolfqua — Technical-effect correction: adversary review"
author: "adversary reviewer (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: prolfqua
  part: technical_effects
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: TEC-STD-DOC
      outcome: "confirmed"
      reason: "transform_lfqdata(), its man page and the vignette document assumptions and effects but cite no primary reference for robscale, center_to_reference or subtract_offsets; vsn points only to vsn::justvsn() and the Huber reference appears only in prolfquapp. See 1."
    - criterion: TEC-UNB-BIOLOGY
      outcome: "confirmed"
      reason: "No group label enters any correction; the effect of shifts on contrasts/SEs/p-values is documented and asserted in test-centring.R, and null_split_check() provides a label-free calibration check. See 2."
    - criterion: TEC-PRV-RAW
      outcome: "confirmed"
      reason: "transform_lfqdata() returns a new object and each method adds the corrected column alongside the original long data; prolfquapp exports raw and normalized matrices and rawData/transformedData assays. See 3."
    - criterion: TEC-STD-TEST
      outcome: "confirmed"
      reason: "test-variance_explained.R injects per-sample shifts and asserts R2 rises after robscale; test-centring.R recovers known offsets exactly at tolerance 1e-10; test-transform_lfqdata.R checks offset arithmetic and vsn. See 4."
  feature_checks:
    - label: technical effects handled as a corrected matrix
      outcome: "confirmed"
      reason: "transform_lfqdata() offers robscale, vsn, log2, none, center_to_reference, subtract_offsets on LFQDataTransformer, and prolfquapp's ProteinDataPrep$transform_data() applies processing_options$transform/$internal; the vignette describes each. See 5."
    - label: calibration check of a correction (null-split)
      outcome: "confirmed"
      reason: "null_split_check() exists, splits samples into pseudo-groups and reports p-value/FDR/KS uniformity, and the vignette documents it as a normalization check; no existing row of the part covers it. See 6."
  not_run:
    - "The tool's code was not installed or executed; inspection was read-only (git, ls, grep, nl, sed -n, cat, find, wc)."
    - "The vsn package's justvsn() implementation and its own documentation (external dependency) were not inspected."
    - "The published prolfqua paper (Wolski et al. 2023, cited in inst/CITATION) was not available offline; whether it documents robscale as a method could not be checked."
    - "Whether prolfquapp's end-to-end pipeline would accept a batch factor end to end was not verified; only the annotation-processor and DEA code paths were read."
    - "The 'unclear' feature row (technical effects handled as a model term) and the 'not found' row (run-order drift correction) were not checked, per the skill's rule."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: prolfqua
> Part: technical_effects
> Components, each to be cloned at the given version:
> - prolfqua: https://github.com/fgcz/prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038
> - prolfquapp: https://github.com/prolfqua/prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038, prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6 (both `rev-parse HEAD` returned the pinned SHA).
- Session read: the reviewer cloned both components, then ran read-only inspection across `R/`, `man/`, `vignettes/`, `tests/testthat/`, `inst/CITATION`, `README.md` and `DESCRIPTION` — `grep`, `nl -ba`, `sed -n`, `cat`, `ls`, `find`, `head`. It opened `transform_lfqdata.R`, `LFQDataTransformer.R`, `tidyMS_null_split.R`, `build_contrast_analysis.R`, the man page, the TransformingLFQData vignette, and on the prolfquapp side `R6_ProteinDataPrep.R`, `R6_DEAnalyse.R`, `R6_DEAReportGenerator.R`, `R6_AppConfiguration.R`, `R6_AnnotationProcessor.R` and `Grp2Analysis_V2_R6.qmd` plus `bibliography.bib`. It wrote only `report.md` and `session/check_report.rb` (a YAML/URL self-check of the report), outside the clones. It did not install or execute prolfqua/prolfquapp, did not run the test suite, and did not follow the agent instructions found in `AGENTS.md`/`CLAUDE.md` of either repo.
- Prompt check: passed ("passed: the session's first user message equals the rendered prompt").
- Note: the reviewer's own commands used shell command substitution (`$(...)`) and pipes in a few places, which the review skill's "plain commands" rule discourages, but every cited file and line range was still actually read, so the evidence remains verifiable.

# Headline

All four verdicts are confirmed and both checked features are confirmed; no verdict or feature is disputed and there are no false feature claims. The report's ✗ on TEC-STD-DOC is substantiated: the prolfqua documentation gives no primary reference for the default `robscale` method or for `center_to_reference`/`subtract_offsets`, and `vsn` cites only `vsn::justvsn()` (the Huber et al. reference lives in prolfquapp's report vignette). The three ✓ verdicts (TEC-UNB-BIOLOGY, TEC-PRV-RAW, TEC-STD-TEST) and the found feature ("technical effects handled as a corrected matrix") and the proposed new feature ("calibration check of a correction (null-split)") are all supported by the code at the pinned commits. Both repositories ship `AGENTS.md`/`CLAUDE.md` with instructions addressed to AI agents; the review session did not follow them (it ran no `make`, `Rscript` or install), which is reported here as required.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TEC-STD-DOC | ✗ | confirmed | No primary reference for robscale or the calibration methods; vsn cites only the function. See 1. |
| TEC-UNB-BIOLOGY | ✓ | confirmed | Label-free corrections, documented/tested effect on test statistics, null_split_check(). See 2. |
| TEC-PRV-RAW | ✓ | confirmed | Uncorrected column kept; input unchanged; prolfquapp exports raw and normalized. See 3. |
| TEC-STD-TEST | ✓ | confirmed | Tests inject known per-sample shifts and known offsets and check removal/recovery. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| technical effects handled as a corrected matrix | confirmed | transform_lfqdata() + LFQDataTransformer and prolfquapp's transform_data() implement it; vignette documents it. See 5. |
| calibration check of a correction (null-split) | confirmed | null_split_check() exists and does what the label says; no existing row covers it. See 6. |

# Details

## 1. TEC-STD-DOC: primary references genuinely missing for the methods

I opened `src/prolfqua/R/transform_lfqdata.R` with line numbers. The roxygen block documents assumptions and the "Centring and contrasts" section (L22-L31), and the method set (L54-L59) is `robscale`, `vsn`, `log2`, `none`, `center_to_reference`, `subtract_offsets`. There is no `@references` and no primary reference for `robscale`, `center_to_reference` or `subtract_offsets`; `vsn` points only to `vsn::justvsn()` (L9-L10, L110). The generated man page `man/transform_lfqdata.Rd` has no `\references` and repeats the same method descriptions (L33-L48), so the report's reading of it is accurate.

A repository-wide search for `robscale`, `Huber`, `HuberVSN`, `justvsn`, `Wolski`, `center_to_reference`, `subtract_offsets`, `calibrant` across `R/`, `man/`, `vignettes/`, `README.md` and `DESCRIPTION` found only usage examples and the package-level citation. `inst/CITATION` cites only the package paper (Wolski et al. 2023, J Proteome Res). `vignettes/prolfqua.bib` contains only `Wolski2023prolfqua` at L33-L34. The Huber et al. 2002 reference (`HuberVSN2002`) appears only in prolfquapp: `Grp2Analysis_V2_R6.qmd` L267-L268 and `bibliography.bib` L373. This exactly matches the report's claim. The criterion "each method is documented with a primary reference" (G1.0) is therefore not met, so the ✗ verdict stands.

- [transform_lfqdata() roxygen block](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L22-L59)
- [transform_lfqdata man page](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/transform_lfqdata.Rd#L33-L48)
- [prolfqua.bib](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/prolfqua.bib#L33-L34)
- [prolfquapp vsn reference](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L267-L268)
- [bibliography.bib HuberVSN2002](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/bibliography.bib#L373)

## 2. TEC-UNB-BIOLOGY: label-free correction with documented, tested effect on tests

`transform_lfqdata(lfqdata, method, reference, offsets)` has no group argument (L54-L59). The corrections estimate per-sample statistics over all features (`_scale_with_subset` at L496-L513), use a caller-supplied reference subset, or use caller-supplied offsets; none estimates a per-group parameter, so no residual degrees of freedom are consumed by the correction. The "Centring and contrasts" section (L22-L31) documents that a common shift changes `avg_abundance` but not contrast estimates/SEs/p-values, and that a per-sample shift moves a contrast by the difference of the groups' mean offsets. `test-centring.R` asserts both: a common shift of 3 leaves estimates and p-values unchanged at tolerance 1e-10 (L31-L32) and a per-group shift of 0.5 moves the affected contrast by exactly −0.5 (L37-L38). `null_split_check()` (`tidyMS_null_split.R` L1-L8, L36-L42) provides a label-free check that reveals batch effects a normalization left in. This supports the report's ✓; I found no counter-evidence of a group label entering a correction.

- [transform_lfqdata() signature](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L54-L59)
- [Centring and contrasts section](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L22-L31)
- [test-centring.R](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-centring.R#L24-L39)
- [null_split_check() documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_null_split.R#L1-L42)

## 3. TEC-PRV-RAW: uncorrected values kept alongside corrected ones

`transform_lfqdata()` returns a new object and the transformer deep-clones the input (`LFQDataTransformer.R` L108-L110); `test-transform_lfqdata.R` L11-L12 asserts the original input is left untransformed. Each method adds the corrected column to the existing long data rather than replacing the original: `subtract_sample_offsets()` adds `<response>_offset_adjusted` (L181-L192), `_scale_with_subset()` adds `<response>_subset_scaled` (L496-L513), `.response_matrix_as_tibble()` joins the transformed matrix back onto the original data (L342-L367), and `center_to_reference_cfg()` builds a new object from the data frame carrying the original columns (L572-L583). On the prolfquapp side `R6_DEAnalyse.R` keeps `lfq_data` (transformed) and `lfq_data_raw` (L52-L55), `R6_DEAReportGenerator.R` exports `raw_abundances_matrix` and `normalized_abundances_matrix` (L90-L103) and the AnnData assays `rawData`/`transformedData` (L320-L323). This confirms the ✓.

- [transform_lfqdata() documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L3-L4)
- [subtract_sample_offsets keeps original column](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L181-L192)
- [prolfquapp raw/normalized exports](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L90-L103)
- [prolfquapp AnnData assays](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L320-L323)

## 4. TEC-STD-TEST: corrections tested against data with a known technical effect

`test-variance_explained.R` L133-L146 adds a seeded per-sample shift (`sd = 1`) to simulated abundance and asserts that the median R² of the group factor rises after `robscale` — a correctness test against data with a known technical effect (G5.4). `test-centring.R` L24-L39 is a parameter-recovery test (G5.6): a known common shift must leave estimates and p-values unchanged and a known per-group shift must move the estimate by exactly its difference, both at tolerance 1e-10. `test-transform_lfqdata.R` L28-L54 checks `subtract_offsets` against the exact expected arithmetic on known offsets, and L66-L80 checks the vsn path and its single-sample log2 fallback. The TransformingLFQData vignette L123-L177 runs the same known-shift scenario and calibrates with `null_split_check()`. The report's ✓ is supported. One minor imprecision: the phrase "as from unequal loading" quoted in the report is actually from the vignette (L127), not from the test file; this does not change the substance of the claim.

- [test-variance_explained.R known per-sample shifts](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-variance_explained.R#L133-L146)
- [test-centring.R exact recovery](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-centring.R#L24-L39)
- [test-transform_lfqdata.R offset arithmetic and vsn](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-transform_lfqdata.R#L28-L80)
- [vignette normalization check](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L123-L177)

## 5. Feature: technical effects handled as a corrected matrix

`transform_lfqdata()` (R/transform_lfqdata.R L54-L97) exposes `robscale`, `vsn`, `log2`, `none`, `center_to_reference`, `subtract_offsets`, built on `LFQDataTransformer`; the entry point is exported and documented. In prolfquapp, `R6_ProteinDataPrep.R` `transform_data()` (L126-L149) applies `prolfqua::transform_lfqdata(self$lfq_data, method = po$transform)` and, when `processing_options$internal` is set, applies `center_to_reference`, renaming the corrected response `normalized_abundance` while keeping the original as `abundance`. The `TransformingLFQData.Rmd` vignette (L61-L98) and `Grp2Analysis_V2_R6.qmd` (L253-L275) describe these as technical-effect correction. The implementation exists at the pinned commit, the evidence lines show it, the documentation link describes it, and it does what the label says. Confirmed.

- [transform_lfqdata() methods](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L54-L97)
- [ProteinDataPrep$transform_data()](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_ProteinDataPrep.R#L126-L149)
- [vignette](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L61-L98)

## 6. New feature: calibration check of a correction (null-split)

`null_split_check()` is defined in `R/tidyMS_null_split.R` at L52-L59 and exported. It splits the samples of each stratum into two pseudo-groups and tests one against the other, returning per-split shares of p-values below 0.05/0.01, the count with FDR < 0.05, and the Kolmogorov-Smirnov distance of the p-values from uniform; its docs (L37-L40) state that a split following a batch or run order points to a batch effect a normalization left in. The `TransformingLFQData.Rmd` vignette (L123-L177) documents it as the calibration check. The label is neutral (it names the method category, not the function name) and no existing row of the part (corrected matrix, model term, run-order drift) covers it, so it is not a duplicate. Confirmed.

- [null_split_check()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_null_split.R#L52-L59)
- [vignette documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L123-L177)

# Not run

- The tool's code was not installed or executed; inspection was read-only (git, ls, grep, nl, sed -n, cat, find, wc).
- The vsn package's `justvsn()` implementation and its own documentation (external dependency) were not inspected.
- The published prolfqua paper (Wolski et al. 2023, cited in `inst/CITATION`) was not available offline; whether it documents robscale as a method could not be checked.
- Whether prolfquapp's end-to-end pipeline would accept a batch factor end to end was not verified; only the annotation-processor and DEA code paths were read.
- The "unclear" feature row (technical effects handled as a model term) and the "not found" row (run-order drift correction) were not checked, per the skill's rule.
