---
title: "normalyzerde — UI: adversary review"
author: "witold (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: normalyzerde
  part: ui
  reviewed_report:
    harness: claude-code unknown
    model: claude-opus-5-5
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: UI-REP-EXPORT
      outcome: "confirmed"
      reason: "The clone at the pinned commit has no interface code; the only interface mentioned is the external online server, which is not part of the reviewed component. See 1."
  feature_checks: []
  not_run:
    - "Feature checks: the report contains no features with status \"found\" and no new features, so no feature verification was possible or needed."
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

- Components cloned: NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d
- Session read: the session (Claude Code, 114 JSONL lines) shows exactly the commands the report's Method lists and nothing else of substance: the clone command; skill-file reads (`partlist.yaml`, `report-template.md`, `features.md`); a full `find` of the clone; two failed/successful repository-wide greps for UI keywords (`shiny|web|gui|interactive|server|graphical|browser|plotly[|quantitativeproteomics]`); `nl` on `README.md`, `DESCRIPTION`, `R/NormalyzerStatistics.R` (lines 330–375), `R/generatePlots.R` (lines 270–300); a grep of `vignettes/vignette.Rmd`, `_pkgdown.yml`, `inst/CITATION`, `NEWS`; and `claude --version` (refused). The report does not claim to have run anything the session does not show. Nothing of the tool was installed or executed.
- Prompt check: passed — "passed: the session's first user message equals the rendered prompt"

# Headline

The single verdict (UI-REP-EXPORT: "not claimed") is confirmed: at the pinned commit the repository is an R package with function-call and `Rscript` entry points only, containing no Shiny, GUI or web-application code, and the only interface documented (the online server at quantitativeproteomics.org/normalyzerde) is external to the reviewed component. The report contains no features with status "found" and no new features, so no feature claims could be false. The reviewer worked from source only, opened every piece of cited evidence, and disclosed its one failed grep honestly. No defects noticed by the reviewer.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| UI-REP-EXPORT | not claimed | confirmed | No interface code exists in the component at the pinned commit; the online server is external. See 1. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| (none) | — | The report has no feature with status "found" and no new features; nothing to check. |

# Details

## 1. UI-REP-EXPORT: no interface in the reviewed component

Criterion statement (partlist, UI part, candidate): "Settings chosen in the interface are recorded with the results and can be rerun without the interface." I verified the report's "not claimed" verdict against a fresh clone at 172959e0bd190b656dd78f94e7cf3799df61f06d.

- The full file list contains only `R/`, `man/`, `tests/`, `vignettes/`, `inst/`, `data/`, README, DESCRIPTION, NEWS and CI configuration. There is no `app.R`, no `ui.R`/`server.R`, no `inst/shiny/`, no HTML/JS/CSS assets.
- A repository-wide grep for `shiny|gui|browser|plotly|app.R|httpbeast|cranvas` (excluding `.git`) finds only an unrelated `browser()` comment in a test and ggplot2 `guide` parameters. A grep for `server|interactive|web|graphical` finds only: the README's link to the online server, the `verifyContrasts` docstring ("Mainly meant to verify strings received during server usage", `R/NormalyzerStatistics.R` L341, rendered in `man/verifyContrasts.Rd` L21), and prose about PDF "graphical" reports. None of these is interface code.
- `DESCRIPTION` L16–36 lists Imports (vsn, preprocessCore, limma, MASS, ape, car, ggplot2, methods, utils, stats, SummarizedExperiment, matrixStats, ggforce) and Suggests (knitr, testthat, rmarkdown, roxygen2, hexbin, BiocStyle); no UI framework.
- README L15–21 names the external online server (quantitativeproteomics.org/normalyzerde, normalyzerde.serve.scilifelab.se); README L63–70 documents the `Rscript` command-line entry points, and the "Code organization" section (L92–115) describes only the R function workflow around `normalyzer()` and `normalyzerDE()`.
- The session shows the reviewer opened every cited evidence link (README, DESCRIPTION, NormalyzerStatistics.R, plus generatePlots.R and the vignette/pkgdown grep) before concluding, and honestly recorded one failed grep (zsh glob error, exit 1) that was then superseded by a working repository-wide search.

Since the component offers no interface of any kind, the criterion's subject ("settings chosen in the interface") does not apply here and "not claimed" is the right verdict for this part. The external server, which is where such settings could be chosen, was correctly excluded (not a given component) and the report says so under Not run.

- [README: online server](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L15-L21)
- [README: Rscript entry points](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L63-L70)
- [DESCRIPTION: Imports and Suggests, no UI framework](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/DESCRIPTION#L16-L36)
- [verifyContrasts: server-usage docstring](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L337-L366)

# Not run

- Feature checks: the report contains no feature with status "found" and no new features (its feature rows are "not found" / "unclear"), so there was nothing in scope for feature verification.
- The NormalyzerDE online server code was not reviewed; it is not among the given components, matching the report's own Not run note.