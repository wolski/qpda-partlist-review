---
title: "msdap — Filtering: adversary review"
author: "wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: msdap
  part: filtering
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: FLT-STD-DOC
      outcome: "confirmed"
      reason: "All filter parameters documented with rules in the man page, terms defined in doc/intro.md, MS-DAP manuscript cited in README. See 1."
    - criterion: FLT-UNB-LABELS
      outcome: "confirmed"
      reason: "Filters count per sample group and the consequence is documented, but no independent filtering or selection correction exists anywhere in R/ or doc/. See 2."
    - criterion: FLT-PRV-RECORD
      outcome: "confirmed"
      reason: "Raw intensity is preserved but removed values are only NA in derived columns; settings are logged as a summary string, not per value. See 3."
    - criterion: FLT-STD-TEST
      outcome: "confirmed"
      reason: "test_filtering.R is entirely commented out and the only active filter test is a reproducibility comparison, with no edge-case tests. See 4."
  feature_checks:
    - label: filter by q-value or score
      outcome: "confirmed"
      reason: "confidence_threshold at import defines the detect flag and can remove peptides; man page documents it. See 5."
    - label: filter by number of peptides per protein
      outcome: "confirmed"
      reason: "filter_min_peptide_per_prot via filter_proteins_by_pepcount exists and is documented. See 5."
    - label: filter by detection count across all samples
      outcome: "confirmed"
      reason: "all_group = TRUE global filter exists and is documented in the userguide. See 5."
    - label: filter by detection count per group
      outcome: "confirmed"
      reason: "by_group = TRUE plus per-group detect/quant criteria exists and is documented. See 5."
    - label: top-N peptide selection per protein
      outcome: "confirmed"
      reason: "filter_topn_peptides via filter_proteins_by_topn exists, is documented, neutral label, and no filtering-part row covers it. See 5."
  not_run:
    - "The msdap package was not installed, loaded or executed; no tests, examples or scripts were run, per the skill's ground rules."
    - "The report's three entries in its Defects noticed list were spot-checked against the clone (man page default and column-name claims, missing NAMESPACE export) and all hold, but defects are not part of the adversary verdict/feature checks."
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

# Method

- Components cloned: msdap at 8af39053b3b0df82601ee63d75eda275b7cedf6a
- Session read: the session shows read-only inspection only — git clone of the pinned commit, then `ls`, `grep`, `nl -ba`, `sed -n`, `read` of R/filter_peptides.R, R/quickstart.R, R/dea.R, R/parse_longformat_generic.R, R/export_data_tables.R, R/report_as_rmarkdown.R, doc/intro.md, doc/userguide.md, README.md, man/filter_dataset.Rd, man/import_dataset_diann.Rd, man/dataset_filter_custom.Rd, NAMESPACE, tests/testthat.R, tests/testthat/test_filtering.R, tests/testthat/test_pipeline-vs-msqrob.R, inst/rmd/report.Rmd, plus writes/edits to its own report.md and YAML validation of it. No installation or execution of the tool; no commands the report does not account for. No prompt-injection-like text was found in the reviewed repository material.
- Prompt check: "passed: the session's first user message equals the rendered prompt" (input/prompt_check.txt)

# Headline

All four verdicts in the report are confirmed against the code at the pinned commit, and all four found features plus the one new feature are confirmed with no false claims. The session shows the reviewer opened every evidence link it cited and never installed or executed the tool. Nothing was disputed.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| FLT-STD-DOC | ✓ | confirmed | Every filter parameter has a rule in the man page; terms defined; primary reference cited. See 1. |
| FLT-UNB-LABELS | ✗ | confirmed | Group labels drive filtering; consequence documented but no correction in the test. See 2. |
| FLT-PRV-RECORD | ✗ | confirmed | Removed values are NA-only; no per-value rule/parameter record. See 3. |
| FLT-STD-TEST | ✗ | confirmed | Dedicated filter test fully commented out; no correctness or edge-case tests. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| filter by q-value or score | confirmed | `confidence_threshold` defines `detect`; documented in man/import_dataset_diann.Rd. See 5. |
| filter by number of peptides per protein | confirmed | `filter_min_peptide_per_prot` / `filter_proteins_by_pepcount`; documented. See 5. |
| filter by detection count across all samples | confirmed | `all_group = TRUE` global filter; documented in doc/userguide.md. See 5. |
| filter by detection count per group | confirmed | `by_group = TRUE` with per-group detect/quant criteria; documented. See 5. |
| top-N peptide selection per protein (new) | confirmed | `filter_topn_peptides` / `filter_proteins_by_topn`; neutral label, not covered by any filtering row. See 5. |

# Details

## 1. FLT-STD-DOC: filters documented with rules and a primary reference

The report's ✓ holds. `man/filter_dataset.Rd` documents each filter parameter with its rule (`filter_min_detect`, `filter_fraction_detect`, `filter_min_quant`, `filter_fraction_quant` at lines 25–31; `filter_min_peptide_per_prot` at line 33; `filter_topn_peptides` at line 35). `doc/intro.md` lines 96–117 list the available criteria and define "identified" and "quantified" (the G1.3 terminology requirement). The MS-DAP manuscript (Koopmans et al. 2022, J. Proteome Res.) is cited in README.md lines 25–31, satisfying G1.0. The confidence/q-value filter is documented in `man/import_dataset_diann.Rd` line 19.

- [man/filter_dataset.Rd](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/filter_dataset.Rd#L23-L35)
- [doc/intro.md](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/intro.md#L96-L117)
- [README.md](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/README.md#L25-L31)

## 2. FLT-UNB-LABELS: group labels used, consequence documented, not accounted for in the test

The report's ✗ holds. `filter_dataset` computes `ndetect`/`nquant` per peptide × sample group from group sizes (lines 286–289) and builds per-group `pass`/`pass_noexclude` flags (lines 296–299), so group labels enter the filter directly. The consequence is documented: the `@section Filter within contrast vs using all groups` in `R/quickstart.R` (lines 30–44) and `doc/userguide.md` lines 216–228 explain the trade-offs of within-contrast vs all-group filtering. I independently searched the whole `R/` and `doc/` trees for "independent filter", "indepfilter", "genefilter" and "selection effect" and found nothing; `dea` (R/dea.R lines 195–224) merely selects the already-filtered `intensity_<filter>` column and runs the model on it, with no correction for the group-aware selection. Documented but not accounted for → ✗ is the correct verdict.

- [R/filter_peptides.R](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L284-L299)
- [R/quickstart.R](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L30-L44)
- [R/dea.R](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L195-L224)

## 3. FLT-PRV-RECORD: values recoverable, but no per-value rule record

The report's ✗ holds. `filter_dataset` copies the raw `intensity` column into each derived column (`intensity_all_group` at line 336, `intensity_by_group_<k>` at line 322, `intensity_<contrast>` at line 387) and sets non-passing values to `NA`, so the original data stays recoverable and the filter mode is named by column. But nothing attaches a rule or parameter to an individual removed value: filter settings are only logged as one console summary string (lines 444–457), and `inst/rmd/report.Rmd` line 663 documents parameters solely through the R command history. `export_peptide_abundance_matrix` (R/export_data_tables.R lines 129–157) writes one file per intensity column, keeping the unfiltered matrix. Criterion requires the rule recorded with each removed value; not met → ✗ confirmed.

- [R/filter_peptides.R](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L333-L349)
- [R/filter_peptides.R](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L444-L457)
- [R/export_data_tables.R](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/export_data_tables.R#L129-L157)

## 4. FLT-STD-TEST: dedicated filter test commented out, no edge-case tests

The report's ✗ holds. Every line of `tests/testthat/test_filtering.R` (52 lines) begins with `#`, including the `filter_dataset()` call and its commented assertions. `tests/testthat.R` lists filter testing as a TODO (lines 3–12). I searched `tests/` for any other file exercising the filter functions: only `test_pipeline-vs-msqrob.R` (active; calls `filter_dataset` at lines 68–73 and asserts equality against the MSqRobSum package's output at lines 99, 114–117 — a pipeline reproducibility comparison, not a filter correctness test) and the data-preparation script `prepare_test_datasets.R`. No test covers zero-length input or all-missing rows/columns. The reviewer's characterization is accurate → ✗ confirmed.

- [tests/testthat/test_filtering.R](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_filtering.R#L1-L52)
- [tests/testthat.R](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat.R#L3-L12)
- [tests/testthat/test_pipeline-vs-msqrob.R](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msqrob.R#L68-L73)

## 5. Features: all four found features and the new top-N feature exist as described

- **filter by q-value or score** — confirmed. `R/parse_longformat_generic.R` lines 548–549 define `detect` from `confidence <= confidence_threshold`; `remove_peptides_never_above_confidence_threshold` (parameter at line 428, applied at line 653) drops peptides never above the threshold. `man/import_dataset_diann.Rd` line 19 documents `confidence_threshold` (default 0.01).
- **filter by number of peptides per protein** — confirmed. `filter_min_peptide_per_prot` (default 1 in `filter_dataset` signature, line 226) is applied via `filter_proteins_by_pepcount` (lines 621–634) to every intensity column (lines 403–408); documented at `man/filter_dataset.Rd` line 33.
- **filter by detection count across all samples** — confirmed. The `all_group` branch (lines 333–349) keeps only peptides passing in every group (`intensity_all_group`); `doc/userguide.md` lines 216–228 document the two approaches including the all-group option.
- **filter by detection count per group** — confirmed. The `by_group` branch (lines 317–330) filters each group separately using `pass_noexclude`; the per-group criteria `filter_min_detect`/`filter_fraction_detect`/`filter_min_quant`/`filter_fraction_quant` are documented at `man/filter_dataset.Rd` lines 25–31.
- **top-N peptide selection per protein (new feature)** — confirmed. `filter_topn_peptides` (applied at lines 412–417) selects the best peptides per protein via `filter_proteins_by_topn` (lines 676–698, ranking by a detect/CoV score); documented at `man/filter_dataset.Rd` line 35 and in `doc/intro.md` lines 107–109. The label is neutral, and none of the four filtering-part rows (q-value/score, peptides per protein, detection count across all samples, detection count per group) covers it, so it is not a duplicate of any row in this part.

- [R/parse_longformat_generic.R](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L548-L549)
- [R/filter_peptides.R](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L621-L634)
- [R/filter_peptides.R](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L676-L698)

# Not run

- The msdap package was not installed, loaded or executed; no tests, examples or scripts were run, per the skill's ground rules. All verification is source inspection of the pinned clone.
- The report's three "Defects noticed" entries were spot-checked (man page says "1 is default" vs code default 0 at R/filter_peptides.R line 226; man page `intensity_all_groups` plural vs code `intensity_all_group` singular at line 336; `dataset_filter_custom` absent from NAMESPACE while man/dataset_filter_custom.Rd exists) and all three hold, but defects are outside the verdict/feature checks.