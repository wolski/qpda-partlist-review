---
title: "ProteinBatcher — Summarisation: adversary review"
author: "Codex (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteinbatcher
  part: summarisation
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: Codex (version unavailable)
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: SUM-STD-DOC
      outcome: "disputed"
      reason: "The cited wrapper range ends before limma testing and output organization. See 1."
    - criterion: SUM-UNB-LABELS
      outcome: "confirmed"
      reason: "The cited reshape combines existing protein-group values by file without condition labels. See 2."
    - criterion: SUM-PRV-LINK
      outcome: "disputed"
      reason: "The cited error applies to recognized nonprotein DIA levels, while unrecognized levels return earlier. See 3."
    - criterion: SUM-STD-TEST
      outcome: "disputed"
      reason: "The review overstates import-test coverage and overlooks the mzTab tests. See 4."
  feature_checks: []
  not_run:
    - "Package behavior and test results were assessed from source. The package was not installed or executed, and no tests, examples, scripts or builds were run."
    - "The exact Codex harness version was unavailable in the supplied run metadata."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteinbatcher
> Part: summarisation
> Components, each to be cloned at the given version:
> - ProteinBatcher: https://github.com/bioc/ProteinBatcher at ffbf19397bf870f036fd6920889c236a320c6e35
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: ProteinBatcher at `ffbf19397bf870f036fd6920889c236a320c6e35`. The clone was clean after inspection.
- Session read: The reviewer opened each cited file and the cited passages appear in the session outputs. All four Git commands listed in the review appear and succeeded. The review's description of its command list is incomplete. The session also shows report generation, metadata queries and local report checks. The Python check failed because PyYAML was unavailable. Node detected front matter and Ruby reported successful YAML parsing.
  - Files opened through the read tool: `<repository>/skills/qpda-review/SKILL.md`, `<repository>/skills/qpda-review/references/partlist.md`, `<repository>/skills/qpda-review/references/report-template.md`, `<repository>/skills/qpda-review/references/standards/general.md`, `src/ProteinBatcher/README.md`, `src/ProteinBatcher/DESCRIPTION`, `src/ProteinBatcher/R/MzTab_reader.R`, `src/ProteinBatcher/vignettes/Vignette.Rmd`, `src/ProteinBatcher/R/Step6_Wrapper_Workflow.R`, `src/ProteinBatcher/R/Wrapper_Imputation_helpers.R`, `src/ProteinBatcher/tests/testthat/test-wrapper_imputation_helpers.R`, `src/ProteinBatcher/NEWS.md`, `src/ProteinBatcher/NAMESPACE`, `src/ProteinBatcher/man/ProteinBatcher-package.Rd`, `src/ProteinBatcher/man/run_proteomics_pipeline.Rd`, `./report.md`.
  - Shell commands recorded in order:
    - `` ls -la <repository>/skills/qpda-review/references/ ``
    - `` ls -la <run-dir> ``
    - `` ls -la <repository>/skills/qpda-review/references/standards/ ``
    - `` git init -q src/ProteinBatcher ``
    - `` git -C src/ProteinBatcher fetch -q --depth 1 https://github.com/bioc/ProteinBatcher ffbf19397bf870f036fd6920889c236a320c6e35 ``
    - `` git -C src/ProteinBatcher checkout -q --detach FETCH_HEAD ``
    - `` git -C src/ProteinBatcher rev-parse HEAD ``
    - `` find src/ProteinBatcher -type f -not -path '*/.git/*' | sort ``
    - `` grep -rn "readQuantTable\|\.pp_import_se\|summarise\|summariz\|aggregate\|median\|MaxLFQ\|topN\|top_n" src/ProteinBatcher/R src/ProteinBatcher/tests src/ProteinBatcher/vignettes src/ProteinBatcher/README.md src/ProteinBatcher/man | head -80 ``
    - `` grep -rni "peptide\|precursor\|topN\|top_n\|maxlfq\|median polish\|medpolish\|robust linear\|rlmer\|rollup\|roll up\|roll-up" src/ProteinBatcher --include=*.R --include=*.Rmd --include=*.md | head -60 ``
    - `` nl -ba src/ProteinBatcher/vignettes/Vignette.Rmd | sed -n '1,90p' ``
    - `` nl -ba src/ProteinBatcher/R/Wrapper_Imputation_helpers.R | sed -n '273,320p' ``
    - `` nl -ba src/ProteinBatcher/R/Wrapper_Imputation_helpers.R | sed -n '495,545p' ``
    - `` nl -ba src/ProteinBatcher/R/Wrapper_Imputation_helpers.R | sed -n '545,560p' ``
    - `` nl -ba src/ProteinBatcher/README.md | sed -n '1,60p' ``
    - `` env | grep -i '^PI_' ``
    - `` pi --version 2>/dev/null || cat <home>/.local/share/fnm/node-versions/v24.11.1/installation/lib/node_modules/@earendil-works/pi-coding-agent/package.json 2>/dev/null | grep -i '"version"' ``
    - `` date +%Y-%m-%d ``
    - `` nl -ba src/ProteinBatcher/R/Step6_Wrapper_Workflow.R | sed -n '280,305p' ``
    - `` grep -n "block" src/ProteinBatcher/R/Step2_DE_limma.R | head -40 ``
    - `` nl -ba src/ProteinBatcher/NEWS.md | sed -n '1,30p' ``
    - `` nl -ba src/ProteinBatcher/tests/testthat/test-wrapper_imputation_helpers.R | sed -n '185,215p' ``
    - `` python3 -c "import yaml,sys; d=yaml.safe_load(open('report.md')); print('YAML OK'); print(d['qpda']['tool'], d['qpda']['part']); print('verdicts', len(d['qpda']['verdicts'])); print('features', len(d['qpda']['features'])); print('new_features', len(d['qpda']['new_features'])); print('defects', len(d['qpda']['defects'])); print('not_run', len(d['qpda']['not_run']))" ``
    - `` node -e "const fs=require('fs'); const s=fs.readFileSync('report.md','utf8'); const m=s.match(/^---\n([\s\S]*?)\n---/); if(!m){console.log('NO FRONT MATTER');process.exit(1)}; console.log('front matter lines:', m[1].split('\n').length);" ``
    - `` ruby -ryaml -e 'd=YAML.load_file("report.md"); puts "YAML OK"; puts d["qpda"]["tool"]; puts d["qpda"]["part"]; puts "verdicts=#{d["qpda"]["verdicts"].length}"; puts "features=#{d["qpda"]["features"].length}"; puts "new_features=#{d["qpda"]["new_features"].length}"; puts "defects=#{d["qpda"]["defects"].length}"; puts "not_run=#{d["qpda"]["not_run"].length}"' ``
    - `` nl -ba src/ProteinBatcher/R/Step2_DE_limma.R | sed -n '138,166p' ``
    - `` git -C src/ProteinBatcher status --short ``
  - The write tool created `./report.md`.
- Prompt check: “passed: the session's first user message equals the rendered prompt”

# Headline

One verdict is confirmed and three are disputed on evidence grounds. The pinned source still supports the underlying conclusion that ProteinBatcher consumes protein-level abundances and offers no peptide-to-protein roll-up. The report made no found or new feature claims, so there are zero false feature claims.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| SUM-STD-DOC | not claimed | disputed | The cited wrapper range ends before limma testing and output organization. See 1. |
| SUM-UNB-LABELS | not claimed | confirmed | The cited reshape combines existing protein-group values by file without condition labels. See 2. |
| SUM-PRV-LINK | not claimed | disputed | The cited error applies to recognized nonprotein DIA levels, while unrecognized levels return earlier. See 3. |
| SUM-STD-TEST | not claimed | disputed | The review overstates import-test coverage and overlooks the mzTab tests. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |

# Details

## 1. SUM-STD-DOC: workflow citation ends early

The vignette describes protein-level inputs and attributes peptide-level modeling to msqrob2. The README gives the full pipeline sequence. The report's code citation stops at line 300 during imputation output. The limma call and effect organization are at lines 305–321, outside the code range cited in the report. The documented workflow supports the absence of a roll-up method, so G1.0 and G1.3 have no in-scope method to assess. The dispute concerns the incomplete code citation. The report's headline also omits mzTab input, which supplies existing protein abundances from the protein section.

- [Vignette, workflow scope](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L21-L27)
- [Vignette, comparison with msqrob2](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L74-L88)
- [README, workflow steps](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/README.md#L26-L31)
- [Wrapper, cited range and subsequent calls](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L283-L321)
- [mzTab protein abundances](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/MzTab_reader.R#L112-L169)

## 2. SUM-UNB-LABELS: duplicate protein entries are combined by file

The DIA TSV cast keys are protein group, protein name, gene and file. Its aggregation function returns the maximum among available values and preserves an all-missing cell as NA. This operates on existing protein-level values and the cast has no condition-label input. The mzTab branch imports already quantified protein abundances. The documented import path therefore supplies no peptide or precursor roll-up for the criterion.

- [DIA TSV and mzTab import branches](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L273-L304)
- [mzTab protein-section reader](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/MzTab_reader.R#L112-L169)

## 3. SUM-PRV-LINK: protein-only construction with two rejection paths

The cited lines construct the DIA assay only for `level = "protein"` and stop for other recognized levels that reach that branch. An earlier guard returns NULL for unrecognized level values, so the report's statement that every other level raises the quoted error is too broad. The TSV reader drops precursor ID and sequence fields. The mzTab reader uses protein rows and assay abundances. Both paths support the absence of a peptide-to-protein provenance link in this part.

- [Level validation and protein-only construction](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L501-L549)
- [TSV columns excluded from the cast](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L288-L303)
- [mzTab protein section and returned columns](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/MzTab_reader.R#L112-L169)

## 4. SUM-STD-TEST: additional protein-import tests

The cited TSV test checks the output class, expected columns and row count. Separate mzTab tests assert protein and gene identifiers, assay naming, a known numeric abundance, missing-value conversion and missing-column errors. The TSV test cannot support the report's statement about what the import tests cover as a whole. These tests exercise protein import. Neither set exercises peptide-to-protein roll-up, so G5.4, G5.8a and G5.8c have no in-scope method to assess. The session did not open the mzTab test file.

- [Cited DIA TSV test](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-wrapper_imputation_helpers.R#L189-L208)
- [mzTab value and missingness checks](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-readQuantTable-mzTab.R#L20-L50)
- [mzTab error and dispatch checks](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-readQuantTable-mzTab.R#L73-L93)

The reported blocking discrepancy is supported. The README names the hardcoded `block` column, while the implementation passes the configurable `block_var`, which defaults to `donor_id`. NEWS describes the change. The session opened each of those references and the discrepancy is outside summarisation.

- [README blocking description](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/README.md#L41-L43)
- [Blocking argument and call](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L141-L163)
- [NEWS entry for configurable blocking](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/NEWS.md#L11-L16)

# Not run

- Package behavior and test results were assessed from source. The package was not installed or executed, and no tests, examples, scripts or builds were run.
- The exact Codex harness version was unavailable in the supplied run metadata.
