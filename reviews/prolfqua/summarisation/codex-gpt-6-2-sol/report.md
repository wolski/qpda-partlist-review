---
title: "prolfqua — Summarisation: AI-assisted part review"
author: "Codex (AI-assisted, Codex / GPT-6)"
date: 2026-12-08
qpda:
  schema: 1
  kind: "review"
  tool: "prolfqua"
  part: "summarisation"
  components:
    - name: "prolfqua"
      repository: "https://github.com/fgcz/prolfqua"
      version: "2e5aca0ad442a849670ff4ea53c08882c1c2f038"
      commit: "2e5aca0ad442a849670ff4ea53c08882c1c2f038"
    - name: "prolfquapp"
      repository: "https://github.com/prolfqua/prolfquapp"
      version: "ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6"
      commit: "ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6"
  harness: "Codex"
  model: "GPT-6"
  skill: "qpda-review"
  verdicts:
    - criterion: "SUM-STD-DOC"
      verdict: "✗"
      reason: "The help describes the methods and input scales, but method-specific primary references and assumptions are incomplete. See 1."
    - criterion: "SUM-UNB-LABELS"
      verdict: "✗"
      reason: "Top-N uses configured factors in its reduction keys, although peptide ranking pools all samples. See 2."
    - criterion: "SUM-PRV-LINK"
      verdict: "✗"
      reason: "The aggregate retains counts and a method record but omits contributor IDs per protein value. See 3."
    - criterion: "SUM-STD-TEST"
      verdict: "✗"
      reason: "Some methods have numerical checks and the robust fit has a single-feature fixture, but known-value and edge-case coverage is incomplete. See 4."
  features:
    - label: "sum or top-N"
      status: "found"
      implementation: "LFQData$get_aggregator(\"topN\", N, func)$aggregate(), aggregate_data(agg_method = \"topN\"), ProteinDataPrep$aggregate()"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L294-L316"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L255-L274"
    - label: "median polish or Tukey's median polish"
      status: "found"
      implementation: "LFQData$get_aggregator(\"medpolish\")$aggregate(), aggregate_data(agg_method = \"medpolish\"), ProteinDataPrep$aggregate()"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L101-L114"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L120-L135"
    - label: "MaxLFQ"
      status: "not found"
    - label: "robust linear model per protein"
      status: "found"
      implementation: "LFQData$get_aggregator(\"rlm\")$aggregate(), aggregate_data(agg_method = \"rlm\"), ProteinDataPrep$aggregate()"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L169-L196"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L183-L201"
    - label: "peptide-level model without summarisation"
      status: "found"
      implementation: "build_contrast_analysis(method = \"lmer_nested\", \"ropeca_nested\" or \"ropecaV2_nested\")"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsChildToParentFacades.R#L63-L79"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/build_contrast_analysis.Rd#L23-L29"
  new_features:
    - label: "least-squares linear model per protein"
      implementation: "LFQData$get_aggregator(\"lm\")$aggregate()"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L175-L196"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L183-L206"
    - label: "detection-probability-curve protein quantification"
      implementation: "LFQData$get_aggregator(\"limpa\")$aggregate(), ProteinDataPrep$aggregate()"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L435-L469"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L373-L401"
    - label: "intensity-based absolute quantification (iBAQ)"
      implementation: "compute_IBAQ_values()"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/aggregation_IBAQ.R#L57-L76"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/QC_ProteinAbundances_tabset.qmd#L142-L143"
  defects:
    - summary: "The iBAQ vignette describes summing all assigned DIA-NN precursors, while the implementation sums the working response after a top-10,000 rank filter when rolling up child-level input."
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/aggregation_IBAQ.R#L63-L76"
    - summary: "The prolfqua checkout contains agent-directed repository instructions."
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/AGENTS.md#L1-L8"
    - summary: "The prolfquapp checkout contains agent-directed repository instructions."
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/AGENTS.md#L1-L17"
    - summary: "The prolfquapp checkout contains a skill that directs agents to use the DEA CLI."
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/prolfquapp-dea/SKILL.md#L1-L5"
  not_run:
    - "Runtime behaviour, test outcomes, examples, builds and CLI outputs were not checked because the review was source-only."
    - "The internals of base R, MASS and limpa were outside the pinned checkouts. Delegated calls were traced to their package interfaces."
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

qpda-review, from local plugin.

# Method

- Components cloned: prolfqua at `2e5aca0ad442a849670ff4ea53c08882c1c2f038`, prolfquapp at `ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6`.
- Commands run, verbatim, with their exit status:

  - `cat .agents/skills/qpda-review/SKILL.md; ls -a` (exit 0)
  - `git init -q src/prolfqua` (exit 0)
  - `git init -q src/prolfquapp` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -A 75 'id: summarisation' .agents/skills/qpda-review/references/partlist.yaml` (exit 0)
  - `git -C src/prolfqua fetch -q --depth 1 https://github.com/fgcz/prolfqua 2e5aca0ad442a849670ff4ea53c08882c1c2f038` (exit 0)
  - `git -C src/prolfquapp fetch -q --depth 1 https://github.com/prolfqua/prolfquapp ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6` (exit 0)
  - `rg -n 'G1\.0|G1\.3|G5\.4|G5\.8a|G5\.8c' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `head -30 harness.log` (exit 0)
  - `git -C src/prolfqua checkout -q --detach FETCH_HEAD` (exit 0)
  - `git -C src/prolfquapp checkout -q --detach FETCH_HEAD` (exit 0)
  - `sed -n '60,72p;110,119p;484,502p;520,538p' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `git -C src/prolfqua rev-parse HEAD` (exit 0)
  - `git -C src/prolfquapp rev-parse HEAD` (exit 0)
  - `rg -il 'medpolish|maxlfq|top.?n|rlm\(|summariz|summaris' src/prolfqua/R src/prolfqua/man src/prolfqua/tests src/prolfqua/vignettes src/prolfqua/README.md` (exit 0)
  - `rg -il 'medpolish|maxlfq|top.?n|rlm\(|summariz|summaris' src/prolfquapp` (exit 0)
  - `rg -n 'Aggregate|medpolish|maxLFQ|topN|rlm|grouping|robust' src/prolfqua/R/LFQDataAggregator.R src/prolfqua/R/tidyMS_aggregation.R src/prolfqua/R/ContrastsChildToParentFacades.R` (exit 0)
  - `rg -n -i 'aggregation|aggregate|ibaq' src/prolfquapp/R/R6_ProteinDataPrep.R src/prolfquapp/R/aggregation_IBAQ.R src/prolfquapp/R/cmd_helpers.R src/prolfquapp/README.md` (exit 0)
  - `rg -n 'Aggregate|aggregat|medpolish|MaxLFQ' src/prolfqua/tests/testthat/test-tidyMS_aggregation.R src/prolfqua/tests/testthat/test-reference-implementations.R src/prolfqua/vignettes/prolfqua.Rmd` (exit 0)
  - `rg -n -i 'assistant|agent|reviewer|instruction' src/prolfquapp/AGENTS.md src/prolfquapp/prolfquapp-dea/SKILL.md` (exit 0)
  - `nl -ba src/prolfqua/R/tidyMS_aggregation.R` (exit 0)
  - `nl -ba src/prolfqua/R/LFQDataAggregator.R` (exit 0)
  - `nl -ba src/prolfquapp/R/aggregation_IBAQ.R` (exit 0)
  - `rg -n -i 'maxlfq|iq::|quantms|nested|tukey|mosteller' src/prolfqua/NAMESPACE src/prolfqua/README.md src/prolfqua/man src/prolfquapp/R/preprocess_DIANN.R src/prolfquapp/R/R6_AppConfiguration.R` (exit 0)
  - `nl -ba src/prolfquapp/AGENTS.md` (exit 0)
  - `rg --files --hidden src/prolfqua src/prolfquapp -g 'AGENTS.md' -g 'CLAUDE.md' -g 'SKILL.md'` (exit 0)
  - `rg -n '^' src/prolfqua/R/LFQDataAggregator.R` (exit 0)
  - `rg -n 'rank_peptide_by_intensity|maxLFQ|iq::|MaxLFQ' src/prolfqua/R src/prolfquapp/R` (exit 0)
  - `rg -n 'lmer_nested|ContrastsLmer' src/prolfqua/R/ContrastsChildToParentFacades.R src/prolfqua/man/build_contrast_analysis.Rd` (exit 0)
  - `rg -n -i 'single|all.?na|all missing|topN|aggregate|ibaq' src/prolfquapp/tests/testthat/test-ProteinDataPrep.R src/prolfquapp/tests/testthat/test-ibaq-assay.R` (exit 0)
  - `rg -n '^' src/prolfquapp/R/aggregation_IBAQ.R src/prolfquapp/tests/testthat/test-ProteinDataPrep.R` (exit 0)
  - `rg -n '^' src/prolfqua/R/tidyMS_aggregation.R -g '*.R' -m 1` (exit 0)
  - `rg -n 'get_aggregator|factor_keys|data_wide' src/prolfqua/R/LFQData.R` (exit 0)
  - `rg -n 'topN|all.NA|all missing|single peptide|one peptide|dpcQuant|AggregateLimpa' src/prolfqua/tests/testthat` (exit 0)
  - `rg -n 'MaxLFQ|primary|Tukey|Schwanh|Huber|Sticker|limpa' src/prolfqua/vignettes/prolfqua.Rmd src/prolfquapp/README.md src/prolfqua/man/AggregateLimpa.Rd src/prolfquapp/man/compute_IBAQ_values.Rd` (exit 0)
  - `rg -n -m 5 '^.' src/prolfqua/AGENTS.md src/prolfqua/CLAUDE.md src/prolfquapp/CLAUDE.md src/prolfquapp/prolfquapp-dea/SKILL.md` (exit 0)
  - `sed -n '380,428p;528,556p' src/prolfqua/R/tidyMS_aggregation.R` (exit 0)
  - `rg -n '^' src/prolfqua/R/tidyMS_aggregation.R -A 29 -e '^\.aggregate_intensity_top_n' -e '^\.rank_peptide_by_intensity'` (exit 2)
  - `rg -n '^' src/prolfqua/R/LFQData.R -A 16 -e '^    get_aggregator'` (exit 2)
  - `rg -n '^' src/prolfqua/R/ContrastsChildToParentFacades.R -A 20 -e '^\.augment_lmer' -e '^ContrastsLmerNestedFacade'` (exit 2)
  - `rg -n '^' src/prolfquapp/R/R6_ProteinDataPrep.R -A 31 -e '^    #'\'' Aggregate peptide'` (exit 2)
  - `rg -n '^' src/prolfqua/tests/testthat/test-missing-nonfinite.R -A 26 -e 'for \(method in'` (exit 2)
  - `rg -n '^' src/prolfqua/tests/testthat/test-ContrastsLimpa.R -A 38 -e 'AggregateLimpa produces' -e 'equal limpa.s own'` (exit 2)
  - `rg -n '^' src/prolfquapp/R/preprocess_DIANN.R -A 12 -e 'pg_quantity_col <-'` (exit 2)
  - `rg -n 'group_by|summari[sz]e' src/prolfquapp/R/preprocess_DIANN.R src/prolfquapp/R/preprocess_FP_PSM.R src/prolfquapp/R/preprocess_APB.R` (exit 0)
  - `rg -n '^(#|[^#]*expect)' src/prolfqua/tests/testthat/test-tidyMS_aggregation.R` (exit 0)
  - `rg -n 'function|annotation' src/prolfqua/R/LFQData.R -A 10 -e 'data_wide = function' -e 'get_aggregator = function'` (exit 2)
  - `rg -n 'limpa|Cox|Tukey|Schwanh|Huber' src/prolfqua/vignettes/references.bib src/prolfqua/inst/REFERENCES.bib src/prolfquapp/vignettes/bibliography.bib` (exit 2)
  - `rg -n 'aggregation' src/prolfquapp/man/make_DEA_config_R6.Rd` (exit 0)
  - `rg -n 'nested' src/prolfquapp/R/cmd_helpers.R -A 14 -m 2` (exit 0)
  - `git -C src/prolfqua status --short` (exit 0)
  - `git -C src/prolfquapp status --short` (exit 0)
  - `rg -n '^(    #'\''|    get_aggregator)' src/prolfqua/R/LFQData.R -B 6 -m 1 -e '    get_aggregator = '` (exit 2)
  - `rg -n 'Tukey|Schwanh|Huber1964|Fang202|^.*limpa' src/prolfqua/vignettes -g '*.bib'` (exit 1)
  - `rg -n 'aggregation =|match.arg\(aggregation|dpc' src/prolfquapp/R/R6_AppConfiguration.R` (exit 0)
  - `rg -n '^' src/prolfqua/tests/testthat/test-tidyMS_aggregation.R -m 115` (exit 0)
  - `rg -n 'complete_cases_impl <-|assert_model_input <-' src/prolfqua/R` (exit 0)
  - `rg -n 'version' .agents/skills/qpda-review/SKILL.md -m 1` (exit 0)
  - `rg -n -A 22 '^\.assert_model_input <-' src/prolfqua/R/conditions.R` (exit 0)
  - `rg -n -A 25 '^\.complete_cases_impl <-' src/prolfqua/R/tidyMS_data_setup.R` (exit 0)
  - `rg -n -A 22 'pg_quantity_col <-' src/prolfquapp/R/preprocess_DIANN.R` (exit 0)
  - `rg -n -A 17 'fit a nested facade|^\.fit_nested' src/prolfquapp/R/cmd_helpers.R` (exit 1)
  - `rg -n 'Medpolish|Tukey|MaxLFQ|intensity-based absolute|iBAQ' src/prolfqua/README.md src/prolfquapp/vignettes src/prolfqua/vignettes -g '*.qmd' -g '*.Rmd' -g '*.md'` (exit 0)
  - `rg -n -A 13 'dplyr::group_by' src/prolfquapp/R/preprocess_APB.R` (exit 0)
  - `rg -n -A 20 'MaxLFQ Total' src/prolfquapp/R/preprocess_FP_PSM.R` (exit 0)
  - `rg -n -A 32 'keys <-' src/prolfquapp/R/preprocess_APB.R` (exit 0)
  - `rg -n -A 8 'test_that\("an input without rows' src/prolfqua/tests/testthat/test-missing-nonfinite.R` (exit 0)
  - `rg -n 'not.*compar|append|top N|LIMPA|Detection Probability' src/prolfqua/README.md src/prolfqua/vignettes/ModellingMethods.Rmd` (exit 0)
  - `rg -n -A 10 -B 2 '^run.*nested|^\.run.*nested|^# Fit a nested' src/prolfquapp/R/cmd_helpers.R` (exit 0)
  - `rg -n 'export\((compute_IBAQ_values|aggregate_data|ContrastsLmerNestedFacade)\)' src/prolfquapp/NAMESPACE src/prolfqua/NAMESPACE` (exit 0)

  - `rg -n -A 8 -B 1 'peptide-level models' src/prolfqua/man/build_contrast_analysis.Rd -m 1` (exit 0)
  - `rg -n -A 14 'estimate_intensity medpolish equals' src/prolfqua/tests/testthat/test-tidyMS_aggregation.R` (exit 0)
  - `rg -n -A 8 '^  \.add_nr_children\(' src/prolfqua/R/tidyMS_aggregation.R` (exit 0)
  - `rg -n -A 12 'test_that\("the ibaq assay' src/prolfquapp/tests/testthat/test-ibaq-assay.R` (exit 0)
  - `rg -n 'ContrastsROPECA|build_model|ropecaV2_nested' src/prolfqua/R/ContrastsChildToParentFacades.R` (exit 0)
  - `rg -n '^' src/prolfqua/man/build_contrast_analysis.Rd -m 29` (exit 0)
  - `rg -n -A 17 'expected <- ibaq' src/prolfquapp/tests/testthat/test-ibaq-assay.R` (exit 0)
  - `rg -n -A 2 'expect_equal\(got\$medpolish' src/prolfqua/tests/testthat/test-tidyMS_aggregation.R` (exit 0)
  - `rg -n -A 13 '^ContrastsROPECANestedFacade|^ContrastsROPECAV2NestedFacade' src/prolfqua/R/ContrastsChildToParentFacades.R` (exit 0)

- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.
- The harness version was unavailable, and the prompt named no human reviewer. The header uses the harness and model family names available in the session.

# Headline

prolfqua rolls up peptide or precursor intensities using top-N sum or mean, median polish, robust or least-squares regression, and limpa's detection probability curve. prolfquapp exposes several of these roll-ups and computes iBAQ. The review found gaps in method documentation, label independence for top-N, traceability of individual contributors, and numerical and edge-case test coverage.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| SUM-STD-DOC | ✗ | The help describes the methods and input scales, but method-specific primary references and assumptions are incomplete. See 1. |
| SUM-UNB-LABELS | ✗ | Top-N uses configured factors in its reduction keys, although peptide ranking pools all samples. See 2. |
| SUM-PRV-LINK | ✗ | The aggregate retains counts and a method record but omits contributor IDs per protein value. See 3. |
| SUM-STD-TEST | ✗ | Some methods have numerical checks and the robust fit has a single-feature fixture, but known-value and edge-case coverage is incomplete. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| sum or top-N | found | [LFQData$get_aggregator("topN", N, func)$aggregate(), aggregate_data(agg_method = "topN"), ProteinDataPrep$aggregate()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L294-L316), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L255-L274) |
| median polish or Tukey's median polish | found | [LFQData$get_aggregator("medpolish")$aggregate(), aggregate_data(agg_method = "medpolish"), ProteinDataPrep$aggregate()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L101-L114), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L120-L135) |
| MaxLFQ | not found |  |
| robust linear model per protein | found | [LFQData$get_aggregator("rlm")$aggregate(), aggregate_data(agg_method = "rlm"), ProteinDataPrep$aggregate()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L169-L196), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L183-L201) |
| peptide-level model without summarisation | found | [build_contrast_analysis(method = "lmer_nested", "ropeca_nested" or "ropecaV2_nested")](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsChildToParentFacades.R#L63-L79), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/build_contrast_analysis.Rd#L23-L29) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| least-squares linear model per protein | [LFQData$get_aggregator("lm")$aggregate()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L175-L196) |
| detection-probability-curve protein quantification | [LFQData$get_aggregator("limpa")$aggregate(), ProteinDataPrep$aggregate()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L435-L469) |
| intensity-based absolute quantification (iBAQ) | [compute_IBAQ_values()](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/aggregation_IBAQ.R#L57-L76) |

The MaxLFQ row concerns calculation of protein quantities. The import code reads upstream values in FragPipe and DIA-NN outputs. [FragPipe intensity import](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_FP_PSM.R#L87-L107), [DIA-NN protein quantity selection](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L148-L165).

The nested mixed model uses child-level measurements for inference and derives random intercepts for the deepest child and sample when the supplied formula has no random effects. The ROPECA variants fit linear models at the child hierarchy. The app also makes a protein roll-up for the report. [ROPECA fit](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsChildToParentFacades.R#L113-L120), [ROPECA V2 fit](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsChildToParentFacades.R#L209-L216). [Mixed-model formula](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsChildToParentFacades.R#L19-L30), [App report preparation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/cmd_helpers.R#L225-L235).

# Details

## 1. SUM-STD-DOC: Method references and assumptions

Median polish and the linear-model methods recommend variance-stabilised inputs. The linear-model help describes additive sample and peptide effects, peptide sum contrasts, and the choice of robust regression or least squares. Top-N documents raw input and sum or mean. The limpa help identifies the detection probability curve, required log-scale input and returned uncertainties. The app's iBAQ vignette explains the peptide-count denominator.

G1.0 calls for a primary published reference, and G1.3 calls for unambiguous statistical terminology. The reviewed method help relies on method names and implementation links such as `stats::medpolish` and `MASS::rlm` for several methods. It does not consistently cite primary literature or spell out assumptions and rules such as how top-N ranks across samples and handles ties.

- [Median polish help](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L120-L135)
- [Linear-model help](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L183-L189)
- [Top-N help and examples](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L255-L274)
- [Top-N ranking and ties](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L540-L550)
- [Limpa help](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L373-L390)
- [Limpa input scale](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L414-L420)
- [iBAQ definition](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/QC_ProteinAbundances_tabset.qmd#L142-L143)

## 2. SUM-UNB-LABELS: Group labels in roll-up

Median polish builds a peptide-by-sample matrix. The robust and least-squares fits use sample and peptide effects, then the shared path reattaches condition metadata after fitting. The limpa call receives the expression matrix and protein identifiers, with sample annotation joined on return. The app's iBAQ path inherits top-N and scales its result using protein annotation.

Top-N ranks by mean intensity over the input samples within each protein. Its final sum or mean explicitly groups by configured factor columns as well as protein, sample and file. With one factor tuple per sample and file, these keys do not split the sample further. The criterion requires summarisation to avoid group labels, and top-N includes them directly in the reduction. The nested peptide model uses design labels in differential inference, outside this roll-up verdict.

- [Median polish matrix](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L101-L114)
- [Linear-model design](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L175-L188)
- [Post-fit annotation join](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L85-L90)
- [Top-N ranking](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L540-L550)
- [Top-N reduction keys](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L389-L409)
- [Limpa quantification inputs](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L435-L461)
- [Limpa output annotation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L343-L356)
- [iBAQ scaling](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/aggregation_IBAQ.R#L63-L76)

## 3. SUM-PRV-LINK: Contributor identifiers

The aggregation helper retains its input for plotting and creates a separate protein-level LFQData with a method record. Median polish and the linear models select parent keys and estimated values after fitting. Top-N reduces the selected rows to protein-level statistics, then adds observed-child counts from the ranked input. Limpa returns an estimate, an observation count and a standard error. The iBAQ computation joins protein-level annotation to the rolled-up table.

The returned values carry protein and sample keys and counts. They lack the peptide or precursor identifiers that specify the inputs to each estimate, including which ranked rows made it into the top-N calculation.

- [Input retained on the aggregator](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L39-L64)
- [Returned LFQData and method record](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L96-L115)
- [Fitted output selection](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L293-L308)
- [Top-N reduction and count input](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L393-L424)
- [Limpa output fields](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L336-L356)
- [iBAQ output construction](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/aggregation_IBAQ.R#L66-L76)

## 4. SUM-STD-TEST: Reference results and edge cases

The aggregation suite asserts equality with `stats::medpolish` and compares the least-squares result to a direct linear fit. Robust-regression fixtures cover the single-feature and single-sample branches for output schema and check retention of samples with missing observations. The limpa tests assert output fields and compare downstream contrast values to a pipeline using limpa directly. The app tests check protein-level output across its configured aggregators and the alignment of its iBAQ assay.

These tests provide some correctness coverage under G5.4 and exercise selected edge cases. The inspected tests did not establish known numerical roll-up results for every method, including top-N, or systematic coverage of zero-length and all-missing aggregation inputs under G5.8a and G5.8c. The zero-row and all-NA fixtures for contrast analysis exercise a different entry point.

- [Least-squares and median-polish reference checks](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-tidyMS_aggregation.R#L190-L229)
- [Robust single-feature and partly missing fixtures](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-tidyMS_aggregation.R#L81-L119)
- [Limpa roll-up output checks](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-ContrastsLimpa.R#L33-L60)
- [Limpa downstream numerical reference](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-ContrastsLimpa.R#L254-L283)
- [App aggregation dispatch checks](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-ProteinDataPrep.R#L36-L58)
- [iBAQ assay alignment](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-ibaq-assay.R#L1-L26)
- [Zero-row and all-NA contrast tests](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-missing-nonfinite.R#L59-L99)

# Defects noticed

- The iBAQ vignette describes summing all assigned DIA-NN precursors. For a child-level roll-up the code instead uses the configured response and applies a top-10,000 rank filter before summing. [Vignette](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/QC_ProteinAbundances_tabset.qmd#L142-L143), [iBAQ implementation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/aggregation_IBAQ.R#L63-L76), [Top-N rank filter](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_aggregation.R#L389-L405).
- The checkouts contain agent-directed instructions. They were treated as repository content and were not followed. [prolfqua AGENTS.md](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/AGENTS.md#L1-L8), [prolfqua CLAUDE.md](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/CLAUDE.md#L1-L1), [prolfquapp AGENTS.md](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/AGENTS.md#L1-L17), [prolfquapp CLAUDE.md](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/CLAUDE.md#L1-L1), [prolfquapp DEA skill](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/prolfquapp-dea/SKILL.md#L1-L5).

# Not run

- Runtime behaviour, test outcomes, examples, builds and CLI outputs were not checked because the review was source-only.
- The internals of base R, MASS and limpa were outside the pinned checkouts. Delegated calls were traced to their package interfaces.
