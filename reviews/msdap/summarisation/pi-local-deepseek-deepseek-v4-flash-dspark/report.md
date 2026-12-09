---
title: "msdap — Summarisation: AI-assisted part review"
author: "pi coding agent (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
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
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: SUM-STD-DOC
      verdict: "✗"
      reason: "The sum, tukey_median and maxlfq rollup methods are described but carry no primary reference and no explicit assumptions; only the robust summarisation (MSqRobSum) has a reference. See 1."
    - criterion: SUM-UNB-LABELS
      verdict: "✓"
      reason: "Every rollup implementation operates only on peptide_id, protein_id, sample_id and intensity; no group label enters the summarisation step. See 2."
    - criterion: SUM-PRV-LINK
      verdict: "✗"
      reason: "Summarised protein values record a peptide count but not the link to the specific precursors/peptides that produced each value. See 3."
    - criterion: SUM-STD-TEST
      verdict: "✗"
      reason: "There are no correctness or edge-case tests for the rollup methods; the only test that exercises a rollup checks reproducibility, not correctness or edge cases. See 4."
  features:
    - label: sum or top-N
      status: found
      implementation: "rollup_pep2prot_summation, reached via rollup_pep2prot with rollup_algorithm=\"sum\""
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L41-L83"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L8"
    - label: median polish or Tukey's median polish
      status: found
      implementation: "rollup_pep2prot_tmp, using stats::medpolish"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L94-L146"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L8"
    - label: MaxLFQ
      status: found
      implementation: "rollup_pep2prot_maxlfq, using iq::fast_MaxLFQ or diann::diann_maxlfq"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L163-L208"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L8"
    - label: robust linear model per protein
      status: found
      implementation: "MSnbase::combineFeatures(fun=\"robust\") and summarizeRobust (MASS::rlm) in the msqrobsum path"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L448-L452"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L381-L394"
    - label: peptide-level model without summarisation
      status: found
      implementation: "de_msempire and de_msqrobsum_msqrob (use_peptide_model=TRUE), run on the peptide-level ExpressionSet"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L259-L267"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L16-L20"
  new_features: []
  defects:
    - summary: "test_dea_reproducibility.R calls msdap::eset_from_peptides_to_proteins and msdap::de_interface_ebayes, neither of which is defined anywhere in the repository, so this test would error if run."
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_dea_reproducibility.R#L9"
  not_run:
    - "The tool and its dependencies were not installed and no code was executed (per ground rules)."
    - "The MaxLFQ implementations from the external iq and DIA-NN packages, and the external msqrobsum / msEmpiRe packages, were not run; only their integration points in MS-DAP were read."
    - "The test suite was read but not run; whether the tests currently pass could not be checked."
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

qpda-review, from local plugin (no repository URL available for the skill itself).

# Method

- Components cloned: msdap at `8af39053b3b0df82601ee63d75eda275b7cedf6a` (`git rev-parse HEAD` = `8af39053b3b0df82601ee63d75eda275b7cedf6a`)
- Commands run, verbatim, with their exit status:
  - `git init -q src/msdap && git -C src/msdap fetch -q --depth 1 https://github.com/ftwkoopmans/msdap 8af39053b3b0df82601ee63d75eda275b7cedf6a && git -C src/msdap checkout -q --detach FETCH_HEAD && git -C src/msdap rev-parse HEAD` → exit 0, printed `8af39053b3b0df82601ee63d75eda275b7cedf6a`
  - `git -C src/msdap rev-parse HEAD` → exit 0
  - `git -C src/msdap status --short` → exit 0, no output (working tree clean)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

MS-DAP performs peptide-to-protein summarisation in a dedicated `rollup_pep2prot()` wrapper that offers three methods — sum, Tukey's median polish and MaxLFQ (via the `iq` or DIA-NN package) — plus a robust per-protein linear model inside the `msqrobsum` DEA path, and peptide-level DEA models (`msqrob`, `msempire`) that avoid summarisation. The methods are described but their documentation lacks primary references and assumptions, the summarised protein values do not keep the link to the contributing peptides, and the rollup methods are not covered by correctness or edge-case tests.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| SUM-STD-DOC | ✗ | The sum, tukey_median and maxlfq methods are described but carry no primary reference and no explicit assumptions; only the robust summarisation has a reference. See 1. |
| SUM-UNB-LABELS | ✓ | Every rollup implementation operates only on peptide_id, protein_id, sample_id and intensity; no group label enters summarisation. See 2. |
| SUM-PRV-LINK | ✗ | Summarised protein values record a peptide count but not the link to the specific peptides that produced each value. See 3. |
| SUM-STD-TEST | ✗ | No correctness or edge-case tests for the rollup methods; the only test exercising a rollup checks reproducibility. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| sum or top-N | found | [rollup_pep2prot_summation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L41-L83), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L8) |
| median polish or Tukey's median polish | found | [rollup_pep2prot_tmp](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L94-L146), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L8) |
| MaxLFQ | found | [rollup_pep2prot_maxlfq](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L163-L208), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L8) |
| robust linear model per protein | found | [MSnbase::combineFeatures(fun="robust") / summarizeRobust (MASS::rlm)](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L448-L452), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L381-L394) |
| peptide-level model without summarisation | found | [de_msempire / de_msqrobsum_msqrob (peptide-level)](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L259-L267), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L16-L20) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| — | — |

Note on "sum or top-N": the `sum` half of this row is a real summarisation method (`rollup_pep2prot_summation`). The "top-N" half is not offered as a summarisation method; MS-DAP's `filter_topn_peptides` keeps the top N peptides per protein as a *filtering* step before summarisation, it does not combine peptides into a protein value.

- [filter_proteins_by_topn — a filtering step, not a summarisation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L667-L698)

# Details

## 1. SUM-STD-DOC: documentation of each method

The part's entry point is `rollup_pep2prot()`, whose `@param rollup_algorithm` line names the available methods and describes what each does in one clause: `'maxlfq'` applies the MaxLFQ algorithm, `'sum'` sums all peptides per protein (non-log values), and `'tukey_median'` uses Tukey's median polish. It does not give a primary reference (e.g. Cox et al. 2014 for MaxLFQ, Tukey 1977 for median polish) and does not state assumptions for any of the three.

- [rollup_pep2prot wrapper and algorithm names](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L11-L30)
- [description of sum / maxlfq / tukey_median without a reference or assumptions](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L8)
- [sum implementation docstring](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L34-L40)
- [Tukey's median polish implementation docstring](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L87-L93)
- [MaxLFQ implementation docstring](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L150-L162)

In contrast, the robust per-protein linear model that the `msqrobsum` DEA path uses does carry a primary reference in its wrapper documentation (PMID:26566788 and PMID:32321741) and the code comment states the rationale ('robust' approach vs the traditional 'sum').

- [de_msqrobsum_msqrob docstring with references](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L381-L394)
- [comment stating the 'robust' summarisation rationale](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L448-L452)

Because the three main rollup methods are documented but lack a primary reference and their assumptions, while only the robust summarisation carries a reference, the criterion is half met and therefore ✗.

## 2. SUM-UNB-LABELS: group labels do not enter summarisation

The rollup functions take a long-format tibble whose required columns are `peptide_id`, `protein_id`, `sample_id` and `intensity`; each groups solely by protein and sample. None of them reference a group or condition column.

- [sum: groups by protein_id, sums per sample](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L54-L59)
- [Tukey's median polish: builds a peptide×sample matrix and polishes per protein](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L106-L126)
- [MaxLFQ: passes peptide_id, protein_id, sample_id, intensity to iq/DIA-NN](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L177-L188)

The robust per-protein model used by `msqrobsum` builds its design matrix from `sample` and `feature` (peptide), not from any group/condition label.

- [summarizeRobust model matrix: sample + feature only](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/msqrobsum__bugfix.R#L214-L231)

Summarisation therefore does not use group labels. ✓

## 3. SUM-PRV-LINK: protein values do not keep the peptide link

The rollup functions return either a protein×sample matrix or a long-format tibble with only `protein_id`, `sample_id` and `intensity`; the peptide identities that produced each value are discarded.

- [sum returns only protein_id/sample_id/intensity](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L69-L77)
- [median polish returns only protein_id/sample_id/intensity](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L135-L141)
- [MaxLFQ returns only protein_id/sample_id/intensity](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L195-L205)

The protein-level ExpressionSet built from the rollup result transfers only protein metadata and drops peptide/sequence columns.

- [protein_eset_from_data drops peptide/sequence columns](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_expressionset.R#L54-L77)

What is recorded is a peptide count, not the link: in DEA the protein ExpressionSet gets an `npep` count and the result table a `peptides_used_for_dea` count.

- [npep count added to protein ExpressionSet](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L227-L229)
- [peptides_used_for_dea count in results](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L317-L319)

The exported protein abundance matrix likewise joins protein metadata only, without peptide identifiers.

- [export_protein_abundance_matrix joins protein metadata only](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/export_data_tables.R#L95-L105)

The peptide-level data itself is preserved elsewhere in the dataset, so the link is recoverable, but the summarised protein value does not keep it. ✗

## 4. SUM-STD-TEST: rollup correctness and edge cases are not tested

A search of `tests/testthat/` found no test that calls any `rollup_*` function. The normalization-reproducibility test exercises `normalize_matrix` (and thus `modebetween_protein`, which internally calls `rollup_pep2prot`) but only asserts that repeated runs give identical output, not that the rollup is correct or handles edge cases.

- [normalization reproducibility test (no correctness assertions)](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_normalization_reproducibility.R#L1-L22)
- [modebetween_protein calls rollup_pep2prot](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/normalize_vwmb.R#L170-L185)

The pipeline-vs-msqrob test compares MS-DAP's peptide-level p-values/foldchanges to the MSqRobSum package; it does not validate the rollup summarisation against known results or against single-peptide / all-missing edge cases.

- [pipeline-vs-msqrob compares peptide-level statistics](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msqrob.R#L111-L122)

There is no test that verifies a rollup against a hand-computed result or that exercises a protein with a single peptide or an all-missing peptide block. ✗

# Defects noticed

- `test_dea_reproducibility.R` line 9 calls `msdap::eset_from_peptides_to_proteins` and `msdap::de_interface_ebayes`; a repository-wide search finds neither function defined anywhere, so this test would error if run (and the test is the only test that references a rollup-to-protein conversion, `eset_from_peptides_to_proteins`). [link](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_dea_reproducibility.R#L9)
- The `sum` rollup treats missing (NA) peptide intensities as zero before summing (pivot_wider fills with 0) while the docstring instructs "missing values should be set NA, not zero"; the behaviour is defensible for a sum but is not documented. [link](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L53-L59)

# Not run

- The tool and its dependencies were not installed and no code was executed (per ground rules).
- The MaxLFQ implementations from the external `iq` and DIA-NN packages, and the external `msqrobsum` / `msEmpiRe` packages, were not run; only their integration points in MS-DAP were read.
- The test suite was read but not run; whether the tests currently pass could not be checked.
