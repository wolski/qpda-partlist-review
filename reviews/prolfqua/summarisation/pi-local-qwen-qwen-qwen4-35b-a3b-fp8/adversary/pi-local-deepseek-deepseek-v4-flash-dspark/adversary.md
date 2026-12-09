---
title: "prolfqua — Summarisation: adversary review"
author: "unattributed (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: prolfqua
  part: summarisation
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: SUM-STD-DOC
      outcome: "confirmed"
      reason: "Each method documents assumptions but none carries a primary reference; the aggregator man pages have no References section and the bibliography cites only modelling methods. See 1."
    - criterion: SUM-UNB-LABELS
      outcome: "confirmed"
      reason: "Every estimator consumes only response/feature/sample columns; factor keys are re-attached after estimation or carried unchanged by the top-N grouping. See 2."
    - criterion: SUM-PRV-LINK
      outcome: "confirmed"
      reason: "The aggregated output keeps per-protein peptide counts and a Record step graph but not the identities/values of the contributing peptides; the vignette states aggregation has no inverse. See 3."
    - criterion: SUM-STD-TEST
      outcome: "confirmed"
      reason: "medpolish and lm have known-result tests, rlm and topN do not, and no aggregator is tested on an all-missing input; the all-NA test runs through the DE facade. See 4."
  feature_checks:
    - label: sum or top-N
      outcome: "confirmed"
      reason: "get_aggregator('topN', N, func='sum'|'mean') and AggregateTopN$aggregate() rank peptides by mean intensity and aggregate the top-N per protein/sample; man page and prolfquapp option document it. See 5."
    - label: median polish or Tukey's median polish
      outcome: "confirmed"
      reason: "AggregateMedpolish$aggregate() fits stats::medpolish per protein, log-transformed then back-transformed in prolfquapp; man page, vignette and README document it. See 6."
    - label: robust linear model per protein
      outcome: "confirmed"
      reason: "AggregateLinearModel$aggregate() with strategy 'rlm' fits one MASS::rlm per protein of response on sample and peptide effects; man page and prolfquapp option document it. See 7."
    - label: peptide-level model without summarisation
      outcome: "confirmed"
      reason: "build_contrast_analysis() routes needs='nested' facades (lmer/ropeca/ropecaV2/binomial/binomial_firth/hurdle/limpa_nested) to peptide-level data; the vignette documents it. See 8."
    - label: detection probability curve based protein quantification (limpa)
      outcome: "confirmed"
      reason: "AggregateLimpa$aggregate() calls limpa::dpc() and limpa::dpcQuant(); the man page documents it; no existing row covers it. See 9."
    - label: least-squares linear model per protein
      outcome: "confirmed"
      reason: "AggregateLinearModel$aggregate() with strategy 'lm' uses stats::lm.fit; the man page documents it; it is distinct from the existing robust-linear-model row. See 10."
  not_run:
    - "The tool's code, tests and examples were not executed (read-only per the ground rules); verdicts rest on source reading."
    - "Runtime behaviour of the external packages MASS (rlm) and limpa (dpc, dpcQuant) was not verified; they are dependencies, not part of the reviewed components."
    - "The rendered pkgdown site was not inspected; only documentation in the repositories at the pinned commits was read."
    - "The prolfquapp YAML-to-config path was traced only for processing_options$aggregate; no workflow was run end to end."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: prolfqua
> Part: summarisation
> Components, each to be cloned at the given version:
> - prolfqua: https://github.com/fgcz/prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038
> - prolfquapp: https://github.com/prolfqua/prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: prolfqua at `2e5aca0ad442a849670ff4ea53c08882c1c2f038`, prolfquapp at `ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6` (both via `git init` + `fetch --depth 1 <sha>` + `checkout --detach FETCH_HEAD`; `rev-parse HEAD` returned the pinned SHAs).
- Session read: the review session shows read-only inspection only — `git` clone/rev-parse commands, `ls`/`find`/`wc`/`grep`/`sed -n`/`nl -ba`/`tail` on the source, `node -e` for the pi version (output `1.8.0`), and `env | grep PI_`; `read` of `R/LFQDataAggregator.R`, `R/tidyMS_aggregation.R`, `R/Record.R`, `R/record_accessors.R`, `vignettes/prolfqua.Rmd`, `vignettes/ModellingMethods.Rmd`, and the test files `test-tidyMS_aggregation.R`, `test-Record.R`, `test-missing-nonfinite.R`, `test-LFQData.R`, `test-subset-and-masking.R`, `test-conditions.R`, `test-ProteinDataPrep.R`; `read` of `prolfquapp/R/R6_ProteinDataPrep.R` and `prolfquapp/R/R6_AppConfiguration.R`. No R code was installed or executed, and no file in the cloned repositories was modified (both `git status --porcelain` outputs are empty).
- Prompt check: `passed` — `input/prompt_check.txt` reads "passed: the session's first user message equals the rendered prompt".

# Headline

All four verdicts (SUM-STD-DOC, SUM-UNB-LABELS, SUM-PRV-LINK, SUM-STD-TEST) are confirmed: the report's cited lines show exactly what it claims, and the reviewer opened every cited evidence link. The four `found` features and the two proposed new features (limpa DPC quantification, least-squares linear model) all exist at the pinned commit, are shown by their cited evidence, are documented in the cited man pages/vignettes/README, and do what their labels say; there are no false claims and no duplicates. The prolfquapp README contains a benign section addressed to LLM coding agents (pointing at a bundled `prolfquapp-dea` skill); it is usage guidance, not an instruction to this review, and was not followed.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| SUM-STD-DOC | ✗ | confirmed | Assumptions documented, but no summarisation method carries a primary reference. |
| SUM-UNB-LABELS | ✓ | confirmed | Estimators see only response/feature/sample; group labels are re-attached after estimation. |
| SUM-PRV-LINK | ✗ | confirmed | Aggregated output keeps peptide counts and a step graph, not per-value peptide identity. |
| SUM-STD-TEST | ✗ | confirmed | rlm/topN lack known-result tests; no aggregator tested on an all-missing input. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| sum or top-N | confirmed | top-N with func sum/mean exists and is documented. |
| median polish or Tukey's median polish | confirmed | stats::medpolish per protein, log-then-exp in prolfquapp. |
| MaxLFQ | not checked | status "not found"; not checked per discipline. |
| robust linear model per protein | confirmed | one MASS::rlm per protein on sample+peptide effects. |
| peptide-level model without summarisation | confirmed | nested facades routed to peptide-level data. |
| detection probability curve based protein quantification (limpa) | confirmed | limpa::dpc/dpcQuant, documented, no existing row covers it. |
| least-squares linear model per protein | confirmed | stats::lm.fit strategy, distinct from the robust row. |

# Details

## 1. SUM-STD-DOC: method documentation and primary references

`LFQData$get_aggregator()` (R/LFQData.R#L522-L538) dispatches `"medpolish"`, `"rlm"`, `"lm"`, `"topN"` and `"limpa"`. Assumptions are documented: median polish and the linear models "work best with variance-stabilized (log-transformed) intensities" with a warning at construction (R/LFQDataAggregator.R#L120-L123, #L183-L189, #L168-L178); top-N "works with raw (untransformed) intensities" (#L256-L258); convergence controls and defaults in `.aggregation_control()` (R/tidyMS_aggregation.R#L557-L569); limpa's defaults and non-checkable convergence (#L373-L391). I found no primary reference for any method: none of the four aggregator man pages has a `\references` section, `vignettes/prolfqua.bib` holds only modelling entries (Goeminne2016, Suomi2017b, Smyth2004, Wolski2023prolfqua, Jung2005, LiuHwang2007), and no Tukey/Venables–Ripley/Silverman or limpa-DPC citation appears in the man pages, vignettes or README. The package's `@srrstats {G1.0}` claim (R/prolfqua-package.R#L170-L171) is scoped to the package citation and the FDR sample-size references (Jung, Liu/Hwang), not to this part's methods. The report's `✗` is supported.

- [R/LFQData.R#L522-L538](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L522-L538)
- [R/LFQDataAggregator.R#L120-L189](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L120-L189)
- [R/prolfqua-package.R#L170-L171](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/prolfqua-package.R#L170-L171)

## 2. SUM-UNB-LABELS: group labels do not enter summarisation

`.estimate_intensity()` (R/tidyMS_aggregation.R#L254-L274) builds, per protein, only the response, child-feature id and sample name; `.medpolish_estimate()` (#L101-L114) fits `stats::medpolish` on that matrix and `.linear_model_estimate()` (#L130-L197) fits `MASS::rlm`/`stats::lm.fit` on the same columns — no factor or contrast column reaches the fit. Factor keys enter only afterwards via `.reestablish_condition()` (#L85-L92). Top-N ranks peptides by their mean intensity within the protein (`.rank_peptide_by_intensity`, #L540-L554) and sums within protein/sample groups (`.aggregate_intensity_top_n`, #L389-L409); the `factor_keys` in that grouping are sample-level annotations carried through unchanged. limpa's `AggregateLimpa$aggregate()` (#L435-L462) fits on the expression matrix only. prolfquapp's `ProteinDataPrep$aggregate()` (#L78-L107) passes no group labels. The `✓` is supported.

- [R/tidyMS_aggregation.R#L101-L197](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L101-L197)
- [R/LFQDataAggregator.R#L435-L462](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L435-L462)

## 3. SUM-PRV-LINK: link from protein values to their peptides

`AggregatorBase$.set_result()` (R/LFQDataAggregator.R#L96-L115) builds a new `LFQData` that continues the input's `Record` (R/Record.R#L19-L75) and adds one `"aggregate"` step; `settings()`/`provenance()` (R/record_accessors.R#L3-L39) expose it and test-Record.R#L222-L246 pins the step order. Per protein and sample the aggregate carries the *count* of observed peptides (`nr_children_*`, via `.add_nr_children()` #L202-L237 and `nr_obs_sample()` #L429-L474), and limpa carries the observation count and its SEs (`.elist_to_lfqdata()` #L336-L357). The aggregated table does not store the identities or values of the contributing peptides; the ranking columns exist only inside the run. The vignette states "Internal child-feature aggregation and detection encoding have no inverse" (vignettes/ModellingMethods.Rmd#L186). prolfquapp keeps the peptide-level object alongside the aggregate (R6_ProteinDataPrep.R#L27-L38), but that is dataset-level lineage outside the output, not a per-protein-value link. The `✗` is supported.

- [R/LFQDataAggregator.R#L96-L115](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L96-L115)
- [vignettes/ModellingMethods.Rmd#L186](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModellingMethods.Rmd#L186)

## 4. SUM-STD-TEST: tests against known results and edge cases

Known-result tests exist for medpolish (test-tidyMS_aggregation.R#L213-L233, vs `stats::medpolish`) and for lm (test-tidyMS_aggregation.R#L190-L201, vs `stats::lm` including weights). Edge cases for the linear model: single-feature and single-sample branches (#L81-L106) and full sample coverage with NA responses (#L108-L135). rlm has no reference-fit test — its tests are structural (row-set equality with medpolish #L137-L155, aliased/unused-level handling #L157-L188). top-N has no value test (test-LFQData.R#L312-L327 checks only class, plot and invalid-func error). No aggregator is tested on an all-missing input: test-missing-nonfinite.R#L21-L67 covers non-finite responses raising classed errors (G5.8a) and an empty input, while the all-NA protein test (#L87-L100) runs through the DE facade (`build_contrast_analysis` on `lm`/`limma`), not through aggregation. The `✗` is supported.

- [tests/testthat/test-tidyMS_aggregation.R#L190-L233](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-tidyMS_aggregation.R#L190-L233)
- [tests/testthat/test-LFQData.R#L312-L327](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-LFQData.R#L312-L327)
- [tests/testthat/test-missing-nonfinite.R#L87-L100](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-missing-nonfinite.R#L87-L100)

## 5. sum or top-N

`get_aggregator("topN", N = 3, func = "sum" | "mean")` constructs `AggregateTopN` (R/LFQDataAggregator.R#L280-L326), whose `aggregate()` ranks peptides by mean intensity within the protein (`.rank_peptide_by_intensity`, R/tidyMS_aggregation.R#L540-L554) and sums the top-N per protein/sample (`.aggregate_intensity_top_n`, #L389-L426). The man page (man/AggregateTopN.Rd#L5-L12) documents it, and prolfquapp exposes `processing_options$aggregate = "topN"` (R6_AppConfiguration.R#L414, R6_ProteinDataPrep.R#L89-L92). The feature does what its label says. Confirmed.

## 6. median polish or Tukey's median polish

`get_aggregator("medpolish")` constructs `AggregateMedpolish`, whose `aggregate()` calls `.estimate_intensity(method = "medpolish")` → `.medpolish_estimate()` fitting `stats::medpolish` per protein (R/LFQDataAggregator.R#L120-L180, R/tidyMS_aggregation.R#L101-L114). In prolfquapp, `processing_options$aggregate = "medpolish"` log-transforms, aggregates, then exponentiates back (R6_ProteinDataPrep.R#L93-L98). Documented in man/AggregateMedpolish.Rd#L5-L12, vignettes/prolfqua.Rmd#L92-L97 and README.md#L266-L267. Confirmed.

## 7. robust linear model per protein

`get_aggregator("rlm")` constructs `AggregateLinearModel(strategy = "rlm")`, whose `aggregate()` calls `.estimate_intensity(method = "rlm")` → `.linear_model_estimate()` fitting one `MASS::rlm` per protein of the response on sample and peptide effects (R/LFQDataAggregator.R#L183-L252, R/tidyMS_aggregation.R#L130-L197). Documented in man/AggregateLinearModel.Rd#L5-L15 and exposed via `processing_options$aggregate = "rlm"` (R6_ProteinDataPrep.R#L93-L98). Confirmed.

## 8. peptide-level model without summarisation

`build_contrast_analysis()` uses `.builtin_facade_entries()` (R/ContrastsFacades.R#L834-L856), which assigns `needs = "nested"` to `lmer_nested`, `ropeca_nested`, `ropecaV2_nested`, `binomial_nested`, `binomial_firth_nested`, `hurdle_nested` and `limpa_nested`, so these model the peptides and report protein-level contrasts without a protein aggregate. prolfquapp's `ProteinDataPrep$build_deanalyse()` routes nested facades to the transformed peptide-level data (R6_ProteinDataPrep.R#L169-L185). Documented in vignettes/ModellingMethods.Rmd#L39-L42. Confirmed.

## 9. detection probability curve based protein quantification (limpa)

`get_aggregator("limpa")` constructs `AggregateLimpa`, whose `aggregate()` calls `limpa::dpc()` then `limpa::dpcQuant()` on the expression matrix and converts the EList back via `.elist_to_lfqdata()` (R/LFQDataAggregator.R#L373-L470, #L336-L357). prolfquapp implements `processing_options$aggregate = "limpa"` (R6_ProteinDataPrep.R#L99-L101). Documented in man/AggregateLimpa.Rd#L5-L26. The label is neutral and no existing row (sum/top-N, median polish, MaxLFQ, robust linear model, peptide-level model) covers DPC-based quantification. Confirmed, not a duplicate.

## 10. least-squares linear model per protein

`get_aggregator("lm")` constructs `AggregateLinearModel(strategy = "lm")`, which fits `stats::lm.fit` (R/LFQDataAggregator.R#L183-L189, R/tidyMS_aggregation.R#L183-L187), documented in man/AggregateLinearModel.Rd#L9-L15. This is distinct from the existing "robust linear model per protein" row (which is `strategy = "rlm"`), so it is a genuine additional feature. Confirmed, not a duplicate.

# Not run

- The tool's code, tests and examples were not executed (read-only per the ground rules); all checks rest on source reading at the pinned commits.
- Runtime behaviour of the external packages MASS (`rlm`) and limpa (`dpc`, `dpcQuant`) was not verified; they are dependencies, not part of the reviewed components.
- The rendered pkgdown site was not inspected; only documentation in the repositories at the pinned commits was read.
- The prolfquapp YAML-to-config path was traced only for `processing_options$aggregate`; no workflow was run end to end.
