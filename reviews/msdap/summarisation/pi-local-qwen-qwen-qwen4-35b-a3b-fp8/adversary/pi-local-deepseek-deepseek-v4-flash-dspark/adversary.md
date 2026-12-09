---
title: "msdap — Summarisation: adversary review"
author: "qpda adversary-review operator (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: msdap
  part: summarisation
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: SUM-STD-DOC
      outcome: "confirmed"
      reason: "The standalone rollup methods (sum, Tukey's median polish, MaxLFQ) carry no primary literature reference and no assumptions statement; only the MSqRob/MSqRobSum path cites PMIDs. See 1."
    - criterion: SUM-UNB-LABELS
      outcome: "confirmed"
      reason: "Every rollup entry point takes only peptide_id/protein_id/sample_id/intensity and the dea() call site and summarizeRobust() pass no group label into the step. See 2."
    - criterion: SUM-PRV-LINK
      outcome: "confirmed"
      reason: "Rollup outputs are pure aggregates and downstream only keeps a per-protein peptide count (npep); no peptide membership is retained. See 3."
    - criterion: SUM-STD-TEST
      outcome: "confirmed"
      reason: "No test exercises the rollup methods against known results or edge cases; grep over tests/ finds only commented-out exploratory lines. See 4."
  feature_checks:
    - label: sum or top-N
      outcome: "confirmed"
      reason: "rollup_pep2prot_summation exists at rollup.R#L41-L83 and is exposed via rollup_algorithm=\"sum\" in rollup_pep2prot(), dea() and analysis_quickstart(); no top-N rollup exists (top-N lives in the filtering part). See 5."
    - label: median polish or Tukey's median polish
      outcome: "confirmed"
      reason: "rollup_pep2prot_tmp at rollup.R#L94-L146 applies stats::medpolish per protein, and the man page describes it. See 6."
    - label: MaxLFQ
      outcome: "confirmed"
      reason: "rollup_pep2prot_maxlfq at rollup.R#L163-L208 delegates to iq::fast_MaxLFQ or diann::diann_maxlfq; the man page documents the two implementations. See 7."
    - label: robust linear model per protein
      outcome: "confirmed"
      reason: "de_msqrobsum_msqrob(use_peptide_model=FALSE) uses MSnbase::combineFeatures(fun=\"robust\") plus summarizeRobust() (MASS::rlm on sample+feature effects) at msqrobsum__bugfix.R#L204-L232. See 8."
    - label: peptide-level model without summarisation
      outcome: "confirmed"
      reason: "de_msqrobsum_msqrob(use_peptide_model=TRUE) calls msqrobsum(mode=\"msqrob\"), which skips summarisation and fits a peptide-level model, at stats_differential_abundance.R#L443-L446. See 9."
  not_run:
    - "The tool and its tests were not installed or executed (read-only rule), so it was not verified at runtime that the stale test calls in the report's Defects list actually error; the defects were only source-traced."
    - "Runtime behaviour of the vendored msqrobsum code and of the external iq/diann MaxLFQ implementations was not checked; only call sites and vendored source were read."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: msdap
> Part: summarisation
> Components, each to be cloned at the given version:
> - msdap: https://github.com/ftwkoopmans/msdap at 8af39053b3b0df82601ee63d75eda275b7cedf6a
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: msdap at 8af39053b3b0df82601ee63d75eda275b7cedf6a (checkout confirmed to the pinned SHA via `git rev-parse HEAD`)
- Session read: the producing session used the qpda-review skill, cloned msdap, and read `R/rollup.R`, `R/msqrobsum__bugfix.R`, `R/stats_differential_abundance.R`, `R/dataset.R`, `R/dea.R`, `R/export_data_tables.R`, `R/quickstart.R`, `R/filter_peptides.R`, `tests/testthat/test_dea_reproducibility.R`, `tests/testthat/test_pipeline-vs-msqrob.R`, `tests/testthat.R`, `tests/exploration/msempire_debug_false_negative_results.R`, and the man pages `rollup_pep2prot.Rd`, `rollup_pep2prot_summation.Rd`, `rollup_pep2prot_tmp.Rd`, `rollup_pep2prot_maxlfq.Rd`, `de_msqrobsum_msqrob.Rd`; it ran read-only `grep`/`nl -ba | sed -n`/`find`/`ls` commands over `R/`, `man/`, `tests/`, `README.md` and `inst/rmd/report.Rmd`. It did not install or execute the tool.
- Prompt check: passed — `passed: the session's first user message equals the rendered prompt`

# Headline

All four verdicts and all five found-feature rows of the reviewed report were confirmed against the code at the pinned commit; no verdict was disputed and no feature was a false claim. The report's citations all point to code that exists and says what the report says, and every cited link was actually opened in the producing session. The two "Defects noticed" items (stale test calls to non-existent functions/parameters) were also independently verified as accurate.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| SUM-STD-DOC | ✗ | confirmed | No primary reference or assumptions for sum / Tukey's median polish / MaxLFQ. See 1. |
| SUM-UNB-LABELS | ✓ | confirmed | No group label enters any rollup entry point. See 2. |
| SUM-PRV-LINK | ✗ | confirmed | Outputs keep only aggregates and an npep count, no peptide membership. See 3. |
| SUM-STD-TEST | ✗ | confirmed | No rollup correctness or edge-case test exists. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| sum or top-N | confirmed | Sum rollup implemented and documented; top-N rollup absent (correctly noted as filtering-part). See 5. |
| median polish or Tukey's median polish | confirmed | rollup_pep2prot_tmp uses stats::medpolish per protein. See 6. |
| MaxLFQ | confirmed | rollup_pep2prot_maxlfq delegates to iq::fast_MaxLFQ or diann::diann_maxlfq. See 7. |
| robust linear model per protein | confirmed | summarizeRobust (MASS::rlm) via de_msqrobsum_msqrob(use_peptide_model=FALSE). See 8. |
| peptide-level model without summarisation | confirmed | msqrobsum(mode="msqrob") skips summarisation. See 9. |

# Details

## 1. SUM-STD-DOC: methods documented but without primary references or assumptions

The criterion (G1.0, G1.3) requires a primary reference per method. I re-read the roxygen in `R/rollup.R` and the generated man pages. `rollup_pep2prot.Rd` (L14-L25), `rollup_pep2prot_summation.Rd`, `rollup_pep2prot_tmp.Rd` and `rollup_pep2prot_maxlfq.Rd` describe the algorithms but contain no academic citation; the only references in the MaxLFQ page are the iq and DIA-NN GitHub repository links. A repo-wide grep for `tukey|medpolish` and for MaxLFQ with citation terms (`navas|cox|2016|doi|PMID|et al`) returned nothing beyond code comments and repo links. The MSqRob/MSqRobSum path does cite PMIDs (dea.R L18/L20, de_msqrobsum_msqrob.Rd L31), but that is a different path. So the verdict ✗ is supported.

- [rollup_pep2prot_maxlfq.Rd: only software repository links](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/rollup_pep2prot_maxlfq.Rd#L23-L27)
- [dea.R: MSqRob/MSqRobSum path cites PMIDs](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L18-L20)

## 2. SUM-UNB-LABELS: no group label enters summarisation

The four rollup entry points accept a long tibble whose required columns are `peptide_id, protein_id, sample_id, intensity` (rollup.R L11, L41, L94, L163). The `dea()` call site subsets `dataset$peptides` to `sample_id, protein_id, peptide_id, sequence_plain, sequence_modified, detect, intensity, ...` (dea.R L212-L214) and passes that to `rollup_pep2prot` at L222; no condition/group/contrast variable is included. `summarizeRobust()` fits `~ -1 + sample + feature` (msqrobsum__bugfix.R L215) and `combineFeatures(fun="robust", groupBy=protein_id)` (stats_differential_abundance.R L450) groups by protein only. Group information enters only in the subsequent statistical model. So ✓ is supported.

- [dea(): peptide subset to rollup contains no group variable](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L210-L222)
- [summarizeRobust(): sample + peptide effects only](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/msqrobsum__bugfix.R#L204-L232)

## 3. SUM-PRV-LINK: protein values do not keep their peptide links

The rollup outputs are pure aggregates: `rollup_pep2prot_summation` and `rollup_pep2prot_tmp` return a long tibble of `protein_id, sample_id, intensity` or a protein×sample matrix, and `rollup_pep2prot_maxlfq` likewise; peptide identities are dropped at the pivot/aggregate step. Downstream, `dea()` counts distinct peptides per protein and stores only `npep` in the protein ExpressionSet fData (dea.R L228-L229), `get_protein_matrix()` returns the matrix plus an `npep` count vector (dataset.R L304-L311), and `export_protein_abundance_matrix()` writes protein-level tables with gene metadata and no peptide linkage (export_data_tables.R L96-L98). A count is not a link, so ✗ is supported.

- [dea(): only npep counts attached to the protein eset](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L226-L229)
- [get_protein_matrix(): matrix + npep counts, no membership](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dataset.R#L298-L311)
- [export_protein_abundance_matrix(): protein-level table, no peptide linkage](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/export_data_tables.R#L82-L113)

## 4. SUM-STD-TEST: no correctness or edge-case tests for the rollup methods

A grep over `tests/` for `rollup|maxlfq|tukey|medpolish` matches only two commented-out exploratory lines in `tests/exploration/msempire_debug_false_negative_results.R` (L35, L41); no `testthat` test calls `rollup_pep2prot*`, `get_protein_matrix`, or asserts a rollup result against known values or edge cases. The closest test, `test_pipeline-vs-msqrob.R`, exercises the msqrob (peptide-level, no-summarisation) path (L114-L117). The single rollup-adjacent call in a test is `msdap::eset_from_peptides_to_proteins` in test_dea_reproducibility.R L9, which does not exist in `R/` or `man/`. So ✗ is supported.

- [commented-out rollup lines are the only tests/ matches](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/exploration/msempire_debug_false_negative_results.R#L35-L41)
- [test_pipeline-vs-msqrob.R compares the no-summarisation path](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msqrob.R#L114-L117)

## 5. sum or top-N

`rollup_pep2prot_summation` (rollup.R L41-L83) sums all peptide intensities per protein per sample, and is reachable via `rollup_pep2prot(rollup_algorithm="sum")` (L22-L23), `dea(rollup_algorithm="sum")` (dea.R L140, L222) and `analysis_quickstart(rollup_algorithm=...)` (quickstart.R L117, L252). The man page `rollup_pep2prot.Rd` L14-L25 documents the `sum` option. No top-N rollup exists anywhere in `R/` (grep for `topN|top_n|top3` returns only filtering and plotting code); top-N peptide selection is in `filter_peptides.R`. So the row is confirmed.

- [rollup_pep2prot_summation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L41-L83)
- [rollup_pep2prot.Rd documents the sum option](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/rollup_pep2prot.Rd#L14-L25)

## 6. median polish or Tukey's median polish

`rollup_pep2prot_tmp` (rollup.R L94-L146) pivots to a peptide×sample matrix and, for proteins with more than one peptide, applies `stats::medpolish(...)` and takes `tmp$overall + tmp$col` (L124-L125); it is reachable via `rollup_pep2prot(rollup_algorithm="tukey_median")` (L25-L26). The man page `rollup_pep2prot_tmp.Rd` L16-L18 describes it. Confirmed.

- [rollup_pep2prot_tmp uses stats::medpolish](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L94-L146)
- [rollup_pep2prot_tmp.Rd description](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/rollup_pep2prot_tmp.Rd#L16-L18)

## 7. MaxLFQ

`rollup_pep2prot_maxlfq` (rollup.R L163-L208) dispatches on `implementation`: for `"diann"` it calls `diann::diann_maxlfq` (L182), for `"iq"` it calls `iq::fast_MaxLFQ(...)$estimate` (L187). It is reachable via `rollup_pep2prot(rollup_algorithm="maxlfq"|"maxlfq_diann")` (L16-L21). The man page `rollup_pep2prot_maxlfq.Rd` L23-L27 documents both implementations. Confirmed.

- [rollup_pep2prot_maxlfq](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L163-L208)
- [rollup_pep2prot_maxlfq.Rd documents both implementations](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/rollup_pep2prot_maxlfq.Rd#L23-L27)

## 8. robust linear model per protein

For `de_msqrobsum_msqrob(use_peptide_model=FALSE)` the non-peptide branch (stats_differential_abundance.R L450) first rolls up with `MSnbase::combineFeatures(msnset, fun="robust", groupBy=protein_id)`, then calls `msqrobsum(mode="msqrobsum")` (L452). Inside `do_mm`, since `mode != 'msqrob'`, it runs `summarizeRobust` (msqrobsum__bugfix.R L164-L167), which fits `MASS::rlm` on `~ -1 + sample + feature` per protein (L215, L227). The documentation link dea.R L20 describes this path. Confirmed.

- [summarizeRobust(): MASS::rlm on sample + feature](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/msqrobsum__bugfix.R#L204-L232)
- [dea.R documents the msqrobsum (hybrid) path](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L20)

## 9. peptide-level model without summarisation

For `de_msqrobsum_msqrob(use_peptide_model=TRUE)` the peptide branch (stats_differential_abundance.R L443-L444) calls `msqrobsum(data=msnset, ..., mode="msqrob")` directly on the peptide-level data, with no prior `combineFeatures` rollup; inside `do_mm`, `mode == 'msqrob'` skips `summarizeRobust` (L164). The documentation link dea.R L18 describes `msqrob` as a peptide-level DEA algorithm. Confirmed.

- [de_msqrobsum_msqrob peptide branch calls msqrobsum(mode="msqrob")](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L443-L446)
- [dea.R documents msqrob as peptide-level](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L18)

# Not run

- The tool and its tests were not installed or executed (read-only rule), so it was not verified at runtime that the stale test calls in the report's Defects list actually error; the defects were verified only by source-traced grep (the referenced functions/parameters are absent from `R/` and `man/`, and `dea()`'s formal is `dea_algorithm`, not `algo_de`).
- Runtime behaviour of the vendored msqrobsum code and of the external iq/diann MaxLFQ implementations was not checked; only their call sites and the vendored source were read.
- The generated PDF QC report (inst/rmd/report.Rmd) was not rendered; only its use of `rollup_pep2prot` was read.
