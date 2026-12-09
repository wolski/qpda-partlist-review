---
title: "normalyzerde — UI: adversary review"
author: "AI-assisted (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: normalyzerde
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
      reason: "No GUI/web-server code or UI dependency exists in the repository at the pinned commit; all configuration is via R function arguments, so the interface-settings criterion does not apply. See 1."
  feature_checks: []
  not_run:
    - "The external web application at https://quantitativeproteomics.org/normalyzerde is outside the pinned component and was not inspected; as in the report, whether its interface records settings could not be checked."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: normalyzerde
> Part: ui
> Components, each to be cloned at the given version:
> - NormalyzerDE: https://github.com/ComputationalProteomics/NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: NormalyzerDE at `172959e0bd190b656dd78f94e7cf3799df61f06d`
- Session read: the session shows the reviewer read the qpda-review skill files, cloned the repository at the pinned SHA, and then inspected with `cat -n`, `nl -ba`, `grep -rniE` and `find` only: `README.md`, `R/NormalyzerDE.R`, `DESCRIPTION`, `NAMESPACE`, `vignettes/vignette.Rmd`, `NEWS`, `_pkgdown.yml`, all `tests/testthat/*.R`, `man/normalyzer.Rd`, `man/normalyzerDE.Rd`, `R/printMeta.R`, `R/outputUtils.R`, `R/generatePlots.R` (ranges), plus tree-wide greps for Shiny/gadget/plumber/UI-framework terms. No tool code was installed or executed; the only git commands were clone and status. The session matches the report's Method section; nothing in the reviewed files contains instructions addressed to the reviewer.
- Prompt check: passed — "passed: the session's first user message equals the rendered prompt"

# Headline

All 1 verdict in the report is confirmed and there are 0 false feature claims (the report claims no found features and no new features, so there were no feature checks to run). The repository genuinely contains no graphical or web interface code, the report's cited evidence links all check out at the pinned commit, and its one defect notice (the misleading `'summarizedExp'` in the error message) is accurate.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| UI-REP-EXPORT | not claimed | confirmed | Tree-wide search found no Shiny/gadget/plumber code and no UI framework in DESCRIPTION; entry points take all settings as R arguments. See 1. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| (none — the report has no "found" features and no new features) | | |

# Details

## 1. UI-REP-EXPORT: not claimed — no interface in the reviewed component

I cloned the repository at the pinned commit and verified the report's evidence. A tree-wide search for `shiny|runApp|gadget|plumber|httpuv|golem|bslib|htmlwidgets|reactive(` over R, Rmd, md and DESCRIPTION files returns nothing. The two documented entry points, `normalyzer` (R/NormalyzerDE.R L86–L199) and `normalyzerDE` (L268–L321), take every setting as a function argument (`jobName`, `designPath`, `dataPath`, `experimentObj`, `comparisons`, `sigThres`, `writeReportAsPngs`, …), matching their man pages. Outputs are static files: TSV matrices (`writeNormalizedDatasets`, R/outputUtils.R L21–L91) and a PDF/PNG report (`setupPlotting` opens `grDevices::pdf`, R/generatePlots.R L194–L206; `generatePlots` lays out pages, L107–L141). DESCRIPTION Imports/Suggests (L16–L36) contain no UI framework. The README (L15–L21) does point to external online servers, but no implementing code is in the repository, so within the reviewed component the criterion cannot be claimed; the report is honest about the uninspectable external server under Not run. Confirmed.

As a side check, the report's defect notice is accurate: both entry points error with "Either options 'designPath' plus 'dataPath' or 'summarizedExp' need to be provided" (R/NormalyzerDE.R L117–L118, L275–L276) while the argument is named `experimentObj`. This defect correctly sits in the report's Defects noticed list rather than in a verdict.

- [normalyzer entry point](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L86-L199)
- [normalyzerDE entry point](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L268-L321)
- [writeNormalizedDatasets](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/outputUtils.R#L21-L91)
- [setupPlotting](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/generatePlots.R#L194-L206)
- [DESCRIPTION dependencies](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/DESCRIPTION#L16-L36)
- [README external server links](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L15-L21)

# Not run

- The external web application at https://quantitativeproteomics.org/normalyzerde (and its mirror) is outside the pinned component; it was not inspected, so whether its interface records settings could not be checked — consistent with the report's own Not run entry.
- Per the skill, the report's features with status "not found" or "unclear" (graphical configuration, web application, interactive result exploration) were not formally checked, and the report contains no new features, so `feature_checks` is empty.