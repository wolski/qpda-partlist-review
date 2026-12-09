---
title: "msdap — Normalisation: AI-assisted part review"
author: "AI-assisted (pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-08
qpda:
  schema: 1
  kind: review
  tool: msdap
  part: normalisation
  components:
    - name: msdap
      repository: https://github.com/ftwkoopmans/msdap
      version: 8af39053b3b0df82601ee63d75eda275b7cedf6a
      commit: 8af39053b3b0df82601ee63d75eda275b7cedf6a
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: NRM-STD-DOC
      verdict: "✓"
      reason: "Every built-in algorithm is documented with a description and, where published, a primary reference (PMID) or the MS-DAP manuscript. See 1."
    - criterion: NRM-UNB-LABELS
      verdict: "✗"
      reason: "Several algorithms use group labels for within/between-group scaling, but I found no documentation of the consequence for the downstream test. See 2."
    - criterion: NRM-PRV-RAW
      verdict: "✓"
      reason: "Raw intensities are kept in dataset$peptides$intensity while normalised values are written to separate intensity_* columns. See 3."
    - criterion: NRM-STD-TEST
      verdict: "✗"
      reason: "Only a reproducibility test exists; the correctness test file is commented out and no fixed seed is used. See 4."
  features:
    - label: choice among several normalisation methods
      status: "found"
      implementation: "normalization_algorithms() list; normalize_matrix() dispatch; norm_algorithm parameter of filter_dataset() / analysis_quickstart()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L2-L37"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L230-L238"
    - label: median or mean centring
      status: "found"
      implementation: "normalize_matrix(algorithm=\"median\") -> normalize_median()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L69-L71"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L6"
    - label: quantile normalisation
      status: "unclear"
      note: "No built-in quantile normalisation is listed in normalization_algorithms(). The custom-function plugin vignette shows a quantile-normalisation example (doc/custom_norm_dea.md), but that is illustrative plugin code for users to implement, not an integrated, tested method."
    - label: variance-stabilising normalisation
      status: "found"
      implementation: "normalize_matrix(algorithm=\"vsn\") -> vsn::justvsn()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L83-L85"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L10"
    - label: robust scaling (e.g. z-score with robust estimators)
      status: "unclear"
      note: "The rlr algorithm (Robust Linear Regression, R/util_normalization.R#L78-L81 and #L221-L259) provides robust per-sample scaling via MASS::rlm, and vw/vwmb use median-based objectives, but no explicit robust z-score standardisation is documented."
  new_features: []
  defects:
    - summary: "The normalization_algorithms() docstring for the 'mw' option says 'Same recommendations/notes as with \"vm\" apply', but no 'vm' algorithm exists (it should refer to 'vw')."
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L30"
  not_run:
    - "The MS-DAP manuscript (Koopmans et al. 2022) is not in the repository, so claims that the manuscript documents the consequence of group-aware normalisation for the test could not be checked; only in-repository documentation was assessed."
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

# Skill

qpda-review, from https://github.com/wolski/qpda-partlist-review at 2c63b1af1b4dad75cfd023c2ca8f2d67ddba5f95.

# Method

- Components cloned: msdap at 8af39053b3b0df82601ee63d75eda275b7cedf6a.
- Commands run, verbatim, with their exit status:
  - `mkdir -p src && git init -q src/msdap && git -C src/msdap fetch -q --depth 1 https://github.com/ftwkoopmans/msdap 8af39053b3b0df82601ee63d75eda275b7cedf6a && git -C src/msdap checkout -q --detach FETCH_HEAD && git -C src/msdap rev-parse HEAD` → exit 0, printed `8af39053b3b0df82601ee63d75eda275b7cedf6a`.
  - Read-only inspection only (`ls`, `grep`, `rg`, `nl -ba`, `sed -n`). Exit status 0 for all.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

MS-DAP normalises peptide-level log2 intensity matrices and offers a wide choice of algorithms, several of which (median, loess, vsn, rlr, msempire, vwmb, mwmb, modebetween, modebetween_protein, vw, mw, pairscale_mode_protein) plus a documented custom-function plugin. The methods are well documented with references and raw values are kept alongside normalised ones, but group labels are used by many algorithms without documented consequence for the test, and the only normalisation test is a reproducibility check rather than a correctness test.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| NRM-STD-DOC | ✓ | Each built-in algorithm is documented with a description and, where published, a primary reference (PMID) or the MS-DAP manuscript. See 1. |
| NRM-UNB-LABELS | ✗ | Several algorithms use group labels for within/between-group scaling, but I found no documentation of the consequence for the downstream test. See 2. |
| NRM-PRV-RAW | ✓ | Raw intensities are kept in `dataset$peptides$intensity` while normalised values are written to separate `intensity_*` columns. See 3. |
| NRM-STD-TEST | ✗ | Only a reproducibility test exists; the correctness test file is commented out and no fixed seed is used. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| choice among several normalisation methods | found | [`normalization_algorithms()`](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L2-L37), [`normalize_matrix()`](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L55-L175), [`norm_algorithm` in filter_dataset/analysis_quickstart](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L213-L214), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L230-L238) |
| median or mean centring | found | [`normalize_matrix(algorithm="median")`](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L69-L71) → [`normalize_median()`](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L185-L190), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L6) |
| quantile normalisation | unclear | No built-in method; only a documented custom-function example. See note. |
| variance-stabilising normalisation | found | [`normalize_matrix(algorithm="vsn")`](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L83-L85) → `vsn::justvsn()`, [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L10) |
| robust scaling (e.g. z-score with robust estimators) | unclear | Robust per-sample scaling via `rlr` and median-based objectives exist, but no robust z-score standardisation is documented. See note. |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| (none) | |

# Details

## 1. NRM-STD-DOC: methods documented with a primary reference and assumptions

The `normalization_algorithms()` docstring in `R/util_normalization.R` describes each built-in algorithm in prose and gives a primary reference where one exists: `median` (line 6), `loess` (line 8, PMID:25605792 for limma), `vsn` (line 10, PMID:12169536, plus a description of the calibration/variance model), `rlr` (line 12, PMID:26566788 for MSqRob), `msempire` (line 14, PMID:31235637 for MS-EmpiRe), and the MS-DAP-specific `vwmb`/`mwmb`/`modebetween`/`modebetween_protein`/`vw`/`mw` methods (lines 16-30), each of which either references the MS-DAP manuscript or the `normalize_vwmb` function; `pairscale_mode_protein` references the pairscale package (line 32). The MS-DAP manuscript (the primary reference for the novel methods) is cited with a DOI in `README.md` (lines 25-31). Terminology is clarified (e.g. "Variation Within, Mode Between", "Mode Within, Mode Between", "log-foldchange mode"). This satisfies G1.0 (primary reference from published literature) and G1.3 (statistical terminology clarified).

- [normalization_algorithms() documentation and method list](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L2-L37)
- [MS-DAP manuscript citation with DOI](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/README.md#L25-L31)
- [userguide on normalisation options](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L230-L238)

## 2. NRM-UNB-LABELS: use of group labels in normalisation and documentation of the consequence

The normalisation pipeline passes group labels into the algorithms. In `normalize_peptide_intensity_column()` the group array is built from the sample group column and passed as `group_by_cols` to `normalize_matrix()` (`R/filter_peptides.R` lines 787-794). In `normalize_matrix()` the algorithms `vwmb`, `mwmb`, `vw`, `mw`, `modebetween`, `modebetween_protein`, `msempire` and `pairscale_mode_protein` consume `group_by_cols` for within- and between-group scaling and raise an error if it is absent (`R/util_normalization.R` lines 88-153). The documentation describes what these algorithms do (e.g. `modebetween_protein` "balances foldchanged between sample groups. Highly recommended"), but I searched the in-repository documentation (`intro.md`, `userguide.md`, `README.md`, `custom_norm_dea.md`, the man pages) and found no statement of the consequence of this group-aware normalisation for the downstream differential-expression test. Because the criterion requires the tool to either avoid group labels or document the consequence, and the tool does use group labels without documenting the consequence, the criterion is not met.

- [group array derived from sample group and passed to normalize_matrix()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L787-L794)
- [group-aware algorithms requiring group_by_cols](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L88-L153)
- [normalisation description in the userguide](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L230-L238)

## 3. NRM-PRV-RAW: unnormalised values kept alongside normalised ones

In the main pipeline, `filter_dataset()` builds separate `intensity_*` columns (e.g. `intensity_by_group`, `intensity_all_group`, `intensity_<contrast>`) from the raw `intensity` column, then normalises only those columns. `normalize_peptide_intensity_column()` removes only the target `col_intensity` and joins the normalised result back, leaving the raw `intensity` column intact (`R/filter_peptides.R` lines 812-815). The QC plotting function documents this design: the peptide tibble "must hold raw intensity data in 'intensity' column and filtered and normalized data in the column 'intensity_qc_basic'" (`R/plot_normalization.R` line 80). So raw (unnormalised) values are kept alongside the normalised ones.

- [normalise only the target column, leaving raw intensity intact](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L812-L815)
- [documented raw vs normalised columns](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_normalization.R#L80)

## 4. NRM-STD-TEST: correctness tests with a fixed seed

The file `tests/testthat/test_normalization.R` is entirely commented out (lines 2-45); it contains a naive data generator and QC plots but no `testthat` assertions, so it does not test correctness against known results. The only active normalisation test is `tests/testthat/test_normalization_reproducibility.R`, which asserts that repeated calls to `normalize_matrix()` for each algorithm in `normalization_algorithms()` return identical results (lines 15-21). This is a reproducibility check, not a correctness test against known expected values, and it deliberately does not set a seed (it generates `rnorm(1)` between calls, line 19). No correctness test against known results, and no fixed random seed, was found for the normalisation methods, so the criterion is not met.

- [commented-out correctness test](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_normalization.R#L2-L45)
- [reproducibility-only test, no fixed seed](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_normalization_reproducibility.R#L15-L21)

# Defects noticed

- `normalization_algorithms()` docstring for the `mw` option says "Same recommendations/notes as with 'vm' apply", but no `vm` algorithm exists; it should refer to `vw`. ([R/util_normalization.R#L30](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L30))

# Not run

- The MS-DAP manuscript (Koopmans et al. 2022) is not in the repository, so claims that the manuscript documents the consequence of group-aware normalisation for the test could not be checked; only in-repository documentation was assessed.
- No tool code was installed or executed (per the skill's ground rules); all evidence is from reading source, documentation and tests.
