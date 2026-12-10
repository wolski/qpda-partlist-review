---
title: "proteinbatcher — UI: adversary review"
author: "Wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteinbatcher
  part: ui
  reviewed_report:
    harness: codex-cli 0.174.0
    model: GPT-6
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: UI-REP-EXPORT
      outcome: "confirmed"
      reason: "The package has no graphical, web or browser interface and nothing that records interface settings; settings are only R function arguments. See 1."
  feature_checks: []
  not_run:
    - "Runtime behaviour (plot rendering, browser or graphical sessions) was not checked; this was a source-only inspection of the pinned commit, per the skill's no-execution rule."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: proteinbatcher
> Part: ui
> Components, each to be cloned at the given version:
> - ProteinBatcher: https://github.com/bioc/ProteinBatcher at ffbf19397bf870f036fd6920889c236a320c6e35
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: ProteinBatcher at `ffbf19397bf870f036fd6920889c236a320c6e35`
- Session read: the session (Codex JSONL) shows the reviewer ran, all read-only: the qpda-review skill and template files, a shallow git clone/checkout at the pinned SHA, `rg --files`, two `rg` sweeps for UI/interactivity keywords (shiny, plotly, htmlwidget, ggiraph, runapp, gui, manipulate, web app, interactive, graphical, browser), `nl -ba` on NAMESPACE, DESCRIPTION, README.md and man/ProteinBatcher-package.Rd, `rg` sweeps over the vignette, tests and Step4/5/6/R sources for plot/export/settings/return/pdf code, a `git status --porcelain`, `codex --version`, and a ruby YAML validation of its own report. Every file cited in the report was opened by the session. Nothing was installed and no tool code was executed. No prompt-injection text was found in the repository or the session outputs.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

The single verdict (UI-REP-EXPORT "not claimed") is confirmed: at the pinned commit ProteinBatcher offers no graphical, web or browser interface and no mechanism to record or replay interface settings, so the criterion has nothing to act on. The report contains no "found" features and no new features, so there are no feature claims to check. The report's defect note about the "interactive visualization" title claim is consistent with the code, which only returns ggplot objects and writes PDFs.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| UI-REP-EXPORT | not claimed | confirmed | No interface of any kind exists at the pinned commit; settings are only R function arguments and nothing records them. See 1. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| (none) | — | The report has no "found" features and no new features; its two "not found" and one "unclear" entries are not checked per the skill. |

# Details

## 1. UI-REP-EXPORT: no interface, so nothing to record or replay

The criterion requires settings chosen in an interface to be recorded with the results and rerunnable without the interface. I verified the tool offers no interface at that layer in this part: `rg -ni 'shiny|plotly|htmlwidget|ggiraph|runApp|manipulate\(|ggvis|dashboard|browser'` over the whole clone returns nothing, the only imports are ggplot2/ggrepel/grDevices/grid for static plotting (NAMESPACE L22-L45), and `inst/` holds only `extdata` — no Shiny app, addin or HTML assets. The documented entry point `run_proteomics_pipeline()` takes formula, contrasts, imputation options and plot flags as R arguments (README L26-L31; Vignette.Rmd L243-L257) and returns a plain list of `se_raw`, `se_filt`, `removed`, `se_imp`, `effects` (Step6_Wrapper_Workflow.R L364-L370). Searches for `match.call`, `sys.call` and any "settings"/"replay"/"rerun" recording turn up nothing: settings are never captured anywhere. The plotting paths are consistent with the report: `.pv_plot_volcano()` builds and returns a ggplot object (Volcano_helpers.R L54-L99), `plot_volcano_customized()` returns it when `plot = TRUE` (Step4_Volcano.R L112-L116, `@return` at L43-L46), `plot_deregulogram()` opens `grDevices::pdf()` per contrast and invisibly returns NULL (Step5_Deregulogram.R L159-L166, `@return` at L67-L68), and the tests assert exactly these outcomes (`expect_s3_class(p, "ggplot")` at test-plot_volcano_customized.R L51; `expect_true(file.exists(pdf_file))` and `expect_null(res)` at test-plot_deregulogram.R L69-L70; PDF file checks at test-pipeline_plots.R L68-L74). Every cited line range shows the code the report claims. With no interface, "not claimed" is the correct verdict for this criterion.

- [README: pipeline entry point](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/README.md#L24-L39)
- [NAMESPACE imports: static plotting only](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/NAMESPACE#L22-L45)
- [Vignette: settings as R arguments](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L238-L257)
- [Wrapper return value](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L364-L370)
- [Volcano plot construction](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Volcano_helpers.R#L54-L99)
- [Deregulogram PDF writing and NULL return](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step5_Deregulogram.R#L159-L166)
- [Pipeline PDF assertions](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-pipeline_plots.R#L68-L74)

# Not run

- Runtime behaviour (plot rendering, browser or graphical sessions) was not checked; this was a source-only inspection of the pinned commit, per the skill's no-execution rule.