---
title: "msdap — Workflow: adversary review"
author: "Wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: msdap
  part: workflow
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: WRK-REP-RECORD
      outcome: "confirmed"
      reason: "Version is recorded in the QC report, but parameters are captured only via the fragile R-history capture and seeds are hardcoded and never recorded. See 1."
    - criterion: WRK-REP-RERUN
      outcome: "confirmed"
      reason: "Dedicated reproducibility tests plus hardcoded seeds show identical results on rerun of the stochastic stages. See 2."
    - criterion: WRK-STD-EXTTEST
      outcome: "confirmed"
      reason: "No test runs analysis_quickstart() end to end, and there is no extended-test framework or test-condition documentation. See 3."
  feature_checks:
    - label: container image (Docker, Apptainer)
      outcome: "confirmed"
      reason: "A Dockerfile and launcher scripts exist and are documented, and Docker alone satisfies the row. See 4."
    - label: pre-execution parameter validation
      outcome: "confirmed"
      reason: "analysis_quickstart() validates output_dir, filter parameters, legacy contrasts and dataset integrity before heavy work. See 5."
  not_run:
    - "The test suite was not executed, so whether the pipeline-vs tests currently pass (given the algo_de argument mismatch) was not re-verified; evidence is source-read only."
    - "The published Docker image and GitHub release artifacts were not inspected; only the repository at the pinned commit was examined."
    - "No R code was run; all evidence was confirmed by reading source files with line numbers."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: msdap
> Part: workflow
> Components, each to be cloned at the given version:
> - msdap: https://github.com/ftwkoopmans/msdap at 8af39053b3b0df82601ee63d75eda275b7cedf6a
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: msdap at 8af39053b3b0df82601ee63d75eda275b7cedf6a (`git rev-parse HEAD` = 8af39053b3b0df82601ee63d75eda275b7cedf6a).
- Session read: the reviewer opened the qpda-review skill and its references, then inspected the clone with read-only `ls`, `find`, `grep`, `nl -ba`, `sed -n`, `wc` and one `read` of `R/quickstart.R`. It never ran R or installed the tool. It wrote `report.md` and then ran a `sed -i` to correct one evidence anchor (`R/quickstart.R#L95-L138` → `#L107-L138`); that edits the report, not the clone. Every evidence link cited in the report corresponds to a range the session actually opened.
- Prompt check: passed (quoted from `input/prompt_check.txt`: "passed: the session's first user message equals the rendered prompt").

# Headline

All three verdicts in the report are confirmed, and both found features are confirmed. The report's ✗ for WRK-REP-RECORD (version recorded, parameters only via a fragile R-history capture, seeds hardcoded and unrecorded), its ✓ for WRK-REP-RERUN (reproducibility tests plus hardcoded seeds), and its ✗ for WRK-STD-EXTTEST (no end-to-end `analysis_quickstart()` test, no extended-test framework, no test-condition docs) all match the source at the pinned commit. The two found features (Docker container image, pre-execution parameter validation) are genuine. No false claims were found; no verdict or feature needed to be disputed.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| WRK-REP-RECORD | ✗ | confirmed | Version is recorded; parameters only via R-history capture; seeds hardcoded, not recorded. See 1. |
| WRK-REP-RERUN | ✓ | confirmed | Reproducibility tests and hardcoded seeds show identical rerun results for stochastic stages. See 2. |
| WRK-STD-EXTTEST | ✗ | confirmed | No end-to-end test of `analysis_quickstart()`; no extended-test framework or test-condition docs. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| container image (Docker, Apptainer) | confirmed | Dockerfile + launcher scripts exist and are documented; Docker alone satisfies the row. See 4. |
| pre-execution parameter validation | confirmed | `analysis_quickstart()` validates output_dir, filters, legacy contrasts and dataset integrity before heavy work. See 5. |

# Details

## 1. WRK-REP-RECORD: version recorded, parameters and seeds not

The reviewer's reasoning matches the code. `inst/rmd/report.Rmd` L3 renders `msdap::msdap_version()` in the subtitle, and L697-717 render an "R session info" section explicitly framed as facilitating reproducibility. Parameters are captured only by the "R command history" section (report.Rmd L661-692), which replays `history_as_string`; the report itself warns at L689-691 that using `source()` defeats this. That capture is produced by `generate_pdf_report()` via `savehistory()` in `R/report_as_rmarkdown.R` L129-145, which reads the `.Rhistory` file and depends on an interactive R session. The quickstart arguments are not written anywhere by `analysis_quickstart()`: R/quickstart.R L140-293 handles output-dir creation, validation, filtering, DEA and exports but never writes the argument list; the `save(dataset, ...)` at L269 stores only the dataset object. Seeds are hardcoded constants (`set.seed(123)` at stats_differential_abundance.R L326, L410, L496; `set.seed(1234)` at dea.R L443), documented as hardcoded at dea.R L348, and no "seed" text appears in `inst/rmd/` or the export code. I found no mechanism that records parameters or seeds with the results, so the ✗ is supported.

- [report.Rmd version subtitle](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L1-L3)
- [report.Rmd R command history section](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L661-L692)
- [report_as_rmarkdown.R history capture](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/report_as_rmarkdown.R#L129-L145)
- [stats_differential_abundance.R hardcoded seeds](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L324-L326)
- [quickstart.R outputs (no parameter record)](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L243-L293)

## 2. WRK-REP-RERUN: reproducibility shown by tests and hardcoded seeds

Confirmed. `test_dea_reproducibility.R` L17-28 runs the ebayes, msqrob and msempire interfaces repeatedly, draws `rnorm(1)` between runs to avoid dependence on prior RNG state, and asserts identical `protein_id`, `foldchange.log2` and `qvalue`. `test_normalization_reproducibility.R` L12-26 does the same for every normalization algorithm, asserting identical normalized matrices. The hardcoded seeds are present exactly where cited (set.seed(123) at stats_differential_abundance.R L326/L410/L496; set.seed(1234) at dea.R L443), and the exploration script `tests/exploration/msempire_reproducibility_needs_set-seed.R` L58-64 demonstrates the underlying MS-EmpiRe problem and the seed fix. Filtering and export are deterministic transforms of the dataset object as far as the source shows. A full-workflow rerun test is indeed absent, but the reviewer judged that gap under WRK-STD-EXTTEST, which is the appropriate split, so the ✓ stands.

- [test_dea_reproducibility.R](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_dea_reproducibility.R#L17-L28)
- [test_normalization_reproducibility.R](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_normalization_reproducibility.R#L12-L26)
- [hardcoded seed before MS-EmpiRe](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L324-L326)
- [hardcoded seed before bootstrap](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L442-L443)

## 3. WRK-STD-EXTTEST: no end-to-end test of the full run on example data

Confirmed. A repository-wide search for `analysis_quickstart` shows the only call in the test suite is `tests/testthat/test_fragpipe_parser.R` L31-51, which is fully commented out and depends on private Windows paths (`C:/VU/projects/...`). `test_pipeline-vs-msqrob.R` runs `import_maxquant_peptides`, `filter_dataset` and `dea()` (L57-119) but not the documented full-run entry point, and `test_pipeline-vs-msempire.R` is analogous. The reproducibility and normalization tests run on the MS-EmpiRe yeast spike-in and the bundled Skyline DIA dataset via `prepare_test_datasets.R`. No extended-test framework exists: there is no `.github` (no CI config), no `MYPKG_EXTENDED_TESTS`-style flag, and `tests/testthat.R` is a commented-out TODO stub (L1-12). There is no `CONTRIBUTING.md` and no `tests/README.md`, so G5.10 (common framework switched on by a flag) and G5.12 (test conditions documented in developer docs) are unmet. The ✗ is supported.

- [commented-out analysis_quickstart() call in tests](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_fragpipe_parser.R#L31-L51)
- [stage-level pipeline test on example data](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msqrob.R#L57-L119)
- [tests/testthat.R TODO stub](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat.R#L1-L12)

## 4. container image (Docker, Apptainer): confirmed

`docker/Dockerfile` exists and builds a `rocker/verse:4.4.0`-based image with system and R dependencies, installing MS-DAP (it references local build artifacts `temp/msdap_1.2.3.tar.gz` at L36 and `temp/exampledata` at L47 — a defect the report correctly flags, not a reason to reject the feature). Launcher scripts `msdap_launcher_unix.sh` and `msdap_launcher_windows.ps1` pull and run the `ftwkoopmans/msdap` image. README.md L220-241 and doc/docker.md L111-140 document the container. No Apptainer/Singularity `.def` file exists anywhere in the repo, so the row is satisfied by Docker alone, as the report states. Confirmed.

- [docker/Dockerfile](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/docker/Dockerfile#L1-L55)
- [docker/msdap_launcher_unix.sh](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/docker/msdap_launcher_unix.sh#L47-L83)
- [README Docker section](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/README.md#L220-L241)
- [doc/docker.md](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/docker.md#L111-L140)

## 5. pre-execution parameter validation: confirmed

`analysis_quickstart()` validates before heavy work. `error_legacy_contrast_definitions(dataset)` runs first (quickstart.R L141); the output-dir block checks the `output_dir` value, write access, creates the directory and pre-checks output-file accessibility (L143-211, with the comment at L191 "check if all output files we want to write to are accessible, before running any time-consuming code"); it errors if no peptide filter parameter is set (L214-216); and after merging fractions it runs `check_dataset_integrity(dataset)` plus a decoy check (L225-230). `check_dataset_integrity()` (exported, dataset.R L64-97) validates the dataset is a list, that required properties exist, the peptide/protein/sample tibble schemas, and cross-table identifier consistency. `error_legacy_contrast_definitions` is documented at sample_metadata.R L487-494. Confirmed.

- [analysis_quickstart() validation block](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L140-L165)
- [check_dataset_integrity()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dataset.R#L64-L97)
- [error_legacy_contrast_definitions](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L487-L494)

# Not run

- The test suite was not executed, so whether `test_pipeline-vs-msqrob.R` and `test_pipeline-vs-msempire.R` currently pass — e.g. despite the `algo_de` argument mismatch the report lists as a defect — was not re-verified; evidence is source-read only.
- The published Docker image and GitHub release artifacts were not inspected; only the repository at the pinned commit was examined, and the Docker build context (`docker/temp/`) is not part of it.
- No R code was run, so the rerun behaviour and the validation error paths were confirmed by reading the tests and source, not by execution.
