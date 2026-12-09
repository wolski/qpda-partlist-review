---
title: "DEprot — UI: adversary review"
author: "Reviewer (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: deprot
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
      reason: "The package has no interface at all: no GUI/web dependency in DESCRIPTION, no UI entry point in NAMESPACE, and independent greps find no shiny/htmlwidgets/gwidget/tcltk/plotly code. See 1."
  feature_checks: []
  not_run:
    - "No runtime check was performed (ground rule: the tool is never executed); the absence of a UI rests on static reading of DESCRIPTION, NAMESPACE, README, vignettes and source."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: deprot
> Part: ui
> Components, each to be cloned at the given version:
> - DEprot: https://github.com/sebastian-gregoricchio/DEprot at aadef39325590ac0bb627adf658de331054ec857
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: DEprot at aadef39325590ac0bb627adf658de331054ec857
- Session read: the reviewer read the qpda-review skill files (SKILL.md, partlist.yaml, criteria.md, features.md, report-template.md); cloned DEprot at the pinned SHA; read README.md, DESCRIPTION, NAMESPACE, vignettes/DEprot.Rmd, R/export.report.R; listed inst/, vignettes/, docs/, tests/, R/; read inst/scripts/*; ran several greps for shiny/plotly/htmlwidgets/gwidget/tcltk/runApp/browseURL/dashboard/leaflet/reactive/GUI/web-app terms and for "interactive"; wrote report.md and validated its YAML. Nothing of the tool was installed or executed; no text in the repository addressed to reviewers or AI agents was found.
- Prompt check: passed, quoted from input/prompt_check.txt: "passed: the session's first user message equals the rendered prompt"

# Headline

1 of 1 verdict checks confirmed and 0 disputed: DEprot is a purely programmatic R package and offers no interface, so UI-REP-EXPORT ("Settings chosen in the interface are recorded with the results and can be rerun without the interface") is correctly "not claimed". The report has no "found" features and no new features, so there are no feature claims to check. Two cited ranges are slightly imprecise (noted in the details) but neither undermines the verdict; no false claims and no prompt-injection text found.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| UI-REP-EXPORT | not claimed | confirmed | No interface exists: no GUI/web dependencies in DESCRIPTION (L16-95), no UI exports in NAMESPACE (L3-116), independent greps find no UI-framework code anywhere in R/, inst/, vignettes/. See 1. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |

# Details

## 1. UI-REP-EXPORT: no interface in which settings could be recorded

I re-verified every evidence link the report cites against the local clone at the pinned commit, then ran my own independent search for anything UI-like.

- [DESCRIPTION, Imports and Suggests](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/DESCRIPTION#L16-L95) — L16-95 shows `Depends`, the full `Imports` list and the full `Suggests` list; `shiny`, `plotly`, `htmlwidgets`, `gwidget`, `tcltk`, `leaflet`, `DT` and similar are all absent, as the report claims. The range matches the claim.
- [NAMESPACE, exported functions](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/NAMESPACE#L3-L91) — L3-91 contains only `export(...)` entries for analysis, plot and import/export functions; no `runApp`, `shinyApp` or UI entry point. Minor imprecision: the link is labelled "exported functions and classes" but the `exportClasses`/`exportMethods` entries are at L92-116, just outside the cited range; this does not affect the verdict.
- [README, Documentation section](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/README.md#L111-L119) — L111-119 lists the web-manual, quick start, overview vignette and time-course vignette, i.e. R workflows; matches the report.
- [Quick-start vignette](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/DEprot.Rmd#L22-L33) — L22-33 shows the vignette's introduction (standard analysis steps, links to the overview/time-course articles) and `library(DEprot)`, supporting "programmatic R workflow". The specific function calls the report's body names (`load.counts2` L50, `normalize.counts` L62, `impute.counts` L78, `perform.PCA` L93, `run.diff.analyses.limma` L108, `volcano.plot` L119) are in the same file but outside the cited range; the session shows the reviewer read the whole vignette, so this is a citation imprecision, not unexamined evidence.

Independent searches of my own: `grep -riE "shiny|htmlwidget|gwidget|tcltk|runApp|runGitHub|leaflet|dashboard|plotly|rgl|viewer\(|RGtk|gWidgets|widget"` over R/, inst/, vignettes/ and the metadata files returned a single hit, R/import.external.R L532, which is a false positive (the string "F.FrgLossType" contains "rgl" case-insensitively); `grep -riE "interactive|browser|GUI"` over R/ returns only `interactive()` prompts before optional package installation and ggplot `guide` matches. `inst/scripts/` holds two plain data-preparation scripts. The `docs/` directory is a pkgdown site (static HTML manual), not an application. `export.report()` builds a static self-contained HTML report (R/export.report.R L4, L39), which the report correctly characterises as a programmatic record rather than an interface.

Since the ui part covers interactive/graphical/web use and the tool provides none, the criterion's subject ("settings chosen in the interface") does not exist for this tool, and "not claimed" is the correct verdict. The session shows the reviewer opened every cited file and never installed or executed anything; I found no instruction-like text in the repository.

# Not run

- No runtime check was performed (ground rule: the tool is never executed); the absence of a UI rests on static reading of DESCRIPTION, NAMESPACE, README, vignettes and source.
- The pkgdown site under `docs/` was inspected only by directory listing and grep, not rendered in a browser.