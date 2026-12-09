---
title: "proteinbatcher — Technical-effect correction: adversary review"
author: "Wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteinbatcher
  part: technical_effects
  reviewed_report:
    harness: codex-cli 0.174.0
    model: GPT-6
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: TEC-STD-DOC
      outcome: "confirmed"
      reason: "No primary reference or assumption statement exists anywhere in README, DESCRIPTION, vignette or man pages; only limma function links. See 1."
    - criterion: TEC-UNB-BIOLOGY
      outcome: "confirmed"
      reason: "Batch enters the same lmFit design as condition, with optional interaction and duplicateCorrelation blocking, so batch is a model term. See 2."
    - criterion: TEC-PRV-RAW
      outcome: "confirmed"
      reason: "The tool produces no batch-corrected matrix at all (no combat/removeBatchEffect, no corrected assay in any return), so nothing is claimed to keep beside uncorrected values. See 3."
    - criterion: TEC-STD-TEST
      outcome: "confirmed"
      reason: "Batch-related tests assert only structure, column presence and p-value bounds; no known technical effect is injected or recovered. See 4."
  feature_checks:
    - label: technical effects handled as a model term
      outcome: "confirmed"
      reason: "design_formula/paired/block_effect/block_var exist in test_limma_customized() and are forwarded by the wrapper; the fit puts them in the design or the duplicateCorrelation block. See 5."
  not_run:
    - "Runtime behaviour was not checked: the tool was not installed and its code, tests or examples were not executed (skill rule)."
    - "Whether the vignette's rendered figures match the text was not checked; figures are shipped PNGs and rendering was out of scope."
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

- Components cloned: ProteinBatcher at `ffbf19397bf870f036fd6920889c236a320c6e35`
- Session read: 11 exec calls, all matching the report's Method list verbatim — clone/checkout of the pinned SHA; `nl -ba` of `R/Step2_DE_limma.R`, `tests/testthat/test-block_var.R`, `tests/testthat/test-test_limma_customized.R`, `NAMESPACE`; `rg` over README, vignette, `R/`, `man/`, `tests/` for batch/combat/drift/reference/block keywords; `rg -A` excerpts of `test_limma_helpers.R`, `Step6_Wrapper_Workflow.R`, `Step3_Organize_Output.R`, `Vignette.Rmd`, `man/run_proteomics_pipeline.Rd`; `git status --porcelain` (clean); a YAML validation of the report itself. Nothing of the tool was installed or executed; no instructions directed at reviewers or AI agents were found in the repository. Every evidence link in the report corresponds to a file the session actually opened (including `man/test_limma_customized.Rd`, seen both via its roxygen source in `Step2_DE_limma.R` and via grep hits at lines 153 and 163).
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

All four verdict checks are confirmed and the single found feature is confirmed; no false feature claims. The review is source-traced, its session commands match the report's Method list, every cited line range shows the claimed code at the pinned commit, and the session shows the reviewer opened all cited evidence. The two defects listed also check out against the code (README says `colData(se)$block` while the default is `donor_id`; the vignette's "average across both days" wording conflicts with the reference-day main contrast under the displayed design).

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TEC-STD-DOC | ✗ | confirmed | No primary reference anywhere in the documentation; only limma function links. See 1. |
| TEC-UNB-BIOLOGY | ✓ | confirmed | Condition and batch fit jointly in one design; batch is a model term, so no correction degrees of freedom carry-over applies. See 2. |
| TEC-PRV-RAW | not claimed | confirmed | No corrected matrix exists to retain; uncorrected assays are kept and only statistics are appended. See 3. |
| TEC-STD-TEST | ✗ | confirmed | No test injects or recovers a known technical effect; assertions are structural only. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| technical effects handled as a model term | confirmed | Batch covariates, interactions, pairing and blocking are real design terms in the fitted limma model. See 5. |

# Details

## 1. TEC-STD-DOC: no primary references in the documentation

The criterion (standards G1.0, G1.3) requires each method to be documented with a primary reference and its assumptions. A search of `README.md`, `DESCRIPTION`, `vignettes/`, `R/` and `man/` for citation markers (`doi`, `et al`, `pmid`, author names such as Smyth, Ritchie, Law, Wu, Johnson, plus `citation`) returns nothing. The documentation explains the design (vignette lines 192–218 describe the crossed condition-by-batch design and show `~ 0 + condition + batch + condition:batch`) and `man/test_limma_customized.Rd` L160–163 links the limma functions, but links to software help are not primary literature references, and the assumptions (common within-block correlation, conditions for separating batch from biology) are left implicit. The report's own `rg` for author names and `doi` over the same paths returned no matches, consistent with my check. The ✗ verdict is supported.

- [Design and formula in the vignette](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L192-L218)
- [limma function links, no literature](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/test_limma_customized.Rd#L160-L163)

## 2. TEC-UNB-BIOLOGY: batch as a model term in the fit

The criterion is satisfied by the "batch is a model term instead" branch. `test_limma_customized()` (Step2_DE_limma.R L138–163) relevels the condition, builds the design from `design_formula` via `.tl_make_design`, and passes the assay and design to `.tl_fit_limma`, which calls `limma::lmFit` (with `duplicateCorrelation` consensus correlation when `block_effect = TRUE`). `run_proteomics_pipeline()` forwards `formula`, `paired`, `block_effect` and `block_var` to the same function (Step6_Wrapper_Workflow.R L305–311). The documented workflow models condition, batch and their interaction in one fit, so biological contrasts are estimated with fixed batch terms and no separate matrix correction arises. The report is right to note that the default formula is condition-only, but the criterion judges the documented design, which does include batch. The ✓ verdict is supported.

- [Testing entry point](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L138-L163)
- [Design matrix and fit](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L69-L95)
- [Wrapper forwarding](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L302-L311)

## 3. TEC-PRV-RAW: no corrected matrix exists, so nothing is claimed

The criterion asks that uncorrected values be kept alongside corrected ones. Searches of `R/`, `man/`, `vignettes/`, `README.md` and `tests/` for `combat`, `removeBatchEffect`/`removebatcheffect`, `corrected` and drift-related terms find no batch-correction function; `NAMESPACE` exports only `.pp_organize_effects`, `filter_se_missing`, `impute_se`, `plot_deregulogram`, `plot_volcano_customized`, `run_proteomics_pipeline` and `test_limma_customized`. The testing function appends contrast statistics to `rowData` and returns the same `SummarizedExperiment` (Step2_DE_limma.R L161–180); the wrapper returns `se_raw`, `se_filt`, `removed`, `se_imp` and `effects` (Step6_Wrapper_Workflow.R L364–370), and the vignette documents these stages. Since no corrected assay is produced anywhere, there is nothing for the tool to claim about preserving uncorrected values beside it; "not claimed" is the right verdict.

- [Statistics appended, assay retained](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L161-L180)
- [Workflow return value](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L363-L371)

## 4. TEC-STD-TEST: no known-technical-effect recovery test

The criterion (G5.4, G5.6) requires testing against data with a known technical effect. `test-test_limma_customized.R` L50–116 fits the HaCaT batch and interaction designs and asserts only that new numeric columns exist, that some column mentions "IL13" or "batchday2", and that finite adjusted p-values lie in [0,1] — no expected effect size or contrast recovery. `test-block_var.R` L7–43 generates independent `rnorm` noise and adds `+3` to columns 5:8 as a *condition* effect (biological), with block labels assigned independently of the values, so no shared technical effect is injected; the tests at L48–95 assert only output class and presence of p-value columns. No test injects or recovers a known batch effect. The ✗ verdict is supported.

- [HaCaT batch test assertions](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-test_limma_customized.R#L50-L116)
- [Blocking fixture](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-block_var.R#L4-L42)

## 5. Feature: technical effects handled as a model term

The feature row covers accounting for a technical factor as a covariate or blocking term in the inference model. `test_limma_customized()` takes `design_formula` (default `~ 0 + condition`), `paired`, `block_effect` and `block_var` (Step2_DE_limma.R L138–143); `paired = TRUE` adds a `replicate` term to the formula (L149–155); `.tl_make_design` builds the model matrix and `.tl_fit_limma` fits it, using `duplicateCorrelation` with the block column when blocking is enabled (`test_limma_helpers.R` L69–95); the wrapper forwards all of these (Step6_Wrapper_Workflow.R L305–311). The cited evidence link (test_limma_helpers.R L69–95) and documentation link (Vignette.Rmd L193–218, describing batch as a factor in the model) show what the label says. The label matches the part-list row exactly and does what it claims. Confirmed.

- [Parameters of test_limma_customized](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L138-L155)
- [Design and blocking fit](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L69-L95)
- [Documented condition-by-batch model](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L193-L218)

# Not run

- Runtime behaviour was not checked: the tool was not installed and its code, tests or examples were not executed (skill rule).
- Whether the vignette's rendered figures match the text was not checked; figures are shipped PNGs and rendering was out of scope.