---
title: "normalyzerde — UI: AI-assisted part review"
author: "Accountable person unspecified (AI-assisted, Codex version unspecified / GPT-6 model ID unspecified)"
date: 2026-12-08
qpda:
  schema: 1
  kind: review
  tool: normalyzerde
  part: ui
  components:
    - name: NormalyzerDE
      repository: https://github.com/ComputationalProteomics/NormalyzerDE
      version: 172959e0bd190b656dd78f94e7cf3799df61f06d
      commit: 172959e0bd190b656dd78f94e7cf3799df61f06d
  harness: "Codex (version unspecified)"
  model: "GPT-6 (model ID unspecified)"
  skill: qpda-review
  verdicts:
    - criterion: UI-REP-EXPORT
      verdict: "not claimed"
      reason: "The pinned component provides scripted entry points, but an interface settings export could not be assessed from its source. See 1."
  features:
    - label: graphical configuration
      status: "not found"
    - label: web application
      status: "unclear"
      implementation: "Hosted NormalyzerDE server linked from the README"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L13-L21"
      note: "The README identifies an online service. No web application implementation was found in the supplied checkout."
    - label: interactive result exploration
      status: "not found"
  new_features: []
  defects: []
  not_run:
    - "Hosted service availability, graphical controls, interactive result exploration, and export or replay of web-selected settings were not checked because the hosted UI implementation is outside the supplied checkout and the review is source-only."
    - "Package workflows, report generation, and tests were not executed under the source-only review method."
    - "The accountable person, harness version, model ID, and skill revision were not supplied or independently verified."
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

# Skill

qpda-review, from local plugin at an unspecified revision.

# Method

- Components cloned: NormalyzerDE at `172959e0bd190b656dd78f94e7cf3799df61f06d`.
- Commands run, verbatim, with their exit status:
  - `cat .agents/skills/qpda-review/SKILL.md` (0)
  - `git init -q src/NormalyzerDE` (0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (0)
  - `rg -A75 '^  - id: ui|^  ui:|^- id: ui' .agents/skills/qpda-review/references/partlist.yaml` (0)
  - `git -C src/NormalyzerDE fetch -q --depth 1 https://github.com/ComputationalProteomics/NormalyzerDE 172959e0bd190b656dd78f94e7cf3799df61f06d` (0)
  - `git -C src/NormalyzerDE checkout -q --detach FETCH_HEAD` (0)
  - `git -C src/NormalyzerDE rev-parse HEAD` (0)
  - `rg --files --hidden -g '!.git' src/NormalyzerDE` (0)
  - `rg -in --max-columns 220 'shiny|web server|web application|graphical|interactive|gui\b|plotly|rstudio|glyt|explor' src/NormalyzerDE` (0)
  - `nl -ba src/NormalyzerDE/README.md` (0)
  - `rg -n '^#{1,5} |normalyzer\(|normalyzerDE\(|generateStatsReport\(' src/NormalyzerDE/vignettes/vignette.Rmd` (0)
  - `nl -ba src/NormalyzerDE/R/NormalyzerDE.R` (0)
  - `nl -ba src/NormalyzerDE/DESCRIPTION` (0)
  - `rg -n 'pdf\(|normalyzer\(|normalyzerDE\(|generateStatsReport\(|expect_' src/NormalyzerDE/R/NormalyzerStatistics.R src/NormalyzerDE/R/generatePlots.R src/NormalyzerDE/tests` (0)
  - `git -C src/NormalyzerDE status --short` (0)
  - `rg -n 'export\(' src/NormalyzerDE/NAMESPACE` (0)
  - `rg -n 'pdf\(|png\(|dev.off|generateStatsReport|setupPlotting' src/NormalyzerDE/R/generatePlots.R src/NormalyzerDE/R/calculateStatistics.R` (0)
  - `rg -in 'server|browser|web |web-|interactive|click|dropdown|javascript|renderPlot|readline|menu\(' src/NormalyzerDE/README.md src/NormalyzerDE/vignettes src/NormalyzerDE/man src/NormalyzerDE/R src/NormalyzerDE/tests` (0)
  - `rg -n 'test_that\(' src/NormalyzerDE/tests` (0)
  - `ls -a` (0)
  - `ruby -ryaml -e 'd = YAML.safe_load(File.read("report.md").split(/^---\s*$\n/)[1], permitted_classes: [Date]); q = d.fetch("qpda"); abort unless q.fetch("features").map { |f| f.fetch("label") } == ["graphical configuration", "web application", "interactive result exploration"] && q.fetch("verdicts").map { |v| v.values_at("criterion", "verdict") } == [["UI-REP-EXPORT", "not claimed"]]; puts "YAML and required rows verified"'` (1, Ruby needed an explicit Date import)
  - `ruby -rdate -ryaml -e 'd = YAML.safe_load(File.read("report.md").split(/^---\s*$\n/)[1], permitted_classes: [Date]); q = d.fetch("qpda"); abort unless q.fetch("features").map { |f| f.fetch("label") } == ["graphical configuration", "web application", "interactive result exploration"] && q.fetch("verdicts").map { |v| v.values_at("criterion", "verdict") } == [["UI-REP-EXPORT", "not claimed"]]; puts "YAML and required rows verified"'` (0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

The NormalyzerDE README advertises a hosted server, and the pinned package exposes R workflows that generate static reports. The review found no graphical configuration or interactive result exploration in the checkout. The verdict records no claim for exporting and replaying UI settings in the supplied component.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| UI-REP-EXPORT | not claimed | The pinned component provides scripted entry points, but an interface settings export could not be assessed from its source. See 1. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| graphical configuration | not found | |
| web application | unclear | [The README advertises a hosted NormalyzerDE server](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L13-L21). No web application implementation was found in the supplied checkout. |
| interactive result exploration | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| none | |

# Details

## 1. UI-REP-EXPORT: Record and rerun interface settings

The README identifies a hosted service and gives command-line examples that invoke `normalyzer()` and `normalyzerDE()` with explicit R arguments. These examples demonstrate the scripted entry points. The pinned documentation does not describe exporting the arguments from the hosted interface or recovering them from its results.

The source and export list expose analysis functions and report generation. The differential expression entry point writes an annotated TSV and calls the report generator. The plot code opens file devices for PDF and PNG output. Searches of the package sources, help, vignette, and tests found no web interface or settings export to trace. The verdict applies to the pinned component. The hosted service's settings capture and replay remain unverified.

- [Hosted server listing](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L13-L21)
- [Scripted entry point examples](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L63-L70)
- [Package exports](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/NAMESPACE#L3-L30)
- [Normalization function arguments](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L86-L113)
- [Differential expression result and report writes](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L306-L320)
- [PNG and PDF report devices](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/generatePlots.R#L172-L203)

# Defects noticed

- none

# Not run

- Hosted service availability, graphical controls, interactive result exploration, and export or replay of web-selected settings were not checked because the hosted UI implementation is outside the supplied checkout and the review is source-only.
- Package workflows, report generation, and tests were not executed under the source-only review method.
- The accountable person, harness version, model ID, and skill revision were not supplied or independently verified.
