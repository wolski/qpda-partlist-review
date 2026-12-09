---
title: "msdap — Filtering: AI-assisted part review"
author: "wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: msdap
  part: filtering
  components:
    - name: msdap
      repository: https://github.com/ftwkoopmans/msdap
      version: 8af39053b3b0df82601ee63d75eda275b7cedf6a
      commit: 8af39053b3b0df82601ee63d75eda275b7cedf6a
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: FLT-STD-DOC
      verdict: "✓"
      reason: "Each filter is documented with its rule (man pages, doc/intro.md), statistical terms are clarified, and a primary reference (MS-DAP manuscript) is cited. See 1."
    - criterion: FLT-UNB-LABELS
      verdict: "✗"
      reason: "Filters use group labels (per-group detection counts); the tool documents the consequence (different subsets per contrast) but does not account for the group-label-based selection in the test. See 2."
    - criterion: FLT-PRV-RECORD
      verdict: "✗"
      reason: "Raw intensities are preserved (recoverable) and the filter mode is named by column, but removed values are only NA in derived columns and no per-value rule/parameter is recorded. See 3."
    - criterion: FLT-STD-TEST
      verdict: "✗"
      reason: "The dedicated filter test (test_filtering.R) is entirely commented out; no correctness tests against known filter results and no edge-case tests (zero-length, all-missing rows). See 4."
  features:
    - label: filter by q-value or score
      status: found
      implementation: "import functions' `confidence_threshold` parameter (e.g. `import_dataset_diann(filename, confidence_threshold = 0.01)`), which defines the `detect` flag; `remove_peptides_never_above_confidence_threshold` drops peptides never above the threshold"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L548-L549"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/import_dataset_diann.Rd#L19-L19"
    - label: filter by number of peptides per protein
      status: found
      implementation: "`filter_dataset(filter_min_peptide_per_prot = ...)` / `analysis_quickstart(filter_min_peptide_per_prot = ...)`, via `filter_proteins_by_pepcount`"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L621-L634"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/filter_dataset.Rd#L33-L33"
    - label: filter by detection count across all samples
      status: found
      implementation: "`filter_dataset(..., all_group = TRUE)` global filter (peptide must meet the detect/quant criteria in every sample group)"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L333-L349"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L216-L228"
    - label: filter by detection count per group
      status: found
      implementation: "`filter_dataset(..., by_group = TRUE)` plus the per-group detect/quant criteria (`filter_min_detect`, `filter_fraction_detect`, `filter_min_quant`, `filter_fraction_quant`)"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L317-L330"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/filter_dataset.Rd#L25-L31"
  new_features:
    - label: top-N peptide selection per protein
      implementation: "`filter_dataset(..., filter_topn_peptides = ...)`, via `filter_proteins_by_topn`"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L676-L698"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/filter_dataset.Rd#L35-L35"
  defects:
    - summary: "The `filter_dataset` man page says `filter_topn_peptides` is '1 is default', but the function signature and `analysis_quickstart` both default it to 0 (disabled)."
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/filter_dataset.Rd#L35-L35"
    - summary: "The `filter_dataset` man page names the global-filter output column `intensity_all_groups` (plural), but the code creates `intensity_all_group` (singular)."
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/filter_dataset.Rd#L43-L43"
    - summary: "`dataset_filter_custom` has a generated man page but is not exported (no entry in NAMESPACE), so it is not callable as a public function."
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/dataset_filter_custom.Rd#L1-L10"
  not_run:
    - "The package was not installed, loaded or executed; no tests, examples or scripts were run. All evidence is source-traced from cloned files."
    - "tests/testthat/test_pipeline-vs-msqrob.R exercises `filter_dataset` but depends on external packages (limma, MSnbase, nloptr, msqrobsum); it was read, not run."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: msdap
> Part: filtering
> Components, each to be cloned at the given version:
> - msdap: https://github.com/ftwkoopmans/msdap at 8af39053b3b0df82601ee63d75eda275b7cedf6a
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from https://github.com/wolski/qpda-partlist-review at 2c63b1af1b4dad75cfd023c2ca8f2d67ddba5f95.

# Method

- Components cloned: msdap at 8af39053b3b0df82601ee63d75eda275b7cedf6a (`git -C src/msdap rev-parse HEAD` = 8af39053b3b0df82601ee63d75eda275b7cedf6a).
- Commands run, verbatim, with their exit status:
  - `git init -q src/msdap && git -C src/msdap fetch -q --depth 1 https://github.com/ftwkoopmans/msdap 8af39053b3b0df82601ee63d75eda275b7cedf6a && git -C src/msdap checkout -q --detach FETCH_HEAD` (exit 0)
  - `git -C src/msdap rev-parse HEAD` (exit 0)
  - Read-only inspection only: `ls`, `grep`, `nl -ba`, `sed -n`, `cat`.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

MS-DAP's filtering step (`filter_dataset` and the all-in-one `analysis_quickstart`) removes peptides by per-group detection/quantification counts, by a minimum number of peptides per protein, and (optionally) by top-N peptide selection per protein; a confidence/q-value threshold is applied at import to define the `detect` flag. The filters are well documented with their rules, but the design uses group labels without statistically accounting for that in the test, does not record per-value which rule removed each value, and the dedicated filter test file is entirely commented out.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| FLT-STD-DOC | ✓ | Filters are documented with their rules, statistical terms are clarified, and a primary reference is cited. See 1. |
| FLT-UNB-LABELS | ✗ | Filters use group labels; consequence is documented but not accounted for in the test. See 2. |
| FLT-PRV-RECORD | ✗ | Removed values are only NA in derived columns; no per-value rule/parameter record. See 3. |
| FLT-STD-TEST | ✗ | Dedicated filter tests are commented out; no correctness or edge-case tests. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| filter by q-value or score | found | [`confidence_threshold`](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L548-L549), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/import_dataset_diann.Rd#L19-L19) |
| filter by number of peptides per protein | found | [`filter_min_peptide_per_prot` / `filter_proteins_by_pepcount`](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L621-L634), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/filter_dataset.Rd#L33-L33) |
| filter by detection count across all samples | found | [`all_group` global filter](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L333-L349), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L216-L228) |
| filter by detection count per group | found | [`by_group` per-group filter](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L317-L330), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/filter_dataset.Rd#L25-L31) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| top-N peptide selection per protein | [`filter_topn_peptides` / `filter_proteins_by_topn`](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L676-L698) |

# Details

## 1. FLT-STD-DOC: each filter documented with its rule and, where applicable, a primary reference

The filtering rules are documented per parameter. `filter_dataset` documents `filter_min_detect`, `filter_fraction_detect`, `filter_min_quant`, `filter_fraction_quant`, `filter_min_peptide_per_prot` and `filter_topn_peptides`; `analysis_quickstart` adds the same and explains two filtering strategies ("within contrast" vs "apply filter to all sample groups"). `doc/intro.md` lists the available criteria and defines the statistical terms used.

- [`filter_dataset` man page: per-parameter rules](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/filter_dataset.Rd#L23-L35)
- [`analysis_quickstart` documentation: Filtering section](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L7-L28)
- [`doc/intro.md`: feature-selection criteria and clarified terms](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/intro.md#L96-L117)
- [`README.md`: primary reference (MS-DAP manuscript)](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/README.md#L25-L30)

G1.0 (primary reference) is met by the cited Koopmans et al. paper; the detect/quant-count filters are simple counting rules rather than a published method, so no per-filter method reference is required. G1.3 (terminology clarified) is met by the definitions of 'identified' and 'quantified' in `doc/intro.md`.

## 2. FLT-UNB-LABELS: use of group labels before testing, and whether it is accounted for

The filters are evaluated per sample group: `filter_dataset` computes `ndetect`/`nquant` per peptide × group and builds per-group `pass`/`pass_noexclude` flags, then applies them by group (`by_group`), globally across all groups (`all_group`), or within each contrast (`by_contrast`). The group labels therefore enter the filtering step directly.

- [`filter_dataset`: per-group criteria derived from group sizes](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L284-L299)
- [`filter_dataset`: by-group masking uses `key_group`/`pass_noexclude`](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L317-L330)
- [`filter_dataset`: contrast-specific filtering on the two contrast groups](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L356-L394)

The consequence is documented: `analysis_quickstart` and `doc/userguide.md` explain that within-contrast filtering uses different peptide subsets and normalization per contrast ("complicates interpretation"), and that the all-group approach requires passing the filter in every group.

- [`analysis_quickstart`: Filter within contrast vs using all groups](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L30-L40)
- [`doc/userguide.md`: the two filtering approaches and their trade-offs](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L216-L228)

However, I found no independent filtering, no correction for the selection effect, and no statement in the statistical step that accounts for the fact that the filter used group labels. The DEA step merely selects the already-filtered intensity column and runs the model on it; the group-aware selection is not modelled or corrected.

- [`dea`: selects the filtered intensity column and runs the model on it](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L195-L224)

Because the tool uses group labels and documents the consequence but does not account for it in the test, this criterion is ✗.

## 3. FLT-PRV-RECORD: removed values recorded with the rule and recoverable

`filter_dataset` preserves the raw `intensity` column and writes filtered values into separate columns (`intensity_all_group`, `intensity_by_group`, `intensity_<contrast>`) where non-passing values are set to `NA`. The original values therefore remain recoverable, and the filter mode is indicated by the column name. The abundance-table export writes one file per intensity column, keeping the unfiltered "input data as-is" matrix.

- [`filter_dataset`: derived intensity columns, raw column preserved](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L333-L349)
- [`export_peptide_abundance_matrix`: one file per intensity column](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/export_data_tables.R#L129-L155)

What is not recorded is a per-value link to the exact rule and its parameters. Removed values are simply `NA` in a derived column; the specific criterion (e.g. `filter_min_detect` vs `filter_min_quant`, or the fraction values) that removed a given value is not attached to that value. The filter settings are only logged to the console and, in the QC report, via the R history commands.

- [`filter_dataset`: settings logged only as a summary string](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L444-L457)
- [`report.Rmd`: parameters documented through the R command history, not per value](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L663-L663)

Since values are recoverable but the rule/parameters are not recorded per value, the criterion is only half met; there is no "partial" verdict, so it is ✗.

## 4. FLT-STD-TEST: filters tested against known results and edge cases

The dedicated test file `tests/testthat/test_filtering.R` is entirely commented out (every line begins with `#`), including the `filter_dataset()` call and its assertions, so there is no active correctness test for the filter against known results.

- [`test_filtering.R`: fully commented out](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_filtering.R#L1-L52)
- [`testthat.R`: filter tests noted as a TODO, not implemented](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat.R#L3-L12)

The only place `filter_dataset` is exercised in an active test is `tests/testthat/test_pipeline-vs-msqrob.R`, which compares the resulting peptide intensities and DEA p-values to the MSqRobSum package. This is a pipeline reproducibility comparison rather than a filter correctness test, and it does not cover zero-length input or all-missing rows/columns (G5.8a, G5.8c).

- [`test_pipeline-vs-msqrob.R`: `filter_dataset` used in a reproducibility comparison](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msqrob.R#L68-L72)

Given that the dedicated filter correctness test is commented out and no edge-case tests exist, this criterion is ✗.

# Defects noticed

- The `filter_dataset` man page says `filter_topn_peptides` is "1 is default", but the function signature and `analysis_quickstart` both default it to `0` (disabled). See [man/filter_dataset.Rd#L35-L35](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/filter_dataset.Rd#L35-L35) and [R/filter_peptides.R#L226-L226](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L226-L226).
- The `filter_dataset` man page names the global-filter output column `intensity_all_groups` (plural), but the code creates `intensity_all_group` (singular). See [man/filter_dataset.Rd#L43-L43](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/filter_dataset.Rd#L43-L43) and [R/filter_peptides.R#L336-L336](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L336-L336).
- `dataset_filter_custom` has a generated man page but is not exported (no entry in NAMESPACE), so it is not callable as a public function. See [man/dataset_filter_custom.Rd#L1-L10](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/dataset_filter_custom.Rd#L1-L10) and [NAMESPACE](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/NAMESPACE).

# Not run

- The package was not installed, loaded or executed; no tests, examples or scripts were run. All evidence is source-traced from cloned files.
- `tests/testthat/test_pipeline-vs-msqrob.R` exercises `filter_dataset` but depends on external packages (limma, MSnbase, nloptr, msqrobsum); it was read, not run.
