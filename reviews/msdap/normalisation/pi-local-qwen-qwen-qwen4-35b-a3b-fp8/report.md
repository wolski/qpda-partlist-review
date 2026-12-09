---
title: "msdap — Normalisation: AI-assisted part review"
author: "unattended qpda review run (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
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
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: NRM-STD-DOC
      verdict: "✗"
      reason: "Four of twelve methods carry a PMID, but median, the VWMB/MWMB family and pairscale have no primary literature reference in the normalisation documentation. See 1."
    - criterion: NRM-UNB-LABELS
      verdict: "✗"
      reason: "Eight of twelve algorithms require sample-group labels, but no repository documentation states the consequence of group-aware normalisation for the downstream test. See 2."
    - criterion: NRM-PRV-RAW
      verdict: "✓"
      reason: "Unnormalised intensities are kept in the 'intensity' column while normalisation only replaces 'intensity_*' copies. See 3."
    - criterion: NRM-STD-TEST
      verdict: "✗"
      reason: "Determinism of every algorithm is tested, but nothing validates normalised output against known results; the one normalisation correctness test file is fully commented out. See 4."
  features:
    - label: choice among several normalisation methods
      status: "found"
      implementation: "The norm_algorithm argument of analysis_quickstart() and filter_dataset() accepts any of the 12 built-in algorithms listed by normalization_algorithms(), plus the name of a custom function (plugin); an array of algorithms is applied consecutively."
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L55-L176"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/normalization_algorithms.Rd#L9-L39"
    - label: median or mean centring
      status: "found"
      implementation: "The 'median' algorithm: normalize_median() scales each sample so all column medians equal the mean of the column medians."
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L180-L190"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L180-L184"
    - label: quantile normalisation
      status: "unclear"
      implementation: "Custom-normalisation plugin mechanism (norm_algorithm accepts a custom function name, dispatched via match.fun); doc/custom_norm_dea.Rmd contains a complete quantile-normalisation implementation as example user code."
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L155-L172"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/custom_norm_dea.Rmd#L76-L88"
      note: "No quantile method is built in (absent from normalization_algorithms()); quantile normalisation exists only as a worked example of user-supplied plugin code in doc/custom_norm_dea.Rmd (per-column 95% quantile scaling), so the row is matched partly by a documented mechanism and partly by documentation-embedded user code rather than a shipped feature."
    - label: variance-stabilising normalisation
      status: "found"
      implementation: "The 'vsn' algorithm: vsn::justvsn() applied to 2^x (justvsn expects non-log input)."
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L83-L85"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/normalization_algorithms.Rd#L14-L14"
    - label: robust scaling (e.g. z-score with robust estimators)
      status: "not found"
  new_features:
    - label: "variation/mode-based within- and between-group scaling (VWMB/MWMB family)"
      implementation: "normalize_vwmb() and normalize_modebetween_protein(), exposed as the algorithms vwmb, mwmb, vw, mw, modebetween and modebetween_protein"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/normalize_vwmb.R#L46-L158"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/normalization_algorithms.Rd#L20-L34"
    - label: "robust linear regression normalisation"
      implementation: "The 'rlr' algorithm: normalize_rlr() wrapping a port of MSqRob's normalize_rlr_MSqRob_implementation() (per-sample MASS::rlm of intensities against row medians)"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L231-L259"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/normalization_algorithms.Rd#L16-L16"
    - label: "clustering-based normalisation (MS-EmpiRe)"
      implementation: "The 'msempire' algorithm: normalize_msempire() wraps msEmpiRe::normalize() via a mock Biobase ExpressionSet; restricted to datasets with exactly 2 groups"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L194-L217"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/normalization_algorithms.Rd#L18-L18"
    - label: "kernel-density mode scaling at protein level (pairscale)"
      implementation: "The 'pairscale_mode_protein' algorithm: pairscale_mode_protein() rolls peptides up to proteins, runs pairscale::pairscale_mode() and back-ports the protein-level scaling factors to the peptide matrix"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L275-L320"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/normalization_algorithms.Rd#L38-L38"
  defects:
    - summary: "test_normalization.R is named as the normalisation validation test but contains only commented-out code; no active assertion exists in it"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_normalization.R#L1-L45"
    - summary: "The 'mw' algorithm documentation refers to recommendations for a 'vm' option that does not exist among the valid algorithm names (valid options are 'vw' and 'mw')"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L30-L30"
  not_run:
    - "none"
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

qpda-review, from local plugin at <repository>/skills/qpda-review (commit unknown).

# Method

- Components cloned: msdap at 8af39053b3b0df82601ee63d75eda275b7cedf6a
- Commands run, verbatim, with their exit status (all exit 0 unless noted):
  - `git init -q src/msdap && git -C src/msdap fetch -q --depth 1 https://github.com/ftwkoopmans/msdap 8af39053b3b0df82601ee63d75eda275b7cedf6a && git -C src/msdap checkout -q --detach FETCH_HEAD && git -C src/msdap rev-parse HEAD`
  - `ls -la src/msdap && find src/msdap -type f | head -100`
  - `ls src/msdap/R && ls src/msdap/tests && find src/msdap/tests -type f | head -50`
  - `grep -n -i "normalis\|normaliz" src/msdap/README.md | head -40`
  - `wc -l src/msdap/R/util_normalization.R src/msdap/R/normalize_vwmb.R src/msdap/tests/testthat/test_normalization.R src/msdap/tests/testthat/test_normalization_reproducibility.R`
  - `read` of R/util_normalization.R, R/normalize_vwmb.R, R/filter_peptides.R (offsets 200, 400, 750), R/quickstart.R (grep), tests/testthat/test_normalization.R, tests/testthat/test_normalization_reproducibility.R, tests/testthat/test_pipeline-vs-msqrob.R, tests/testthat/test_pipeline-vs-msempire.R, tests/testthat.R, doc/custom_norm_dea.Rmd, man/normalization_algorithms.Rd (all via `read`, `grep -n`, `nl`-style line-numbered output and `sed -n` on line-numbered ranges)
  - `grep -vn "^#\|^$" src/msdap/tests/testthat/test_normalization.R` (exit 1: no non-comment, non-empty lines)
  - `grep -rn "normalize" src/msdap/tests/testthat/*.R | grep -v test_normalization` and related greps over R/, man/, doc/
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

MS-DAP offers normalisation through the `norm_algorithm` argument of `analysis_quickstart()`/`filter_dataset()`, with 12 built-in algorithms (median centring, cyclic loess, VSN, MSqRob-style robust linear regression, MS-EmpiRe, and the tool's own VWMB/MWMB/mode-between family plus a pairscale protein-level variant) and a plugin mechanism for custom functions. Unnormalised values are demonstrably kept alongside normalised ones, and every algorithm is tested for run-to-run determinism. However, several methods lack a primary literature reference, group-aware methods' consequence for the downstream test is never documented, and no test validates normalised output against known results.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| NRM-STD-DOC | ✗ | Four of twelve methods carry a PMID; median, the VWMB/MWMB family and pairscale have none in the normalisation docs. See 1. |
| NRM-UNB-LABELS | ✗ | Group labels are required by eight algorithms, but no doc states the consequence for the downstream test. See 2. |
| NRM-PRV-RAW | ✓ | Raw intensities stay in `intensity`; normalisation only replaces `intensity_*` copies. See 3. |
| NRM-STD-TEST | ✗ | Determinism is tested for all algorithms; correctness against known results is not tested anywhere. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| choice among several normalisation methods | found | [`norm_algorithm` / `normalization_algorithms()`](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L35-L37), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/normalization_algorithms.Rd#L9-L39) |
| median or mean centring | found | [`normalize_median()`](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L180-L190), [docstring](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L180-L184) |
| quantile normalisation | unclear | Plugin mechanism ([dispatch](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L155-L172)) plus a quantile-normalisation example in [doc/custom_norm_dea.Rmd](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/custom_norm_dea.Rmd#L76-L88); no built-in quantile method, the example is user code |
| variance-stabilising normalisation | found | [`vsn` branch calling vsn::justvsn()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L83-L85), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/normalization_algorithms.Rd#L14-L14) |
| robust scaling (e.g. z-score with robust estimators) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| variation/mode-based within- and between-group scaling (VWMB/MWMB family) | [`normalize_vwmb()` / `normalize_modebetween_protein()`](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/normalize_vwmb.R#L46-L158) |
| robust linear regression normalisation | [`normalize_rlr()`](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L231-L259) |
| clustering-based normalisation (MS-EmpiRe) | [`normalize_msempire()`](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L194-L217) |
| kernel-density mode scaling at protein level (pairscale) | [`pairscale_mode_protein()`](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L275-L320) |

# Details

## 1. NRM-STD-DOC: primary references and assumptions per method

I read the full method documentation in the roxygen block of `R/util_normalization.R` (rendered as `man/normalization_algorithms.Rd`). Every method gets a prose description of its mechanics, and the wrapper `normalize_matrix()` documents the log2 input expectation and the thresholding of results at 1. Four methods carry a primary literature reference (PMID) in this documentation: loess (PMID:25605792), vsn (PMID:12169536), rlr (PMID:26566788) and msempire (PMID:31235637).

What is missing: `median` has no reference at all; the VWMB/MWMB family (`vwmb`, `mwmb`, `modebetween`, `modebetween_protein`, `vw`, `mw`) — the tool's own signature methods — carries no literature reference in its own documentation, only the internal pointer "See further MS-DAP function normalize_vwmb" and, in `quickstart.R`, "see MS-DAP manuscript" (the platform paper, Koopmans et al. 2022, is cited in README.md and inst/CITATION but is not given as a reference for these algorithms in the normalisation documentation); `pairscale_mode_protein` carries only a GitHub URL. G1.0 asks that statistical software list at least one primary reference from published academic literature for what it implements; for roughly half of the offered methods this is not met within the part's documentation, so the criterion is not met, even though the assumption/mechanism descriptions (G1.3) are otherwise detailed.

- [method documentation with PMIDs](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L1-L33)
- [man/normalization_algorithms.Rd](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/normalization_algorithms.Rd#L9-L39)
- [normalize_vwmb docstring (no reference)](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/normalize_vwmb.R#L1-L32)
- [MS-DAP citation (README)](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/README.md#L25-L31)
- [inst/CITATION](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/CITATION#L1-L11)

## 2. NRM-UNB-LABELS: group labels in normalisation

Group labels enter normalisation pervasively. In `normalize_matrix()`, the algorithms `vwmb`, `mwmb`, `vw`, `mw`, `modebetween`, `modebetween_protein`, `msempire` and `pairscale_mode_protein` require `group_by_cols` (sample groups) and log an error when it is missing or malformed; `normalize_vwmb()` asserts `groups` and uses it to define the within-group scaling and between-group balancing. So the "does not use group labels" branch of the criterion does not apply; the second branch does.

What the repository documentation states: each group-aware method's documentation describes what it does — e.g. vwmb "scales between all pairwise sample groups such that the log-foldchange mode is zero" (R/util_normalization.R#L16-L21), modebetween_protein "balances foldchanged between sample groups. Highly recommended, see MS-DAP manuscript" (R/quickstart.R#L52), and the per-contrast normalisation option is flagged as complicating interpretation because "the exact data used is different in each contrast" (R/quickstart.R#L34-L36, doc/userguide.Rmd#L184-L186). What I could not find anywhere in the repository (R docstrings, man/, doc/, README) is a statement of the consequence of group-aware normalisation for the downstream statistical test: that forcing the between-group log-foldchange mode to zero centers the very quantity the DEA tests, that genuine group differences may be attenuated or removed, or that the test accounts for the group information consumed by normalisation. The mechanism is documented; the consequence for the test is not, so the criterion is not met.

- [normalize_matrix group requirements](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L88-L152)
- [normalize_vwmb docstring and validation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/normalize_vwmb.R#L1-L60)
- [quickstart Normalization section](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L50-L57)
- [per-contrast caveat](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L34-L36)

## 3. NRM-PRV-RAW: unnormalised values kept alongside normalised ones

The code shows unnormalised values are retained. `filter_dataset()` collects the columns to normalise with `grep("^intensity_", colnames(dataset$peptides))`, a pattern that does not match the bare `intensity` column, and `normalize_peptide_intensity_column()` replaces only the targeted `col_intensity` column (`select(-one_of(!!col_intensity)) %>% full_join(...)`). `filter_peptides_by_group()` makes the retention explicit: it first copies `dataset$peptides$intensity` into the new `intensity_*` column (filter_peptides.R#L737) and then normalises only the copy (filter_peptides.R#L749). In the returned dataset, the raw `intensity` column and the normalised `intensity_by_group`/`intensity_all_group`/`intensity_contrast: ...` columns coexist. `dea.R` confirms the design intent: `get_column_intensity()` prioritises the filtered/normalised columns and falls back to the raw column, labelled "input data as-is" (R/dea.R#L63-L78). `analysis_quickstart()` routes its `norm_algorithm` through `filter_dataset()` (R/quickstart.R#L242-L247), so this holds in the main workflow.

- [cols_intensity selection excludes bare 'intensity'](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L400-L400)
- [normalisation loop over intensity_* columns](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L436-L440)
- [copy then normalise in filter_peptides_by_group](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L722-L752)
- [column replacement in normalize_peptide_intensity_column](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L812-L815)
- [get_column_intensity: raw 'intensity' as fallback](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L63-L78)

## 4. NRM-STD-TEST: correctness tests and fixed seeds

I read every test file under tests/testthat. `test_normalization.R` — the file that would plausibly hold normalisation correctness tests — contains only comments; `grep -vn "^#\|^$"` on it returns nothing (exit 1), so no active assertion exists. `test_normalization_reproducibility.R` loops over all of `normalization_algorithms()` and, for each, runs `normalize_matrix()` once, then three more times with an intervening `rnorm(1)` draw, asserting identical output each time (lines 12-26). This tests that results are independent of the RNG state (determinism), which covers the spirit of G5.5 (no unseeded randomness dependence) but is not a correctness test.

Nothing tests normalised output against known or reference results (G5.4): the two pipeline-comparison tests do not exercise normalisation — `test_pipeline-vs-msqrob.R` calls `filter_dataset(..., norm_algorithm = "", ...)` (line 70) and its vsn normalisation line is commented out (lines 40-41), and `test_pipeline-vs-msempire.R` tests the MS-EmpiRe DEA algorithm, not the `msempire` normalisation algorithm. With G5.4 unmet, the criterion fails despite the determinism testing.

- [test_normalization.R: entirely commented out](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_normalization.R#L1-L45)
- [test_normalization_reproducibility.R: determinism for all algorithms](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_normalization_reproducibility.R#L12-L26)
- [pipeline-vs-msqrob test with norm_algorithm = "" ](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msqrob.R#L66-L71)

# Defects noticed

- `tests/testthat/test_normalization.R` is named and headed as validating that normalisation "maintains data integrity", but every line is commented out; no active assertion runs. See [test_normalization.R#L1-L45](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_normalization.R#L1-L45).
- The `mw` algorithm documentation says "Same recommendations/notes as with \"vm\" apply", but no `vm` option exists among the valid algorithm names (the valid options are `vw` and `mw`). See [R/util_normalization.R#L30-L30](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L30-L30).

# Not run

- none