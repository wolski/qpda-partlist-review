---
title: "prolfqua — Summarisation: adversary review"
author: "QPDA adversary reviewer (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: "2026-12-09"
qpda:
  schema: 1
  kind: adversary
  tool: prolfqua
  part: summarisation
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: SUM-STD-DOC
      outcome: "confirmed"
      reason: "The four aggregation classes and their .Rd pages name the methods and their assumptions but carry no @references and no literature citation. See 1."
    - criterion: SUM-UNB-LABELS
      outcome: "confirmed"
      reason: ".medpolish_estimate and .linear_model_estimate receive response, child-feature and sample columns only; factor columns are joined back afterwards. See 2."
    - criterion: SUM-PRV-LINK
      outcome: "confirmed"
      reason: ".set_result builds a new LFQData from the aggregated rows and adds only an nr_children count; no child identifier reaches the output. See 3."
    - criterion: SUM-STD-TEST
      outcome: "confirmed"
      reason: "Only medpolish and lm are compared with reference fits; no topN or rlm correctness test and no zero-length or all-missing aggregation test exist. See 4."
  feature_checks:
    - label: sum or top-N
      outcome: "confirmed"
      reason: "AggregateTopN ranks children by mean intensity and sums or means the top N. See 5."
    - label: median polish or Tukey's median polish
      outcome: "confirmed"
      reason: "AggregateMedpolish calls stats::medpolish, which is Tukey's median polish. See 5."
    - label: robust linear model per protein
      outcome: "confirmed"
      reason: "AggregateLinearModel with the default strategy \"rlm\" fits MASS::rlm per protein. See 5."
    - label: peptide-level model without summarisation
      outcome: "confirmed"
      reason: "The nested facades model peptide-level input and are registered as methods lmer_nested and ropeca_nested. See 5."
    - label: linear model per protein (least squares)
      outcome: "confirmed"
      reason: "The strategy \"lm\" branch fits stats::lm.fit per protein; no existing row names least squares. See 6."
    - label: probabilistic detection-based quantification (limpa DPC)
      outcome: "confirmed"
      reason: "AggregateLimpa calls limpa::dpcQuant with protein ids and documents the output columns. See 6."
  not_run:
    - "Nothing was executed: no R, no tests, no examples. All checks are source reads at the pinned commits, as required."
    - "The behaviour of the optional 'limpa' package behind AggregateLimpa (dpcQuant, dpcQuantByRow) could not be checked, only its call site."
    - "Whether prolfquapp's Docker/Quarto application exposes further summarisation entry points was not checked beyond R/aggregation_IBAQ.R, R/R6_ProteinDataPrep.R and the tests named in the report."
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

# Method

- Components cloned:
  - prolfqua at `2e5aca0ad442a849670ff4ea53c08882c1c2f038` (`git -C src/prolfqua rev-parse HEAD`)
  - prolfquapp at `ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6` (`git -C src/prolfquapp rev-parse HEAD`)
- Session read: `input/session.jsonl` (pi, 292 lines). The reviewer's tool calls show it read the qpda-review skill and its references, cloned both components at the pinned SHAs, then read or `nl -ba`-inspected `R/LFQDataAggregator.R`, `R/tidyMS_aggregation.R`, `R/LFQDataSummariser.R`, `R/tidyMS_summarize_hierarchy.R`, `R/Record.R`, `R/record_accessors.R`, `R/prolfqua-package.R`, `R/ContrastsChildToParentFacades.R`, `R/ContrastsFacades.R`, `R/ContrastsFacadeBase.R`, `README.md`, `vignettes/prolfqua.Rmd`, `vignettes/ModellingMethods.Rmd`, `vignettes/prolfqua.bib`, `srr/standards-assessment.tsv`, `man/Aggregate*.Rd`, and the test files `test-tidyMS_aggregation.R`, `test-reference-implementations.R`, `test-missing-nonfinite.R`, `test-LFQData.R`, `test-subset-and-masking.R`, `test-conditions.R`, `test-warnings.R`, `test-input-validation.R`, `test-Record.R`, plus `prolfquapp/R/aggregation_IBAQ.R`, `R/R6_ProteinDataPrep.R`, `R/R6_AppConfiguration.R`, `R/preprocess_FP_PSM.R`, `man/ProteinDataPrep.Rd`, `man/DEAnalysePeptideToProtein.Rd`, `man/aggregate_data.Rd` and `tests/testthat/test-ProteinDataPrep.R`. Only `git`, `ls`, `nl`, `cat`, `head`, `sed -n`, `grep`, `find`, `wc`, `env`, `pi --version` and a YAML parse of its own report appear; no R, no test run, no installation. Every evidence link of the report was opened by the reviewer except `man/AggregateLimpa.Rd`, which it listed in a `for f in ...` existence check.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

All four verdicts are confirmed and all six feature entries (four found, two new) are confirmed; I found no false feature claim. I could not refute any verdict: the per-method primary references are genuinely absent, the estimators genuinely ignore factor columns, the aggregated object genuinely drops the child identifiers, and the test suite genuinely has no topN/rlm correctness test or zero-length/all-missing aggregation test. Both components contain AI-agent instruction files (`AGENTS.md`, `CLAUDE.md`) with build and test commands for an agent; they are ordinary contributor guidance, contain nothing addressed to a reviewer, and were treated as untrusted data.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| SUM-STD-DOC | ✗ | confirmed | No per-method primary reference exists in the class docs, the `.Rd` pages, the README or the vignette. See 1. |
| SUM-UNB-LABELS | ✓ | confirmed | The two estimators take no factor argument; factor columns are re-attached after the fit. See 2. |
| SUM-PRV-LINK | ✗ | confirmed | The result is a fresh `LFQData` over aggregated rows plus an `nr_children` count; no child id is retained. See 3. |
| SUM-STD-TEST | ✗ | confirmed | Only medpolish and lm are checked against reference fits; topN and rlm have none at the aggregation level. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| sum or top-N | confirmed | `AggregateTopN` exists and does what the label says. See 5. |
| median polish or Tukey's median polish | confirmed | `AggregateMedpolish` wraps `stats::medpolish`. See 5. |
| robust linear model per protein | confirmed | `AggregateLinearModel` with `strategy = "rlm"` (the default) fits `MASS::rlm`. See 5. |
| peptide-level model without summarisation | confirmed | The nested facades take peptide-level input and are registered as `lmer_nested`/`ropeca_nested`. See 5. |
| linear model per protein (least squares) | confirmed | New feature: the `strategy = "lm"` branch; no existing row names least squares. See 6. |
| probabilistic detection-based quantification (limpa DPC) | confirmed | New feature: `AggregateLimpa` over `limpa::dpcQuant`; label is neutral. See 6. |

# Details

## 1. SUM-STD-DOC: no per-method primary reference

The criterion reads "Each method is documented with a primary reference and its assumptions". The assumptions half holds and I confirmed it: the roxygen of `AggregateMedpolish` says it "works best with variance-stabilized (log-transformed) intensities" and warns at run time, `AggregateLinearModel` says the same for both strategies, `AggregateTopN` says it "works with raw (untransformed) intensities" and warns in the opposite direction, and the convergence controls of `stats::medpolish` (`maxiter`, `eps`) and `MASS::rlm` (`maxit`, `acc`) are documented with their meaning.

The reference half fails, and I looked for it in every place it could be. `grep -rn -i "tukey|1977|hoaglin|holland|wolberg|stahel|@references"` over `man/AggregateTopN.Rd`, `man/AggregateMedpolish.Rd`, `man/AggregateLinearModel.Rd`, `man/AggregateLimpa.Rd` and `R/LFQDataAggregator.R` returns nothing. The vignette names "Tukey's median polish" in prose (`vignettes/prolfqua.Rmd:92`) and cites only `@Wolski2023prolfqua` at line 46, which is the package paper. `README.md:266-267` lists "top N, Tukey's median polish, robust regression" with no citation. The package-level `@srrstats {G1.0}` block at `R/prolfqua-package.R:169-171` points at the CITATION and the vignette bibliography, and `srr/standards-assessment.tsv` line 2 itself records the gap: "Per-backend @references would improve traceability". So the ✗ stands; the report's evidence links (LFQDataAggregator.R L120-L166, L183-L237, L255-L326, README L266-L267, prolfqua-package.R L169-L171, standards-assessment.tsv L2) all show what the report says they show.

- [AggregateMedpolish docs, no reference](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L120-L166)
- [G1.0 self-assessment names the gap](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/srr/standards-assessment.tsv#L2)

## 2. SUM-UNB-LABELS: factor columns do not enter the estimate

`.estimate_intensity` computes `feature <- base::setdiff(hkeys, hkeysd)` and passes only `response`, `feature` and `sample_name` to the estimator; `fkeys <- lfqdata$factor_keys()` is read but used only by `.reestablish_condition` (line 304) and never reaches `.medpolish_estimate` or `.linear_model_estimate`. In `.medpolish_estimate` the matrix is built from `match(feature_id, features)` against `match(pdata[[sample_name]], samples)` and no other column is touched. In `.linear_model_estimate` the model frame is `data.frame(sample_id, feature)` and the formula is `~ -1 + samples + feature` with `contr.sum` on `feature`; no group term appears. `.rank_peptide_by_intensity` groups on `hierarchy_keys` only, so the top-N ranking is within protein and ignores labels too. In `.aggregate_intensity_top_n` the `group_by` does include `lfqdata$factor_keys()`, as the report says, but it is combined with `sample_name`, so within a valid configuration (one factor combination per sample) it cannot change a per-sample aggregate; the report states this rather than hiding it. `prolfquapp::aggregate_data()` adds only a log/exp transform around the same aggregators and uses no group column. The ✓ stands.

- [.estimate_intensity passes only response, feature and sample to the estimators](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L254-L309)
- [.medpolish_estimate builds the matrix from feature and sample only](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L101-L114)
- [.reestablish_condition joins the factor columns after the fit](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L85-L91)

## 3. SUM-PRV-LINK: the child identifiers are not kept

`.set_result` takes the aggregated rows, wraps them in `check_aggregatable`-validated `LFQData$new(data, config, prefix, record = self$lfq$get_record())` and records `add_step("aggregate", c(args, prefix = self$prefix))`. The record is the only carrier between input and output, and `Record` stores per-step `call`, `args`, `parents`, `versions`, `time` and a separate `events` table (`event`, `n`, `ids`, `reason`, `failure`, `response`); it holds no measurement rows. The only per-value child information added is `nr_obs_sample`'s count, joined by `.add_nr_children` into a `nr_children_<depth>` column, which is a count, not an identifier. I searched for another route (`hierarchy_id`, `child_id`, `peptide_id`, `precursor`, provenance, checksum): `hierarchy_id` appears only inside `.estimate_plot_data`, which is a plotting helper whose tibble is returned by `plot()` and never stored on the aggregated object, and `provenance()` exposes the events table only. So the ✗ stands. The report's own caveat that the aggregation plot shows feature intensities alongside the aggregate is accurate.

- [.set_result creates a new LFQData from the aggregated rows and records one step](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L98-L115)
- [Record stores steps and events, not measurement rows](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/Record.R#L29-L81)
- [.add_nr_children adds a count only](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L211-L237)

## 4. SUM-STD-TEST: reference checks and edge cases are partial

I tried to refute the ✗ by searching the whole test tree for aggregation-level correctness tests and found none beyond what the report names. Positive: `test-tidyMS_aggregation.R:213-230` compares `.estimate_intensity(..., method = "medpolish")` with `stats::medpolish` on a per-protein wide matrix for three proteins; `:190-201` compares the `lm` strategy with `stats::lm(response ~ -1 + samples + feature, contrasts = list(feature = "contr.sum"))` including the weights; `:81-135` covers the single-feature branch, the single-sample branch and explicit `NA` response rows, and re-runs both branches on the stored `data_checksummarizationrobust87`/`...robust69` datasets.

Negative, all confirmed: `grep -rn "lmrob"` over the test tree returns only self-comparisons (rlm with an unused factor level against rlm without it, `:157-188`) and column-name assertions — no `MASS::rlm` reference fit at the aggregation level; the one `MASS::rlm` comparison in `test-reference-implementations.R:117-133` builds a modelling strategy via `strategy_rlm("abundance ~ group_")`, not an aggregator. For top-N, `grep -rn "topN|AggregateTopN|srm_"` finds `test-LFQData.R:312-327`, which asserts only `expect_s3_class(result, "LFQData")`, that `plot()` returns a `plots` slot, and that an invalid `func` errors; `test-subset-and-masking.R:40-48` compares row counts with and without a data column named `N`; `test-conditions.R:452` expects an informative message; `test-warnings.R:56` expects the transform warning. None asserts an aggregated value. For the edge cases, `test-missing-nonfinite.R:59-67` runs the empty input through `build_contrast_analysis`, and `:87-100` makes one protein all-`NA` on already-aggregated protein-level input and checks the contrasts; `test-missing-nonfinite.R:69-85` does aggregate, but only with a single zero-turned-`NA` value, not with all children missing. `prolfquapp/tests/testthat/test-ProteinDataPrep.R:36-58` loops over every `aggregation` option and asserts only class and `hierarchy_keys()`. The ✗ stands.

- [medpolish against stats::medpolish](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-tidyMS_aggregation.R#L213-L230)
- [AggregateTopN test asserts class and plot slot only](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-LFQData.R#L312-L327)
- [zero-length input is tested at the modelling step](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-missing-nonfinite.R#L59-L67)

## 5. Found features: sum or top-N, median polish, robust lm, peptide-level models

All four implementation ranges the report cites contain the code it names. `R/LFQDataAggregator.R#L280-L326` is the whole `AggregateTopN` class, with `func` matched over `c("sum","mean")`, ranking via `.rank_peptide_by_intensity` and aggregation via `.aggregate_intensity_top_n`, whose output column is `srm_<func>_<N>` — so the label "sum or top-N" is accurate. `#L140-L166` is the whole `AggregateMedpolish` class calling `stats::medpolish` (`na.rm = TRUE`, `maxiter`, `eps`), which is Tukey's median polish, so the label is accurate. `#L209-L237` covers `AggregateLinearModel`'s `strategy` field, its documented `MASS::rlm` controls and its `aggregate()`, whose `rlm` default routes to `MASS::rlm` at `tidyMS_aggregation.R:185`. `#L59-L84` is the whole `ContrastsLmerNestedFacade` class, and `ContrastsFacades.R:853-854` registers `lmer_nested` and `ropeca_nested` as methods with `needs = "nested"`, i.e. peptide-level input, matching `vignettes/ModellingMethods.Rmd:42` ("`nested`: peptide-level input, `lfq_peptide`. The method models the peptides and reports protein-level contrasts"). All four cited `.Rd` pages exist and describe the same behaviour. One label sits awkwardly in this part: "peptide-level model without summarisation" is a modelling capability of `Contrasts*` facades rather than of the aggregators, but it is a row of the summarisation part in `partlist.yaml`, so the review answered the row it was given.

- [AggregateTopN](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L280-L326)
- [AggregateMedpolish](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L140-L166)
- [Nested facade registration for peptide-level input](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacades.R#L853-L854)

## 6. New features: least-squares per protein, limpa DPC

"linear model per protein (least squares)": the `strategy = "lm"` branch is real and reachable — `.arg_match_prolfqua(strategy, c("rlm","lm"), ...)` accepts it, `aggregate()` routes `method = "lm"` to `.estimate_intensity`, which fits `stats::lm.fit` after pivoted-QR rank selection, and `test-tidyMS_aggregation.R:190-201` pins it against `stats::lm`. The label is neutral. It shares the `AggregateLinearModel` class and the `AggregateLinearModel.Rd` page with the existing row "robust linear model per protein", which is the strongest duplicate argument available, but that row's label names only the robust method and no summarisation row names a least-squares fit, so I do not call it a duplicate; the report is right that the two are one documented capability with two strategies, and the row's reason is worth reading that way.

"probabilistic detection-based quantification (limpa DPC)": `AggregateLimpa` at `#L403-L470` requires the optional `limpa` package with `rlang::check_installed`, builds the protein id by uniting the depth-level hierarchy keys, and calls `limpa::dpcQuant` (`dpcQuantByRow` in `impute_only` mode, which is not an aggregation). `AggregateLimpa.Rd` documents the three output columns (`limpa` intensity, posterior SE via `config$opt_se`, precursor count via `config$nr_children`) and names `limpa::dpcQuant` as the method, so the label matches the documentation. No existing summarisation row covers detection-based probabilistic quantification. The label is neutral.

- [AggregateLinearModel with the lm strategy](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L209-L237)
- [AggregateLimpa DPC call](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L403-L470)

# Not run

- Nothing was executed: no R, no `testthat`, no examples, no package installation, per the skill's ground rules. Every check is a read of the pinned source.
- The runtime behaviour of the optional `limpa` package behind `AggregateLimpa` (and therefore whether the DPC result matches the limpa paper) could not be checked; only the call site and its arguments were read.
- `prolfquapp`'s Docker/Quarto application was inspected only through the files listed in Method; no container was built and no Quarto render attempted.
- The `MaxLFQ` entry is recorded as "not found" in the report and is therefore not checked per the skill. For the record, my own `grep -rin maxlfq src/prolfqua/` returns nothing, and the term appears only in prolfquapp's upstream readers (`R/preprocess_FP_PSM.R:86-114`, `R/preprocess_DIANN.R:148`), which is consistent with the report.