---
title: "msdap — Summarisation: AI-assisted part review"
author: "qpda part-review operator (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: msdap
  part: summarisation
  components:
    - name: msdap
      repository: https://github.com/ftwkoopmans/msdap
      version: 8af39053b3b0df82601ee63d75eda275b7cedf6a
      commit: 8af39053b3b0df82601ee63d75eda275b7cedf6a
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: SUM-STD-DOC
      verdict: "✗"
      reason: "Methods are described, but sum, Tukey's median polish and MaxLFQ carry no primary literature reference and no statement of assumptions. See 1."
    - criterion: SUM-UNB-LABELS
      verdict: "✓"
      reason: "Rollup entry points take only peptide_id, protein_id, sample_id and intensity; no group label enters the step. See 2."
    - criterion: SUM-PRV-LINK
      verdict: "✗"
      reason: "Outputs keep only aggregated protein values; peptide membership is dropped, and only a per-protein peptide count (npep) is retained. See 3."
    - criterion: SUM-STD-TEST
      verdict: "✗"
      reason: "No test exercises the rollup methods against known results or edge cases (single peptide, all missing). See 4."
  features:
    - label: sum or top-N
      status: "found"
      implementation: "rollup_pep2prot(rollup_algorithm = \"sum\") / rollup_pep2prot_summation(); exposed via dea(rollup_algorithm = \"sum\") and analysis_quickstart(rollup_algorithm = ...)"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L41-L83"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/rollup_pep2prot.Rd#L14-L25"
    - label: median polish or Tukey's median polish
      status: "found"
      implementation: "rollup_pep2prot(rollup_algorithm = \"tukey_median\") / rollup_pep2prot_tmp(), using stats::medpolish per protein"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L94-L146"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/rollup_pep2prot_tmp.Rd#L16-L18"
    - label: MaxLFQ
      status: "found"
      implementation: "rollup_pep2prot(rollup_algorithm = \"maxlfq\" | \"maxlfq_diann\") / rollup_pep2prot_maxlfq(), delegating to iq::fast_MaxLFQ or diann::diann_maxlfq"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L163-L208"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/rollup_pep2prot_maxlfq.Rd#L23-L27"
    - label: robust linear model per protein
      status: "found"
      implementation: "de_msqrobsum_msqrob(use_peptide_model = FALSE) (dea_algorithm \"msqrobsum\"): MSnbase::combineFeatures(fun = \"robust\") plus the MSqRobSum summarizeRobust() robust regression (MASS::rlm on sample + peptide effects per protein)"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/msqrobsum__bugfix.R#L204-L232"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L20"
    - label: peptide-level model without summarisation
      status: "found"
      implementation: "de_msqrobsum_msqrob(use_peptide_model = TRUE) (dea_algorithm \"msqrob\"): msqrobsum(mode = \"msqrob\"), which skips the summarisation step and fits a mixed model on peptide-level data; also internal de_msqrob_customformula()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L443-L446"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L18"
  new_features: []
  defects:
    - summary: "tests/testthat/test_dea_reproducibility.R calls msdap::eset_from_peptides_to_proteins, msdap::de_interface_ebayes and an input_intensities_are_log2 argument that do not exist in R/ or man/ at this commit; de_msqrobsum_msqrob now requires model_matrix and model_matrix_result_prop"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_dea_reproducibility.R#L9-L11"
    - summary: "tests/testthat/test_pipeline-vs-msqrob.R calls msdap::dea(..., algo_de = \"msqrob\") but dea()'s parameter is dea_algorithm (algo_de is not a prefix of it, so the call cannot match)"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msqrob.R#L76"
  not_run:
    - "msdap and its tests were not installed or executed (skill rule: read-only review), so it was not verified at runtime that the stale test calls in the Defects list actually error"
    - "runtime behaviour of the vendored msqrobsum code and of the external iq/diann MaxLFQ implementations was not checked; only their call sites and the vendored source were read"
    - "the generated PDF QC report (inst/rmd/report.Rmd) was not rendered; only its use of rollup_pep2prot was read"
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: msdap
> Part: summarisation
> Components, each to be cloned at the given version:
> - msdap: https://github.com/ftwkoopmans/msdap at 8af39053b3b0df82601ee63d75eda275b7cedf6a
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin at <repository>/skills/qpda-review.

# Method

- Components cloned: msdap at 8af39053b3b0df82601ee63d75eda275b7cedf6a
- Commands run, verbatim, with their exit status:
  - `git init -q src/msdap && git -C src/msdap fetch -q --depth 1 https://github.com/ftwkoopmans/msdap 8af39053b3b0df82601ee63d75eda275b7cedf6a && git -C src/msdap checkout -q --detach FETCH_HEAD && git -C src/msdap rev-parse HEAD` — exit 0, printed the commit SHA
  - `ls src/msdap`, `find src/msdap/tests src/msdap/examples src/msdap/inst -type f` — exit 0
  - `grep -rn ...` / `nl -ba ... | sed -n ...` over R/, man/, tests/, README.md, inst/rmd/report.Rmd — exit 0 (multiple read-only inspection commands)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

MS-DAP rolls precursor/peptide values up to proteins in two places: a standalone `rollup_pep2prot()` family (sum, Tukey's median polish, and MaxLFQ via the iq or DIA-NN implementations) used by the eBayes/DEqMS/limpa DEA paths and by exported protein matrices, and the vendored MSqRobSum/MSqRob machinery (robust-regression rollup, or a peptide-level mixed model with no summarisation at all). All five feature rows of the part are found. The verdicts are mixed: rollup is group-label-free (✓), but the methods lack primary references (✗), protein outputs do not keep a link to the contributing peptides (only peptide counts, ✗), and no test exercises the rollup methods against known results or edge cases (✗).

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| SUM-STD-DOC | ✗ | Methods described but no primary references or assumptions for sum / median polish / MaxLFQ. See 1. |
| SUM-UNB-LABELS | ✓ | No group label enters any rollup entry point. See 2. |
| SUM-PRV-LINK | ✗ | Only aggregated values kept; peptide membership dropped, only npep counts retained. See 3. |
| SUM-STD-TEST | ✗ | No correctness or edge-case tests for the rollup methods. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| sum or top-N | found | [rollup_pep2prot(rollup_algorithm = "sum") / rollup_pep2prot_summation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L41-L83), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/rollup_pep2prot.Rd#L14-L25). Sum only; no top-N rollup exists (top-N selection in msdap lives in the filtering part, not in rollup). |
| median polish or Tukey's median polish | found | [rollup_pep2prot_tmp (stats::medpolish per protein)](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L94-L146), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/rollup_pep2prot_tmp.Rd#L16-L18) |
| MaxLFQ | found | [rollup_pep2prot_maxlfq (iq::fast_MaxLFQ or diann::diann_maxlfq)](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L163-L208), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/rollup_pep2prot_maxlfq.Rd#L23-L27) |
| robust linear model per protein | found | [de_msqrobsum_msqrob(use_peptide_model = FALSE) → summarizeRobust (MASS::rlm)](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/msqrobsum__bugfix.R#L204-L232), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L20) |
| peptide-level model without summarisation | found | [de_msqrobsum_msqrob(use_peptide_model = TRUE), msqrob mode](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L443-L446), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L18) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| (none) | |

# Details

## 1. SUM-STD-DOC: methods documented, but without primary references or assumptions

The rollup family is documented in roxygen and man pages: `rollup_pep2prot()` explains what each option does ("the 'classic' strategy of summing all peptides per protein (non-log values)", "Tukey's median polish algorithm", MaxLFQ), and the wrapper is exposed through `dea(rollup_algorithm = ...)` and `analysis_quickstart(rollup_algorithm = ...)`. However, G1.0 asks for at least one primary reference from published literature per method, and none is given for sum, Tukey's median polish, or MaxLFQ: the only citations in the MaxLFQ documentation are links to the iq and DIA-NN software repositories, not papers, and no Tukey (1977) or MaxLFQ (Navas-Torres et al. 2016) reference appears anywhere in R/ or man/. The vendored MSqRob/MSqRobSum documentation does cite PMIDs (PMID:26566788, PMID:32321741), so the criterion is partly met on that path, but not for the standalone rollup methods. Method assumptions (e.g. the additive peptide/sample model behind median polish, the ratio-based model MaxLFQ optimises, how zeros and NAs are treated) are not documented as assumptions; only the `intensity_is_log2` input convention is. Hence ✗.

- [rollup_pep2prot roxygen and options](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L1-L30)
- [man/rollup_pep2prot.Rd](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/rollup_pep2prot.Rd#L14-L25)
- [MaxLFQ documentation cites only software repositories](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/rollup_pep2prot_maxlfq.Rd#L23-L27)
- [MSqRob/MSqRobSum documentation with PMIDs (partly met)](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L18-L20)

## 2. SUM-UNB-LABELS: group labels do not enter summarisation

I traced every rollup entry point. `rollup_pep2prot`, `rollup_pep2prot_summation`, `rollup_pep2prot_tmp` and `rollup_pep2prot_maxlfq` take a long-format tibble whose required columns are `peptide_id`, `protein_id`, `sample_id`, `intensity`; no condition, group or contrast variable appears in any signature or in the function bodies, which pivot and aggregate per protein over samples only. The call site in `dea()` selects only `sample_id, protein_id, peptide_id, sequence_plain, sequence_modified, detect, intensity` before rolling up (the sequence and detect columns are not used by the rollup functions). The MSqRobSum robust rollup is likewise label-free: `summarizeRobust()` fits `~ -1 + sample + feature` per protein (sample and peptide effects only, no condition term), and `MSnbase::combineFeatures(fun = "robust", groupBy = protein_id)` groups by protein only. The contrast/group information enters only in the subsequent statistical model, not in summarisation. Verdict ✓.

- [rollup_pep2prot wrapper, options and validation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L11-L30)
- [rollup_pep2prot_summation body](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L41-L83)
- [dea(): peptide subset passed to rollup contains no group variable](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L210-L229)
- [summarizeRobust(): sample + peptide effects only](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/msqrobsum__bugfix.R#L204-L232)

## 3. SUM-PRV-LINK: protein values do not keep their peptide links

The rollup outputs are pure aggregates: `rollup_pep2prot_summation` and `rollup_pep2prot_tmp` return a long tibble with `protein_id, sample_id, intensity` (or a protein×sample matrix), and `rollup_pep2prot_maxlfq` likewise; the contributing peptide identities are dropped at the pivot/aggregate step. Downstream, `dea()` computes only a *count* of distinct peptides per protein and stores it as `npep` in the protein ExpressionSet's fData, and `get_protein_matrix()` similarly returns the matrix plus an `npep` count vector; `export_protein_abundance_matrix()` writes protein-level tables with gene metadata but no peptide linkage. A peptide count is not a link: from a protein value alone one cannot recover which precursors/peptides produced it. The criterion is therefore not met by the documented design. Verdict ✗.

- [rollup outputs are protein×sample aggregates](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L138-L146)
- [dea(): only npep counts attached to the protein eset](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L226-L229)
- [get_protein_matrix(): matrix + peptide counts, no membership](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dataset.R#L298-L311)
- [export_protein_abundance_matrix(): protein-level table output](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/export_data_tables.R#L82-L109)

## 4. SUM-STD-TEST: no correctness or edge-case tests for the rollup methods

The test suite (`tests/testthat/`) contains test_fragpipe_parser.R, test_dea_reproducibility.R, test_pipeline-vs-msqrob.R, test_filtering.R, test_normalization.R, test_normalization_reproducibility.R and test_pipeline-vs-msempire.R. None of them calls `rollup_pep2prot*`: a grep for `rollup|maxlfq|tukey|medpolish` over tests/ finds only commented-out exploratory lines. The code does handle the relevant edge cases — `rollup_pep2prot_tmp` has an explicit single-peptide branch (`if(length(rows) == 1)`) and filters non-finite intensities, and `summarizeRobust()` short-circuits single-peptide proteins — but no test asserts any rollup method against known results (G5.4) or exercises single-peptide / all-missing inputs (G5.8a, G5.8c). The closest test, test_pipeline-vs-msqrob.R, compares the msqrob DEA path (mode = "msqrob"), which skips summarisation entirely, against the upstream package. The remaining reproducibility test is stale: it calls `msdap::eset_from_peptides_to_proteins`, `msdap::de_interface_ebayes` and an `input_intensities_are_log2` argument that do not exist anywhere in R/ or man/ at this commit (see Defects noticed). Verdict ✗.

- [the only mentions of rollup inside tests/ are commented-out exploratory code](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/exploration/msempire_debug_false_negative_results.R#L35-L41) (grep over tests/ for `rollup|maxlfq|tukey|medpolish`; full listing of test files in the Method section)
- [single-peptide branch in rollup_pep2prot_tmp (untested)](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L115-L127)
- [test_pipeline-vs-msqrob.R compares the msqrob (no-summarisation) path](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msqrob.R#L114-L117)
- [stale test_dea_reproducibility.R calls](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_dea_reproducibility.R#L9-L11)

# Defects noticed

- `tests/testthat/test_dea_reproducibility.R` (lines 9–11) calls `msdap::de_interface_ebayes`, `msdap::eset_from_peptides_to_proteins` and passes `input_intensities_are_log2 = T` to `de_msqrobsum_msqrob` and `de_msempire`; none of these exist in R/ or man/ at this commit — `de_msqrobsum_msqrob` now has signature `(eset, model_matrix, model_matrix_result_prop, use_peptide_model, random_variables)`. The tests contradict the current code. ([link](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_dea_reproducibility.R#L9-L11))
- `tests/testthat/test_pipeline-vs-msqrob.R` line 76 calls `msdap::dea(dataset, qval_signif = 0.01, algo_de = "msqrob")`, but `dea()`'s parameter is `dea_algorithm`; `algo_de` is not a prefix of it, so R's partial matching cannot rescue the call. ([link](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msqrob.R#L76))

# Not run

- msdap and its tests were not installed or executed (skill rule: read-only review), so it was not verified at runtime that the stale test calls listed under Defects actually error.
- Runtime behaviour of the vendored msqrobsum code and of the external iq/diann MaxLFQ implementations was not checked; only their call sites and the vendored source were read.
- The generated PDF QC report (inst/rmd/report.Rmd) was not rendered; only its use of `rollup_pep2prot` was read.
- No probes or experiments were written to hunt for bugs beyond the documented design (skill rule).