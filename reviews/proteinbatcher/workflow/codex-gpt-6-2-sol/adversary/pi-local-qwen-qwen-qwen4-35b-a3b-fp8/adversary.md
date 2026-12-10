---
title: "proteinbatcher — Workflow: adversary review"
author: "Wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteinbatcher
  part: workflow
  reviewed_report:
    harness: Codex (version unavailable)
    model: GPT-6 family (exact model ID unavailable)
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: WRK-REP-RECORD
      outcome: "confirmed"
      reason: "No package version, resolved parameter record or seed is attached to the returned objects or written by the workflow. See 1."
    - criterion: WRK-REP-RERUN
      outcome: "confirmed"
      reason: "LDV imputation draws from the RNG and no workflow-level test or documented procedure compares two runs. See 2."
    - criterion: WRK-STD-EXTTEST
      outcome: "confirmed"
      reason: "Ordinary testthat tests run run_proteomics_pipeline() end to end on bundled inst/extdata HaCaT files, with and without plots. See 3."
  feature_checks:
    - label: "pre-execution parameter validation"
      outcome: "confirmed"
      reason: ".pp_validate_inputs() runs before import and stops on bad paths, ranges, and annotation headers. See 4."
    - label: "single-call analysis with explicit R arguments"
      outcome: "confirmed"
      reason: "run_proteomics_pipeline() takes all stages as explicit named arguments and no part-list row covers an R-argument single call. See 5."
  not_run:
    - "The tool, its dependencies and its tests were never installed or executed, so the verdicts rest on the source, tests and documentation only; runtime behaviour, generated artefacts and rerun equality could not be observed."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: proteinbatcher
> Part: workflow
> Components, each to be cloned at the given version:
> - ProteinBatcher: https://github.com/bioc/ProteinBatcher at ffbf19397bf870f036fd6920889c236a320c6e35
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: ProteinBatcher at `ffbf19397bf870f036fd6920889c236a320c6e35` (`git init`, `fetch --depth 1`, `checkout --detach FETCH_HEAD`, `rev-parse HEAD`).
- Session read: `input/session.jsonl` is a Codex session with 14 `exec` tool calls. The first six read the qpda-review skill, its part list and `standards/general.md` (G5.5, G5.10–G5.12), cloned the repository and confirmed HEAD; the next seven read `man/run_proteomics_pipeline.Rd`, `DESCRIPTION`, `tests/testthat.R`, `tests/testthat/test-run_proteomics_pipeline.R`, `tests/testthat/test-pipeline_plots.R`, `tests/testthat/test-optional_columns.R` (head), `README.md`, `NEWS.md`, `NAMESPACE`, `R/Step6_Wrapper_Workflow.R` (via `rg`, `tail -88`, `sed -n '270,290p'`), `R/Wrapper_Imputation_helpers.R` (`sed -n '80,268p'`, `'472,489p'`, `head -12`), `R/Step1_Filter_Imputation.R` (`tail -43`), `R/Step2_DE_limma.R` (`sed -n '137,191p'`), `R/Step4_Volcano.R` (`sed -n '178,248p'`), `vignettes/Vignette.Rmd` (`sed -n '142,189p'`, `'212,269p'`, `tail -12`, `rg`), plus repository-wide `rg` sweeps for containers, workflow managers, seeds, version capture and config files, and a final `head -64 report.md`. Every command is a read; no repository file, skill file or script of the tool was executed, and no installation happened. The report's command list matches the session, including the one command that returned exit 1.
- Prompt check: `passed: the session's first user message equals the rendered prompt`.

# Headline

All three verdicts are confirmed and both feature claims are confirmed: no false feature claims were found. The reviewer read every file it cited, ran only read-only inspection, and the two ✗ verdicts survive targeted searches for the missing capability under other names (`packageVersion`, `match.call`, `.Random.seed`, `sys.call`, JSON/YAML provenance writers).

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| WRK-REP-RECORD | ✗ | confirmed | Nothing in `R/` records package version, resolved parameters or RNG state; the only metadata are `log2transform`, `exp`, `lfq_type`, `exp_type`, `level` and `imputation_map`. See 1. |
| WRK-REP-RERUN | ✗ | confirmed | `stats::rnorm()` drives LDV fill, and the one test named "reproducible" never re-seeds nor compares its two runs. See 2. |
| WRK-STD-EXTTEST | ✓ | confirmed | `tests/testthat/test-run_proteomics_pipeline.R` and `test-pipeline_plots.R` call the full wrapper on `inst/extdata` HaCaT files inside the ordinary suite. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| pre-execution parameter validation | confirmed | `.pp_validate_inputs()` is the first statement of the wrapper and stops before any import or computation. See 4. |
| single-call analysis with explicit R arguments | confirmed | The wrapper signature carries every stage parameter explicitly; no part-list row describes an R-argument single call. See 5. |

# Details

## 1. WRK-REP-RECORD: no provenance in results or exports

I searched the whole repository (not only the cited ranges) for provenance capture: `packageVersion`, `match.call`, `.Random.seed`, `sessionInfo`, `sys.call`, `RNGkind`, `installed.packages`, `saveRDS`, `jsonlite`, `writeLines`. In `R/` the only hits are none of those; the sole writer calls are the three `utils::write.csv()` calls in `.pp_write_filtered()` and `.pp_write_before_after()`, which write a removed-feature table and before/after matrices and carry no header of version, arguments or seed. The wrapper's return list (L364-370) is `se_raw`, `se_filt`, `removed`, `se_imp`, `effects`, and the metadata attached along the way is `log2transform`, `exp`, `lfq_type`, `exp_type`, `level` at import and `imputation_map` / `rowData$imputed` at imputation. `sessionInfo()` appears only in the rendered vignette (L486-488), which is separate from the results and not a mechanism the user gets with the objects. The verdict ✗ stands.

- [run_proteomics_pipeline() signature and stages](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L274-L321)
- [Return value](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L361-L371)
- [Import metadata](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L479-L484)
- [Imputation metadata](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L108-L124)
- [The only CSV writers](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L244-L268)
- [Vignette session information, outside the results](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L484-L488)

## 2. WRK-REP-RERUN: stochastic imputation with no rerun demonstration

The workflow calls `impute_se()`, whose LDV path draws with `stats::rnorm(1L, mean = mu_j, sd = sd_prot[i])` per missing cell, so repeated runs differ unless the RNG state is fixed. I looked for a test or documented procedure that shows identical reruns and found none at the workflow level. The plotting tests do call `set.seed(123)` before a single run each (L34, L104) but assert structure and file presence only. The one test whose name mentions reproducibility, `test-impute_se.R` "impute_se imputes NAs and is reproducible with seed", seeds once and then calls `impute_se()` twice without re-seeding, and compares neither `X1` with `X2`; it does not demonstrate identical reruns. `set.seed(123)` also appears in `test-block_var.R`, `test-wrapper_imputation_helpers.R` and the `impute_se()` example, all for individual steps. The vignette's end-to-end example (L220-257) sets no seed. A repository-wide search for `identical(`, `reproduc`, `determinis`, `rerun` returns only prose and unrelated column-binding notes. The verdict ✗ stands.

- [Wrapper imputation call](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L291-L310)
- [LDV draws with rnorm](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L86-L103)
- [Seeded plotting test, no rerun comparison](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-pipeline_plots.R#L28-L80)
- ["Reproducible" imputation test that does not compare the two runs](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-impute_se.R#L26-L61)
- [Workflow example without a seed](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L212-L257)
- [Seeded example for the standalone step](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L228-L241)

## 3. WRK-STD-EXTTEST: end-to-end tests on bundled example data

Both cited test files locate `annotation_HaCaT.tsv` and `2024MK017_HaCaT_Stimulation_1to24_Astral_report.pg_matrix.tsv` through `system.file("extdata", ...)`, and both files are present under `inst/extdata` at this commit. `test-run_proteomics_pipeline.R` runs the wrapper with `plots = FALSE` and asserts the returned stages, the SE classes, the filtering inequality and the `imputation_map` / `rowData$imputed` metadata; `test-pipeline_plots.R` runs it twice with `plots = TRUE`, once with interaction testing and once with `tests_interaction = "NA"`, asserting contrast keys, `rowData` statistic columns and the presence of PDF/CSV artefacts. Both skip when the fixtures are missing, and both live in `tests/testthat/` under the ordinary `testthat::test_check("ProteinBatcher")` runner, so they are standard rather than flag-gated extended tests. The report's note that G5.10 and G5.12 do not bite here is fair: the criterion asks only that end-to-end tests run on example data. The verdict ✓ stands.

- [Ordinary testthat runner](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat.R#L9-L12)
- [Bundled fixture lookup and skip](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-run_proteomics_pipeline.R#L1-L18)
- [End-to-end call and assertions](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-run_proteomics_pipeline.R#L41-L82)
- [Plotting run with artefact assertions](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-pipeline_plots.R#L34-L81)
- [Plotting run without interaction](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-pipeline_plots.R#L98-L128)

## 4. Feature: pre-execution parameter validation

`.pp_validate_inputs()` is the first thing `run_proteomics_pipeline()` does, before `make_se_from_files()` and before any computation (L283-286). It resolves the annotation format with `match.arg()`, checks that both input files exist, that `percent_missing` is numeric in (0, 100], that `path_output` is a directory and that `experiment` is a non-empty string, reads only the annotation header, rejects duplicated column names, and stops with the missing column names for the standard format or the missing SDRF columns / `sdrf_map` for the SDRF format. This matches the row's scope "Checks analysis parameters before processing begins", and the cited range L128-L213 is exactly this function. The documentation link (`Vignette.Rmd#L142-L156`) documents the annotation part of that validation explicitly ("the input validator stops with an informative error if any of them is missing"), though it does not mention the numeric and path checks; that is a partial documentation match, not a false claim. Confirmed.

- [Validator called first in the wrapper](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L283-L286)
- [Validator body](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L128-L223)
- [Vignette description of the required columns](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L142-L169)

## 5. New feature: single-call analysis with explicit R arguments

`run_proteomics_pipeline()` is a single exported entry point whose signature names every stage parameter explicitly (`path_pgmatrix`, `path_annotation`, `path_output`, `level`, `type`, `experiment`, `percent_missing`, `ldv_source`, `threshold`, `tests`, `tests_interaction`, `formula`, `reference_condition`, `paired`, `block_effect`, `block_var`, `annotation_format`, `sdrf_map`, `plots`, `...`) and whose body runs import, filter, impute, test, organise and optional export in one call, returning one list. The cited range L274-L370 covers the signature through the return list, and `man/run_proteomics_pipeline.Rd#L128-L136` describes the same single call. The label is neutral. Against the part list, the nearest workflow row is "full run without interaction, from a configuration file", whose scope is specifically a configuration file; this tool has none (the report marks it not found and my search for `yaml`, `toml`, `config file` and `Sys.getenv` in the sources returns nothing), so the proposed label is not covered by that row and no other row in the part list describes a call-with-arguments single entry point. Confirmed, with the caveat that the distinction from that row rests entirely on the configuration-file mechanism.

- [Signature and single-call body](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L274-L370)
- [Help description of the single call](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/run_proteomics_pipeline.Rd#L128-L136)

# Not run

- The tool, its dependencies and its tests were never installed or executed, so the verdicts rest on the source, tests and documentation only; runtime behaviour, generated artefacts and rerun equality could not be observed.