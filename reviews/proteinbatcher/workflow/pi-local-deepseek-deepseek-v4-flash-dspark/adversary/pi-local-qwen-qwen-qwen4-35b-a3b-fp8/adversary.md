---
title: "proteinbatcher — Workflow: adversary review"
author: "QPDA adversary review (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteinbatcher
  part: workflow
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: WRK-REP-RECORD
      outcome: "confirmed"
      reason: "Outputs record only import-level metadata and the imputation map; no version, workflow parameters or seed anywhere. See 1."
    - criterion: WRK-REP-RERUN
      outcome: "confirmed"
      reason: "LDV draws use rnorm with no set.seed in package code and no test compares two runs. See 2."
    - criterion: WRK-STD-EXTTEST
      outcome: "confirmed"
      reason: "End-to-end testthat tests run the full workflow on shipped extdata; no extended tests or flag switch exist. See 3."
  feature_checks:
    - label: pre-execution parameter validation
      outcome: "confirmed"
      reason: ".pp_validate_inputs() exists at the cited lines, validates files/parameters/columns before any processing, and the vignette documents it. See 4."
  not_run:
    - "The 'unclear' feature (full run from a configuration file) was not checked per the skill (only found features and new features are checked); an independent grep nonetheless found no YAML/JSON/INI reader, config parser, CLI option handling (optparse/argparse/commandArgs) in R/ or DESCRIPTION."
    - "Whether two full-pipeline runs with a fixed user-supplied seed give identical outputs was not established; running the tool is disallowed, and no test asserts equality across runs."
    - "The report's Defects noticed list was spot-verified (all four claims hold at the pinned commit) but is not part of the verdict/feature checks."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteinbatcher
> Part: workflow
> Components, each to be cloned at the given version:
> - ProteinBatcher: https://github.com/bioc/ProteinBatcher at ffbf19397bf870f036fd6920889c236a320c6e35
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: ProteinBatcher at `ffbf19397bf870f036fd6920889c236a320c6e35`
- Session read: the session shows only read-only inspection — reads of README.md, DESCRIPTION, NAMESPACE, NEWS.md, R/Step1_Filter_Imputation.R, R/Step2_DE_limma.R, R/Step3_Organize_Output.R, R/Step6_Wrapper_Workflow.R, R/Wrapper_Imputation_helpers.R, vignettes/Vignette.Rmd, man/run_proteomics_pipeline.Rd, tests/testthat/test-run_proteomics_pipeline.R, test-pipeline_plots.R, test-impute_se.R, tests/testthat.R; ls/find/grep/nl/sed commands; the clone command; and writing report.md. No installation, no test execution, no example runs. All files cited by the report were opened by the reviewer in the session.
- Prompt check: passed — "passed: the session's first user message equals the rendered prompt"

# Headline

All three verdicts are confirmed (two ✗, one ✓) and the one found feature is confirmed; no false feature claims and no disputed verdicts. Every cited evidence link resolves to the claimed code at the pinned commit, and the session shows the reviewer read all cited files without executing anything.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| WRK-REP-RECORD | ✗ | confirmed | Return value and all metadata assignments carry only import parameters and the imputation map; no version, workflow parameters or seed. See 1. |
| WRK-REP-RERUN | ✗ | confirmed | `stats::rnorm` draws in `.impute_ldv_fill` with no `set.seed` in package code; no test compares two runs. See 2. |
| WRK-STD-EXTTEST | ✓ | confirmed | `test-run_proteomics_pipeline.R` and `test-pipeline_plots.R` run the full workflow on shipped extdata as regular testthat tests; no extended-test machinery exists. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| pre-execution parameter validation | confirmed | `.pp_validate_inputs()` at the cited lines validates paths, ranges and annotation columns before any processing step; vignette documents the validation. See 4. |

# Details

## 1. WRK-REP-RECORD: outputs record only partial provenance

`run_proteomics_pipeline()` returns `list(se_raw, se_filt, removed, se_imp, effects)` (Step6_Wrapper_Workflow.R L364-L370), exactly as cited. A repository-wide grep for `metadata(` assignments in `R/` finds only three write sites: `make_se_customized` records `metadata = list(log2transform, exp, lfq_type, exp_type, level)` (Wrapper_Imputation_helpers.R L479-L484), `.impute_write_back` records `metadata(se_out)$imputation_map` and `rowData(se_out)$imputed` (L120-L121; note the report's link to Step1_Filter_Imputation.R L184-L185 points at the roxygen text describing this behaviour, which is accurate but not the assignment itself), and an mzTab path sets `exp_type`/`level` (L558-L559). The CSV writers (`.pp_write_filtered`, `.pp_write_before_after`, Wrapper_Imputation_helpers.R L244-L265) write data frames only. There is no `packageVersion`/`sessionInfo`/seed recording anywhere in `R/`. The vignette prints `sessionInfo()` (Vignette.Rmd L484-L488) but that only displays versions in the rendered document and is not recorded with the results. The verdict ✗ stands.

- [run_proteomics_pipeline return value](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L364-L370)
- [import metadata recorded](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L479-L484)
- [imputation map recorded (actual assignment)](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L120-L121)
- [CSV writers write data only](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L244-L265)

## 2. WRK-REP-RERUN: random LDV draws with no seed discipline

`.impute_ldv_fill` draws `stats::rnorm(1L, mean = mu_j, sd = sd_prot[i])` per missing cell (Wrapper_Imputation_helpers.R L89-L103, rnorm at L97). A grep for `set.seed` finds no occurrence in `R/` (only in tests and one roxygen example line in Step1_Filter_Imputation.R L231), and no vignette/README/NEWS text documents a rerun procedure or seed ("reproducible" appears only as marketing prose at Vignette.Rmd L26, L80 and README.md L19). `test-impute_se.R` sets `set.seed(123)` once and calls `impute_se` twice (L43-L45) but the expectations (L51-L60) only check no-NAs, the imputation map and the imputed flag — never `X1 == X2`; since the RNG advances between calls the two assays would differ. `test-pipeline_plots.R` sets `set.seed(123)` before single runs (L34, L104) and never compares two runs. No test demonstrates identical reruns and no documented procedure exists; verdict ✗ stands.

- [random LDV draws](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L89-L103)
- [reproducibility test never compares runs](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-impute_se.R#L43-L61)
- [vignette reproducibility claim without a procedure](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L19-L27)

## 3. WRK-STD-EXTTEST: end-to-end tests on example data

`test-run_proteomics_pipeline.R` runs `run_proteomics_pipeline()` end-to-end on the shipped HaCaT extdata via `system.file("extdata", ...)` (L4-L13, run at L42-L54) and asserts the returned list structure and SE outputs (L57-L81); a second test asserts a clear error on missing files (L84-L100). `test-pipeline_plots.R` runs the pipeline with `plots = TRUE` (L34-L47) and asserts the contrast-keyed `effects` structure, `<stat>_<contrast>` rowData columns, and the written PDF/CSV side effects (L49-L81). These are regular tests in `tests/testthat/` with `Config/testthat/edition: 3` in DESCRIPTION. The repository has no `.github/`, no `CONTRIBUTING.md`, no `tests/README.md`, and no extended-test environment-variable switch (verified by find), so G5.10/G5.12 have no extended tests to apply to, and the criterion's requirement — end-to-end tests running the workflow on example data — is met. Verdict ✓ stands.

- [end-to-end run on example data](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-run_proteomics_pipeline.R#L1-L82)
- [end-to-end run with plots](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-pipeline_plots.R#L34-L81)

## 4. pre-execution parameter validation: .pp_validate_inputs()

`.pp_validate_inputs()` exists at Wrapper_Imputation_helpers.R L128-L223 exactly as cited: it checks file existence for pg_matrix and annotation, the `percent_missing` range, the output directory, the experiment name, duplicate annotation columns, and the required annotation columns (`file`, `sample`, `sample_name`, `condition` for the standard format; SDRF-specific checks otherwise). It is called first inside `run_proteomics_pipeline()` (Step6_Wrapper_Workflow.R L283-L286) before any import or processing. The cited documentation link (Vignette.Rmd L144-L149) describes the validator and its informative errors. The feature label matches: validation happens before execution. Confirmed.

- [.pp_validate_inputs()](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L128-L223)
- [called first in the wrapper](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L283-L286)
- [vignette documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L144-L149)

# Not run

- The "unclear" feature (full run from a configuration file) was not checked per the skill's step 5 (only found features and new features are checked). An independent grep nonetheless found no YAML/JSON/INI reader, config parser, or CLI option handling in `R/` or DESCRIPTION, consistent with the report.
- Whether two full-pipeline runs with a fixed user-supplied seed give identical outputs could not be checked: running the tool is disallowed and no test asserts equality across runs.
- The report's four Defects noticed were spot-verified against the pinned commit and all hold (roxygen L19-L27 vs NEWS 0.99.7 and the validator; vignette L144-L162 required-column list; README L41-L43 `colData(se)$block` vs the `block_var` parameter defaulting to `donor_id`; the non-comparing impute test), but defects are outside the template's verdict/feature checks.