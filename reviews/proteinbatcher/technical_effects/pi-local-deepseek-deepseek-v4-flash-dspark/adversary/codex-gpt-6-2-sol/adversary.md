---
title: "proteinbatcher — Technical-effect correction: adversary review"
author: "Codex (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteinbatcher
  part: technical_effects
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: Codex version unavailable
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: TEC-STD-DOC
      outcome: "confirmed"
      reason: "The method documentation supplies no primary academic reference. See 1."
    - criterion: TEC-UNB-BIOLOGY
      outcome: "confirmed"
      reason: "The documented design fits condition and batch jointly and supports correlation-aware blocking. See 2."
    - criterion: TEC-PRV-RAW
      outcome: "confirmed"
      reason: "The documented workflow produces no batch-corrected intensity matrix. See 3."
    - criterion: TEC-STD-TEST
      outcome: "disputed"
      reason: "The cited range omits the batch formula and the report overlooks a p-value assertion, although the suite lacks a known-effect recovery check. See 4."
  feature_checks:
    - label: technical effects handled as a model term
      outcome: "confirmed"
      reason: "The documented formula and optional block reach the limma fit. See 5."
  not_run:
    - "Package installation, execution, tests, and builds were outside the source-only review."
    - "Bundled binary output artifacts and the large example intensity matrix were not inspected for content. The review traced source and documentation."
    - "The current Codex harness version and exact model ID were unavailable."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteinbatcher
> Part: technical_effects
> Components, each to be cloned at the given version:
> - ProteinBatcher: https://github.com/bioc/ProteinBatcher at ffbf19397bf870f036fd6920889c236a320c6e35
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: ProteinBatcher at `ffbf19397bf870f036fd6920889c236a320c6e35`.
- Session read: The reviewer directly opened the following files, also used shell output to open both cited help pages, and wrote and edited `report.md`. The recorded Git clone and revision checks succeeded. The Python YAML check failed because PyYAML was unavailable, and the Ruby YAML checks succeeded. No package installation or execution appears in the session.
  - Direct reads: `<repository>/skills/qpda-review/SKILL.md`, `<repository>/skills/qpda-review/references/partlist.md`, `<repository>/skills/qpda-review/references/report-template.md`, `<repository>/skills/qpda-review/references/standards/general.md`, `<run-dir>/src/ProteinBatcher/README.md`, `<run-dir>/src/ProteinBatcher/DESCRIPTION`, `<run-dir>/src/ProteinBatcher/NAMESPACE`, `<run-dir>/src/ProteinBatcher/R/Step2_DE_limma.R`, `<run-dir>/src/ProteinBatcher/R/test_limma_helpers.R`, `<run-dir>/src/ProteinBatcher/R/Step6_Wrapper_Workflow.R`, `<run-dir>/src/ProteinBatcher/vignettes/Vignette.Rmd`, `<run-dir>/src/ProteinBatcher/tests/testthat/test-block_var.R`, `<run-dir>/src/ProteinBatcher/tests/testthat/test-test_limma_customized.R`, `<run-dir>/src/ProteinBatcher/tests/testthat/test-run_proteomics_pipeline.R`, `<run-dir>/src/ProteinBatcher/R/ProteinBatcher-package.R`, `<run-dir>/src/ProteinBatcher/NEWS.md`, `<run-dir>/report.md`.
  - Shell commands:
    - `` ls -la <repository>/skills/qpda-review/references/ ``
    - `` ls -la <repository>/skills/qpda-review/ ``
    - `` ls -la <repository>/skills/qpda-review/references/standards/ ``
    - `` pwd && ls -la ``
    - `` git --version ``
    - `` git init -q src/ProteinBatcher ``
    - `` git -C src/ProteinBatcher fetch -q --depth 1 https://github.com/bioc/ProteinBatcher ffbf19397bf870f036fd6920889c236a320c6e35 ``
    - `` git -C src/ProteinBatcher checkout -q --detach FETCH_HEAD ``
    - `` git -C src/ProteinBatcher rev-parse HEAD ``
    - `` ls -la src/ProteinBatcher ``
    - `` find src/ProteinBatcher -maxdepth 2 -type d | sort ``
    - `` ls -la src/ProteinBatcher/R ``
    - `` ls -la src/ProteinBatcher/tests/testthat ``
    - `` ls -la src/ProteinBatcher/man ``
    - `` ls -la src/ProteinBatcher/vignettes ``
    - `` ls -la src/ProteinBatcher/inst/extdata ``
    - `` cd src/ProteinBatcher && grep -rni "ComBat\|RemoveBatchEffect\|removeBatch\|batch correction\|batch-correct\|drift\|run-order\|run order\|acquisition order\|batch_effect\|corrected matrix" --include="*.R" --include="*.md" --include="*.Rmd" --include="*.Rd" . | head -80 ``
    - `` cd src/ProteinBatcher && grep -rni "batch" --include="*.R" . | head -80 ``
    - `` cd src/ProteinBatcher && grep -rni "block_var\|block_effect\|duplicateCorrelation\|condition:batch\|+ batch" --include="*.R" R/ | head -60 ``
    - `` cd src/ProteinBatcher && grep -rni "block_var\|block_effect\|duplicateCorrelation" --include="*.Rd" man/ | head -40 ``
    - `` cd src/ProteinBatcher && grep -rni "Ritchie\|Smyth\|Phipson\|citation\|references\|doi\|DOI\|publication\|J. Stat\|Bioconductor" --include="*.R" --include="*.Rd" --include="*.Rmd" --include="*.md" . | head -60 ``
    - `` cd src/ProteinBatcher && grep -rni "batch\|block\|coefficient\|logFC\|expect_equal\|expect_lt\|recover\|known effect\|technical" --include="*.R" tests/ | head -60 ``
    - `` cd src/ProteinBatcher && grep -ni "batch\|block\|condition\|drift\|correct" R/Step1_Filter_Imputation.R | head -30 ``
    - `` cd src/ProteinBatcher && grep -ni "batch\|block\|drift\|correct\|ComBat\|RemoveBatch" R/Wrapper_Imputation_helpers.R | head -30 ``
    - `` cd src/ProteinBatcher && nl -ba R/Step2_DE_limma.R | sed -n '120,170p' ``
    - `` cd src/ProteinBatcher && nl -ba R/test_limma_helpers.R | sed -n '60,95p' ``
    - `` cd src/ProteinBatcher && nl -ba vignettes/Vignette.Rmd | sed -n '120,175p' ``
    - `` cd src/ProteinBatcher && nl -ba vignettes/Vignette.Rmd | sed -n '200,235p' ``
    - `` cd src/ProteinBatcher && nl -ba man/test_limma_customized.Rd | sed -n '40,90p' ``
    - `` cd src/ProteinBatcher && nl -ba man/run_proteomics_pipeline.Rd | sed -n '75,110p' ``
    - `` cd src/ProteinBatcher && nl -ba README.md | sed -n '25,45p' ``
    - `` cd src/ProteinBatcher && nl -ba tests/testthat/test-block_var.R | sed -n '45,75p' ``
    - `` cd src/ProteinBatcher && nl -ba tests/testthat/test-test_limma_customized.R | sed -n '55,90p' ``
    - `` cd src/ProteinBatcher && grep -rni "combat\|removebatcheffect\|sva\|batchcorrect\|batch correct\|drift\|run-order\|run order\|acquisition order\|time series\|loess on time" --include="*.R" --include="*.Rmd" --include="*.Rd" --include="*.md" --include="*.txt" . | head -40 ``
    - `` cd src/ProteinBatcher && git log --oneline -5 ``
    - `` cd src/ProteinBatcher && nl -ba man/run_proteomics_pipeline.Rd | sed -n '118,150p' ``
    - `` cd src/ProteinBatcher && grep -n "formula" man/run_proteomics_pipeline.Rd ``
    - `` cd src/ProteinBatcher && nl -ba man/run_proteomics_pipeline.Rd | sed -n '60,70p' ``
    - `` env | grep -i "^PI_" | sort ``
    - `` pi --version 2>/dev/null || echo "pi version not found" ``
    - `` node -e "console.log(require('<home>/.local/share/fnm/node-versions/v24.11.1/installation/lib/node_modules/@earendil-works/pi-coding-agent/package.json').version)" 2>/dev/null || echo "not found" ``
    - `` date +%Y-%m-%d ``
    - `` cd src/ProteinBatcher && nl -ba DESCRIPTION | sed -n '1,40p' ``
    - `` cd src/ProteinBatcher && grep -n "before\|after\|Imputation_before\|Imputation_after\|before/after" vignettes/Vignette.Rmd ``
    - `` cd src/ProteinBatcher && nl -ba vignettes/Vignette.Rmd | sed -n '296,306p' ``
    - `` cd <run-dir> && python3 -c "import yaml,sys; d=yaml.safe_load(open('report.md').read().split('---')[1]); print('OK', d['qpda']['tool'], d['qpda']['part'], len(d['qpda']['verdicts']), len(d['qpda']['features']))" 2>&1 || echo "yaml not available or parse error" ``
    - `` cd <run-dir> && ruby -ryaml -e "d=YAML.load(File.read('report.md').split('---')[1]); puts 'OK tool='+d['qpda']['tool']+' part='+d['qpda']['part']+' verdicts='+d['qpda']['verdicts'].length.to_s+' features='+d['qpda']['features'].length.to_s" 2>&1 || echo "ruby yaml failed" ``
    - `` cd src/ProteinBatcher && nl -ba R/Step6_Wrapper_Workflow.R | sed -n '287,325p' ``
    - `` cd src/ProteinBatcher && nl -ba tests/testthat/test-block_var.R | sed -n '30,44p' ``
    - `` cd src/ProteinBatcher && nl -ba tests/testthat/test-block_var.R | sed -n '1,30p' ``
    - `` cd src/ProteinBatcher && grep -n "list(" R/Step6_Wrapper_Workflow.R | tail -5 ``
    - `` cd src/ProteinBatcher && nl -ba R/Step6_Wrapper_Workflow.R | sed -n '360,375p' ``
    - `` cd <run-dir> && ruby -ryaml -e "d=YAML.load(File.read('report.md').split('---')[1]); puts 'parses OK'; d['qpda']['verdicts'].each{|v| puts v['criterion']+' => '+v['verdict']}; d['qpda']['features'].each{|f| puts f['label']+' => '+f['status']}" ``
    - `` cd src/ProteinBatcher && git status --short && echo "---status done---" ``
- Prompt check: “passed: the session's first user message equals the rendered prompt”

# Headline

Three verdicts confirmed, one disputed, and zero false feature claims. The disputed verdict cites a test range that omits the batch formula and overstates the limits of the assertions, though the test suite still lacks a known-effect recovery check.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TEC-STD-DOC | ✗ | confirmed | The method documentation supplies no primary academic reference. See 1. |
| TEC-UNB-BIOLOGY | ✓ | confirmed | The documented design fits condition and batch jointly and supports correlation-aware blocking. See 2. |
| TEC-PRV-RAW | not claimed | confirmed | The documented workflow produces no batch-corrected intensity matrix. See 3. |
| TEC-STD-TEST | ✗ | disputed | The cited range omits the batch formula and the report overlooks a p-value assertion, although the suite lacks a known-effect recovery check. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| technical effects handled as a model term | confirmed | The documented formula and optional block reach the limma fit. See 5. |

# Details

## 1. TEC-STD-DOC: Primary reference

The session shows successful reads covering all five cited ranges. The vignette describes the acquisition-day covariate and interaction, and the help pages specify the design formula and the conditions for using a blocking column. The vignette also explains how the balanced example makes the interaction estimable. Searches of the package documentation and metadata turned up method names and help links. The DESCRIPTION range establishes the limma import, and the broader documentation check found no primary academic citation for these methods. The missing G1.0 reference supports the negative verdict.

- [Covariate and blocking terminology](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L159-L162)
- [Balanced design and formula](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L196-L217)
- [Pipeline formula help](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/run_proteomics_pipeline.Rd#L64-L67)
- [Blocking arguments and constraints](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/test_limma_customized.Rd#L48-L56)
- [Dependency declaration](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/DESCRIPTION#L23-L34)

## 2. TEC-UNB-BIOLOGY: Adjustment in the inference model

The reviewer opened all three cited source ranges. The wrapper forwards the caller’s model formula and blocking arguments. The differential-analysis entry point relevels condition and passes the assay and model matrix to the fitter. Both branches fit the design directly to the assay, and the optional branch estimates within-block correlation and supplies it to limma. The documented balanced example supports separate condition and batch terms. This confirms the model-term alternative for the documented design, where the condition effect is estimable.

- [Wrapper forwards formula and blocking arguments](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L303-L310)
- [Condition releveling and fitting call](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L157-L163)
- [Model matrix and optional blocking](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L69-L94)

## 3. TEC-PRV-RAW: No corrected intensities

The reviewer opened both final cited ranges after the initial draft. The wrapper returns the imported, filtered, and imputed objects and the effects list. The vignette identifies the exported before/after matrices as imputation quality control. Source inspection found no documented matrix output with estimated technical effects removed, so the requirement to keep uncorrected values alongside corrected values is unclaimed.

- [Pipeline return values](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L361-L370)
- [Before and after imputation exports](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L300-L304)

## 4. TEC-STD-TEST: Evidence for the testing verdict

The session shows reads of all three cited ranges. The block fixture injects a treatment effect, and the shown block test checks class and adjusted-p-value column presence. The cited differential-test range starts at line 56 and passes a formula by name. The batch terms themselves appear in the formula at line 53, outside the cited range. The interaction test also conditionally checks that finite adjusted p-values lie in the unit interval, which goes beyond the report’s account of structure and error checks. The fixed-data test for imputation-aware FDR leaves batch and blocking out of the fit. The pipeline tests using batch check output structure, preprocessing, and exports. None of these assertions establishes correctness or recovery given a known batch or block effect under G5.4 or G5.6. The underlying coverage gap stands, but the verdict as presented is disputed on the cited range and its characterization of the assertions.

- [Injected condition effect](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-block_var.R#L15-L16)
- [Blocking smoke test](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-block_var.R#L48-L71)
- [Batch formula and main-effect checks](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-test_limma_customized.R#L53-L84)
- [Interaction and adjusted p-value checks](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-test_limma_customized.R#L86-L116)
- [Separate imputation-aware FDR test](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-test_limma_customized.R#L158-L216)

## 5. technical effects handled as a model term: Documented and wired to limma

The vignette and the wrapper help describe the same condition-by-batch design. The feature’s cited entry-point range shows the custom formula becoming the design and passes the blocking arguments to the fitter. The helper implements correlation-aware fitting, and the dedicated help page documents the configurable column. The report separately records the stale README claim about the hardcoded block column. The implementation defaults to `donor_id`.

- [Vignette formula](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L212-L217)
- [Wrapper formula help](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/run_proteomics_pipeline.Rd#L64-L67)
- [Differential analysis entry point](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L138-L163)
- [Correlation-aware fit](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L79-L94)
- [Blocking column help](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/test_limma_customized.Rd#L48-L56)
- [README wording](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/README.md#L43)

# Not run

- Package installation, execution, tests, and builds were outside the source-only review.
- Bundled binary output artifacts and the large example intensity matrix were not inspected for content. The review traced source and documentation.
- The current Codex harness version and exact model ID were unavailable.
