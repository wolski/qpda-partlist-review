---
title: "prolfqua — Differential expression: AI-assisted part review"
author: "Codex (AI-assisted, codex-cli 0.174.0 / GPT-6)"
date: 2026-12-08
qpda:
  schema: 1
  kind: review
  tool: prolfqua
  part: differential_expression
  components:
    - name: prolfqua
      repository: https://github.com/fgcz/prolfqua
      version: 2e5aca0ad442a849670ff4ea53c08882c1c2f038
      commit: 2e5aca0ad442a849670ff4ea53c08882c1c2f038
    - name: prolfquapp
      repository: https://github.com/prolfqua/prolfquapp
      version: ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
      commit: ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
  harness: codex-cli 0.174.0
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: DEA-STD-SPEC
      verdict: "✓"
      reason: "The formula interface preserves the fitted specification and the documentation describes assumptions and consequences of violations. See 1."
    - criterion: DEA-STD-OUTPUT
      verdict: "✓"
      reason: "The fitted analysis exposes feature-keyed coefficients, intervals and observed sample counts through its accessors. See 2."
    - criterion: DEA-UNB-MULTIPLE
      verdict: "✓"
      reason: "Benjamini–Hochberg adjustment is applied within contrasts, and the documentation describes how model-based imputation changes inference. See 3."
    - criterion: DEA-PRV-INPUT
      verdict: "✓"
      reason: "The fitted object links feature and contrast rows to the fitted model and a retained snapshot of the analysis input. See 4."
    - criterion: DEA-STD-TEST
      verdict: "✓"
      reason: "Tests assert rejection of exact predictor aliasing, deterministic contrast recovery and recovery of simulated fold changes over multiple seeds. See 5."
    - criterion: DEA-UNC-REPORT
      verdict: "✗"
      reason: "Uncertainty is documented and reported, but calibration of every reported interval is unsupported, including the heuristic ROPECA intervals. See 6."
  features:
    - label: "differential-expression testing"
      status: "found"
      implementation: "build_contrast_analysis() → get_contrasts(); prolfqua_dea.sh"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacadeBase.R#L79-L85"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/build_contrast_analysis.R#L3-L23"
    - label: "moderated t-test (limma or equivalent)"
      status: "found"
      implementation: "build_contrast_analysis(method = 'limma'); limma_voom; DEqMS variants"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsLimma.R#L985-L1000"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/build_contrast_analysis.R#L24-L50"
    - label: "linear or mixed-effects models"
      status: "found"
      implementation: "build_contrast_analysis(method = 'lm'); rlm; rfit; lmer_nested"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacades.R#L443-L453"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/build_contrast_analysis.R#L24-L33"
    - label: "peptide-level models"
      status: "found"
      implementation: "build_contrast_analysis(method = 'lmer_nested'); ropeca_nested; ropecaV2_nested"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsChildToParentFacades.R#L73-L79"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/build_contrast_analysis.R#L211-L223"
    - label: "Bayesian models"
      status: "unclear"
      implementation: "prolfqua_dea.sh --model saint"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAnalyse.R#L136-L154"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AppConfiguration.R#L424-L425"
      note: "The app documents optional SAINTexpress interaction scoring and delegates model fitting to prolfquasaint, outside the pinned components. The built-in empirical Bayes moderation is covered by the moderated t-test row."
  new_features:
    - label: "differential detection tests"
      implementation: "build_contrast_analysis(method = 'binomial_nested'); binomial_firth_nested; firth"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsChildToParentFacades.R#L299-L304"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/build_contrast_analysis.R#L27-L36"
    - label: "hurdle test combining intensity and detection"
      implementation: "build_contrast_analysis(method = 'hurdle_nested')"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsHurdle.R#L132-L143"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsHurdle.R#L3-L16"
  defects:
    - summary: "The standards-compliance table still describes exact collinearity coverage as partial for lm and limma, while the test suite asserts classed rejection for every registered built-in method."
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/srr/standards-compliance.md#L244-L247"
    - summary: "The app README directs coding agents to load its bundled workflow instructions. This is instruction-bearing repository content and was treated as review evidence."
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L15-L18"
  not_run:
    - "No package installation, builds, examples, scripts, tests, CLI runs, or export round trips were performed. The review protocol uses source inspection only."
    - "The optional prolfquasaint backend and dependency internals were outside the two pinned clones. SAINTexpress fitting and its uncertainty could only be traced to the app's dispatch."
    - "The harness model identifier beyond GPT-6 and the review skill's source commit were unavailable."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: prolfqua
> Part: differential_expression
> Components, each to be cloned at the given version:
> - prolfqua: https://github.com/fgcz/prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038
> - prolfquapp: https://github.com/prolfqua/prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin.

# Method

- Components cloned: prolfqua at `2e5aca0ad442a849670ff4ea53c08882c1c2f038`, prolfquapp at `ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6`.
- Commands run, verbatim, with their exit status
  - ``cat .agents/skills/qpda-review/SKILL.md; ls -a`` (exit 0)
  - ``git init -q src/prolfqua`` (exit 0)
  - ``git init -q src/prolfquapp`` (exit 0)
  - ``cat .agents/skills/qpda-review/references/report-template.md`` (exit 0)
  - ``rg -n -A 130 'id: differential_expression' .agents/skills/qpda-review/references/partlist.yaml`` (exit 0)
  - ``git -C src/prolfqua fetch -q --depth 1 https://github.com/fgcz/prolfqua 2e5aca0ad442a849670ff4ea53c08882c1c2f038`` (exit 0)
  - ``git -C src/prolfquapp fetch -q --depth 1 https://github.com/prolfqua/prolfquapp ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6`` (exit 0)
  - ``rg -n 'RE1\.0|RE1\.4|RE4\.[2345]|RE7\.[01]|G5\.6' .agents/skills/qpda-review/references/standards`` (exit 0)
  - ``head -20 harness.log`` (exit 0)
  - ``git -C src/prolfqua checkout -q --detach FETCH_HEAD`` (exit 0)
  - ``git -C src/prolfquapp checkout -q --detach FETCH_HEAD`` (exit 0)
  - ``sed -n '70,118p;178,198p;295,313p' .agents/skills/qpda-review/references/standards/regression.md`` (exit 0)
  - ``sed -n '498,516p' .agents/skills/qpda-review/references/standards/general.md`` (exit 0)
  - ``codex --version`` (exit 0)
  - ``git -C src/prolfqua rev-parse HEAD`` (exit 0)
  - ``git -C src/prolfquapp rev-parse HEAD`` (exit 0)
  - ``rg --files src/prolfqua | rg -i 'contrast|model|limma|ttest|vignettes'`` (exit 0)
  - ``rg --files src/prolfquapp | rg -i 'contrast|model|limma|ttest|vignettes|readme'`` (exit 0)
  - ``rg -il 'bayes|brms|stan_glm|msqrob|proDA' src/prolfqua src/prolfquapp -g '*.R' -g '*.Rmd' -g '*.md' -g '*.Rd'`` (exit 0)
  - ``nl -ba src/prolfqua/R/build_contrast_analysis.R`` (exit 0)
  - ``nl -ba src/prolfqua/R/ContrastsLimma.R`` (exit 0)
  - ``rg -n -i 'bayes|peptide|imput|assum|FDR|interval' src/prolfqua/vignettes/ModellingMethods.Rmd src/prolfqua/vignettes/Comparing2Groups.Rmd`` (exit 0)
  - ``rg -n -i 'contrast|saint|fdr' src/prolfquapp/README.md src/prolfquapp/inst/application/CMD_CONTRASTS.R`` (exit 0)
  - ``rg -n 'RE7\.0|RE7\.1|G5\.6|RE1\.4' src/prolfqua/srr`` (exit 0)
  - ``rg -n -i 'saint|build_contrast_analysis|get_contrasts|write.*(csv|xlsx)|provenance' src/prolfquapp/R src/prolfquapp/inst/application -g '*.R'`` (exit 0)
  - ``rg -n 'BH|p.adjust|FDR|confint|nobs|formula' src/prolfqua/R/ContrastsFacadeBase.R src/prolfqua/R/model_accessors.R src/prolfqua/R/ContrastsInterface.R`` (exit 0)
  - ``rg -n -i 'calibrat|coverage|collinear|exact|expect_' src/prolfqua/tests/testthat/test-design-checks.R src/prolfqua/tests/testthat/test-recovery.R src/prolfqua/tests/testthat/test-assumptions.R src/prolfqua/tests/testthat/test-ContrastsLimma.R`` (exit 0)
  - ``rg -n 'BH|Benjamini' src/prolfqua/R src/prolfqua/vignettes`` (exit 0)
  - ``rg -n -i 'interval coverage|nominal coverage|coverage.*(95|interval)|standard error calibration|calibrat' src/prolfqua/tests/testthat -g '*.R' -m 2`` (exit 0)
  - ``rg -n -i 'assumpt|independ|normal' src/prolfqua/man/prolfqua-package.Rd`` (exit 0)
  - ``rg -n 'formula|nobs|confint|settings|no model' src/prolfqua/R/ContrastsFacades.R src/prolfqua/R/ContrastsChildToParentFacades.R`` (exit 0)
  - ``rg -n 'build_contrast_analysis|facade|write|run_dea' src/prolfquapp/inst/application/CMD_DEA_V2.R`` (exit 0)
  - ``rg -n '^|.' src/prolfquapp/R/R6_DEAReportGenerator.R -m 1`` (exit 0)
  - ``rg -n -A 64 'artifact_type = "dea_results"' src/prolfquapp/R/R6_DEAReportGenerator.R`` (exit 0)
  - ``rg -n -A 23 'add_model = function|contrast_results\[\[name\]\]' src/prolfquapp/R/R6_DEAnalyse.R`` (exit 0)
  - ``rg -n -A 15 '^build_contrast_analysis <-' src/prolfqua/R/build_contrast_analysis.R`` (exit 0)
  - ``rg -n -A 12 'eBayes\(|p.adjust' src/prolfqua/R/ContrastsLimma.R`` (exit 0)
  - ``rg -n 'settings|formula|nobs|confint|lfqdata' src/prolfqua/R/ContrastsFacadeBase.R`` (exit 0)
  - ``rg -n -i 'assumpt|FDR|Wald' src/prolfqua/man/prolfqua-package.Rd -C 4`` (exit 0)
  - ``rg -n 'prolfquasaint|saint' src/prolfquapp/DESCRIPTION src/prolfquapp/tests/testthat/test-saint-model.R -m 8`` (exit 0)
  - ``rg -n -C 3 'settings\.|nobs\.|confint\.|formula\.' src/prolfqua/R/ContrastsFacadeMethods.R`` (exit 0)
  - ``rg -n -C 4 'assays =|lfq_data|formula =' src/prolfquapp/R/R6_DEAReportGenerator.R -m 12`` (exit 0)
  - ``rg -n -C 3 'calibrated|expect_' src/prolfqua/tests/testthat/test-null_split.R -m 13`` (exit 0)
  - ``rg -n -i 'saint(express)?|bayes' src/prolfquapp/man/app_config.Rd src/prolfquapp/R/zzz.R src/prolfquapp/R/R6_AppConfiguration.R`` (exit 2)
  - ``rg -n -C 4 'lmFit\(|contrasts.fit\(|fit2 <- limma::eBayes' src/prolfqua/R/ContrastsLimma.R -m 6`` (exit 0)
  - ``rg -n -A 25 'initialize = function\(lfqdata, modelstr, contrasts' src/prolfqua/R/ContrastsChildToParentFacades.R -m 2`` (exit 0)
  - ``rg -n -A 24 'std.error = diff / statistic|hurdle_nested.*combines' src/prolfqua/R/ContrastsChildToParentFacades.R`` (exit 0)
  - ``rg -n -A 84 '^ContrastsHurdle <-' src/prolfqua/R/ContrastsHurdle.R`` (exit 1)
  - ``rg -n -A 26 'p-values of a no-effect' src/prolfqua/tests/testthat/test-null_split.R`` (exit 0)
  - ``rg -n -C 5 'test_that|seeds = 1:2' src/prolfqua/tests/testthat/test-recovery.R -m 4`` (exit 0)
  - ``rg -n -A 12 'confidence intervals|Confidence intervals' src/prolfqua/vignettes/ModellingMethods.Rmd -m 2`` (exit 0)
  - ``rg -n -A 14 'self\$model <- .build_model_strategy\(lfqdata, strat\)' src/prolfqua/R/ContrastsFacades.R -m 4`` (exit 0)
  - ``rg -n -i 'SKILL|version' .agents/skills/qpda-review -g 'SKILL.md' -m 2`` (exit 0)
  - ``rg -n -A 35 '^build_contrast_analysis <-' src/prolfqua/R/build_contrast_analysis.R`` (exit 0)
  - ``rg -n -C 4 'combine|pchisq|p.value' src/prolfqua/R/ContrastsHurdle.R -m 10`` (exit 0)
  - ``rg -n -A 15 'binomial_firth_nested", modelstr|binomial_nested", modelstr' src/prolfqua/R/ContrastsChildToParentFacades.R`` (exit 0)
  - ``rg -n -A 30 '^coef.ContrastsFacadeBase' src/prolfqua/R/ContrastsFacadeMethods.R`` (exit 0)
  - ``rg -n -A 10 'contrast facade method|write_dea_run_outputs' src/prolfquapp/inst/application/CMD_DEA_V2.R`` (exit 0)
  - ``rg -n -A 14 'get_contrasts =|\.setup = function' src/prolfqua/R/ContrastsFacadeBase.R`` (exit 0)
  - ``rg -n -A 17 'test_that\(.*exact|expect_equal\(comparison\$diff_limma' src/prolfqua/tests/testthat/test-ContrastsLimma.R -B 8`` (exit 0)
  - ``rg -n -A 16 'test_that' src/prolfqua/tests/testthat/test-design-checks.R -m 2`` (exit 0)
  - ``rg -n -A 24 'self\$\.lfqdata <-|do.call\(facade_class' src/prolfqua/R/ContrastsFacadeBase.R src/prolfqua/R/build_contrast_analysis.R`` (exit 0)
  - ``rg -n -A 20 'chi.*<-|stats::pchisq' src/prolfqua/R/ContrastsHurdle.R -m 3`` (exit 0)
  - ``rg -n -B 3 -A 18 'expected_diff = .data\$A' src/prolfqua/tests/testthat/test-ContrastsLimma.R`` (exit 0)
  - ``rg -n -A 14 '^adjust_p_values <-' src/prolfqua/R/tidyMS_moderation.R`` (exit 0)
  - ``rg -n -C 3 'estimate_type =|borrowed.*variance|n_observed' src/prolfqua/R/ContrastsFacades.R -m 8`` (exit 0)
  - ``rg -n -C 3 'model =|prolfqua_dea' src/prolfquapp/README.md -m 6`` (exit 0)
  - ``rg -n -C 3 'test_that' src/prolfquapp/tests/testthat/test-CMD_DEA* -m 3`` (exit 0)
  - ``rg -n -A 39 'expected_diff = .data\$A' src/prolfqua/tests/testthat/test-ContrastsLimma.R -B 27 -m 1`` (exit 0)
  - ``rg -n -A 19 'facade_class\$new|do.call' src/prolfqua/R/build_contrast_analysis.R -m 2`` (exit 0)
  - ``rg -n -A 18 'prolfquasaint|Bayesian' src/prolfquapp/tests/testthat/test-saint-model.R -m 2`` (exit 0)
  - ``rg -n -A 10 'fit.*p.value|conf.low' src/prolfqua/R/ContrastsLimma.R -m 5`` (exit 0)
  - ``git -C src/prolfqua status --short`` (exit 0)
  - ``git -C src/prolfquapp status --short`` (exit 0)
  - ``rg -n '^# ' report.md`` (exit 0)
  - ``git -C src/prolfqua grep -n -e '^' -- R/ContrastsFacadeBase.R`` (exit 0)
  - ``git -C src/prolfqua grep -n -e '^' -- R/build_contrast_analysis.R`` (exit 0)
  - ``git -C src/prolfqua grep -n -e '^' -- R/ContrastsLimma.R`` (exit 0)
  - ``git -C src/prolfqua grep -n -e '^' -- R/ContrastsFacades.R`` (exit 0)
  - ``git -C src/prolfqua grep -n -e '^' -- R/ContrastsChildToParentFacades.R`` (exit 0)
  - ``git -C src/prolfquapp grep -n -e '^' -- R/R6_DEAnalyse.R`` (exit 0)
  - ``git -C src/prolfquapp grep -n -e '^' -- R/R6_AppConfiguration.R`` (exit 0)
  - ``git -C src/prolfqua grep -n -e '^' -- R/ContrastsHurdle.R`` (exit 0)
  - ``git -C src/prolfqua grep -n -e '^' -- srr/standards-compliance.md`` (exit 0)
  - ``git -C src/prolfquapp grep -n -e '^' -- README.md`` (exit 0)
  - ``git -C src/prolfqua grep -n -e '^' -- R/ContrastsFacadeMethods.R`` (exit 0)
  - ``git -C src/prolfqua grep -n -e '^' -- man/prolfqua-package.Rd`` (exit 0)
  - ``git -C src/prolfqua grep -n -e '^' -- tests/testthat/test-assumptions.R`` (exit 0)
  - ``git -C src/prolfqua grep -n -e '^' -- vignettes/ModellingMethods.Rmd`` (exit 0)
  - ``git -C src/prolfqua grep -n -e '^' -- R/model_accessors.R`` (exit 0)
  - ``git -C src/prolfquapp grep -n -e '^' -- R/R6_DEAReportGenerator.R`` (exit 0)
  - ``git -C src/prolfqua grep -n -e '^' -- R/tidyMS_moderation.R`` (exit 0)
  - ``git -C src/prolfqua grep -n -e '^' -- tests/testthat/test-design-checks.R`` (exit 0)
  - ``git -C src/prolfqua grep -n -e '^' -- tests/testthat/test-ContrastsLimma.R`` (exit 0)
  - ``git -C src/prolfqua grep -n -e '^' -- tests/testthat/test-recovery.R`` (exit 0)
  - ``git -C src/prolfqua grep -n -e '^' -- tests/testthat/test-null_split.R`` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

prolfqua fits feature-level models and evaluates named contrasts, with moderated, mixed-effects, peptide-level, detection and hurdle analyses. Five criteria are met in the documented design. The uncertainty criterion is unmet because the protein-level ROPECA intervals are heuristic and the reviewed calibration tests address p-values.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| DEA-STD-SPEC | ✓ | The formula interface preserves the fitted specification and the documentation describes assumptions and consequences of violations. See 1. |
| DEA-STD-OUTPUT | ✓ | The fitted analysis exposes feature-keyed coefficients, intervals and observed sample counts through its accessors. See 2. |
| DEA-UNB-MULTIPLE | ✓ | Benjamini–Hochberg adjustment is applied within contrasts, and the documentation describes how model-based imputation changes inference. See 3. |
| DEA-PRV-INPUT | ✓ | The fitted object links feature and contrast rows to the fitted model and a retained snapshot of the analysis input. See 4. |
| DEA-STD-TEST | ✓ | Tests assert rejection of exact predictor aliasing, deterministic contrast recovery and recovery of simulated fold changes over multiple seeds. See 5. |
| DEA-UNC-REPORT | ✗ | Uncertainty is documented and reported, but calibration of every reported interval is unsupported, including the heuristic ROPECA intervals. See 6. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| differential-expression testing | found | [build_contrast_analysis() → get_contrasts(); prolfqua_dea.sh](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacadeBase.R#L79-L85), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/build_contrast_analysis.R#L3-L23) |
| moderated t-test (limma or equivalent) | found | [build_contrast_analysis(method = 'limma'); limma_voom; DEqMS variants](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsLimma.R#L985-L1000), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/build_contrast_analysis.R#L24-L50) |
| linear or mixed-effects models | found | [build_contrast_analysis(method = 'lm'); rlm; rfit; lmer_nested](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacades.R#L443-L453), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/build_contrast_analysis.R#L24-L33) |
| peptide-level models | found | [build_contrast_analysis(method = 'lmer_nested'); ropeca_nested; ropecaV2_nested](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsChildToParentFacades.R#L73-L79), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/build_contrast_analysis.R#L211-L223) |
| Bayesian models | unclear | [prolfqua_dea.sh --model saint](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAnalyse.R#L136-L154), [documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AppConfiguration.R#L424-L425). The app documents optional SAINTexpress interaction scoring and delegates model fitting to prolfquasaint, outside the pinned components. The built-in empirical Bayes moderation is covered by the moderated t-test row. |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| differential detection tests | [build_contrast_analysis(method = 'binomial_nested'); binomial_firth_nested; firth](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsChildToParentFacades.R#L299-L304) |
| hurdle test combining intensity and detection | [build_contrast_analysis(method = 'hurdle_nested')](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsHurdle.R#L132-L143) |

# Details

## 1. DEA-STD-SPEC: Model specification

The builder accepts a right-hand-side formula and named contrast expressions. The facade records the requested specification and `formula()` retrieves the fitted formula. Combined hurdle results expose the fitted formulas on their component models. The glossary describes the linear mean, independence, variance and normal-error assumptions. Tests assert consequences of outliers and selective loss of low intensities.

- [Builder formula and contrasts](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/build_contrast_analysis.R#L13-L43)
- [Recorded specification](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacadeBase.R#L147-L156)
- [Formula accessor](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacadeMethods.R#L251-L259)
- [Linear-model assumptions](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/prolfqua-package.Rd#L187-L199)
- [Assumption tests](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-assumptions.R#L38-L66)
- [Hurdle component accessors](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModellingMethods.Rmd#L182-L190)
- [App CLI documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L125-L131)
- [App facade dispatch](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAnalyse.R#L136-L154)

## 2. DEA-STD-OUTPUT: Model output

`coef()`, `confint()` and `nobs()` provide the requested information from the fitted analysis. Per-fit counts are keyed by feature, and the matrix implementation counts observed cells by row. ROPECA coefficients are keyed by protein and peptide, and hurdle outputs expose the underlying quantities through their intensity and detection components. In the app, the Excel result list exports the contrast table and separate abundance matrices, while the model accessors are available on the underlying R analysis object.

- [Coefficient accessor](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacadeMethods.R#L205-L210)
- [Interval and observation accessors](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacadeMethods.R#L229-L259)
- [Feature-level observation counts](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/model_accessors.R#L344-L367)
- [Documented output and component access](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModellingMethods.Rmd#L182-L190)
- [App workbook contents](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L83-L106)

## 3. DEA-UNB-MULTIPLE: Multiple testing and imputation

The formula and contrasts supply group labels to the modelling step. The documented BH adjustment groups by contrast and states its test-dependence assumptions. This controls the stated family within each contrast. The limit-of-detection methods document when missing values enter group fits, how covariance is borrowed, and how residual degrees of freedom are assigned. For example, `lm_impute` describes modes where a missing cell in a group with no observations receives full weight, and the posterior mode describes its contributions to estimates and standard errors. The limma contrast output flags refitted proteins.

- [Design and group labels](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/build_contrast_analysis.R#L109-L119)
- [Documented BH scope and assumptions](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/prolfqua-package.Rd#L177-L190)
- [Grouping and BH implementation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_moderation.R#L197-L207)
- [Imputation, weights and degrees of freedom](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/build_contrast_analysis.R#L54-L77)
- [Adjustment and refit flag](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsLimma.R#L1053-L1066)

## 4. DEA-PRV-INPUT: Result provenance

The facade retains an input snapshot and records the method, formula and named contrast expressions. The limma model also retains the fitted matrix, weights, observed mask and sample annotation. Feature and contrast identifiers connect each row to those objects through the analysis facade. The app's structured export aligns contrast rows with its feature keys and stores raw and transformed assays alongside the model name, formula and contrast definitions. Exact refit matrices and model internals are available through the fitted R object. The exported transformed assay represents the input to modelling, including cases where a backend subsequently aggregates or fills values.

- [Facade results and identity](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacadeBase.R#L79-L85)
- [Input and call record](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacadeBase.R#L147-L156)
- [Retained limma model inputs](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsLimma.R#L753-L766)
- [Documented modelling transformations](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/build_contrast_analysis.R#L121-L133)
- [App assays](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L313-L327)
- [App metadata and keyed contrasts](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L345-L388)

## 5. DEA-STD-TEST: Exact and simulated tests

Design tests construct an aliased factor and require a classed error across the built-in methods. The limma-imputation regression test constructs deterministic abundances, interleaves samples, and asserts that estimates agree with directly calculated group mean differences within `1e-8`. The recovery suite applies per-seed tolerances for bias, slope and RMSE and tighter tolerances on the cross-seed mean. Its standard and extended cases use two and fifty seeds respectively.

- [Aliased-design test](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-design-checks.R#L17-L33)
- [Deterministic contrasts](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-ContrastsLimma.R#L156-L191)
- [Recovery tolerances](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-recovery.R#L37-L48)
- [Recovery seeds](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-recovery.R#L61-L71)

## 6. DEA-UNC-REPORT: Uncertainty calibration

The documentation identifies Wald intervals and the moderated standard errors and degrees of freedom used for limma. ROPECA's protein-level standard errors, degrees of freedom and intervals are explicitly heuristic: the standard error is reconstructed from the effect and statistic, and the degrees of freedom are set to the number of contributing peptide results. The null-split tests assert p-value behaviour. The reviewed assertions provide no direct interval-coverage evidence for the heuristic limits.

- [Documented intervals and fitted covariance](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModellingMethods.Rmd#L182-L184)
- [ROPECA heuristic intervals](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsChildToParentFacades.R#L128-L145)
- [Null p-value tests](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-null_split.R#L99-L118)

# Defects noticed

- The standards-compliance table still describes exact collinearity coverage as partial for lm and limma, while the test suite asserts classed rejection for every registered built-in method. [Compliance table](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/srr/standards-compliance.md#L244-L247), [design test](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-design-checks.R#L17-L33).
- The app README directs coding agents to load its bundled workflow instructions. This is instruction-bearing repository content and was treated as review evidence. [App README](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L15-L18).

# Not run

- No package installation, builds, examples, scripts, tests, CLI runs, or export round trips were performed. The review protocol uses source inspection only.
- The optional prolfquasaint backend and dependency internals were outside the two pinned clones. SAINTexpress fitting and its uncertainty could only be traced to the app's dispatch.
- The harness model identifier beyond GPT-6 and the review skill's source commit were unavailable.
