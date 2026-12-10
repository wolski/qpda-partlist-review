---
title: "proteinbatcher — transparency: AI-assisted part review"
author: "qpda run operator (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: proteinbatcher
  part: transparency
  components:
    - name: ProteinBatcher
      repository: https://github.com/bioc/ProteinBatcher
      version: ffbf19397bf870f036fd6920889c236a320c6e35
      commit: ffbf19397bf870f036fd6920889c236a320c6e35
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: TRN-PRV-VALUE
      verdict: "✓"
      reason: "Per-cell imputation provenance (metadata(imputation_map), rowData(imputed)) plus a removed-protein table with reasons and before/after imputation matrices are recorded with the output. See 1."
    - criterion: TRN-PRV-STEP
      verdict: "✗"
      reason: "Intermediate objects per step are returned, but no processing-step parameters (percent_missing, threshold, ldv_source, formula, tests) are recorded with the output. See 2."
    - criterion: TRN-STD-REPRO
      verdict: "not claimed"
      reason: "No publication is cited anywhere in the repository, so there are no published results to reproduce. See 3."
  features:
    - label: per-value filtering and imputation provenance
      status: found
      implementation: "impute_se() records a per-cell imputation_map (none/mean/ldv) in metadata(se) and a per-protein imputed flag in rowData(se); filter_se_missing() returns a removed-protein table with a reason column; run_proteomics_pipeline() returns se_raw/se_filt/removed/se_imp and writes <experiment>_filtered_out_proteins.csv and <experiment>_Imputation_before/after.csv"
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L108-L124, https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L151-L163, https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L291-L301"
      documentation: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L184-L185, https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L293-L304"
    - label: automated per-step visual QC
      status: not found
    - label: analysis report (HTML or PDF)
      status: not found
  new_features:
    - label: "visual marking of imputed features in result plots"
      implementation: "plot_volcano_customized(name_imputed = 'imputed') colours significant points by imputation status"
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Volcano_helpers.R#L33-L58"
      documentation: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step4_Volcano.R#L21-L23"
  defects:
    - summary: "Vignette states run_proteomics_pipeline() with plots = FALSE 'does not write any files', but the CSV writers for the removed-protein table and the before/after imputation matrices are called unconditionally, outside the plots branch"
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L238-L241 vs https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L291-L301"
    - summary: "Vignette claims the package ships precomputed copies of HaCaT_filtered_out_proteins.csv, HaCaT_Imputation_before.csv and HaCaT_Imputation_after.csv in inst/extdata, but at this commit inst/extdata contains no CSV files (only HaCaT_filtered_out_proteins.xlsx and HaCaT_Imputation_step.xlsx)"
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L295-L318"
  not_run:
    - "Nothing was executed; the pipeline was only read. Whether the unconditional CSV writes in run_proteomics_pipeline() actually succeed at runtime (e.g. when path_output is not writable) was not checked."
    - "The presence of the precomputed example CSV tables at Bioconductor build time could not be checked beyond this commit's inst/extdata contents."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteinbatcher
> Part: transparency
> Components, each to be cloned at the given version:
> - ProteinBatcher: https://github.com/bioc/ProteinBatcher at ffbf19397bf870f036fd6920889c236a320c6e35
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin (`<repository>/skills/qpda-review`).

# Method

- Components cloned: ProteinBatcher at ffbf19397bf870f036fd6920889c236a320c6e35 (`git init -q src/ProteinBatcher && git -C src/ProteinBatcher fetch -q --depth 1 <url> <sha> && git -C src/ProteinBatcher checkout -q --detach FETCH_HEAD && git -C src/ProteinBatcher rev-parse HEAD`, exit 0)
- Commands run, verbatim, with their exit status:
  - `git init -q src/ProteinBatcher && git -C src/ProteinBatcher fetch -q --depth 1 https://github.com/bioc/ProteinBatcher ffbf19397bf870f036fd6920889c236a320c6e35 && git -C src/ProteinBatcher checkout -q --detach FETCH_HEAD && git -C src/ProteinBatcher rev-parse HEAD` — 0
  - `ls -R src/ProteinBatcher | head -100` — 0
  - `wc -l src/ProteinBatcher/R/*.R src/ProteinBatcher/vignettes/Vignette.Rmd src/ProteinBatcher/README.md` — 0
  - `grep -rn "sessionInfo\|rlang::call\|match.call\|metadata(" src/ProteinBatcher/R src/ProteinBatcher/vignettes src/ProteinBatcher/README.md src/ProteinBatcher/DESCRIPTION` — 0
  - `grep -rn "write\|saveRDS\|rmarkdown\|render(" src/ProteinBatcher/R` — 0
  - `grep -n "imputation_map\|imputed\|removed" src/ProteinBatcher/tests/testthat/test-impute_se.R src/ProteinBatcher/tests/testthat/test-filter_se_missing.R src/ProteinBatcher/tests/testthat/test-run_proteomics_pipeline.R src/ProteinBatcher/tests/testthat/test-wrapper_imputation_helpers.R` — 0
  - `grep -rn "imputed\|colour\|color" src/ProteinBatcher/R/Volcano_helpers.R; grep -rn "name_imputed" src/ProteinBatcher/R; head -40 src/ProteinBatcher/NEWS.md` — 0
  - `grep -rni "doi\|preprint\|manuscript\|publication\|paper\|cite\|citation\|bibtex" src/ProteinBatcher --include="*.md" --include="*.Rmd" --include="DESCRIPTION" --include="NAMESPACE"` — 0 (single hit: "publication-ready volcano plots" in README)
  - `grep -n "does not write any files\|Filtering and imputation summary tables\|precomputed copies\|HaCaT_filtered_out_proteins.csv\|fully transparent" src/ProteinBatcher/vignettes/Vignette.Rmd; ls src/ProteinBatcher/inst/extdata | grep -i csv` — 1 (no CSV files in inst/extdata)
  - several `nl -ba ... | sed -n` line-numbered reads of the cited files — 0
  - `env | grep -i "^PI_"` — 0
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

ProteinBatcher's transparency story is carried by its pipeline wrapper: `run_proteomics_pipeline()` returns and writes out per-step intermediates — a removed-protein table with reasons, before/after imputation matrices — and `impute_se()` attaches a per-cell `imputation_map` (`"none"|"mean"|"ldv"`) plus a per-protein `imputed` flag to the imputed `SummarizedExperiment`. Per-value provenance is therefore well covered; what is missing is any record of the processing-step parameters with the output, and there is no automated per-step visual QC and no HTML/PDF analysis report. The tool cites no publication, so the publication-reproducibility criterion is not claimed.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TRN-PRV-VALUE | ✓ | Per-cell imputation provenance, a removed-protein table with reasons, and before/after matrices are recorded with the output. See 1. |
| TRN-PRV-STEP | ✗ | Step intermediates are returned, but step parameters are not recorded anywhere with the output. See 2. |
| TRN-STD-REPRO | not claimed | No publication is cited in the repository. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| per-value filtering and imputation provenance | found | [`impute_se()` / `filter_se_missing()` / `run_proteomics_pipeline()`](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L291-L301), [documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L293-L304) |
| automated per-step visual QC | not found | |
| analysis report (HTML or PDF) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| visual marking of imputed features in result plots | [`plot_volcano_customized(name_imputed = ...)`](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Volcano_helpers.R#L33-L58) |

# Details

## 1. TRN-PRV-VALUE: per-value history is recorded in the output objects

`impute_se()` builds a per-cell matrix `imp_map` initialised to `"none"` and fills it with `"mean"` or `"ldv"` as values are imputed ([Step1_Filter_Imputation.R L258-L266](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L258-L266), [Wrapper_Imputation_helpers.R L37-L57, L92-L103](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L37-L103)). `.impute_write_back()` stores it as `metadata(se)$imputation_map` and adds a row-level `rowData(se)$imputed` flag ([Wrapper_Imputation_helpers.R L108-L124](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L108-L124)); the roxygen docs state this explicitly ([Step1_Filter_Imputation.R L184-L185](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L184-L185)) and the behaviour is asserted in tests ([test-impute_se.R L53-L60](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-impute_se.R#L53-L60), [test-run_proteomics_pipeline.R L76-L81](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-run_proteomics_pipeline.R#L76-L81)). The downstream limma step consumes this map ([test_limma_helpers.R L27-L35](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L27-L35)), so the recorded provenance is also load-bearing, not decorative.

For filtering, `filter_se_missing()` returns a `removed` data frame with `protein_id`, `gene_name` and a `reason` string naming the failed threshold ([Step1_Filter_Imputation.R L151-L163](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L151-L163)). Note that filtering operates on whole proteins (rows), so the filter provenance is per protein rather than per individual value; the values of removed proteins are still recoverable from the returned `se_raw`. `run_proteomics_pipeline()` returns `se_raw`, `se_filt`, `removed`, `se_imp` and `effects` ([Step6_Wrapper_Workflow.R L364-L370](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L364-L370)) and additionally writes `<experiment>_filtered_out_proteins.csv` and `<experiment>_Imputation_before.csv` / `<experiment>_Imputation_after.csv` ([Step6_Wrapper_Workflow.R L291-L301](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L291-L301), [Wrapper_Imputation_helpers.R L244-L269](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L244-L269)), documented in the vignette as making preprocessing "fully transparent" ([Vignette.Rmd L293-L304](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L293-L304)). Together this records, for every value, whether it was observed, part of a filtered-out protein (with reason), or imputed (with method). Criterion met.

## 2. TRN-PRV-STEP: step parameters are not recorded with the output

The pipeline's steps are traceable as objects: `run_proteomics_pipeline()` returns the raw, filtered and imputed `SummarizedExperiment`s and the organised effects ([Step6_Wrapper_Workflow.R L364-L370](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L364-L370)). However, the criterion requires that each processing step *and its parameters* be recorded with the output. The parameters that define the steps — `percent_missing`, `threshold`, `ldv_source`, `formula`, `tests`, `tests_interaction`, `reference_condition`, `paired`, `block_effect`, `block_var` ([Step6_Wrapper_Workflow.R L274-L282](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L274-L282)) — are not written to any returned object or to disk. A search for `sessionInfo`, `match.call` and `metadata(` writes found only the `imputation_map` and the import-time fields set in `make_se_customized()` (`log2transform`, `exp`, `lfq_type`, `exp_type`, `level`; [Wrapper_Imputation_helpers.R L482-L483](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L482-L483)) — none of the pipeline step parameters. A user who saves `res$se_imp` cannot recover from the object what filter threshold, imputation strategy or design formula produced it. Half of the criterion (steps as objects) is met; the parameter recording is not, so the verdict is ✗.

## 3. TRN-STD-REPRO: no publication to reproduce

G1.5 applies "where software supports a publication". A search of the README, DESCRIPTION, vignette and NEWS for any paper, preprint, DOI or citation found nothing (the only hit is the phrase "publication-ready volcano plots" in the README, [README.md L5](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/README.md#L5)); [DESCRIPTION](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/DESCRIPTION) lists no publication and [NEWS.md](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/NEWS.md) records only the Bioconductor submission. With no associated publication claiming results, the criterion is not claimed.

# Defects noticed

- The vignette states that with `plots = FALSE` the pipeline "does not write any files" ([Vignette.Rmd L238-L241](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L238-L241)), but `.pp_write_filtered()` and `.pp_write_before_after()` are called unconditionally in `run_proteomics_pipeline()`, before the `if (plots)` branch ([Step6_Wrapper_Workflow.R L291-L301](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L291-L301)); the three CSVs are therefore written even with `plots = FALSE`. (The `@param plots` doc, [Step6_Wrapper_Workflow.R L163-L164](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L163-L164), is consistent with the code in that respect.)
- The vignette claims "the package ships precomputed copies of these tables as example outputs" — `HaCaT_filtered_out_proteins.csv`, `HaCaT_Imputation_before.csv`, `HaCaT_Imputation_after.csv` ([Vignette.Rmd L295-L318](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L295-L318)) — but `inst/extdata` at this commit contains no CSV files; it holds `HaCaT_filtered_out_proteins.xlsx` and `HaCaT_Imputation_step.xlsx` instead. The vignette chunks guard with `nzchar(system.file(...))` so they silently skip.

# Not run

- The tool was not executed; in particular it was not checked at runtime whether the unconditional CSV writes succeed or how they behave when `path_output` is not writable.
- Whether precomputed example tables exist in a Bioconductor build beyond this commit's `inst/extdata` contents could not be checked.
- Nothing else was skipped: all three criteria and all three feature rows of the part were examined in the documentation, source and tests.