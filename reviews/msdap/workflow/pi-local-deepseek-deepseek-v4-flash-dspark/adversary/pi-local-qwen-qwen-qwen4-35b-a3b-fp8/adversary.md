---
title: "msdap — Workflow: adversary review"
author: "Adversary reviewer (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-08
qpda:
  schema: 1
  kind: adversary
  tool: msdap
  part: workflow
  reviewed_report:
    harness: pi
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: WRK-REP-RECORD
      outcome: "confirmed"
      reason: "Report records version, session info, R history and log, but no seed is recorded with the results; the cited hardcoded seeds are real. See 1."
    - criterion: WRK-REP-RERUN
      outcome: "confirmed"
      reason: "The cited reproducibility tests rerun each algorithm three times with an rnorm(1) draw in between and assert identical results, and the stochastic algorithms hardcode their seeds. See 2."
    - criterion: WRK-STD-EXTTEST
      outcome: "confirmed"
      reason: "No test invokes analysis_quickstart() (the only occurrence in tests/ is commented out), no extended-test switch exists, and there is no CONTRIBUTING.md or tests/README.md. See 3."
  feature_checks:
    - label: "container image (Docker, Apptainer)"
      outcome: "confirmed"
      reason: "Dockerfile and documented docker pull exist and do what the label says for Docker; no Apptainer-specific support exists, but a Docker image is the container image offered. See 4."
    - label: "pre-execution parameter validation"
      outcome: "confirmed"
      reason: "quickstart.R L143-230 and dea.R L140-174 contain the cited output_dir, filter-parameter, dataset-integrity, decoy and DEA input checks. See 5."
  not_run:
    - "The Docker image (ftwkoopmans/msdap) was not pulled or inspected; only the Dockerfile and docs were read."
    - "Whether the testthat tests actually pass was not verified, per the ground rule of never running the tool's code."
    - "The launcher scripts were not executed, so the reviewer's shell-assignment defect claim was assessed by reading only (it is not part of the verdict/feature checks)."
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

- Components cloned: msdap at `8af39053b3b0df82601ee63d75eda275b7cedf6a`
- Session read: the session (pi, DeepSeek-V4-Flash-DSpark, 65 bash calls) shows the reviewer read the qpda-review skill files, cloned the repository, and read or inspected `R/quickstart.R`, `R/dea.R`, `R/stats_differential_abundance.R`, `R/dataset.R`, `R/util_log.R`, `R/report_as_rmarkdown.R`, `R/export_data_tables.R`, `inst/rmd/report.Rmd`, `README.md`, `doc/userguide.md`, `doc/docker.md`, `doc/custom_norm_dea.md`, `docker/Dockerfile`, `docker/msdap_launcher_unix.sh`, `DESCRIPTION`, `.Rbuildignore`, `tests/testthat.R`, all eight `tests/testthat/` files, `tests/prepare_test_datasets.R`, two `tests/exploration/` scripts and two `examples/` scripts, plus greps for seed/extended/skip/Sys.getenv/restart/config-file/nextflow/apptainer terms. Nothing of the tool was installed or executed; no evidence link in the report was left unopened.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

All three verdicts are confirmed and both found features are confirmed; no false claims and no disputed verdicts were found. The session is clean (no installation or execution of the tool, no unopened evidence links) and no prompt-injection text was found in the reviewed repository.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| WRK-REP-RECORD | ✗ | confirmed | Version, session info, R history and log are in the PDF report; the hardcoded random seeds are not recorded with the results. See 1. |
| WRK-REP-RERUN | ✓ | confirmed | Reproducibility tests rerun DEA and normalisation three times each with random draws in between and assert identical results; seeds are hardcoded in the algorithms. See 2. |
| WRK-STD-EXTTEST | ✗ | confirmed | No test calls analysis_quickstart(), no extended-test switch, and no developer documentation of test conditions exists. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| container image (Docker, Apptainer) | confirmed | Dockerfile builds the image and the docs document docker pull; no Apptainer-specific support exists, noted in the details. See 4. |
| pre-execution parameter validation | confirmed | The cited checks in quickstart.R and dea.R exist at the pinned commit. See 5. |

# Details

## 1. WRK-REP-RECORD: version and parameters recorded, seeds not

I checked the report template and the seed-hardcoding claims at the pinned commit. `inst/rmd/report.Rmd` line 3 sets `subtitle: "version: r msdap::msdap_version() ..."` (cited range L1-L13), the log section is at L617-657, the "R command history" section (which documents the user's parameter settings, with the source() caveat) at L660-692, and the "R session info" section at L697-723 — all exactly as cited. The seeds: `de_msempire()` sets `set.seed(123)` at stats_differential_abundance.R L326 (cited L320-326), the msqrob path sets `set.seed(123)` at L410 (cited L405-410), and `permute_ab()` sets `set.seed(1234)` at dea.R L443 (cited L437-443; function starts at L432). A grep for "seed" across `inst/`, `doc/`, `README.md` and the export/log code found no place where a seed is written to the report or an output file. The criterion requires version, parameters **and** random seeds to be recorded with the results; since seeds are not, ✗ stands.

- [report.Rmd subtitle](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L1-L13)
- [report.Rmd R command history](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L660-L692)
- [stats_differential_abundance.R set.seed(123)](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L320-L326)
- [dea.R permute_ab set.seed(1234)](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L432-L443)

## 2. WRK-REP-RERUN: reproducibility shown by tests

The cited tests exist and assert what the report says. `test_dea_reproducibility.R` L17-29 loops three times over ebayes/msqrob/msempire, draws `rnorm(1)` between runs and asserts equal protein_id, foldchange.log2 and qvalue. `test_normalization_reproducibility.R` L12-26 does the same for every normalisation algorithm. `test_pipeline-vs-msempire.R` L36-41 runs MS-EmpiRe twice under `set.seed(123)` and asserts identical p-values; the MS-DAP path hardcodes the same seed (see 1). `test_pipeline-vs-msqrob.R` L68-76 runs `filter_dataset()` + `dea()` on the MSqRobSum example dataset. The stochastic algorithms hardcode their seeds, so rerunning with the same inputs gives identical results; the ✓ stands. Whether the tests actually pass cannot be checked without running them, but the criterion ("shown by a test or documented procedure") is met by the tests as written.

- [test_dea_reproducibility.R](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_dea_reproducibility.R#L17-L29)
- [test_normalization_reproducibility.R](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_normalization_reproducibility.R#L12-L26)
- [test_pipeline-vs-msqrob.R](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msqrob.R#L68-L76)

## 3. WRK-STD-EXTTEST: no end-to-end workflow test, no extended-test framework

A grep of `tests/` for `analysis_quickstart` finds exactly one hit, at test_fragpipe_parser.R L31, inside a commented-out block — no test invokes the full-workflow entry point. The three other small test files (test_filtering.R, test_normalization.R, test_fragpipe_parser.R) are indeed almost entirely commented out, as the report says. A grep for `extended`, `skip_on`, `Sys.getenv` and `EXTENDED` in `tests/` and `.github/` returns nothing (the repository has no `.github/` directory), and neither `CONTRIBUTING.md` nor `tests/README.md` exists. The cited component tests (import → filter → DEA, normalisation) do run on example data, so the criterion is only partly met; given the absence of an end-to-end test of `analysis_quickstart()` and of the G5.10/G5.12 extended-test framework, the ✗ stands.

- [test_fragpipe_parser.R commented analysis_quickstart call](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_fragpipe_parser.R#L31)
- [tests/testthat.R](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat.R#L1-L20)

## 4. Feature: container image (Docker, Apptainer)

The Dockerfile at docker/Dockerfile L1-L53 builds an image from rocker/verse:4.4.0 installing MS-DAP and dependencies; doc/docker.md L14-22 describes the provided container, and README.md L220-241 documents pulling it (docker pull ftwkoopmans/msdap). The label also names Apptainer, but a grep for "apptainer" and "singularity" across the whole repository returns no match, and doc/docker.md states "only the Docker software is needed". Since a Docker image is the container image the tool ships (and Docker images run under Apptainer), I confirm the feature, but note that Apptainer-specific support is not documented — the reviewer's evidence covers only the Docker half of the label.

- [docker/Dockerfile](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/docker/Dockerfile#L1-L53)
- [doc/docker.md](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/docker.md#L14-L22)

## 5. Feature: pre-execution parameter validation

quickstart.R L143-L230 contains the cited checks: output_dir type/validity (L147-149), directory creation and write access (L155-165), pre-run check that all output files are accessible (L191-207), the filter-parameter check requiring at least one active filter (L214-216), `check_dataset_integrity()` (L226) and the decoy check (L228-230). dea.R L140-L174 validates qval_signif, fc_signif, rollup_algorithm, dea_algorithm options and contrasts before analysis. The documentation link (userguide.md L197-L265) shows the parameterised `analysis_quickstart()` call these checks guard; it does not itself describe the validation behaviour, but the code evidence at the pinned commit is unambiguous, so the feature is confirmed.

- [quickstart.R parameter checks](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L143-L230)
- [dea.R input validation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L140-L174)

# Not run

- The Docker image (ftwkoopmans/msdap) was not pulled or inspected; only the Dockerfile and documentation were read.
- Whether the testthat tests actually pass was not verified, per the ground rule of never running the tool's code.
- The launcher scripts were not executed; the reviewer's shell-assignment defect (docker/msdap_launcher_unix.sh L48) and the version-mismatch defect (DESCRIPTION 1.2.4 vs 1.2.3) were assessed by reading only, and are not part of the verdict/feature checks in this adversary review.