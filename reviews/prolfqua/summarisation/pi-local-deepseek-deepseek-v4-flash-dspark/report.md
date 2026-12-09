---
title: "prolfqua — Summarisation: AI-assisted part review"
author: "QPDA reviewer (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: "2026-12-09"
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
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: SUM-STD-DOC
      verdict: "✗"
      reason: "Each summarisation method is documented with its assumptions and its terminology is clarified, but no primary reference from the academic literature is given for median polish, robust regression or top-N. See 1."
    - criterion: SUM-UNB-LABELS
      verdict: "✓"
      reason: "The per-protein estimate is computed from the response, child-feature and sample columns only; group/factor labels are re-attached to the output but do not enter the summarisation. See 2."
    - criterion: SUM-PRV-LINK
      verdict: "✗"
      reason: "Each protein value carries a count of observed children and the aggregation step is recorded, but the identifiers of the precursors/peptides that produced a protein value are not retained in the output. See 3."
    - criterion: SUM-STD-TEST
      verdict: "✗"
      reason: "Medpolish and lm are tested against reference implementations and the single-feature/single-sample branches are covered, but rlm and topN are not correctness-tested at the aggregation level and zero-length/all-missing aggregation is not tested. See 4."
  features:
    - label: sum or top-N
      status: "found"
      implementation: "LFQData$get_aggregator(\"topN\", N = , func = \"sum\"/\"mean\")$aggregate() (AggregateTopN)"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L280-L326"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/AggregateTopN.Rd"
    - label: median polish or Tukey's median polish
      status: "found"
      implementation: "LFQData$get_aggregator(\"medpolish\")$aggregate() (AggregateMedpolish)"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L140-L166"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/AggregateMedpolish.Rd"
    - label: MaxLFQ
      status: "not found"
    - label: robust linear model per protein
      status: "found"
      implementation: "LFQData$get_aggregator(\"rlm\")$aggregate() (AggregateLinearModel with strategy \"rlm\", MASS::rlm)"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L209-L237"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/AggregateLinearModel.Rd"
    - label: peptide-level model without summarisation
      status: "found"
      implementation: "build_contrast_analysis(lfq_peptide, modelstr, contrasts, method = \"lmer_nested\") and the other nested facades"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsChildToParentFacades.R#L59-L84"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModellingMethods.Rmd#L39-L42"
  new_features:
    - label: linear model per protein (least squares)
      implementation: "LFQData$get_aggregator(\"lm\")$aggregate() (AggregateLinearModel with strategy \"lm\", stats::lm.fit)"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L209-L237"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/AggregateLinearModel.Rd"
    - label: probabilistic detection-based quantification (limpa DPC)
      implementation: "LFQData$get_aggregator(\"limpa\")$aggregate() (AggregateLimpa, limpa::dpcQuant)"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L403-L470"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/AggregateLimpa.Rd"
  defects: []
  not_run:
    - "No code was executed. Whether the aggregation produces exactly the documented output was not verified at runtime (source-traced only)."
    - "AggregateLimpa requires the optional 'limpa' package; its run-time behaviour and the limpa DPC reference were not checked."
    - "The prolfquapp integration tests that exercise the full peptide-to-protein workflow were read, not run; runtime behaviour of the Docker/Quarto application was not checked."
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

qpda-review, from a local plugin (`<repository>/skills/qpda-review`). Commit not recorded.

# Method

- Components cloned:
  - prolfqua at `2e5aca0ad442a849670ff4ea53c08882c1c2f038` (`git -C src/prolfqua rev-parse HEAD`)
  - prolfquapp at `ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6` (`git -C src/prolfquapp rev-parse HEAD`)
- Commands run, verbatim, with their exit status:
  - `git init -q src/prolfqua && git -C src/prolfqua fetch -q --depth 1 https://github.com/fgcz/prolfqua 2e5aca0ad442a849670ff4ea53c08882c1c2f038 && git -C src/prolfqua checkout -q --detach FETCH_HEAD && git -C src/prolfqua rev-parse HEAD` — exit 0
  - `git init -q src/prolfquapp && git -C src/prolfquapp fetch -q --depth 1 https://github.com/prolfqua/prolfquapp ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6 && git -C src/prolfquapp checkout -q --detach FETCH_HEAD && git -C src/prolfquapp rev-parse HEAD` — exit 0
  - Read-only inspection only (`ls`, `nl -ba`, `grep`, `cat`, `find`, `wc`, `head`, `sed -n`).
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.
- The cloned repositories contain AI-agent instruction files (`AGENTS.md`, `CLAUDE.md`). They were treated as untrusted material and their instructions were not followed.

# Headline

The summarisation part of prolfqua rolls peptide or precursor intensities up to proteins, and is driven through `LFQData$get_aggregator()` (in prolfqua) and `aggregate_data()` / `ProteinDataPrep$aggregate()` (in prolfquapp). It offers top-N (sum or mean), Tukey's median polish, a robust/least-squares linear model per protein, limpa DPC quantification, and peptide-level models without summarisation; it does not compute MaxLFQ (it only reads MaxLFQ values produced by upstream software). The methods are documented with their assumptions and do not use group labels, but they carry no per-method primary reference, the protein values do not retain the identifiers of the peptides that produced them, and the edge cases of zero-length and all-missing aggregation are not tested.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| SUM-STD-DOC | ✗ | Methods document assumptions and clarify terminology, but give no primary reference for median polish, robust regression or top-N. See 1. |
| SUM-UNB-LABELS | ✓ | Group labels do not enter the per-protein estimate; they are re-attached to the output only. See 2. |
| SUM-PRV-LINK | ✗ | Protein values keep a count of observed children and the step record, but not the peptide identifiers. See 3. |
| SUM-STD-TEST | ✗ | Medpolish and lm are tested against references and single-feature branches are covered, but rlm/topN are not correctness-tested and zero-length/all-missing aggregation is not tested. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| sum or top-N | found | [AggregateTopN](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L280-L326), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/AggregateTopN.Rd) |
| median polish or Tukey's median polish | found | [AggregateMedpolish](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L140-L166), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/AggregateMedpolish.Rd) |
| MaxLFQ | not found | |
| robust linear model per protein | found | [AggregateLinearModel (rlm)](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L209-L237), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/AggregateLinearModel.Rd) |
| peptide-level model without summarisation | found | [ContrastsLmerNestedFacade and the nested facades](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsChildToParentFacades.R#L59-L84), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModellingMethods.Rmd#L39-L42) |

`MaxLFQ` is recorded as **not found**: a search of prolfqua's `R/`, `man/` and `vignettes/` found no function that computes MaxLFQ, and the only occurrences of the term in the two components are in the upstream-software readers of prolfquapp, which import MaxLFQ intensities that FragPipe or DIA-NN already produced ([preprocess_FP_PSM.R](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_FP_PSM.R#L86-L114)) rather than compute them.

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| linear model per protein (least squares) | [AggregateLinearModel (lm)](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L209-L237) |
| probabilistic detection-based quantification (limpa DPC) | [AggregateLimpa](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L403-L470) |

# Details

## 1. SUM-STD-DOC: per-method primary reference is missing

The aggregation methods are documented with their assumptions and their statistical terminology is named. `AggregateMedpolish` and `AggregateLinearModel` say they "work best with variance-stabilized (log-transformed) intensities", `AggregateTopN` says it "works with raw (untransformed) intensities", and the methods are named ("Tukey's median polish", "robust regression (`MASS::rlm`)", "least squares (`stats::lm.fit`)"). The vignette and README describe the same design. What is absent is a primary reference from the published literature for these methods: no citation is given for Tukey's median polish, for robust regression, or for the top-N rule. The package-level references (Wolski et al. 2023, and the vignette bibliography) are not per-method, so they do not satisfy the "each method is documented with a primary reference" part of the criterion.

- [AggregateMedpolish doc: no primary reference](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L120-L166)
- [AggregateLinearModel doc: no primary reference](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L183-L237)
- [AggregateTopN doc: no primary reference](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L255-L326)
- [README lists the aggregation methods but gives no citation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/README.md#L266-L267)
- [Package-level @srrstats G1.0 cites references but acknowledges per-backend references are absent](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/prolfqua-package.R#L169-L171)
- [srr assessment: G1.0 "met", with the note that per-backend references would improve traceability](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/srr/standards-assessment.tsv#L2)

## 2. SUM-UNB-LABELS: group labels do not enter the summarisation

The per-protein estimate is computed from the response, the child-feature identifier and the sample column only. In `.medpolish_estimate` the arguments are the response, the feature and the sample; in `.linear_model_estimate` the model matrix is built from `samples` and `feature` only (with sum contrasts on the feature). Neither takes a factor/group column. The factor columns are re-attached to the output afterwards in `.reestablish_condition`, and in `.aggregate_intensity_top_n` the grouping includes the factor keys, but because each sample maps to a single factor combination that grouping does not change the per-sample aggregate. So no group label enters the computation of a protein value.

- [.medpolish_estimate uses only response, feature, sample](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L101-L116)
- [.linear_model_estimate fits sample and feature effects only](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L130-L197)
- [.reestablish_condition attaches the factor columns after estimation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L85-L91)
- [.aggregate_intensity_top_n groups by factor but per-sample](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L389-L409)

## 3. SUM-PRV-LINK: the protein value does not keep the peptide identifiers

After aggregation the output is a new `LFQData` built from the aggregated rows. Each protein value carries a count of observed children per sample (`nr_children`, added in `.add_nr_children`), and the record records the aggregation step and its arguments (`add_step("aggregate", ...)` in `AggregatorBase$.set_result`). The specific identifiers of the precursors/peptides that produced a protein value are not retained: the peptide-level input is not carried into the aggregated object (a new `LFQData` is created from the reduced rows). The aggregation plot does display the feature intensities alongside the aggregate, but that is a visual artifact, not a data link.

- [.add_nr_children adds only a count of observed children](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L211-L237)
- [.set_result builds a new LFQData from the aggregated rows and records the step](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L98-L115)
- [Record stores steps and events, not the input data](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/Record.R#L31-L81)

## 4. SUM-STD-TEST: correctness is partial and the edge cases are not covered at the aggregation level

Correctness against known results is tested for two of the methods: `estimate_intensity medpolish equals stats::medpolish` and `lm aggregation is the least-squares fit ... with sum contrasts` compares the lm estimates with `stats::lm`. The linear-model aggregation also tests the single-feature and single-sample branches (the "single peptide" case) and the handling of `NA` response rows. What is not covered at the aggregation level: the robust (`rlm`) aggregation is not compared with `MASS::rlm` in the aggregation tests (the `MASS::rlm` comparison in `test-reference-implementations.R` targets the modelling step, not the aggregator), the `topN` aggregation has no correctness test, and there is no test that aggregates a zero-length input or a protein whose peptides are all missing (the zero-length and all-NA tests in `test-missing-nonfinite.R` exercise the modelling step, not the aggregators).

- [medpolish vs stats::medpolish](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-tidyMS_aggregation.R#L213-L230)
- [lm vs stats::lm with sum contrasts](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-tidyMS_aggregation.R#L190-L201)
- [single-feature / single-sample / NA-response branches](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-tidyMS_aggregation.R#L81-L135)
- [rlm correctness is compared with MASS::rlm at the modelling step, not the aggregator](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-reference-implementations.R#L117-L133)
- [zero-length input is tested for modelling, not aggregation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-missing-nonfinite.R#L62-L64)
- [all-NA protein is tested for modelling, not aggregation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-missing-nonfinite.R#L87-L95)

# Defects noticed

No contradiction between the documented design and the code was noticed for the summarisation part. The cloned repositories contain AI-agent instruction files (`AGENTS.md`, `CLAUDE.md`) addressed to an AI agent; they were treated as untrusted material and their instructions were not followed.

# Not run

- No code was executed. Whether the aggregation produces exactly the documented output was not verified at runtime (source-traced only).
- `AggregateLimpa` requires the optional `limpa` package; its run-time behaviour and the limpa DPC reference were not checked.
- The prolfquapp integration tests that exercise the full peptide-to-protein workflow were read, not run; runtime behaviour of the Docker/Quarto application was not checked.
