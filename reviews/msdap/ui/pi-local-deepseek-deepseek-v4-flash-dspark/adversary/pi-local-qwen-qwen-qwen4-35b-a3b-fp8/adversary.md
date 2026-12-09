---
title: "msdap — UI: adversary review"
author: "wolski (AI-assisted, pi 1.8.0 / Qwen4-35B-A3B-FP8)"
date: 2026-12-08
qpda:
  schema: 1
  kind: adversary
  tool: msdap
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
      reason: "All cited ranges show the claimed code at the pinned commit: quickstart settings as R arguments, history capture in generate_pdf_report, and the 'R command history'/'R session info' sections of report.Rmd. See 1."
  feature_checks: []
  not_run:
    - "Runtime behaviour of the report was not checked (the tool was never executed); only the design in code, template and documentation was re-verified, as required by the skill."
    - "The report's Defects noticed entry (Unix launcher '=' spacing) was not re-adjudicated; defects are outside the adversary checks and belong in the report's own Defects list."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: msdap
> Part: ui
> Components, each to be cloned at the given version:
> - msdap: https://github.com/ftwkoopmans/msdap at 8af39053b3b0df82601ee63d75eda275b7cedf6a
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: msdap at `8af39053b3b0df82601ee63d75eda275b7cedf6a`
- Session read: the session shows only `git clone`/`fetch` of msdap and read-only inspection (`ls`, `grep`, `nl`, `cat`, `find`, `read`); the reviewer opened README.md, docker/msdap_launcher_unix.sh, docker/msdap_launcher_windows.ps1, doc/docker.md, docker/Dockerfile, R/quickstart.R, R/report_as_rmarkdown.R, R/util_rmarkdown.R, R/util_generic.R, inst/rmd/report.Rmd (lines 655–730), DESCRIPTION, and the skill's own references. No tool code was installed or executed. Every evidence link in the report was opened by the reviewer in the session.
- Prompt check: "passed: the session's first user message equals the rendered prompt" (input/prompt_check.txt)

# Headline

1 of 1 verdicts confirmed (UI-REP-EXPORT ✓), 0 disputed. No found or new features to check (all three feature rows are "not found", which the skill does not check), so 0 false feature claims. The reviewer did not execute the tool, and no injected instructions were found in the repository.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| UI-REP-EXPORT | ✓ | confirmed | Cited code and template at the pinned commit record the R command history (settings) and R session info with the results, and the recorded code is the code to rerun. See 1. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| (none) | — | The report has no "found" features and no new features; "not found" entries are not checked per the skill. |

# Details

## 1. UI-REP-EXPORT: settings recorded with the results and rerunnable

I re-checked each cited range against the local clone at `8af39053b3b0df82601ee63d75eda275b7cedf6a`:

- `R/quickstart.R` L107–L137: `analysis_quickstart()` takes all analysis settings (filter thresholds, `norm_algorithm`, `dea_algorithm`, thresholds, output options) as function arguments, exactly as claimed.
- `R/report_as_rmarkdown.R` L129–L144: `generate_pdf_report()` saves the R command history via `savehistory()` into a `.Rhistory` file and reads it into `history_as_string` for the report, as claimed (including the documented comment about `utils::savehistory()` failing).
- `inst/rmd/report.Rmd` L661–L692: the "R command history" section exists, states it "automatically document[s] the parameters/settings used", prints the captured history, and documents the interactive-"run" vs `source()` constraint — matching the report's note that this is a documented design constraint.
- `inst/rmd/report.Rmd` L697–L700: the "R session info" section exists and records platform and package versions "to facilitate ... reproducibility".
- `README.md` L12–L21: the QC report "includes documentation and information needed to reproduce results".

The chain from settings-in-code → captured history → printed in the report → rerunnable code is present in the design, so the ✓ is supported. The criterion's "interface" here is the generic RStudio session the report describes; the reviewer's reading (settings chosen as R code are recorded and rerunnable) is a faithful application of the criterion to this tool, and the conditional nature of the history capture is itself documented in the template. The reviewer correctly flagged that runtime rendering was not verified, which the skill's scope (design, not execution) permits.

- [`analysis_quickstart()` settings as arguments](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L107-L137)
- [`generate_pdf_report()` history capture](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/report_as_rmarkdown.R#L129-L144)
- [Report "R command history" section](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L661-L692)
- [Report "R session info" section](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L697-L700)
- [README reproducibility claim](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/README.md#L12-L21)

# Not run

- Runtime behaviour was not checked: the tool, its report rendering, the Docker container and RStudio Server were not started, per the skill's prohibition on executing tool code.
- The report's Defects noticed entry (the Unix launcher's `MSDAP_IMAGE_LOCAL = $(...)` spacing) was not re-adjudicated; I confirmed only that the cited lines 47–49 of `docker/msdap_launcher_unix.sh` do contain the quoted code, but adjudicating defects is outside the adversary checks.