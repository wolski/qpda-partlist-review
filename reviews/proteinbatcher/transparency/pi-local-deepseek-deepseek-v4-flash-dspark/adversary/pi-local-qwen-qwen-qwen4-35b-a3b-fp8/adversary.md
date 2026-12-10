---
title: "proteinbatcher — Transparency: adversary review"
author: "qpda adversary reviewer (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteinbatcher
  part: transparency
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: TRN-PRV-VALUE
      outcome: "confirmed"
      reason: "imputation_map and rowData$imputed are written by impute_se() and asserted in tests; the reviewer correctly notes filtering history is per feature, not per value. See 1."
    - criterion: TRN-PRV-STEP
      outcome: "confirmed"
      reason: "No processing-step parameters are stored in any returned object's metadata; only imputation_map, exp/level-type info and the threshold embedded in the removed-table reason string. See 2."
    - criterion: TRN-STD-REPRO
      outcome: "confirmed"
      reason: "No citation, inst/CITATION, .bib or paper reference exists in the package, so G1.5 has nothing to apply to. See 3."
  feature_checks:
    - label: per-value filtering and imputation provenance
      outcome: "confirmed"
      reason: "All cited implementation, evidence and documentation links exist at the pinned commit and show the claimed provenance recording. See 4."
  not_run:
    - "Runtime behaviour was not verified: the tool was not installed and no code was executed (consistent with the reviewed report's own Not run note)."
    - "Whether a publication exists for the package outside the repository (e.g. on bioRxiv) was not searched; only in-repository evidence could be checked."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: proteinbatcher
> Part: transparency
> Components, each to be cloned at the given version:
> - ProteinBatcher: https://github.com/bioc/ProteinBatcher at ffbf19397bf870f036fd6920889c236a320c6e35
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: ProteinBatcher at ffbf19397bf870f036fd6920889c236a320c6e35
- Session read: the session (pi JSONL, 127 lines) shows the reviewer cloned the repository, then read: the qpda-review skill files (partlist, report template, standards/general.md); README.md, DESCRIPTION, NAMESPACE, NEWS.md; R/Step6_Wrapper_Workflow.R, R/Step1_Filter_Imputation.R, R/Wrapper_Imputation_helpers.R, R/Step3_Organize_Output.R, R/Step2_DE_limma.R, R/Step4_Volcano.R; vignettes/Vignette.Rmd; tests test-impute_se.R, test-filter_se_missing.R, test-run_proteomics_pipeline.R, test-pipeline_plots.R; man/impute_se.Rd, man/ProteinBatcher-package.Rd, R/ProteinBatcher-package.R; plus targeted `nl`/`grep` scans of R/ for write.csv/metadata/report/QC/citation keywords. Every file cited in the report was opened in the session. No tool code was installed or executed; the report.md was written and edited in the run directory.
- Prompt check: passed — "passed: the session's first user message equals the rendered prompt"

# Headline

All three verdict checks are confirmed and the one found feature is confirmed; no verdict or feature claim is disputed and no false claims were found. The reviewer's evidence links all resolve to the claimed code at the pinned commit, and its scan of metadata assignments and its "no publication" search are reproducible in the local clone. The reviewer also ran nothing of the tool and found no instruction-like text in the reviewed repository.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TRN-PRV-VALUE | ✓ | confirmed | impute_se() writes metadata(se)$imputation_map and rowData(se)$imputed; tests assert both; the report correctly qualifies that filter history is per feature. See 1. |
| TRN-PRV-STEP | ✗ | confirmed | No metadata/log/file carries percent_missing, threshold, ldv_source, formula, tests or reference_condition; a repo-wide grep of metadata assignments confirms the report's list. See 2. |
| TRN-STD-REPRO | not claimed | confirmed | No CITATION file, .bib, or paper reference anywhere in the package; "publication" occurs only as "publication-ready volcano plots". See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| per-value filtering and imputation provenance | confirmed | Implementation, evidence and documentation links all exist and show the claimed behaviour at the pinned commit. See 4. |

# Details

## 1. TRN-PRV-VALUE: imputation provenance recorded per value

I opened every cited link at the pinned commit. `R/Wrapper_Imputation_helpers.R` L120-L122 stores `S4Vectors::metadata(se_out)$imputation_map <- imp_map` and sets `rowData(se_out)$imputed` to whether any cell was `"mean"`/`"ldv"`. `R/Step1_Filter_Imputation.R` L151-L163 builds the `removed` data.frame with `protein_id`, `gene_name` and a `reason` string embedding the threshold. `tests/testthat/test-impute_se.R` L53-L60 asserts `imputation_map` is a matrix with entries in `c("none","mean","ldv")` and that the `imputed` column exists. The report's nuance — that filtering removes whole proteins so its history is per feature rather than per value — matches the code (`filter_se_missing()` operates on rows). The ✓ is supported by the design (code, docs and tests), not by reviewer probes.

- [.impute_write_back stores imputation_map and imputed](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L120-L122)
- [filter_se_missing removed table](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L151-L163)
- [test asserting imputation_map and imputed](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-impute_se.R#L53-L60)

## 2. TRN-PRV-STEP: step parameters not recorded

The documented return of `run_proteomics_pipeline()` (`R/Step6_Wrapper_Workflow.R` L189-L206) is `se_raw`, `se_filt`, `removed`, `se_imp`, `effects`; none carries the step parameters. I re-ran a repo-wide `grep -rn "metadata("` over `R/`: the only assignments are `imputation_map` (L120 of Wrapper_Imputation_helpers.R), `exp_type`/`level` (L558-559) and the `metadata = list(log2transform, exp, lfq_type, exp_type, level)` at construction (L482-484) — exactly the set the report lists. `percent_missing`, `threshold`, `ldv_source`, `formula`, `tests`/`tests_interaction` and `reference_condition` appear only as call arguments (L292-L311), never stored. The ✗ is supported; the threshold embedded in the removed-table `reason` string is the only captured parameter, as the report states.

- [documented return value of run_proteomics_pipeline](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L189-L206)
- [metadata list at SE construction](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L482-L484)
- [threshold/ldv_source passed but never stored](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L292-L311)

## 3. TRN-STD-REPRO: no associated publication

I confirmed independently: `find` over the clone finds no `CITATION` file or `.bib`; `DESCRIPTION` (L1-L42) has no paper/citation field; `man/ProteinBatcher-package.Rd` L12-L16 lists only the repository and bug tracker; the only case-insensitive "publication" hit in the package is README.md L5 ("publication-ready volcano plots"), a figure-quality phrase. G1.5 ("reproduce results which form the basis of performance claims made in associated publications") therefore has no referent, and "not claimed" is the right verdict. Caveat recorded under Not run: a publication outside the repository was not searched for.

- [DESCRIPTION without citation fields](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/DESCRIPTION#L1-L42)
- [package-level docs list only repo and bug tracker](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/ProteinBatcher-package.Rd#L12-L16)
- [only "publication" mention is figure quality](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/README.md#L5)

## 4. Feature: per-value filtering and imputation provenance

Every link in the report's feature row resolves at the pinned commit and shows what the label claims: the per-cell `imputation_map` and row-level `imputed` (Wrapper_Imputation_helpers.R L120-122), the `removed` table (Step1_Filter_Imputation.R L151-163), `.pp_write_filtered()` writing `<experiment>_filtered_out_proteins.csv` (Wrapper_Imputation_helpers.R L244-248), and the wiring in `run_proteomics_pipeline()` (Step6_Wrapper_Workflow.R L292-301). The documentation links (impute_se roxygen L184-185 describing the per-cell map and row flag; Vignette.Rmd L293-304 describing the filtered-out and before/after imputation CSVs) describe the same behaviour. The feature does what the label says.

- [.pp_write_filtered writes the filtered-out CSV](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L244-L248)
- [documentation of the per-cell imputation_map](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L184-L185)
- [vignette: filtering and imputation summary tables](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L295-L304)

# Not run

- Runtime behaviour was not verified: the tool was not installed and no code was executed (consistent with the reviewed report's own Not run note).
- Whether a publication exists for the package outside the repository (e.g. on bioRxiv) was not searched; only in-repository evidence could be checked.