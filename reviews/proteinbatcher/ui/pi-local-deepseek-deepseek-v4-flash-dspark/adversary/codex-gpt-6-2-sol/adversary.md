---
title: "proteinbatcher — UI: adversary review"
author: "Wolski (AI-assisted, Codex CLI 0.174.0 / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteinbatcher
  part: ui
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: Codex CLI 0.174.0
  model: gpt-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: UI-REP-EXPORT
      outcome: "disputed"
      reason: "The cited volcano range shows PDF export and omits the claimed plot return. See 1."
  feature_checks: []
  not_run:
    - "Package installation, tests, examples, vignette rendering and runtime plot checks were omitted under the skill's static-inspection rule."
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

- Components cloned: ProteinBatcher at `ffbf19397bf870f036fd6920889c236a320c6e35`.
- Session read: The following inventory follows the recorded pi tool calls. The report abridges several compound commands, omits the numbered wrapper read, and says test files were read. The session shows filename listings and search hits, including three incidental lines from the filtering test.
  - Opened `<repository>/skills/qpda-review/SKILL.md`.
  - ``ls -la <repository>/skills/qpda-review/``
  - ``ls -la <repository>/skills/qpda-review/references/``
  - Opened `<repository>/skills/qpda-review/references/partlist.md`.
  - Opened `<repository>/skills/qpda-review/references/report-template.md`.
  - ``ls -la <repository>/skills/qpda-review/references/standards/``
  - ``cd <run-dir> && git init -q src/ProteinBatcher && git -C src/ProteinBatcher fetch -q --depth 1 https://github.com/bioc/ProteinBatcher ffbf19397bf870f036fd6920889c236a320c6e35 && git -C src/ProteinBatcher checkout -q --detach FETCH_HEAD && git -C src/ProteinBatcher rev-parse HEAD``
  - ``cd <run-dir> && ls -la src/ProteinBatcher/``
  - Opened `<run-dir>/src/ProteinBatcher/README.md`.
  - Opened `<run-dir>/src/ProteinBatcher/DESCRIPTION`.
  - ``cd <run-dir> && ls -la src/ProteinBatcher/R/ && echo "---INST---" && find src/ProteinBatcher/inst -type f && echo "---VIGNETTES---" && ls -la src/ProteinBatcher/vignettes/ && echo "---TESTS---" && find src/ProteinBatcher/tests -type f && echo "---MAN---" && ls src/ProteinBatcher/man/``
  - Opened `<run-dir>/src/ProteinBatcher/NAMESPACE`.
  - Opened `<run-dir>/src/ProteinBatcher/vignettes/Vignette.Rmd`.
  - Opened `<run-dir>/src/ProteinBatcher/R/Step4_Volcano.R`.
  - Opened `<run-dir>/src/ProteinBatcher/R/Step5_Deregulogram.R`.
  - ``cd <run-dir> && grep -rniE "shiny|interactive|plotly|htmlwidget|widget|browser|webapp|web app|gtk|tcltk|tk$|gwidget|dash|dashboard|html$|\.html|ui|gui|rstudio|addins|gadget|app\b|server\.R|ui\.R|flexdashboard|blo|jsonlite|leaflet" src/ProteinBatcher --include="*.R" --include="*.md" --include="*.Rmd" --include="*.Rd" --include="DESCRIPTION" --include="NAMESPACE" | grep -vi "usepackage\|guid\|quick\|require\|anual\|usual\|build\|unit\b" | head -100``
  - Opened `<run-dir>/src/ProteinBatcher/R/Volcano_helpers.R`.
  - Opened `<run-dir>/src/ProteinBatcher/R/Deregulogram_helpers.R`.
  - Opened `<run-dir>/src/ProteinBatcher/R/Step6_Wrapper_Workflow.R`.
  - Opened `<run-dir>/src/ProteinBatcher/R/ProteinBatcher-package.R`.
  - ``cd <run-dir> && echo "=== search all files for shiny/plotly/htmlwidget/server/ui ===" && grep -rniE "shiny|plotly|htmlwidget|htmlwidgets|leaflet|server\.R|ui\.R|fluidPage|runApp|flexdashboard|DT::|datatable|reactive|observe|input\$|output\$" src/ProteinBatcher 2>/dev/null | head -50 && echo "=== list all file extensions ===" && find src/ProteinBatcher -type f | sed 's/.*\.//' | sort | uniq -c | sort -rn``
  - ``cd <run-dir> && nl -ba src/ProteinBatcher/DESCRIPTION | head -30``
  - ``cd <run-dir> && nl -ba src/ProteinBatcher/man/ProteinBatcher-package.Rd | head -20``
  - ``cd <run-dir> && nl -ba src/ProteinBatcher/R/Step4_Volcano.R | sed -n '220,260p'``
  - ``cd <run-dir> && nl -ba src/ProteinBatcher/R/Step5_Deregulogram.R | sed -n '150,200p'``
  - ``cd <run-dir> && nl -ba src/ProteinBatcher/R/Step4_Volcano.R | tail -40``
  - ``env | grep -i "^PI_" 2>/dev/null; echo "---"; echo "harness/pi version:"; cat <home>/.local/share/fnm/node-versions/v24.11.1/installation/lib/node_modules/@earendil-works/pi-coding-agent/package.json 2>/dev/null | grep '"version"' | head -1``
  - ``date +%Y-%m-%d``
  - ``cd <run-dir> && nl -ba src/ProteinBatcher/NAMESPACE | sed -n '1,15p'``
  - Wrote `<run-dir>/report.md`.
  - `python3 -c` attempted report YAML validation and exited with a missing `yaml` module.
  - ``cd <run-dir> && nl -ba src/ProteinBatcher/R/Step6_Wrapper_Workflow.R | sed -n '268,285p'``
  - ``cd <run-dir> && ruby -ryaml -e "d=YAML.load_file('report.md'); puts 'YAML OK'; puts d['qpda']['tool']; puts d['qpda']['part']; puts d['qpda']['components'][0]['commit']; puts 'verdicts='+d['qpda']['verdicts'].length.to_s; puts 'features='+d['qpda']['features'].length.to_s; puts 'new_features='+d['qpda']['new_features'].length.to_s; puts 'defects='+d['qpda']['defects'].length.to_s; d['qpda']['features'].each{|f| puts '  '+f['label']+' -> '+f['status']}"``
  - Edited `<run-dir>/report.md`.
  - ``cd <run-dir> && grep -oE "https://github.com/bioc/ProteinBatcher/blob/[0-9a-f]{40}/[^#]+#L[0-9]+-L[0-9]+" report.md | sort -u``
  - ``cd <run-dir> && grep -n "L269-L284\|L274-L284" report.md``
  - Edited `<run-dir>/report.md`.
  - ``cd <run-dir> && echo "=== pinned URLs ===" && grep -oE "https://github.com/bioc/ProteinBatcher/blob/[0-9a-f]{40}/[^#]+#L[0-9]+(-L[0-9]+)?" report.md | sort -u && echo "=== verify YAML re-parses ===" && ruby -ryaml -e "d=YAML.load_file('report.md'); puts 'YAML OK'; puts 'commit='+d['qpda']['components'][0]['commit']; puts 'v='+d['qpda']['verdicts'][0]['verdict']"``
  - Opened `<run-dir>/report.md`.
  - ``cd <run-dir> && git -C src/ProteinBatcher status --short && echo "--- repo clean (empty above) ---" && ls -la report.md``
- Prompt check: “passed: the session's first user message equals the rendered prompt”

# Headline

I confirmed 0 verdicts and disputed 1 on citation grounds. The pinned source supports the underlying `not claimed` conclusion, and the report contains zero found or proposed features to check for false claims. The session shows no ProteinBatcher installation or execution.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| UI-REP-EXPORT | not claimed | disputed | The cited volcano range shows PDF export and omits the claimed plot return. See 1. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |

# Details

## 1. UI-REP-EXPORT: The volcano citation omits the plot return

The criterion asks whether settings chosen through a graphical or web interface are recorded with results and can be rerun without the interface. It cites no external standard. The session shows the reviewer opened all four files cited for the verdict and printed all four cited ranges. The namespace lists the package exports, the wrapper range shows the R function signature, and the vignette demonstrates configuring the workflow in an R call. The vignette renders as HTML documentation and embeds bundled example images. I found no graphical configuration or browser analysis entry point in the pinned package.

The cited volcano range shows `.pp_export_volcano_tables()` opening a PDF device, printing the result of `plot_volcano_customized()`, and closing the device. It omits the plot function's return branches, which the reviewer did see earlier in the full file. The function delegates to a ggplot2 helper when plotting and returns a data frame with `plot = FALSE`. The cited deregulogram range also writes PDF, and the pipeline plot test checks for PDF filenames. The report's PDF/PNG wording overstates what the export code writes. The vignette loads the PNGs from bundled example assets. The title's “interactive visualization” wording appears at both cited locations and gives no instructions for choosing, recording, or rerunning UI settings.

- [Exported functions](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/NAMESPACE#L3-L9)
- [Pipeline signature](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L274-L284)
- [Documented R invocation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L240-L256)
- [HTML vignette format](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L1-L9)
- [Bundled PNG included in the vignette](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L357-L363)
- [Volcano PDF export cited by the report](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step4_Volcano.R#L198-L206)
- [Volcano plot and data return branches](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step4_Volcano.R#L112-L116)
- [Deregulogram PDF export](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step5_Deregulogram.R#L159-L164)
- [Pipeline plot test assertions](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-pipeline_plots.R#L68-L74)
- [Package title](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/DESCRIPTION#L2)
- [Package help title](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/ProteinBatcher-package.Rd#L7)

# Not run

- Package installation, tests, examples, vignette rendering and runtime plot checks were omitted under the skill's static-inspection rule.
