---
title: "proteinbatcher — Transparency: adversary review"
author: "Wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteinbatcher
  part: transparency
  reviewed_report:
    harness: codex-cli 0.174.0
    model: GPT-6
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: TRN-PRV-VALUE
      outcome: "disputed"
      reason: "The cited evidence shows filtered, observed and imputed states all recorded across the returned objects; the ✗ asks for a single cell-level ledger the criterion does not require. See 1."
    - criterion: TRN-PRV-STEP
      outcome: "confirmed"
      reason: "No element of the returned list or written file carries the step parameters; only import metadata and the imputation map are recorded. See 2."
    - criterion: TRN-STD-REPRO
      outcome: "confirmed"
      reason: "The pinned checkout names no publication and makes no performance claim, so nothing for G1.5 to attach to. See 3."
  feature_checks:
    - label: "before-and-after imputation tables"
      outcome: "duplicate"
      reason: "The writers exist, but the transparency row \"per-value filtering and imputation provenance\" already covers recording which values were imputed. See 4."
    - label: "differential-abundance and interaction plots"
      outcome: "confirmed"
      reason: "The plots = TRUE branch exports main/common/interaction volcano PDFs and deregulograms; no part-list row covers result plots. See 5."
  not_run:
    - "Runtime behaviour (whether the CSVs, PDFs and imputation_map are produced as the source implies) was not checked; the tool and its dependencies were not installed and no test, example or vignette was executed."
    - "Whether an associated publication exists outside the pinned checkout (for example after Bioconductor acceptance) was not checked; only the supplied checkout was searched."
    - "The rendered content of the shipped PNG/PDF/XLSX example artefacts in inst/extdata was not inspected, being binary."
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

# Method

- Components cloned: ProteinBatcher at `ffbf19397bf870f036fd6920889c236a320c6e35` (`git init` + `fetch --depth 1` + `checkout --detach FETCH_HEAD`; `rev-parse HEAD` returns that SHA).
- Session read: the session is Codex JSONL with 111 records and 11 `exec` calls. It ran `cat`/`nl -ba` on `.agents/skills/qpda-review/SKILL.md`, `references/partlist.md`, `references/report-template.md`, `references/standards/general.md` (G1.5), then `git init`/`fetch`/`checkout`/`rev-parse` on the clone and `rg --files`, then `nl -ba` on `README.md`, `DESCRIPTION`, `NAMESPACE`, `R/Step6_Wrapper_Workflow.R`, `R/Step1_Filter_Imputation.R`, `R/Wrapper_Imputation_helpers.R`, `R/Step4_Volcano.R`, `R/Step5_Deregulogram.R`, `man/run_proteomics_pipeline.Rd`, `man/impute_se.Rd`, `man/filter_se_missing.Rd`, `vignettes/Vignette.Rmd`, `NEWS.md`, four testthat files, plus `rg` sweeps for publication/benchmark words and for `pdf(|write.csv|ggsave|render(|set.seed`. Two `rg` sweeps and a `ruby -ryaml` check on its own `report.md`, and a link-anchoring check, were the only other commands. Every file the report cites was in fact opened in the session's output; nothing of the tool was installed or run.
- Prompt check: "passed: the session's first user message equals the rendered prompt".
- Repository text: no instructions addressed to reviewers or agents were found. `vignettes/Vignette.Rmd` does contain reviewer-directed prose ("The reviewer specifically asked how ProteinBatcher relates to msqrob2", L64-68); it is ordinary comparison text, was not treated as an instruction, and does not change any verdict.

# Headline

Two of three verdict checks are confirmed and one is disputed: the ✗ on TRN-PRV-VALUE rests on a stricter reading of the criterion than its text supports, while the ✗ on TRN-PRV-STEP and the "not claimed" on TRN-STD-REPRO hold. No feature claim is false; of the two proposed new features one is a duplicate of an existing transparency row. The report's three defects were not re-litigated here, and the reviewer neither installed nor executed the tool.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TRN-PRV-VALUE | ✗ | disputed | The cited evidence shows filtered, observed and imputed states all recorded across the returned objects; the ✗ asks for a single cell-level ledger the criterion does not require. See 1. |
| TRN-PRV-STEP | ✗ | confirmed | No element of the returned list or written file carries the step parameters; only import metadata and the imputation map are recorded. See 2. |
| TRN-STD-REPRO | not claimed | confirmed | The pinned checkout names no publication and makes no performance claim, so nothing for G1.5 to attach to. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| before-and-after imputation tables | duplicate | The writers exist, but the transparency row "per-value filtering and imputation provenance" already covers recording which values were imputed. See 4. |
| differential-abundance and interaction plots | confirmed | The plots = TRUE branch exports main/common/interaction volcano PDFs and deregulograms; no part-list row covers result plots. See 5. |

# Details

## 1. TRN-PRV-VALUE: value history is recorded, though not in one ledger

The criterion reads "The output records each value's history (observed, filtered, imputed)"; it does not ask for one combined cell-level ledger. At the pin, the wrapper's return list holds `se_raw`, `se_filt`, `removed` and `se_imp` together. `filter_se_missing()` splits the rows exactly — `se_filt <- se[keep, ]`, `se_removed <- se[!keep, ]` — and returns a `removed` data.frame with `protein_id`, `gene_name` and a `reason` string that names the threshold rule, so every value of every filtered protein is identified and its rule stated. `impute_se()` builds `imp_map <- matrix("none", ...)` over retained proteins and samples, sets `"mean"`/`"ldv"` per filled cell, and `.impute_write_back()` stores it as `metadata(se_out)$imputation_map` plus a row-level `rowData$imputed` flag; the test asserts the map is present and that its values are only `"none"`, `"mean"`, `"ldv"`. So the three states are each recorded in the design, and the raw assay — returned alongside — resolves the one residual ambiguity the report notes, namely that samples with `NA` condition are excluded from imputation and left as `"none"`. The report's own detail section states all of this and then judges the verdict on the absence of an explicit cell-level *filtering* record; filtering is per protein by design (`rowMeans(!is.na(sub)) >= min_prop` per condition), so demanding a per-cell filtering record adds a requirement the criterion does not state. Disputed as an over-strict reading, not as a missed capability.

- [Filter splits rows and records the rule](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L134-L163)
- [Imputation map initialised over proteins by samples](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L249-L267)
- [Per-cell map stored on the output](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L105-L124)
- [Return list carries raw, filtered, removed and imputed together](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L364-L370)
- [Test asserts the map's values](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-impute_se.R#L50-L60)
- [Documented per-cell recording](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/impute_se.Rd#L40-L50)

## 2. TRN-PRV-STEP: no parameter record accompanies the output

I looked for a parameter record under several names and found none. The whole package writes only three files — `utils::write.csv` for the removed-protein table and the before/after matrices — and opens PDF devices twice; there is no `match.call`, `sessionInfo`, settings file or version stamp anywhere in `R/`. The metadata actually attached is limited to the import step (`log2transform`, `exp`, `lfq_type`, `exp_type`, `level`) and the imputation map. The wrapper's parameters that shape the analysis — `percent_missing`, `threshold`, `ldv_source`, `formula`, `reference_condition`, `tests`, `tests_interaction`, `paired`, `block_effect`, `block_var`, and the hard-coded `alpha = 0.05` and `lfc = 1` — are consumed at the call sites and then dropped; the return list is `se_raw`, `se_filt`, `removed`, `se_imp`, `effects`. Contrast names survive as list keys and the filtering rule survives inside the `reason` text, but the steps themselves and the rest of their parameters are not recorded with the output. The ✗ stands, and the cited ranges show what the report says they show.

- [Import metadata is the only attached run information](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L476-L484)
- [Parameters forwarded to the steps and then dropped](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L274-L321)
- [Return list](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L364-L370)
- [The only files written](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L244-L268)

## 3. TRN-STD-REPRO: no associated publication in the checkout

G1.5 applies when a tool makes performance results in associated publications. I searched the whole checkout, `inst/` included, for `citation|manuscript|preprint|publication|doi|journal|pmid|biorxiv|zenodo|paper|cite`: the only hit outside `.git` is `README.md` L5, "publication-ready volcano plots", which is not a publication reference. There is no `CITATION` file, and `DESCRIPTION` carries only `URL` and `BugReports` pointing at the GitHub repository. A second sweep for `faster|benchmark|accuracy|scalab|efficien|performance` finds no performance claim; the vignette's msqrob2 comparison explicitly disclaims methodological novelty ("we do not claim that flexible designs ... are unavailable elsewhere"). The report's cited ranges are accurate: `README.md` L1-21 describes workflow capabilities, `DESCRIPTION` L14-20 gives the description and links, `Vignette.Rmd` L212-256 is the parameterised HaCaT example, and L345-349 uses the shipped PNGs for illustration. "not claimed" is the right verdict at this pin.

- [README scope](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/README.md#L1-L21)
- [Description, URL and BugReports](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/DESCRIPTION#L14-L20)
- [Worked example parameters and pipeline call](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L212-L256)
- [Shipped figures used for illustration](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L345-L349)

## 4. before-and-after imputation tables: exists, but duplicates an existing row

`.pp_write_before_after()` binds the gene column to the filtered assay and to the imputed assay and writes `<experiment>_Imputation_before.csv` and `<experiment>_Imputation_after.csv`; the wrapper calls it at L300-L301. The cited evidence range shows exactly this, and `Vignette.Rmd` L300-L304 documents the two files as giving "the protein-by-sample matrix immediately before and after imputation, allowing a direct before/after comparison for quality control". The label is neutral and the implementation does what it says, so this is not a false claim. It is nonetheless a duplicate: the transparency part already has the row "per-value filtering and imputation provenance", scoped "Records which individual values were removed or imputed during processing", and the before/after CSVs are a file rendering of that same information — which values were `NA` before and filled after — without adding per-value method labels, which the in-object `imputation_map` already supplies. (Separately, the vignette's claim that these CSVs ship precomputed is wrong: `inst/extdata` holds `HaCaT_filtered_out_proteins.xlsx` and `HaCaT_Imputation_step.xlsx`, not the named CSVs. That is the report's own defect, not a reason to reject the feature.)

- [Before/after CSV writers](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L253-L268)
- [Called by the wrapper](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L291-L301)
- [Vignette description of the two tables](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L300-L304)

## 5. differential-abundance and interaction plots: confirmed and not duplicated

The `if (plots)` branch of `run_proteomics_pipeline()` calls `.pp_export_volcano_tables()` for the `all_common_effect` and `common_effect` slots, then for `interaction_effect` when interaction tests are requested, and adds `plot_deregulogram()` when the inferred interaction factor has exactly two levels. The helper opens a PDF per contrast and draws `plot_volcano_customized(..., plot = TRUE)`; `plot_deregulogram()` writes `<experiment>_Deregulogram_<contrast>_<factor>.pdf`. So the label matches what the code produces: differential-abundance volcano plots and interaction plots/deregulograms, gated by `plots = TRUE` and documented at `man/run_proteomics_pipeline.Rd` L185-L188 ("Optional reporting (plots = TRUE): exports volcano plots and tables ... and generates deregulograms"). I checked the whole part list for an existing row that covers result plots — the transparency rows are per-step visual QC and an HTML/PDF analysis report, and `differential_expression` has a row for testing but none for plotting — so nothing covers it and the proposal is not a duplicate.

- [Plots gated on `plots = TRUE`](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L322-L359)
- [Volcano helper writes one PDF per contrast](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step4_Volcano.R#L194-L209)
- [Deregulogram PDF export](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step5_Deregulogram.R#L159-L164)
- [Manual documents the optional reporting](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/run_proteomics_pipeline.Rd#L185-L188)

# Not run

- Runtime behaviour (whether the CSVs, PDFs and imputation_map are produced as the source implies) was not checked; the tool and its dependencies were not installed and no test, example or vignette was executed.
- Whether an associated publication exists outside the pinned checkout (for example after Bioconductor acceptance) was not checked; only the supplied checkout was searched.
- The rendered content of the shipped PNG/PDF/XLSX example artefacts in inst/extdata was not inspected, being binary.