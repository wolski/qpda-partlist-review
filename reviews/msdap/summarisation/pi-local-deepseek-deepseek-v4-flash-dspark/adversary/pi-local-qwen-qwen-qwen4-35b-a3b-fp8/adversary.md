---
title: "msdap — Summarisation: adversary review"
author: "Wouter (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: msdap
  part: summarisation
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: SUM-STD-DOC
      outcome: "confirmed"
      reason: "The rollup docstrings at rollup.R L8, L34-40, L87-93 and L150-162 describe sum/tukey_median/maxlfq without any primary reference or assumptions; no reference exists in README, doc/ or man/ either. See 1."
    - criterion: SUM-UNB-LABELS
      outcome: "confirmed"
      reason: "All three rollup implementations require only peptide_id, protein_id, sample_id and intensity, and summarizeRobust builds its model matrix from sample + feature only. See 2."
    - criterion: SUM-PRV-LINK
      outcome: "confirmed"
      reason: "Rollup outputs carry only protein_id/sample_id/intensity; the protein ExpressionSet drops peptide/sequence columns and only a peptide count (npep, peptides_used_for_dea) is kept. See 3."
    - criterion: SUM-STD-TEST
      outcome: "confirmed"
      reason: "No test in tests/testthat/ calls any rollup_* function; the only rollup-exercising test (normalization reproducibility) asserts only run-to-run identity, and test_normalization.R is entirely commented out. See 4."
  feature_checks:
    - label: sum or top-N
      outcome: "confirmed"
      reason: "rollup_pep2prot_summation exists at rollup.R L41-83 and sums non-log peptide intensities per protein; the report correctly notes the top-N half is a filter, not a summarisation. See 5."
    - label: median polish or Tukey's median polish
      outcome: "confirmed"
      reason: "rollup_pep2prot_tmp at rollup.R L94-146 applies stats::medpolish per protein (L124). See 5."
    - label: MaxLFQ
      outcome: "confirmed"
      reason: "rollup_pep2prot_maxlfq at rollup.R L163-208 calls iq::fast_MaxLFQ (L187) or diann::diann_maxlfq (L182). See 5."
    - label: robust linear model per protein
      outcome: "confirmed"
      reason: "MSnbase::combineFeatures(fun=\"robust\") is called at stats_differential_abundance.R L450 with PMIDs at L386, and the vendored summarizeRobust (msqrobsum__bugfix.R L204-232) fits MASS::rlm in the msqrobsum path. See 5."
    - label: peptide-level model without summarisation
      outcome: "confirmed"
      reason: "de_msempire and de_msqrobsum_msqrob(use_peptide_model=TRUE) are called on the peptide-level ExpressionSet at dea.R L259-267, documented as peptide-level at dea.R L16-20. See 5."
  not_run:
    - "The tool and its dependencies were not installed and no code was executed, per the ground rules; all findings are source-traced."
    - "The external iq and DIA-NN MaxLFQ implementations and the vendored msqrobsum/msEmpiRe code internals were not executed; only MS-DAP integration points were read."
    - "The test suite was read but not run; whether the tests pass could not be checked."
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

# Method

- Components cloned: msdap at `8af39053b3b0df82601ee63d75eda275b7cedf6a`
- Session read: the review session (pi, DeepSeek-V4-Flash-DSpark) cloned the repo at the pinned SHA and read only: the qpda-review skill files; `R/rollup.R` (full), `R/dea.R` (L1-260, L255-290, L310-325), `R/export_data_tables.R` (L1-140), `R/stats_differential_abundance.R` (L204-232, L280-520), `R/msqrobsum__bugfix.R` (L155-260, L203-232), `R/util_expressionset.R` (full), `R/normalize_vwmb.R` (L167-186), `R/filter_peptides.R` (L660-700), `R/quickstart.R` (L80-120), `README.md`/`README.Rmd`, `doc/` markdown and vignette sources, `man/rollup_pep2prot*.Rd`, and the test files `test_dea_reproducibility.R`, `test_normalization_reproducibility.R`, `test_normalization.R`, `test_pipeline-vs-msqrob.R`, `helper.R`, `tests/prepare_test_datasets.R`; plus repository-wide greps for rollup references, `eset_from_peptides_to_proteins`, `de_interface_ebayes`, and Cox/Tukey/MaxLFQ citations. No R or tool code was executed; every evidence link in the report corresponds to a file the session opened.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

All four verdicts are confirmed against the code at the pinned commit, and all five found features are confirmed with no false claims. The reviewer opened every cited evidence file and ran no tool code; I found no counter-evidence that would flip any verdict, including for the three ✗ verdicts where I searched README, doc/ and man/ for missing references and for any test exercising a rollup.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| SUM-STD-DOC | ✗ | confirmed | Rollup docstrings give one-clause method descriptions with no primary reference or assumptions; only the msqrobsum robust path carries PMIDs. See 1. |
| SUM-UNB-LABELS | ✓ | confirmed | Every rollup implementation uses only peptide_id/protein_id/sample_id/intensity; no group label enters summarisation. See 2. |
| SUM-PRV-LINK | ✗ | confirmed | Rollup outputs and the protein ExpressionSet drop peptide identities; only counts are kept. See 3. |
| SUM-STD-TEST | ✗ | confirmed | No test calls any rollup function; the reproducibility test asserts only run-to-run identity. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| sum or top-N | confirmed | `rollup_pep2prot_summation` at rollup.R L41-83 sums per protein; top-N correctly noted as a filter, not summarisation. See 5. |
| median polish or Tukey's median polish | confirmed | `rollup_pep2prot_tmp` at rollup.R L94-146 calls `stats::medpolish`. See 5. |
| MaxLFQ | confirmed | `rollup_pep2prot_maxlfq` at rollup.R L163-208 calls `iq::fast_MaxLFQ` or `diann::diann_maxlfq`. See 5. |
| robust linear model per protein | confirmed | `combineFeatures(fun="robust")` at stats_differential_abundance.R L450; `summarizeRobust` fits `MASS::rlm` in the msqrobsum path. See 5. |
| peptide-level model without summarisation | confirmed | `de_msempire` and `de_msqrobsum_msqrob(use_peptide_model=TRUE)` run on the peptide-level ExpressionSet at dea.R L259-267. See 5. |

# Details

## 1. SUM-STD-DOC: no primary references or assumptions for the rollup methods

I opened `R/rollup.R` at the pinned commit. The wrapper's `@param rollup_algorithm` (L8) names 'maxlfq', 'sum', 'tukey_median' with one-clause descriptions and no citations. The three implementation docstrings (L34-40, L87-93, L150-162) likewise carry no primary reference and no assumptions; the MaxLFQ docstring links to the iq and DIA-NN implementation repositories (L152-154), which are implementation sources, not primary method references. A repository-wide search of README.md/README.Rmd, doc/ and man/ for "Cox", "2014", "medpolish", "Tukey" and DOI patterns found only the MS-DAP platform paper DOI and the generated Rd files mirroring the same uncited descriptions. In contrast, `de_msqrobsum_msqrob` does carry "ref; PMID:26566788 PMID:32321741" (stats_differential_abundance.R L386) and the L448 comment states the robust-vs-sum rationale. The ✗ verdict stands: the three main methods are described but lack a primary reference and assumptions, so the criterion is not met.

- [rollup_pep2prot wrapper, algorithm descriptions without reference](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L8)
- [sum implementation docstring without reference](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L34-L40)
- [median polish docstring without reference](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L87-L93)
- [MaxLFQ docstring, implementation links only](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L150-L162)
- [msqrobsum wrapper with PMIDs](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L381-L394)

## 2. SUM-UNB-LABELS: no group label enters summarisation

All three rollup functions stopifnot-require exactly `peptide_id`, `protein_id`, `sample_id`, `intensity` (rollup.R L43, L95, L164) and group only by protein and sample: sum aggregates by `protein_id` per sample column (L59), median polish builds a peptide×sample matrix per protein (L106-126), MaxLFQ passes only those four columns to iq/DIA-NN (L182, L187). The robust summarisation in the msqrobsum path groups by `protein_id` (stats_differential_abundance.R L450), and `summarizeRobust` builds its model matrix `~ -1 + sample + feature` (msqrobsum__bugfix.R L215) — no condition/group term. I looked for a group-aware rollup elsewhere: `filter_proteins_by_topn` is group-aware but is filtering, and `normalize_modebetween_protein` receives groups but passes them only to the VWMB scaling step, not to `rollup_pep2prot` (normalize_vwmb.R L179-185). The ✓ verdict stands.

- [sum: required columns and protein-only aggregation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L43-L59)
- [median polish: peptide×sample matrix per protein](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L106-L126)
- [summarizeRobust model matrix: sample + feature](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/msqrobsum__bugfix.R#L214-L231)

## 3. SUM-PRV-LINK: the summarised value does not keep the peptide link

The sum output is a long tibble of `protein_id`/`sample_id`/`intensity` (rollup.R L71-77); median polish likewise (L138-141); MaxLFQ likewise (L201-204). `protein_eset_from_data` transfers only fData columns whose names do not match "sequence|peptide" (util_expressionset.R L75), so peptide/sequence metadata is dropped from the protein ExpressionSet. DEA then adds only counts: `npep` per protein in the ExpressionSet (dea.R L227-229) and `peptides_used_for_dea` in the result table (dea.R L317-319). The exported protein abundance matrix joins protein metadata only (export_data_tables.R L95-98). The report's own caveat that the peptide-level input data is preserved elsewhere (so the link is recoverable in principle) does not change that the summarised protein value itself carries no link; no output I found attaches the contributing peptide identities to a protein value. The ✗ verdict stands.

- [sum output: protein_id/sample_id/intensity only](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L69-L77)
- [protein_eset_from_data drops peptide/sequence columns](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_expressionset.R#L54-L77)
- [npep count added to protein ExpressionSet](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L227-L229)
- [peptides_used_for_dea count in results](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L317-L319)

## 4. SUM-STD-TEST: no correctness or edge-case test for the rollup methods

A grep of `tests/testthat/` for "rollup" finds no test file calling any `rollup_*` function (the only matches in the whole tests tree are comments in `tests/exploration/msempire_debug_false_negative_results.R`). The normalization-reproducibility test loops over all `normalization_algorithms()` — which includes `modebetween_protein`, routed to `normalize_modebetween_protein` and hence `rollup_pep2prot` (util_normalization.R L126-134, normalize_vwmb.R L185) — but only asserts `expect_equal` between repeated runs (test_normalization_reproducibility.R L15-21), not correctness. I additionally checked `test_normalization.R`: it is entirely commented out, so it contributes no assertions at all. The pipeline-vs-msqrob test compares peptide-level p-values/foldchanges against the MSqRobSum package (test_pipeline-vs-msqrob.R L111-117), not rollup output. No test exercises a single-peptide or all-missing rollup case. The ✗ verdict stands.

- [normalization reproducibility test: identity assertions only](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_normalization_reproducibility.R#L12-L26)
- [modebetween_protein routes to rollup_pep2prot](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/normalize_vwmb.R#L170-L185)

## 5. Features: all five implementations exist and do what the labels say

Each cited line range was opened at the pinned commit. "sum or top-N": `rollup_pep2prot_summation` (rollup.R L41-83) exponentiates log2 input, pivots wide with `values_fill=0` and sums per `protein_id`; the report's note that MS-DAP's top-N (`filter_proteins_by_topn`, filter_peptides.R L676-698) is a pre-summarisation filter, not a summarisation method, is accurate. "median polish": `rollup_pep2prot_tmp` (L94-146) calls `stats::medpolish(na.rm=TRUE)` per protein (L124), with a single-peptide passthrough (L118-120). "MaxLFQ": `rollup_pep2prot_maxlfq` (L163-208) dispatches to `diann::diann_maxlfq` (L182) or `iq::fast_MaxLFQ` (L187). "robust linear model per protein": the msqrobsum path calls `MSnbase::combineFeatures(fun="robust", groupBy=protein_id)` (stats_differential_abundance.R L450) under a docstring with PMIDs (L386), and the vendored msqrobsum calls `summarizeRobust` when mode != "msqrob" (msqrobsum__bugfix.R L164-165), which fits `MASS::rlm` on `~ -1 + sample + feature` (L215-227); the evidence link (L448-452) shows the combineFeatures call. "peptide-level model without summarisation": `de_msempire` and `de_msqrobsum_msqrob(..., use_peptide_model = TRUE)` are called on `eset_peptides` (dea.R L259-265), documented as peptide-level algorithms (dea.R L16-18). All five confirmed.

- [rollup_pep2prot_summation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L41-L83)
- [rollup_pep2prot_tmp with medpolish](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L94-L146)
- [rollup_pep2prot_maxlfq](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L163-L208)
- [combineFeatures(fun="robust") in the msqrobsum path](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L448-L452)
- [summarizeRobust with MASS::rlm](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/msqrobsum__bugfix.R#L203-L232)
- [peptide-level DEA calls](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L259-L267)

# Not run

- The tool and its dependencies were not installed and no code was executed, per the ground rules; all findings are source-traced.
- The external iq and DIA-NN MaxLFQ implementations and the vendored msqrobsum/msEmpiRe code internals were not executed; only MS-DAP integration points were read.
- The test suite was read but not run; whether the tests pass could not be checked.