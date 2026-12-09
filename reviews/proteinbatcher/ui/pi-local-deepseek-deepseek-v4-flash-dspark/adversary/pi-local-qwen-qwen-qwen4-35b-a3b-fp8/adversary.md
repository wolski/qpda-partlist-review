---
title: "proteinbatcher — ui: adversary review"
author: "Wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteinbatcher
  part: ui
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: UI-REP-EXPORT
      outcome: "confirmed"
      reason: "No interface of any kind exists at the pinned commit; the only configuration path is function arguments, so nothing is claimed for interface settings to record or rerun. See 1."
  feature_checks: []
  not_run:
    - "Nothing was installed or executed; all checks were read-only inspection of the pinned source and the session log, matching the review's own not-run scope."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteinbatcher
> Part: ui
> Components, each to be cloned at the given version:
> - ProteinBatcher: https://github.com/bioc/ProteinBatcher at ffbf19397bf870f036fd6920889c236a320c6e35
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: ProteinBatcher at `ffbf19397bf870f036fd6920889c236a320c6e35` (verified with `git rev-parse HEAD`).
- Session read: the session shows the reviewer cloned the repository at the exact SHA, read `ls` of the repo root and `inst/`, the README, `DESCRIPTION`, `man/ProteinBatcher-package.Rd`, `NAMESPACE`, `vignettes/`, `R/Step4_Volcano.R`, `R/Step5_Deregulogram.R`, `R/Step6_Wrapper_Workflow.R`, `R/Volcano_helpers.R` and the package-level docs, ran two repository-wide greps for UI/web frameworks (only false positives in example data files matched), checked the harness environment variables, and verified the pinned URLs in the final report. No install or execution of the tool appears in the session. Every evidence file cited in the report was opened by the reviewer.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

1 of 1 verdict confirmed, 0 disputed. The report has no found features and no new features, so no feature claims required checking; the three "not found" statuses are consistent with my independent repository-wide search. The report's single defect claim (the title's "interactive visualization" versus static PDF output) is accurate at the pinned commit. No false claims found.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| UI-REP-EXPORT | not claimed | confirmed | No interface exists at the pinned commit; all settings are function arguments to `run_proteomics_pipeline()`, so no interface settings are recorded or rerunnable. See 1. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |

No features with status "found" and no new features were reported, so there is nothing to check. My independent grep for `shiny|plotly|htmlwidget|leaflet|runApp|fluidPage|flexdashboard|reactive|observeEvent|input$|output$|gtk|tcltk|gadget|addin` across the repository found only false-positive matches in example data files, consistent with all three rows being "not found".

# Details

## 1. UI-REP-EXPORT: no interface exists, so "not claimed" stands

I re-verified every cited range at the pinned commit. `NAMESPACE` lines 3–9 export exactly the seven analysis-oriented symbols the report names (`.pp_organize_effects`, `filter_se_missing`, `impute_se`, `plot_deregulogram`, `plot_volcano_customized`, `run_proteomics_pipeline`, `test_limma_customized`) and no UI entry point. `R/Step6_Wrapper_Workflow.R` lines 274–284 are the signature of `run_proteomics_pipeline()`, showing the configuration is entirely argument-based (`percent_missing`, `tests`, `tests_interaction`, `formula`, `reference_condition`, `paired`, `block_effect`, `plots`, ...). `R/Step4_Volcano.R` lines 198–206 show `.pp_export_volcano_tables()` building a `.pdf` path, calling `grDevices::pdf()`, printing the plot and closing the device — static output; the report's claim that `plot_volcano_customized()` returns a ggplot2 object (or a data.frame when `plot = FALSE`, line 114) is also accurate. `R/Step5_Deregulogram.R` lines 159–164 show the deregulogram likewise written to a `.pdf` via `grDevices::pdf()`. My independent search found no Shiny, plotly, htmlwidgets, leaflet, GUI toolkit or web-app code anywhere in the package, and `inst/` contains only example data and static example PDF/PNG plots. Since no interface exists, the criterion "settings chosen in the interface are recorded with the results and can be rerun without the interface" is indeed not claimed, and the reviewer opened every cited file in the session. Verdict confirmed.

The report's defect note is also accurate: `DESCRIPTION` line 2 carries the title "An end-to-end proteomics workflow with condition-aware imputation, flexible statistical modelling and interactive visualization", mirrored at `man/ProteinBatcher-package.Rd` line 7, while the only visualisation code writes static PDF output.

- [NAMESPACE: exports are analysis functions only](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/NAMESPACE#L3-L9)
- [run_proteomics_pipeline(): all settings are function arguments](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L274-L284)
- [volcano export writes a static PDF](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step4_Volcano.R#L198-L206)
- [deregulogram writes a static PDF](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step5_Deregulogram.R#L159-L164)
- [DESCRIPTION: title claims "interactive visualization"](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/DESCRIPTION#L2)

# Not run

- Nothing was installed or executed; all checks were read-only inspection of the pinned source and the session log, matching the review's own not-run scope.