---
title: "proteinbatcher — Technical-effect correction: AI-assisted part review"
author: "Codex (AI-assisted, codex-cli 0.174.0 / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: proteinbatcher
  part: technical_effects
  components:
    - name: ProteinBatcher
      repository: https://github.com/bioc/ProteinBatcher
      version: ffbf19397bf870f036fd6920889c236a320c6e35
      commit: ffbf19397bf870f036fd6920889c236a320c6e35
  harness: codex-cli 0.174.0
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: TEC-STD-DOC
      verdict: "✗"
      reason: "The docs explain model inputs and some design requirements but omit primary references and key model assumptions. See 1."
    - criterion: TEC-UNB-BIOLOGY
      verdict: "✓"
      reason: "Condition and batch can enter the same inferential fit, with optional interaction terms and correlation-aware blocking. See 2."
    - criterion: TEC-PRV-RAW
      verdict: "not claimed"
      reason: "The input assay is retained and the batch model produces statistics, so there is no corrected assay to store beside it. See 3."
    - criterion: TEC-STD-TEST
      verdict: "✗"
      reason: "Tests exercise batch terms and blocking but do not assert recovery with a known technical effect. See 4."
  features:
    - label: technical effects handled as a corrected matrix
      status: "not found"
    - label: technical effects handled as a model term
      status: "found"
      implementation: "test_limma_customized() (design_formula, paired, block_effect, block_var), run_proteomics_pipeline() (formula, paired, block_effect, block_var)"
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L69-L95"
      documentation: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L193-L218"
    - label: run-order drift correction
      status: "not found"
  new_features: []
  defects:
    - summary: "The README identifies the block column as colData(se)$block, but the default is donor_id and the implementation uses block_var."
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/README.md#L39-L43"
    - summary: "The vignette calls the HaCaT main contrast an across-day average, but the documented interaction model tests the reference-day contrast."
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L353-L368"
  not_run:
    - "Installation, runtime behavior, examples, builds and test execution were not checked because the review is source-only."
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

# Skill

qpda-review, from local plugin.

# Method

- Components cloned: ProteinBatcher at `ffbf19397bf870f036fd6920889c236a320c6e35`.
- Commands run, verbatim, with their exit status
  - `cat .agents/skills/qpda-review/SKILL.md; ls -a` (exit 0)
  - `git init -q src/ProteinBatcher` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -n -A 50 'technical_effects' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `git -C src/ProteinBatcher fetch -q --depth 1 https://github.com/bioc/ProteinBatcher ffbf19397bf870f036fd6920889c236a320c6e35` (exit 0)
  - `rg -n -A 8 'G1\.0|G1\.3|G5\.4|G5\.6' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `head -20 harness.log` (exit 0)
  - `git -C src/ProteinBatcher checkout -q --detach FETCH_HEAD` (exit 0)
  - `git -C src/ProteinBatcher rev-parse HEAD` (exit 0)
  - `rg --files src/ProteinBatcher` (exit 0)
  - `nl -ba src/ProteinBatcher/NAMESPACE` (exit 0)
  - `codex --version` (exit 0)
  - `nl -ba src/ProteinBatcher/R/Step2_DE_limma.R` (exit 0)
  - `nl -ba src/ProteinBatcher/tests/testthat/test-block_var.R` (exit 0)
  - `nl -ba src/ProteinBatcher/tests/testthat/test-test_limma_customized.R` (exit 0)
  - `rg -in 'combat|removebatcheffect|drift|run.order|reference|batch|duplicateCorrelation' src/ProteinBatcher/README.md src/ProteinBatcher/vignettes/Vignette.Rmd` (exit 0)
  - `rg -in 'robinson|ritchie|smyth|doi|combat|removebatcheffect|run.order|drift|duplicateCorrelation|design_formula|se_raw|se_test' src/ProteinBatcher/R src/ProteinBatcher/man src/ProteinBatcher/README.md src/ProteinBatcher/vignettes src/ProteinBatcher/DESCRIPTION` (exit 0)
  - `rg -n 'batch|block_effect|paired|expect_' src/ProteinBatcher/tests/testthat/test-run_proteomics_pipeline.R src/ProteinBatcher/tests/testthat/test-optional_columns.R` (exit 0)
  - `rg -n -A 95 '^\.tl_make_design' src/ProteinBatcher/R/test_limma_helpers.R` (exit 0)
  - `sed -n '110,116p' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `rg -n -A 20 '^The returned object|^The main-effect volcano|^In this first example|^  `?block_effect|^The reviewer' src/ProteinBatcher/vignettes/Vignette.Rmd` (exit 0)
  - `rg -n -A 19 '^    se_de|^        se_raw|^    se_imp <- test' src/ProteinBatcher/R/Step6_Wrapper_Workflow.R` (exit 0)
  - `rg -n -A 18 '^\.tl_build_full_contrasts' src/ProteinBatcher/R/test_limma_helpers.R` (exit 0)
  - `rg --hidden -in 'known batch|batch_shift|batch_effect|batch offset|combat|removebatcheffect|run[-_ ]order|drift|smyth|ritchie|doi.org' src/ProteinBatcher/R src/ProteinBatcher/man src/ProteinBatcher/tests src/ProteinBatcher/vignettes src/ProteinBatcher/README.md` (exit 1)
  - `rg -n -C 5 'test_limma_customized\(|\.pp_organize_effects\(' src/ProteinBatcher/R/Step6_Wrapper_Workflow.R` (exit 0)
  - `rg -n -C 5 'common_effect|all_common_effect' src/ProteinBatcher/R/Step3_Organize_Output.R` (exit 0)
  - `rg -n 'batch|block_var|paired|offset' src/ProteinBatcher/tests/testthat` (exit 0)
  - `rg -n -A 32 '^## How to|^## Required|^The HaCaT|^### Differential|^\\section\{Paired' src/ProteinBatcher/vignettes/Vignette.Rmd src/ProteinBatcher/man/run_proteomics_pipeline.Rd src/ProteinBatcher/README.md` (exit 0)
  - `git -C src/ProteinBatcher status --porcelain` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

ProteinBatcher handles technical effects inside the limma differential-abundance model through batch covariates, condition-by-batch interactions and optional blocking. The model can estimate biological contrasts while accounting for batch. Documentation omits primary references and some assumptions, the tests lack known-effect recovery assertions, and retaining a corrected assay alongside its input is outside the package's claimed workflow.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TEC-STD-DOC | ✗ | The docs explain model inputs and some design requirements but omit primary references and key model assumptions. See 1. |
| TEC-UNB-BIOLOGY | ✓ | Condition and batch can enter the same inferential fit, with optional interaction terms and correlation-aware blocking. See 2. |
| TEC-PRV-RAW | not claimed | The input assay is retained and the batch model produces statistics, so there is no corrected assay to store beside it. See 3. |
| TEC-STD-TEST | ✗ | Tests exercise batch terms and blocking but do not assert recovery with a known technical effect. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| technical effects handled as a corrected matrix | not found | |
| technical effects handled as a model term | found | [`test_limma_customized()`](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L138-L178), [`run_proteomics_pipeline()`](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L302-L311), [model implementation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L69-L95), [batch documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L193-L218), [pairing and blocking documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/run_proteomics_pipeline.Rd#L220-L246) |
| run-order drift correction | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |

# Details

## 1. TEC-STD-DOC: Method references and assumptions

The vignette describes why crossing condition with acquisition day makes the interaction estimable and shows the corresponding formula. The help explains pairing through a replicate term and blocking through an estimated within-block correlation. The documentation names and links limma functions but gives no primary literature reference for the methods reviewed. It also leaves assumptions such as the common within-block correlation and the conditions for separating batch from biology in an additive design implicit.

- [Crossed batch design and example formula](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L193-L218)
- [Paired and blocked model documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/run_proteomics_pipeline.Rd#L220-L246)
- [limma function links](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/test_limma_customized.Rd#L160-L163)
- [Consensus correlation passed to the fit](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L79-L94)

## 2. TEC-UNB-BIOLOGY: Biological contrasts in the batch model

The documented batch workflow jointly models condition, batch and their interaction. The testing entry point relevels the biological condition, builds the supplied design from sample annotations and fits that design to the input assay. The wrapper forwards the same formula and block settings. When blocking is enabled, the fit uses the consensus correlation estimated with that design. Biological contrasts are tested on this fit, so fixed batch terms are handled within the fitted model and there is no separate matrix correction whose degrees of freedom must be carried forward. This verdict concerns the documented estimable design. The default condition-only formula requires the user to add batch when needed.

- [Documented condition-by-batch example](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L193-L218)
- [Condition, assay and design passed to the fit](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L138-L178)
- [Wrapper forwards design and block settings](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L302-L311)
- [Model matrix, fitting and moderated contrasts](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L69-L112)

## 3. TEC-PRV-RAW: Assay and model output

The testing function reads the assay and appends contrast statistics to the returned object's row metadata. The wrapper keeps the imported, filtered and imputed objects alongside organised effects. These are preprocessing stages and model results, with no batch-corrected intensity assay in the output.

- [Assay read and row metadata updates](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L161-L180)
- [Workflow result construction](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L363-L371)
- [Documented output stages and model statistics](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L259-L279)

## 4. TEC-STD-TEST: Known-effect correctness and recovery tests

The HaCaT test fits batch and condition-by-batch terms and checks result columns and adjusted p-value bounds. It gives no expected batch effect or known adjusted biological contrast. The blocking fixture adds a known condition shift to independently generated noise and assigns block labels without injecting a shared technical effect. The custom batch-block test checks the output class. These assertions provide workflow coverage and leave known-effect correctness and recovery untested.

- [HaCaT batch design and assertions](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-test_limma_customized.R#L50-L116)
- [Blocking fixture with a condition shift](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-block_var.R#L4-L42)
- [Custom batch-block assertion](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-block_var.R#L74-L95)

# Defects noticed

- The README identifies `colData(se)$block` as the blocking column. The testing function defaults to `donor_id` and uses the configured `block_var`. [README](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/README.md#L39-L43) · [Default argument](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L138-L143) · [Block lookup](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L79-L94)
- The vignette describes the main-effect volcano as an average across both days. Under the displayed treatment-coded interaction design, `IL13 - NoTreated` is the reference-day contrast. The code evaluates that expression directly and adds the interaction only for the full contrast. [Volcano description](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L353-L368) · [Design and requested contrasts](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L214-L234) · [Contrast evaluation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L100-L112) · [Full contrast construction](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L165-L170)

# Not run

- Installation, runtime behavior, examples, builds and test execution were not checked because the review is source-only.
