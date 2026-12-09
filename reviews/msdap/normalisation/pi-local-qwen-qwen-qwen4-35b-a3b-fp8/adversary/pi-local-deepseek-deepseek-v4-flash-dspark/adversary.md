---
title: "msdap — Normalisation: adversary review"
author: "unattended qpda adversary run (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: msdap
  part: normalisation
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: NRM-STD-DOC
      outcome: "confirmed"
      reason: "The normalisation documentation gives a primary reference for only loess/vsn/rlr/msempire; median, the VWMB/MWMB family and pairscale carry none within it. See 1."
    - criterion: NRM-UNB-LABELS
      outcome: "confirmed"
      reason: "Eight algorithms require group labels and the docs describe the mechanics but not the consequence for the downstream test. See 2."
    - criterion: NRM-PRV-RAW
      outcome: "confirmed"
      reason: "Raw intensities stay in the bare 'intensity' column while normalisation only replaces 'intensity_*' copies. See 3."
    - criterion: NRM-STD-TEST
      outcome: "confirmed"
      reason: "Only determinism is tested; the correctness test file is fully commented out and the pipeline tests do not exercise normalisation. See 4."
  feature_checks:
    - label: choice among several normalisation methods
      outcome: "confirmed"
      reason: "norm_algorithm of analysis_quickstart()/filter_dataset() dispatches the 12 built-ins and a custom plugin, applied consecutively. See 5."
    - label: median or mean centring
      outcome: "confirmed"
      reason: "normalize_median() centres each column so all column medians equal their mean. See 6."
    - label: variance-stabilising normalisation
      outcome: "confirmed"
      reason: "The 'vsn' algorithm applies vsn::justvsn() to 2^x. See 7."
    - label: variation/mode-based within- and between-group scaling (VWMB/MWMB family)
      outcome: "confirmed"
      reason: "normalize_vwmb()/normalize_modebetween_protein() exist and are exposed as vwmb/mwmb/vw/mw/modebetween/modebetween_protein; no existing row covers it. See 8."
    - label: robust linear regression normalisation
      outcome: "confirmed"
      reason: "normalize_rlr() wraps the MSqRob port; distinct from the 'not found' robust-scaling row. See 9."
    - label: clustering-based normalisation (MS-EmpiRe)
      outcome: "confirmed"
      reason: "normalize_msempire() wraps msEmpiRe::normalize() via a mock ExpressionSet and enforces exactly 2 groups. See 10."
    - label: kernel-density mode scaling at protein level (pairscale)
      outcome: "confirmed"
      reason: "pairscale_mode_protein() rolls up to proteins, runs pairscale::pairscale_mode() and back-ports the factors. See 11."
  not_run:
    - "The tool's code and tests were not executed (read-only inspection only, per ground rules)."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: msdap
> Part: normalisation
> Components, each to be cloned at the given version:
> - msdap: https://github.com/ftwkoopmans/msdap at 8af39053b3b0df82601ee63d75eda275b7cedf6a
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: msdap at 8af39053b3b0df82601ee63d75eda275b7cedf6a
- Session read: the reviewer (pi, Qwen/Qwen4-35B-A3B-FP8) read the qpda-review SKILL, partlist.yaml, report template, standards/general.md, then cloned the repo and ran `ls`, `find`, `grep`, `wc`, `cat`, `sed -n`, `read` over R/util_normalization.R, R/normalize_vwmb.R, R/filter_peptides.R (offsets 200/400/750), R/quickstart.R, R/dea.R, R/stats_differential_abundance.R, tests/testthat/*, doc/custom_norm_dea.Rmd, doc/userguide.Rmd, man/normalization_algorithms.Rd, README.md, inst/CITATION; no tool code was installed or executed; self-checks parsed the report with python3 and ruby. It then wrote report.md.
- Prompt check: passed — quoted from input/prompt_check.txt: "passed: the session's first user message equals the rendered prompt".

# Headline

All four verdicts are confirmed: the report correctly finds that primary literature references are missing for the median, VWMB/MWMB and pairscale methods, that group-aware normalisation consequences are not documented, that raw intensities are retained alongside normalised copies, and that no test validates normalised output against known results. All found features and all four proposed new features are confirmed; no false feature claims were found.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| NRM-STD-DOC | ✗ | confirmed | Four of twelve methods carry a PMID; median, the VWMB/MWMB family and pairscale carry none in the normalisation documentation. See 1. |
| NRM-UNB-LABELS | ✗ | confirmed | Eight algorithms require group labels and the consequence for the downstream test is not documented. See 2. |
| NRM-PRV-RAW | ✓ | confirmed | Raw intensities stay in `intensity`; normalisation only replaces `intensity_*` copies. See 3. |
| NRM-STD-TEST | ✗ | confirmed | Determinism is tested but correctness against known results is not. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| choice among several normalisation methods | confirmed | See 5. |
| median or mean centring | confirmed | See 6. |
| variance-stabilising normalisation | confirmed | See 7. |
| variation/mode-based within- and between-group scaling (VWMB/MWMB family) | confirmed | See 8. |
| robust linear regression normalisation | confirmed | See 9. |
| clustering-based normalisation (MS-EmpiRe) | confirmed | See 10. |
| kernel-density mode scaling at protein level (pairscale) | confirmed | See 11. |

# Details

## 1. NRM-STD-DOC: primary references

`normalization_algorithms()` returns exactly 12 names, and the method documentation in `R/util_normalization.R` (rendered to `man/normalization_algorithms.Rd`) carries a PMID only for loess (25605792), vsn (12169536), rlr (26566788) and msempire (31235637). `median` has no reference at all; `vwmb`/`mwmb`/`modebetween`/`modebetween_protein`/`vw`/`mw` point only to "See further MS-DAP function normalize_vwmb"; `pairscale_mode_protein` carries only the pairscale GitHub URL. The reviewer also acknowledged that the platform paper (Koopmans et al. 2022) is cited in README and inst/CITATION and pointed to from quickstart.R, but it is not given as a per-method primary reference in the normalisation documentation. Even granting that passing manuscript mention, median and pairscale still lack any published reference, so the criterion is not met. The reviewer opened every cited file (full reads of util_normalization.R, normalize_vwmb.R; `sed` on the .Rd, README, CITATION). Verdict confirmed.

- [R/util_normalization.R#L1-L37](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L1-L37)
- [man/normalization_algorithms.Rd#L9-L39](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/normalization_algorithms.Rd#L9-L39)
- [README.md#L25-L31](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/README.md#L25-L31)
- [inst/CITATION#L1-L11](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/CITATION#L1-L11)

## 2. NRM-UNB-LABELS: group labels and the downstream test

In `normalize_matrix()`, `vwmb`, `mwmb`, `vw`, `mw`, `modebetween`, `modebetween_protein` and `msempire` all error when `group_by_cols` is missing/malformed, and `msempire` additionally requires exactly 2 groups; `pairscale_mode_protein` requires `group_by_rows` and its body `stopifnot`s on `group_by_cols`. That is 8 group-aware algorithms. The docs describe what each does (e.g. vwmb "scales between all pairwise sample groups such that the log-foldchange mode is zero") and the per-contrast caveat ("the exact data used is different in each contrast", userguide.Rmd#L186), but no repository text states the consequence for the test — that centring the between-group log-foldchange mode could attenuate genuine group differences or that the test accounts for the group information consumed. Searches over R docstrings, man/, doc/ and README found no such statement. Verdict confirmed.

- [R/util_normalization.R#L88-L152](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L88-L152)
- [R/normalize_vwmb.R#L46-L60](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/normalize_vwmb.R#L46-L60)
- [R/quickstart.R#L30-L59](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L30-L59)
- [doc/userguide.Rmd#L186](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.Rmd#L186)

## 3. NRM-PRV-RAW: raw intensities retained

`filter_dataset()` selects the columns to normalise with `grep("^intensity_", colnames(dataset$peptides))` (filter_peptides.R#L400), which excludes the bare `intensity` column; the normalisation loop then targets only `intensity_*` columns (L436-L440). `filter_peptides_by_group()` copies `dataset$peptides$intensity` into the new `intensity_*` column (L737) and normalises only that copy (L749). `normalize_peptide_intensity_column()` drops and re-joins only the targeted `col_intensity` column (L812-L815). `dea.R`'s `get_column_intensity()` falls back to the raw column labelled "input data as-is" (L74-L79), confirming the raw column persists. `analysis_quickstart()` routes `norm_algorithm` through `filter_dataset()` (quickstart.R#L242-L247). Verdict confirmed.

- [R/filter_peptides.R#L400](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L400)
- [R/filter_peptides.R#L436-L440](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L436-L440)
- [R/filter_peptides.R#L737-L749](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L737-L749)
- [R/filter_peptides.R#L812-L815](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L812-L815)
- [R/dea.R#L63-L79](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L63-L79)

## 4. NRM-STD-TEST: correctness vs determinism

`test_normalization.R` contains only comment lines (the only non-comment grep returns nothing), so no correctness assertion runs. `test_normalization_reproducibility.R` loops over all of `normalization_algorithms()` and asserts `normalize_matrix()` output is equal after intervening `rnorm(1)` draws — a determinism check, not a correctness test against known results. The pipeline tests do not fill the gap: `test_pipeline-vs-msqrob.R` calls `filter_dataset(..., norm_algorithm = "", ...)` (L70) with the vsn line commented out (L40-L41), and `test_pipeline-vs-msempire.R` tests the MS-EmpiRe `de.ana()` DEA routine rather than the `msempire` normalisation algorithm. No file validates normalised output against known or reference values (G5.4), and the determinism test does not use a fixed seed for a correctness test (G5.5). Verdict confirmed.

- [tests/testthat/test_normalization.R#L1-L45](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_normalization.R#L1-L45)
- [tests/testthat/test_normalization_reproducibility.R#L12-L26](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_normalization_reproducibility.R#L12-L26)
- [tests/testthat/test_pipeline-vs-msqrob.R#L40-L41](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msqrob.R#L40-L41)
- [tests/testthat/test_pipeline-vs-msqrob.R#L70](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msqrob.R#L70)

## 5. Feature: choice among several normalisation methods

`normalization_algorithms()` lists 12 built-in names (util_normalization.R#L35-L37); `normalize_matrix()` dispatches each and, after the built-in branches, resolves an unknown name via `match.fun`/namespace lookup to call a user-supplied function (L156-L172), validating the returned matrix. `analysis_quickstart()` and `filter_dataset()` both take `norm_algorithm`, and `normalize_peptide_intensity_column()` applies an array of algorithms consecutively (filter_peptides.R#L793-L795). Confirmed.

- [R/util_normalization.R#L35-L37](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L35-L37)
- [R/util_normalization.R#L55-L176](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L55-L176)

## 6. Feature: median or mean centring

`normalize_median()` computes `s = colMedians(x)` then `s = s - mean(s)` and returns `x - rep(s, ...)`, so each column is shifted so all column medians equal the mean of the column medians. This is the `median` algorithm. Confirmed.

- [R/util_normalization.R#L180-L190](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L180-L190)

## 7. Feature: variance-stabilising normalisation

The `vsn` branch calls `vsn::justvsn(2^x_as_log2)` (non-log input as `justvsn` expects), then thresholds at 1. This is variance-stabilising normalisation. Confirmed.

- [R/util_normalization.R#L83-L85](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L83-L85)

## 8. New feature: VWMB/MWMB family

`normalize_vwmb()` (L46-L158) implements within-group `var`/`mode` scaling and between-group `mode`/`var` balancing; `normalize_modebetween_protein()` (L170+) rolls peptides to proteins and applies mode-between at protein level. They are exposed as `vwmb`, `mwmb`, `vw`, `mw`, `modebetween`, `modebetween_protein` in `normalize_matrix()`. No existing normalisation row (method choice, median/mean, quantile, vsn, robust scaling) covers this group-aware family, and the label is neutral. Confirmed, not a duplicate.

- [R/normalize_vwmb.R#L46-L158](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/normalize_vwmb.R#L46-L158)
- [R/util_normalization.R#L88-L135](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L88-L135)

## 9. New feature: robust linear regression normalisation

`normalize_rlr()` wraps `normalize_rlr_MSqRob_implementation()`, which per sample fits `MASS::rlm(exprs[,j] ~ mediandata)` and rescales by the fitted coefficients. This is robust linear regression normalisation, distinct from the "robust scaling (z-score)" row the report marked not found. Confirmed, not a duplicate.

- [R/util_normalization.R#L231-L259](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L231-L259)

## 10. New feature: clustering-based normalisation (MS-EmpiRe)

`normalize_msempire()` builds a mock `Biobase::ExpressionSet` and calls `msEmpiRe::normalize()`; `normalize_matrix()` restricts it to datasets with exactly 2 groups (L141-L142). Confirmed, not a duplicate.

- [R/util_normalization.R#L194-L217](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L194-L217)
- [R/util_normalization.R#L141-L142](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L141-L142)

## 11. New feature: kernel-density mode scaling at protein level (pairscale)

`pairscale_mode_protein()` rolls the peptide matrix up to protein level, runs `pairscale::pairscale_mode()`, and subtracts the resulting per-column scaling factors from the peptide matrix. Confirmed, not a duplicate.

- [R/util_normalization.R#L275-L320](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L275-L320)

# Not run

- The tool's code and tests were not executed (read-only inspection only, per ground rules). Runtime behaviour of the normalisation functions was verified by source reading, not by running.
- The report's method section states it "read every test file under tests/testthat", whereas the session only fully read the normalisation and pipeline-vs-* test files and grepped the rest; this does not affect any verdict, as I independently inspected every test file and found no additional normalisation correctness test.
