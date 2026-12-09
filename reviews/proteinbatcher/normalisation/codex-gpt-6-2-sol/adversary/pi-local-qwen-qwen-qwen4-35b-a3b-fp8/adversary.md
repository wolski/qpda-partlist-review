---
title: "proteinbatcher — Normalisation: adversary review"
author: "Accountable reviewer unspecified (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteinbatcher
  part: normalisation
  reviewed_report:
    harness: "Codex (version unavailable)"
    model: "GPT-6 (exact model ID unavailable)"
  harness: "pi 1.8.0"
  model: "Qwen/Qwen4-35B-A3B-FP8"
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: NRM-STD-DOC
      outcome: "confirmed"
      reason: "No between-sample normalisation method exists to document; the only transform is an elementwise log2 on import. See 1."
    - criterion: NRM-UNB-LABELS
      outcome: "confirmed"
      reason: "The workflow has no between-sample normalisation step; condition labels are used only in imputation and design. See 2."
    - criterion: NRM-PRV-RAW
      outcome: "confirmed"
      reason: "The wrapper returns se_raw, se_filt, removed, se_imp and effects, with no normalised assay output. See 3."
    - criterion: NRM-STD-TEST
      outcome: "confirmed"
      reason: "There is no normalisation method for correctness and fixed-seed tests to assess. See 4."
  feature_checks: []
  not_run:
    - "Feature-row checks: the report marks all five feature rows 'not found' and proposes no new features, so there are no found or new features to verify per the skill's step 5."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: proteinbatcher
> Part: normalisation
> Components, each to be cloned at the given version:
> - ProteinBatcher: https://github.com/bioc/ProteinBatcher at ffbf19397bf870f036fd6920889c236a320c6e35
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: ProteinBatcher at `ffbf19397bf870f036fd6920889c236a320c6e35`
- Session read: the session (Codex, 0.174.0) shows only read-only commands: reading the qpda-review skill, report template, partlist and standards; `git init/fetch/checkout/rev-parse/status` on the clone; `rg`/`nl`/`sed` inspections of README.md, NAMESPACE, man/run_proteomics_pipeline.Rd, R/Step6_Wrapper_Workflow.R, R/Step1_Filter_Imputation.R, R/Step2_DE_limma.R, R/Wrapper_Imputation_helpers.R, R/test_limma_helpers.R, vignettes/Vignette.Rmd, tests/testthat/test-run_proteomics_pipeline.R and DESCRIPTION; plus a `ruby` one-liner that parsed the reviewer's own report.md and partlist (not the tool's code). The tool was never installed or executed. The commands listed in the report's Method match the session's calls.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

All four verdicts are confirmed: at the pinned commit ProteinBatcher contains no between-sample normalisation anywhere in R code, NAMESPACE, man pages, vignette or tests, so "not claimed" and "not found" are correct across the part. No false feature claims; the report proposes no new features and lists no defects. The reviewer opened every cited evidence link and ran nothing that installs or executes the tool.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| NRM-STD-DOC | not claimed | confirmed | No normalisation method exists; only an elementwise log2 at import. See 1. |
| NRM-UNB-LABELS | not claimed | confirmed | No normalisation step; labels appear only in imputation and design construction. See 2. |
| NRM-PRV-RAW | not claimed | confirmed | Returned objects are se_raw, se_filt, removed, se_imp, effects; no normalised output. See 3. |
| NRM-STD-TEST | not claimed | confirmed | No normalisation method for correctness tests to assess. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| — none — | — | The report marks all five feature rows "not found" and proposes no new features; per the skill, "not found" entries are not checked. |

# Details

## 1. NRM-STD-DOC: no normalisation method to document

I searched the whole clone at the pinned commit for `normali[sz]|quantile|vsn|loess|cyclic|comBat|removeBatchEffect|medianNorm|colMedians|sweep`. The only hits are a comment about trimming column-name whitespace, a formula-normalisation helper for the model matrix (`.tl_normalize_formula_for_model_matrix`, unrelated to intensities), and `median` used as a fallback SD and in the package keyword list. The cited ranges all show what the report says: README L24–L34 describes import → filtering → imputation → limma testing; NAMESPACE L3–L9 exports only `.pp_organize_effects`, `filter_se_missing`, `impute_se`, `plot_deregulogram`, `plot_volcano_customized`, `run_proteomics_pipeline`, `test_limma_customized`; Wrapper_Imputation_helpers.R L493–L506 shows `make_se_from_files` defaulting `log2transform <- TRUE` for DIA, and L458–L463 shows the elementwise `raw <- log2(raw)` inside `make_se_customized`, which estimates no sample-specific adjustment. "Not claimed" is supported.

- [README core features](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/README.md#L24-L34)
- [Exported functions](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/NAMESPACE#L3-L9)
- [DIA log2 default](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L493-L506)
- [Elementwise log2](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L458-L463)

## 2. NRM-UNB-LABELS: no normalisation step to assess for label use

Step6_Wrapper_Workflow.R L274–L311 shows the full wrapper body: `.pp_import_se` → `filter_se_missing` → `impute_se` → `test_limma_customized`, with no normalisation call in between. Wrapper_Imputation_helpers.R L35–L53 shows `.impute_mean_within_condition`, which does use condition labels but for imputation (within-condition row means), and Step2_DE_limma.R L159–L163 shows `raw <- assay(se)` and `design <- .tl_make_design(...)` passed to the limma fit. The report's characterisation — labels used only in imputation and modelling — is accurate; with no normalisation step, "not claimed" stands.

- [Workflow call sequence](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L274-L311)
- [Within-condition mean imputation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L35-L53)
- [Assay and design to limma](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L159-L163)

## 3. NRM-PRV-RAW: returned objects and absence of a normalised assay

Step6_Wrapper_Workflow.R L283–L290 assigns `se0 <- .pp_import_se(...)` and L361–L371 returns `list(se_raw = se0, se_filt = ..., removed = ..., se_imp = ..., effects = ...)`. Wrapper_Imputation_helpers.R L227–L240 shows `.pp_import_se` forwarding to `make_se_from_files`, and L539–L544 shows the DIA branch calling `make_se_customized(..., exp = "DIA")`, whose L458–L484 constructs the single `intensity` assay after the elementwise log2. Since no between-sample normalisation exists at any stage, there is no normalised output for unnormalised values to be kept alongside; the "not claimed" verdict is supported. (The report is also candid that `se_raw` on the DIA path is post-log2; that is a naming nuance, not a normalisation.)

- [Wrapper import assignment](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L283-L290)
- [Returned objects](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L361-L371)
- [Import forwarding](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L227-L240)
- [DIA assay construction call](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L539-L544)
- [Transformation and assay construction](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L458-L484)

## 4. NRM-STD-TEST: no method to test for correctness

tests/testthat/test-run_proteomics_pipeline.R L56–L82 checks the returned list structure, `SummarizedExperiment` classes, filtering sanity, absence of NAs after imputation and imputation metadata — as the report says, no normalisation result is compared against known values, because none exists. man/run_proteomics_pipeline.Rd L128–L136 documents the six workflow stages (import, filtering, imputation, limma testing, effect organisation, optional plots) with no normalisation stage. With no between-sample normalisation method in the part's scope, criteria G1.0/G1.3/G5.4/G5.5 have nothing to assess and "not claimed" is the correct verdict.

- [End-to-end test assertions](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-run_proteomics_pipeline.R#L56-L82)
- [Documented workflow](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/run_proteomics_pipeline.Rd#L128-L136)

# Not run

- Feature-row verification: the report's five feature rows are all "not found" and `new_features` is empty, so per the skill there are no found or new features to check; my own keyword sweep nonetheless corroborates the "not found" statuses.
- The reviewer's claimed exit statuses per command were not re-derived from raw output records; the session's call list was compared against the report's Method list instead.
- Package execution, tests, examples and builds: excluded by the skill's never-run rule, matching the reviewed report's own Not run entries.