---
title: "prolfqua — Summarisation: AI-assisted part review"
author: "Requesting user (AI-assisted, claude-code unknown version / claude-opus-5-5)"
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
  harness: claude-code (version not available to the session)
  model: claude-opus-5-5
  skill: qpda-review
  verdicts:
    - criterion: SUM-STD-DOC
      verdict: "✗"
      reason: "Methods and input-scale assumptions are documented, but no primary reference is given for median polish, robust M-estimation or top-N in the package docs. See 1."
    - criterion: SUM-UNB-LABELS
      verdict: "✓"
      reason: "Median polish, rlm/lm, top-N ranking and limpa use only feature, sample and response; factors are joined back after estimation. See 2."
    - criterion: SUM-PRV-LINK
      verdict: "✗"
      reason: "Protein key, per-sample peptide count, recorded aggregate step and retained input link medpolish/rlm values to their peptides; top-N does not record which N peptides were used. See 3."
    - criterion: SUM-STD-TEST
      verdict: "✗"
      reason: "Median polish and lm are tested against stats references and linear-model edge branches are tested; top-N values, rlm aggregation, single-peptide median polish and all-missing/zero-length aggregation are not. See 4."
  features:
    - label: sum or top-N
      status: "found"
      implementation: "LFQData$get_aggregator(\"topN\", N = 3, func = \"sum\" | \"mean\") (AggregateTopN); prolfquapp aggregate_data(agg_method = \"topN\") and ProcessingOptions$aggregate = \"topN\""
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L389-L426"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L255-L279"
    - label: median polish or Tukey's median polish
      status: "found"
      implementation: "LFQData$get_aggregator(\"medpolish\") (AggregateMedpolish, the default); prolfquapp aggregate_data(agg_method = \"medpolish\") and ProteinDataPrep$aggregate() (default aggregate = \"medpolish\")"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L101-L114"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L120-L139"
    - label: MaxLFQ
      status: "not found"
    - label: robust linear model per protein
      status: "found"
      implementation: "LFQData$get_aggregator(\"rlm\") (AggregateLinearModel, strategy = \"rlm\", MASS::rlm); prolfquapp aggregate_data(agg_method = \"rlm\")"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L130-L197"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L183-L208"
    - label: peptide-level model without summarisation
      status: "found"
      implementation: "build_contrast_analysis(peptide_lfqdata, ..., method = \"lmer_nested\" | \"ropeca_nested\" | \"ropecaV2_nested\" | \"hurdle_nested\" | \"binomial_nested\" ...) (facades registered with needs = \"nested\")"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacades.R#L849-L855"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/build_contrast_analysis.R#L24-L36"
  new_features:
    - label: "least-squares linear model per protein (sample and peptide effects)"
      implementation: "LFQData$get_aggregator(\"lm\") (AggregateLinearModel, strategy = \"lm\")"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L175-L187"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L183-L189"
    - label: "detection-probability-curve protein quantification with per-value standard errors"
      implementation: "LFQData$get_aggregator(\"limpa\") (AggregateLimpa, limpa::dpcQuant); prolfquapp ProcessingOptions$aggregate = \"limpa\""
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L435-L470"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L373-L391"
    - label: "intensity-based absolute quantification (iBAQ)"
      implementation: "prolfquapp compute_IBAQ_values()"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/aggregation_IBAQ.R#L57-L77"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/aggregation_IBAQ.R#L42-L56"
  defects:
    - summary: "Top-N aggregation counts every observed peptide of the protein in nr_children, not the N peptides that produced the value, although the internal docs describe the count as the peptides behind each protein intensity"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L417-L425"
  not_run:
    - "No code was executed (per skill rules): no tests, examples or vignettes were run; all evidence is source-traced."
    - "The rendered pkgdown site and external publications (e.g. the prolfqua JPR paper) were not consulted; only documentation in the repositories at the pinned commits was read."
    - "prolfquapp tests calling ProteinDataPrep$aggregate() and compute_IBAQ_values() were located but not read in full; the SUM-STD-TEST judgement rests on the prolfqua tests."
    - "The harness version string was not available to the session."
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

qpda-review, from local plugin (`.qpda-plugin/skills/qpda-review`) at unknown commit.

# Method

- Components cloned: prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038, prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
- Commands run, verbatim, with their exit status:
  - `git init -q src/prolfqua` (0); `git init -q src/prolfquapp` (0)
  - `git -C src/prolfqua fetch -q --depth 1 https://github.com/fgcz/prolfqua 2e5aca0ad442a849670ff4ea53c08882c1c2f038` (0)
  - `git -C src/prolfquapp fetch -q --depth 1 https://github.com/prolfqua/prolfquapp ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6` (0)
  - `git -C src/prolfqua checkout -q --detach FETCH_HEAD` (0); `git -C src/prolfquapp checkout -q --detach FETCH_HEAD` (0)
  - `git -C src/prolfqua rev-parse HEAD` (0); `git -C src/prolfquapp rev-parse HEAD` (0)
  - `grep -rn -i -E "medpolish|median.?polish|rlm|topN|top_n|maxlfq|iq::|aggregate_" src/prolfqua/R --include=*.R` (0)
  - `nl -ba src/prolfqua/R/LFQDataAggregator.R` (0); `nl -ba src/prolfqua/R/tidyMS_aggregation.R` (0)
  - `grep -rln -i -E "aggregat|medpolish|topN|maxlfq" src/prolfqua/tests src/prolfqua/vignettes src/prolfqua/README.md src/prolfqua/inst` (0)
  - `grep -rn -i -E "maxlfq|iq::|fast_MaxLFQ|ropeca|lmer.*peptide|peptide.*lmer|Tukey|Mosteller|Huber|citation|doi" src/prolfqua/R src/prolfqua/vignettes src/prolfqua/README.md` (0)
  - `nl -ba src/prolfqua/README.md | sed -n 250,300p` (0)
  - `grep -rn -i -E "maxlfq|medpolish|topN|get_aggregator|aggregat|rlm|lmrob|limpa" src/prolfquapp/R` (0)
  - `nl -ba src/prolfquapp/R/R6_ProteinDataPrep.R | sed -n 1,125p` (0); `nl -ba src/prolfquapp/R/aggregation_IBAQ.R` (0)
  - `nl -ba src/prolfqua/tests/testthat/test-tidyMS_aggregation.R` (0)
  - `grep -n -i -E "aggregat|medpolish|topN|test_that" <seven prolfqua test files>` (0)
  - `nl -ba src/prolfqua/tests/testthat/test-LFQData.R | sed -n 278,330p` (0); `nl -ba src/prolfqua/tests/testthat/test-missing-nonfinite.R | sed -n 1,90p` (0)
  - `cat src/prolfqua/tests/testthat/_problems/test-tidyMS_aggregation-214.R | head -30` (0)
  - `grep -rn -i -E "single.peptide|one peptide|all.NA|all missing|srm_sum|AggregateTopN|\"topN\"" src/prolfqua/tests/testthat` (0)
  - `grep -rn -i -E "aggregat|median polish|Tukey|Mosteller|Huber|topN|top N|top 3|Silva|robust" src/prolfqua/vignettes/prolfqua.bib src/prolfqua/inst/CITATION src/prolfqua/vignettes/prolfqua.Rmd` (0)
  - `nl -ba src/prolfqua/R/LFQData.R | sed -n 490,540p` (0); `nl -ba src/prolfqua/R/prolfqua-package.R | sed -n 150,180p` (0)
  - `grep -rln -i -E "medpolish|median polish" src/prolfqua/man src/prolfquapp/man src/prolfquapp/vignettes src/prolfquapp/README.md src/prolfquapp/inst` (0)
  - `nl -ba src/prolfquapp/inst/application/AboutTukeysMedpolish.txt` (0)
  - `grep -rn -i -E "medpolish|median polish|aggregat|topN|rlm|Tukey" src/prolfquapp/inst/application src/prolfquapp/inst/rmarkdown src/prolfquapp/vignettes ...` (0)
  - `grep -rn -E "nr_children|nr_peptides|nrPeptides|lfq_data_peptide|peptide_wide|write_aggregation_plots" src/prolfquapp/R` (0)
  - `grep -rn -i -E "Tukey.*19|Huber|Venables|Silva|Mosteller|Exploratory Data Analysis|Hoaglin|top3|Hi3|Cox.*2014" src/prolfqua src/prolfquapp --include=...` (0)
  - `nl -ba src/prolfqua/R/build_contrast_analysis.R | sed -n 20,40p` (0); `nl -ba src/prolfqua/R/ContrastsFacades.R | sed -n 836,860p` (0)
  - `grep -n -E "ContrastsLmerNestedFacade <-|strategy_lmer|ContrastsROPECANestedFacade <-" ...` (0)
  - `nl -ba src/prolfqua/vignettes/articles/ComparingMethods.Rmd | sed -n 45,52p` (0); `nl -ba src/prolfqua/vignettes/prolfqua.Rmd | sed -n 88,100p` (0)
  - `nl -ba src/prolfquapp/R/R6_AppConfiguration.R | sed -n 405,470p` (0)
  - one `grep` over `src/prolfquapp/tests/testthat` was refused by the harness before it ran; the same search was then done with the Grep tool
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

prolfqua rolls peptide or precursor intensities up to proteins through `LFQData$get_aggregator()`. The options are Tukey's median polish (the default), a robust (`MASS::rlm`) or least-squares linear model of sample and peptide effects, top-N sum/mean, and limpa's detection-probability quantification. It also offers peptide-level models that skip summarisation. prolfquapp wraps these as `aggregate_data()` and `ProteinDataPrep$aggregate()`, and adds iBAQ. Summarisation does not use group labels, and the median polish and lm estimates are tested against base-R references. However, the documentation gives no primary reference for any summarisation method. Top-N output does not record which peptides it used. Tests do not cover top-N values or the all-missing and single-peptide edge cases.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| SUM-STD-DOC | ✗ | Methods and input-scale assumptions are documented, but no primary reference is given for median polish, robust M-estimation or top-N in the package docs. See 1. |
| SUM-UNB-LABELS | ✓ | Median polish, rlm/lm, top-N ranking and limpa use only feature, sample and response; factors are joined back after estimation. See 2. |
| SUM-PRV-LINK | ✗ | Protein key, per-sample peptide count, recorded aggregate step and retained input link medpolish/rlm values to their peptides; top-N does not record which N peptides were used. See 3. |
| SUM-STD-TEST | ✗ | Median polish and lm are tested against stats references and linear-model edge branches are tested; top-N values, rlm aggregation, single-peptide median polish and all-missing/zero-length aggregation are not. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| sum or top-N | found | [`get_aggregator("topN", N, func = "sum"/"mean")` / `AggregateTopN`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L389-L426), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L255-L279); prolfquapp [`aggregate_data(agg_method = "topN")`](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/aggregation_IBAQ.R#L18-L40) |
| median polish or Tukey's median polish | found | [`get_aggregator("medpolish")` / `AggregateMedpolish`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L101-L114), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L120-L139), [vignette](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/prolfqua.Rmd#L92-L97) |
| MaxLFQ | not found | |
| robust linear model per protein | found | [`get_aggregator("rlm")` / `AggregateLinearModel`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L130-L197), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L183-L208) |
| peptide-level model without summarisation | found | [`build_contrast_analysis(method = "lmer_nested"/"ropeca_nested"/"ropecaV2_nested"/...)`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacades.R#L849-L855), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/build_contrast_analysis.R#L24-L36), [vignette](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/articles/ComparingMethods.Rmd#L45-L49) |

MaxLFQ: neither component computes MaxLFQ. prolfquapp reads MaxLFQ intensities that other software already computed (FragPipe columns such as "MaxLFQ Total Intensity", DIA-NN `PG.MaxLFQ`). That is import, not summarisation by the tool.

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| least-squares linear model per protein (sample and peptide effects) | [`get_aggregator("lm")`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L175-L187), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L183-L189) |
| detection-probability-curve protein quantification with per-value standard errors | [`get_aggregator("limpa")` / `AggregateLimpa`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L435-L470), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L373-L391) |
| intensity-based absolute quantification (iBAQ) | [prolfquapp `compute_IBAQ_values()`](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/aggregation_IBAQ.R#L57-L77), [documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/aggregation_IBAQ.R#L42-L56) |

# Details

## 1. SUM-STD-DOC: methods described, primary references missing

**What is documented.** Each aggregator class has roxygen documentation that names the method, gives its convergence controls and states its input-scale assumption:

- median polish and the linear models "work best with variance-stabilized (log-transformed) intensities"
- top-N "works with raw (untransformed) intensities"

The code backs these assumptions with warnings when the input is on the wrong scale. The linear-model aggregator documents its design: sample and peptide effects, sum contrasts, so a sample effect is the mean over peptides.

**What is missing.** G1.0 asks for a primary reference for each method, and G1.3 asks for unambiguous terminology. No primary reference for median polish (Tukey 1977), robust M-estimation (Huber; Venables and Ripley's `MASS::rlm`) or top-N quantification appears in:

- the man pages or roxygen
- the vignettes or the vignette bibliography
- the README

The only Tukey 1977 and Venables and Ripley entries are in a conference-poster bibliography in prolfquapp (`inst/poster/prolfqua.bib`). That file does not document the methods. The `AggregateLimpa` docs name `limpa::dpcQuant` but cite no paper.

prolfquapp's report text on median polish describes the method informally and cites only the prolfqua paper. The package's own srrstats note for G1.0 cites references for FDR sample-size planning, not for summarisation. So the assumptions are met, but the references are not.

- [AggregateMedpolish docs and assumption](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L120-L180)
- [AggregateLinearModel docs: model and assumption](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L183-L252)
- [AggregateTopN docs: raw-intensity assumption](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L255-L326)
- [AggregateLimpa docs, no paper cited](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L373-L391)
- [srrstats G1.0 note citing FDR planning references only](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/prolfqua-package.R#L170-L171)
- [prolfquapp median polish text citing only the prolfqua paper](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/AboutTukeysMedpolish.txt#L1-L2)

## 2. SUM-UNB-LABELS: no group labels enter summarisation

**Median polish and the linear models.** `.estimate_intensity()` nests the data by protein and passes each protein's table to the estimator. For median polish, the estimator builds a feature-by-sample matrix from the response alone. For rlm and lm, it fits `~ -1 + samples + feature`. Neither uses factor keys. The factor columns (`fkeys`) are joined back only after estimation, in `.reestablish_condition()`.

**Top-N.** Peptides are ranked by their mean intensity over all samples within the protein, not within groups. The factor keys appear in the `group_by` only to carry each sample's annotation; each sample has one level, so they do not change the values.

**limpa.** `limpa::dpcQuant` is called with the expression matrix and protein ids only.

**prolfquapp.** Its wrappers log-transform, call these aggregators and back-transform. They pass no group information.

- [`.estimate_intensity` nests by protein and re-attaches factors after estimation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L254-L309)
- [`.reestablish_condition` joins annotations after estimation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L85-L91)
- [median polish on the feature × sample matrix](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L101-L114)
- [linear model `~ -1 + samples + feature`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L175-L187)
- [top-N ranking by mean over all samples](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L540-L554)
- [limpa call without group labels](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L452-L461)
- [prolfquapp `ProteinDataPrep$aggregate()`](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_ProteinDataPrep.R#L78-L107)

## 3. SUM-PRV-LINK: link kept for model-based methods, not for top-N

**What links each protein value to its inputs:**

- the protein hierarchy key, shared with the peptide table
- a per-protein, per-sample count of observed children (`nr_children_*`), added by `.add_nr_children()`
- a record step `aggregate` with the method and its arguments, plus the proteins whose estimation raised warnings
- the aggregator object itself, which keeps a deep copy of the input peptide data (`agg$lfq`) next to the result (`agg$lfq_agg`)
- `plot()`/`write_plots()`, which draw each protein's peptide profiles with the summary overlaid

The linear-model aggregator also returns per-sample fitting `weights`. limpa returns per-value standard errors and observation counts. prolfquapp keeps `aggregator` and `lfq_data_peptide` on `ProteinDataPrep` and writes the aggregation plots.

**What is missing.** For top-N, the protein value comes from a subset of peptides chosen by rank. The rank column (`srm_meanIntRank`) is not carried into the aggregated output or the record. So the output does not say which N peptides produced each value, and the `nr_children` count does not reflect that subset either (see Defects). The link is met for median polish, rlm/lm and limpa, but not for top-N.

- [`.set_result`: record step, warnings, result built on input record](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L96-L115)
- [aggregator keeps a copy of the input and plots per protein](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L50-L86)
- [`.add_nr_children` per-sample child counts](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L211-L237)
- [top-N keeps only the summarised value and q-value, not the selected peptides](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L389-L426)
- [record args for top-N: method, N, func only](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L302-L317)
- [prolfquapp keeps the aggregator and writes aggregation plots](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_ProteinDataPrep.R#L109-L122)

## 4. SUM-STD-TEST: partial correctness and edge-case coverage

**Covered by tests:**

- **Median polish correctness (G5.4).** `test-tidyMS_aggregation.R` checks the median polish estimates against `stats::medpolish` on the pivoted matrix (tolerance 1e-12).
- **lm correctness (G5.4).** It checks the `lm` aggregation against `stats::lm` with sum contrasts, including the weights.
- **Linear-model edge branches.** Tests cover the single-feature and single-sample branches, with NA responses keeping all samples, and two stored problem datasets for rlm.
- **Inputs.** `test-missing-nonfinite.R` checks that Inf, -Inf and NaN responses are rejected by the medpolish, rlm and topN aggregators.

**Not covered by tests:**

- **Top-N values.** `AggregateTopN` is tested only for the returned class, the plot and the `func` choice. No test checks that the top-N sum or mean equals a hand computation.
- **rlm aggregation correctness.** No test compares the rlm aggregate with a direct `MASS::rlm` fit. The rlm reference test in `test-reference-implementations.R` concerns contrasts, not aggregation.
- **Single-peptide median polish.** Not tested.
- **All-missing protein in aggregation (G5.8c).** The all-NA test is at protein level and goes through `build_contrast_analysis`.
- **Zero-length input to an aggregator (G5.8a).** The empty-input test also targets `build_contrast_analysis`.

- [medpolish vs stats::medpolish](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-tidyMS_aggregation.R#L213-L230)
- [lm aggregation vs stats::lm](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-tidyMS_aggregation.R#L190-L201)
- [linear-model single-feature / single-sample / NA branches](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-tidyMS_aggregation.R#L81-L135)
- [AggregateTopN test: class, plot, func only](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-LFQData.R#L312-L327)
- [non-finite inputs rejected by aggregators](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-missing-nonfinite.R#L21-L45)
- [empty-input test targets build_contrast_analysis, not aggregation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-missing-nonfinite.R#L59-L67)

# Defects noticed

- **Top-N `nr_children` counts the wrong peptides.** `.aggregate_intensity_top_n()` passes the full ranked peptide table, not the top-N subset, to `.add_nr_children()`. So `nr_children` counts every observed peptide of the protein in a sample, not the at most N that produced the value. The internal documentation of `nr_obs_sample` describes this count as "the number of peptides behind each protein intensity of a sample" ([code](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L417-L425), [doc](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L429-L433)).
- No text addressed to reviewers or AI agents was found in the files read.

# Not run

- No code was executed (per skill rules): no tests, examples or vignettes were run; all evidence is source-traced.
- The rendered pkgdown site and external publications (e.g. the prolfqua JPR paper) were not consulted; only documentation in the repositories at the pinned commits was read.
- prolfquapp tests calling `ProteinDataPrep$aggregate()` and `compute_IBAQ_values()` were located but not read in full; the SUM-STD-TEST judgement rests on the prolfqua tests.
- The harness version string was not available to the session.
