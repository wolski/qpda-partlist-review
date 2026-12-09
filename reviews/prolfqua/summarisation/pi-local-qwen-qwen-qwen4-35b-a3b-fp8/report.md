---
title: "prolfqua — Summarisation: AI-assisted part review"
author: "unattributed (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: prolfqua
  part: summarisation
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
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: SUM-STD-DOC
      verdict: "✗"
      reason: "Assumptions are documented per method, but no summarisation method of this part carries a primary reference in the repositories. See 1."
    - criterion: SUM-UNB-LABELS
      verdict: "✓"
      reason: "Every estimator sees only intensities, feature ids and samples; group annotations are re-attached only after estimation. See 2."
    - criterion: SUM-PRV-LINK
      verdict: "✗"
      reason: "The aggregated output keeps per-protein counts of observed peptides and a Record step graph back to the input, but not the identities or values of the contributing peptides per protein value; the vignette states aggregation has no inverse. See 3."
    - criterion: SUM-STD-TEST
      verdict: "✗"
      reason: "medpolish and lm are tested against stats:: reference fits and single-peptide/single-sample branches are tested, but rlm and topN have no known-result tests and no aggregator is tested on an all-missing input. See 4."
  features:
    - label: sum or top-N
      status: "found"
      implementation: "LFQData$get_aggregator(\"topN\", N = 3, func = \"sum\" | \"mean\") followed by AggregateTopN$aggregate(); in prolfquapp, processing_options$aggregate = \"topN\""
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L528-L538; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L280-L325; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L389-L427; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L540-L554"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/AggregateTopN.Rd#L5-L12; https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AppConfiguration.R#L414"
    - label: median polish or Tukey's median polish
      status: "found"
      implementation: "LFQData$get_aggregator(\"medpolish\") followed by AggregateMedpolish$aggregate(), which fits stats::medpolish per protein; in prolfquapp, processing_options$aggregate = \"medpolish\" (log-transformed, then back-transformed)"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L120-L180; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L101-L114; https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_ProteinDataPrep.R#L93-L98"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/AggregateMedpolish.Rd#L5-L12; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/prolfqua.Rmd#L92-L97; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/README.md#L266-L267"
    - label: MaxLFQ
      status: "not found"
    - label: robust linear model per protein
      status: "found"
      implementation: "LFQData$get_aggregator(\"rlm\") followed by AggregateLinearModel$aggregate() with strategy \"rlm\": one MASS::rlm fit per protein of the response on sample and peptide effects; in prolfquapp, processing_options$aggregate = \"rlm\""
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L183-L247; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L130-L197; https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_ProteinDataPrep.R#L93-L98"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/AggregateLinearModel.Rd#L5-L15"
    - label: peptide-level model without summarisation
      status: "found"
      implementation: "build_contrast_analysis() on peptide-level LFQData with a \"nested\" facade (lmer_nested, ropeca_nested, ropecaV2_nested, binomial_nested, binomial_firth_nested, hurdle_nested, limpa_nested); in prolfquapp, ProteinDataPrep$build_deanalyse() routes nested facades to the transformed peptide-level data instead of the aggregate"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacades.R#L834-L856; https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_ProteinDataPrep.R#L169-L185"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModellingMethods.Rmd#L39-L42"
  new_features:
    - label: "detection probability curve based protein quantification (limpa)"
      implementation: "LFQData$get_aggregator(\"limpa\") followed by AggregateLimpa$aggregate(), which runs limpa::dpc() and limpa::dpcQuant() on the peptide intensity matrix; in prolfquapp, processing_options$aggregate = \"limpa\""
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L373-L470; https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_ProteinDataPrep.R#L99-L101"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/AggregateLimpa.Rd#L5-L26"
    - label: "least-squares linear model per protein"
      implementation: "LFQData$get_aggregator(\"lm\") followed by AggregateLinearModel$aggregate() with strategy \"lm\": stats::lm.fit of the response on sample and peptide effects per protein"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L183-L189; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L183-L187"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/AggregateLinearModel.Rd#L9-L15"
  defects:
    - summary: "prolfquapp's make_DEA_config_R6 documents the aggregation options as \"medpolish\", \"topN\", \"rlm\", but ProteinDataPrep$aggregate() also implements \"limpa\" and build_deanalyse() switches the setting to \"limpa\" silently for limpa facades."
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AppConfiguration.R#L414; https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_ProteinDataPrep.R#L99-L101; https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_ProteinDataPrep.R#L186-L194"
  not_run:
    - "No tool code, tests, scripts or examples were installed or executed; all evidence is source-traced (read-only review)."
    - "Runtime behaviour of the external packages MASS (rlm) and limpa (dpc, dpcQuant) was not checked; they are dependencies, not part of the reviewed components."
    - "The rendered pkgdown site was not checked; only documentation in the repositories at the checked-out commits was read."
    - "The prolfquapp YAML-to-config path was traced only for processing_options$aggregate (list_to_R6_app_config fills ProcessingOptions fields); no workflow was run end to end."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: prolfqua
> Part: summarisation
> Components, each to be cloned at the given version:
> - prolfqua: https://github.com/fgcz/prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038
> - prolfquapp: https://github.com/prolfqua/prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from https://github.com/wolski/qpda-partlist-review.git at 2c63b1af1b4dad75cfd023c2ca8f2d67ddba5f95.

# Method

- Components cloned: prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038, prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
- Commands run (all exit 0 unless noted): `git init -q src/<name>` + `git -C src/<name> fetch -q --depth 1 <url> <sha>` + `git -C src/<name> checkout -q --detach FETCH_HEAD` + `git -C src/<name> rev-parse HEAD` for each component; `ls`, `find`, `wc -l`, `grep -rn/-n`, `nl -ba ... | sed -n`, `tail`, `sed -n` for inspection; `node -e` to read the pi-coding-agent package version; `env | grep PI_`; `git -C <skill dir> rev-parse HEAD` and `git -C <skill dir> remote get-url origin` for the skill provenance.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

prolfqua rolls peptide or precursor intensities up to proteins through `LFQData$get_aggregator()` with five methods — Tukey's median polish, a robust or least-squares linear model per protein, top-N peptides (sum or mean), and limpa's detection-probability-curve quantification — and offers peptide-level nested models that bypass summarisation entirely; prolfquapp exposes the choice through `processing_options$aggregate`. The methods are group-blind and reasonably documented as to assumptions, but the part lacks primary references for its methods, the aggregated output does not retain per-value peptide identity, and the test suite covers known results and edge cases only for two of the methods.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| SUM-STD-DOC | ✗ | Assumptions are documented per method, but no summarisation method of this part carries a primary reference in the repositories. See 1. |
| SUM-UNB-LABELS | ✓ | Every estimator sees only intensities, feature ids and samples; group annotations are re-attached only after estimation. See 2. |
| SUM-PRV-LINK | ✗ | The aggregated output keeps per-protein counts of observed peptides and a Record step graph back to the input, but not the identities or values of the contributing peptides per protein value. See 3. |
| SUM-STD-TEST | ✗ | medpolish and lm are tested against stats:: reference fits and single-peptide/single-sample branches are tested, but rlm and topN have no known-result tests and no aggregator is tested on an all-missing input. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| sum or top-N | found | [`get_aggregator("topN")` / `AggregateTopN$aggregate()`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L280-L325), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/AggregateTopN.Rd#L5-L12) |
| median polish or Tukey's median polish | found | [`get_aggregator("medpolish")` / `AggregateMedpolish$aggregate()`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L120-L180), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/AggregateMedpolish.Rd#L5-L12) |
| MaxLFQ | not found | |
| robust linear model per protein | found | [`get_aggregator("rlm")` / `AggregateLinearModel$aggregate()`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L183-L247), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/AggregateLinearModel.Rd#L5-L15) |
| peptide-level model without summarisation | found | [`build_contrast_analysis()` with "nested" facades](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacades.R#L834-L856), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModellingMethods.Rmd#L39-L42) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| detection probability curve based protein quantification (limpa) | [`get_aggregator("limpa")` / `AggregateLimpa$aggregate()`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L373-L470) |
| least-squares linear model per protein | [`get_aggregator("lm")` / `AggregateLinearModel$aggregate()`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L183-L189) |

# Details

## 1. SUM-STD-DOC: method documentation and primary references

The entry point is [`LFQData$get_aggregator()`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L522-L538), which dispatches "medpolish", "rlm", "lm", "topN" and "limpa" to the R6 aggregators in `R/LFQDataAggregator.R`. Each method's assumptions are documented: median polish and the linear models "work best with variance-stabilized (log-transformed) intensities" and warn otherwise ([`AggregateMedpolish`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L120-L123), [`AggregateLinearModel`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L183-L189), [warning at construction](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L168-L178)), top-N "works with raw (untransformed) intensities" ([`AggregateTopN`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L256-L258)), convergence controls and their defaults are documented ([`.aggregation_control()`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L557-L569)), and limpa's defaults and non-checkable convergence are stated ([`AggregateLimpa`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L373-L391)). The quick-start vignette and README name the methods ("aggregate the peptides to proteins with Tukey's median polish", "aggregates peptides to proteins (top N, Tukey's median polish, robust regression)").

What is missing is the primary reference. None of the four aggregator man pages has a References section, the vignette bibliography [`vignettes/prolfqua.bib`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/prolfqua.bib) contains only entries for modelling methods (Goeminne2016, Suomi2017b, Smyth2004, Wolski2023prolfqua, Jung2005, LiuHwang2007), and no citation of Tukey (median polish), Venables/Ripley or Stewart (robust regression), or the limpa DPC paper appears in the man pages, vignettes or README of this part. The package's own `@srrstats {G1.0}` claim ([`R/prolfqua-package.R`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/prolfqua-package.R#L170-L171)) is scoped to the package citation and the FDR sample-size references, not to this part's methods. Criterion half met (assumptions yes, primary references no): ✗.

## 2. SUM-UNB-LABELS: group labels do not enter summarisation

I traced every estimator in the part. [`​.estimate_intensity()`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L254-L274) builds, per protein, only the response, the child-feature id and the sample name; [`​.medpolish_estimate()`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L101-L114) and [`​.linear_model_estimate()`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L130-L197) fit `stats::medpolish`, `MASS::rlm` or `stats::lm.fit` on those columns alone — no factor or contrast column reaches the fit. Factor keys enter only afterwards, when [`​.reestablish_condition()`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L85-L92) re-attaches the sample annotation to the finished estimates. Top-N ranks precursors by their mean intensity within the protein ([`​.rank_peptide_by_intensity()`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L540-L554)) and sums within protein/sample groups ([`​.aggregate_intensity_top_n()`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L389-L409)); the factor columns in that grouping merely carry annotations through unchanged. limpa's [`AggregateLimpa$aggregate()`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L435-L462) fits `limpa::dpc()`/`limpa::dpcQuant()` on the expression matrix only. In prolfquapp, [`ProteinDataPrep$aggregate()`](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_ProteinDataPrep.R#L78-L107) likewise passes no group labels (it log-transforms, aggregates, and exponentiates back). Group labels therefore do not enter any summarisation step of this part: ✓.

## 3. SUM-PRV-LINK: link from protein values to their peptides

The aggregated output is built by [`AggregatorBase$private$.set_result()`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L96-L115): a new `LFQData` continues the input's [`Record`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/Record.R#L19-L75) (step graph with arguments, versions and parents) and adds one "aggregate" step; [`settings()` and `provenance()`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/record_accessors.R#L3-L39) expose it, and a test pins the step order from `LFQData$new` through `aggregate` to the model ([test-Record.R](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-Record.R#L222-L246)). Per protein and sample, the aggregate carries the *count* of observed peptides in a `nr_children_*` column ([`​.add_nr_children()`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L202-L237), [`nr_obs_sample()`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L429-L474)); limpa carries the observation count and its standard errors but likewise no peptide identities ([`​.elist_to_lfqdata()`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L336-L357)).

What the output does not keep is the per-value link the criterion asks for: which precursors or peptides produced each protein value. The peptide rows, their ids, weights or fit contributions are not written into the aggregated table (the top-N ranking columns exist only inside the run and are not stored), and the package's own vignette states that "Internal child-feature aggregation and detection encoding have no inverse" ([ModellingMethods.Rmd](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModellingMethods.Rmd#L186)). The Record chain links the aggregate *step* to the input *dataset*, and prolfquapp keeps the peptide-level object alongside the aggregate ([`ProteinDataPrep`](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_ProteinDataPrep.R#L27-L38)), but that is dataset-level lineage held outside the output, not a per-protein-value link to the peptides that produced it. Criterion not met as stated: ✗.

## 4. SUM-STD-TEST: tests against known results and edge cases

Known-result tests exist for two methods: [`estimate_intensity medpolish equals stats::medpolish on the pivoted feature x sample matrix`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-tidyMS_aggregation.R#L213-L233) (G5.4) and [`lm aggregation is the least-squares fit of sample and peptide effects with sum contrasts`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-tidyMS_aggregation.R#L190-L201), compared against `stats::lm` including its weights. Edge cases are covered for the linear model: the single-feature and single-sample branches ([`.linear_model_estimate` schema test](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-tidyMS_aggregation.R#L81-L106)) and full sample coverage with NA responses ([test](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-tidyMS_aggregation.R#L108-L135)); zero-row inputs and non-finite responses raise classed errors before aggregation ([test-missing-nonfinite.R](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-missing-nonfinite.R#L21-L67), G5.8a); rlm non-convergence is recorded with feature ids ([test-Record.R](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-Record.R#L199-L220)).

Gaps: rlm has no test against a known or reference fit — its tests are structural (row-set equality with medpolish, aliased-column handling, [test-tidyMS_aggregation.R#L137-L188](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-tidyMS_aggregation.R#L137-L188)); top-N has no value test at all, only class, plot and argument-validation checks ([test-LFQData.R#L312-L327](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-LFQData.R#L312-L327)); and no aggregator is tested on an all-missing protein — the all-NA-response test runs at the protein level through the DE facade, not through aggregation ([test-missing-nonfinite.R#L87-L100](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-missing-nonfinite.R#L87-L100)), so G5.8c is not covered for this part. Criterion half met: ✗.

# Defects noticed

- prolfquapp's [`make_DEA_config_R6()`](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AppConfiguration.R#L414) documents the aggregation options as `"medpolish", "topN", "rlm"`, but [`ProteinDataPrep$aggregate()`](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_ProteinDataPrep.R#L99-L101) also implements `"limpa"`, and [`build_deanalyse()`](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_ProteinDataPrep.R#L186-L194) silently overwrites `processing_options$aggregate` with `"limpa"` when a limpa facade is selected without a limpa aggregate. The documented option set is narrower than the implemented one.

# Not run

- No tool code, tests, scripts or examples were installed or executed; all evidence is source-traced (read-only review).
- Runtime behaviour of the external packages MASS (`rlm`) and limpa (`dpc`, `dpcQuant`) was not checked; they are dependencies, not part of the reviewed components.
- The rendered pkgdown site was not checked; only documentation in the repositories at the checked-out commits was read.
- The prolfquapp YAML-to-config path was traced only for `processing_options$aggregate` ([`list_to_R6_app_config()`](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AppConfiguration.R#L368-L398) fills `ProcessingOptions` fields); no workflow was run end to end.