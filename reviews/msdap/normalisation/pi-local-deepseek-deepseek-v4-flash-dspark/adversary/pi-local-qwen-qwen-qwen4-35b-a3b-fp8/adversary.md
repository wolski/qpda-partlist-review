---
title: "msdap — Normalisation: adversary review"
author: "Wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-08
qpda:
  schema: 1
  kind: adversary
  tool: msdap
  part: normalisation
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: NRM-STD-DOC
      outcome: "confirmed"
      reason: "All cited docstring lines carry the claimed descriptions and references; the only gap is the broken \"vm\" note, which the report lists as a defect. See 1."
    - criterion: NRM-UNB-LABELS
      outcome: "confirmed"
      reason: "Group labels are passed into eight algorithms, and no in-repository text states the consequence for the test; the closest text is a QC recommendation. See 2."
    - criterion: NRM-PRV-RAW
      outcome: "confirmed"
      reason: "Normalisation only touches columns matching ^intensity_, so dataset$peptides$intensity stays raw, as claimed. See 3."
    - criterion: NRM-STD-TEST
      outcome: "confirmed"
      reason: "test_normalization.R is fully commented out and the only live test asserts seed-independence, not known results. See 4."
  feature_checks:
    - label: choice among several normalisation methods
      outcome: "confirmed"
      reason: "normalization_algorithms() lists twelve options, normalize_matrix() dispatches on them and norm_algorithm is a documented parameter. See 5."
    - label: median or mean centring
      outcome: "confirmed"
      reason: "algorithm=\"median\" routes to normalize_median(), which subtracts per-sample column medians. See 6."
    - label: variance-stabilising normalisation
      outcome: "confirmed"
      reason: "algorithm=\"vsn\" calls vsn::justvsn() on 2^x, with PMID:12169536 in the docstring. See 7."
  not_run:
    - "The MS-DAP manuscript (Koopmans et al. 2022) is not in the repository, so as in the reviewed report I could not check whether it documents the consequence of group-aware normalisation for the test."
    - "The two \"unclear\" feature rows (quantile normalisation, robust scaling) were not checked, per the skill's instruction to check only found and new-feature entries."
    - "No tool code was installed or executed; nothing was verified by running msdap or its tests, only by reading source, documentation and tests at the pinned commit."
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

- Components cloned: msdap at 8af39053b3b0df82601ee63d75eda275b7cedf6a (verified with `git rev-parse HEAD`; `git status --short` empty).
- Session read: the session (pi JSONL, 153 lines) shows one `git` clone of msdap at the pinned SHA, then read-only inspection only — `ls`, `grep`, `rg`, `nl -ba`, `sed -n` and `read` of `R/util_normalization.R`, `R/normalize_vwmb.R`, `R/filter_peptides.R`, `R/quickstart.R`, `R/util_generic.R`, `R/plot_normalization.R`, `README.md`, `doc/userguide.md`, `doc/intro.md`, `doc/custom_norm_dea.md`, `man/normalize_matrix.Rd`, `man/normalization_algorithms.Rd`, `tests/testthat/test_normalization.R`, `tests/testthat/test_normalization_reproducibility.R`, `tests/testthat/test_pipeline-vs-msqrob.R`, `tests/exploration/msempire_reproducibility_needs_set-seed.R` — plus `python3`/`ruby` YAML syntax checks and `env`/`node --version` for the harness metadata. Nothing of the tool was installed or executed; the report's "Commands run" list matches the session, and the report claims nothing the session does not show.
- Prompt check: "passed: the session's first user message equals the rendered prompt".

# Headline

All four verdicts are confirmed and all three found features are confirmed; no false feature claims and no disputed verdicts. The report's evidence links all resolve at the pinned commit and every cited line range shows what the report says is there. Two caveats are recorded rather than disputed: the nearest documentation of the consequence of group-aware normalisation (`doc/intro.md#L670-L679`) is a QC recommendation that the report neither cited nor read, and the `median` algorithm has no primary reference at all. I found no instruction-like or prompt-injection text in the repository, and the session shows no execution of tool code.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| NRM-STD-DOC | ✓ | confirmed | Every cited docstring line carries the claimed description and reference; the broken `"vm"` note is listed by the report as a defect, not leaned on. See 1. |
| NRM-UNB-LABELS | ✗ | confirmed | Group labels reach eight algorithms and no in-repository text states the consequence for the test. See 2. |
| NRM-PRV-RAW | ✓ | confirmed | `cols_intensity = grep("^intensity_", ...)` excludes the raw `intensity` column, which is never normalised in place. See 3. |
| NRM-STD-TEST | ✗ | confirmed | The correctness test file is entirely commented out; the live test asserts repeated calls agree, not that results are correct. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| choice among several normalisation methods | confirmed | `normalization_algorithms()` returns twelve IDs and `normalize_matrix()` dispatches on them; `norm_algorithm` is a documented parameter of `filter_dataset()` and `analysis_quickstart()`. See 5. |
| median or mean centring | confirmed | `algorithm == "median"` returns `threshold_numerics(normalize_median(...))`, and `normalize_median()` subtracts per-sample column medians. See 6. |
| variance-stabilising normalisation | confirmed | `algorithm == "vsn"` calls `vsn::justvsn(2^x_as_log2)`, documented with PMID:12169536 and a variance-model description. See 7. |

# Details

## 1. NRM-STD-DOC: documented methods and references

I re-read `R/util_normalization.R#L1-L37` with line numbers. Line 6 documents `median`, line 8 `loess` with PMID:25605792, line 10 `vsn` with PMID:12169536 and a quote of the calibration/variance model, line 12 `rlr` with PMID:26566788, line 14 `msempire` with PMID:31235637, lines 16-30 the MS-DAP-specific `vwmb`, `mwmb`, `modebetween`, `modebetween_protein`, `vw`, `mw`, and line 32 `pairscale_mode_protein` with a package URL. Terminology is spelled out ("Variation Within, Mode Between", "Mode Within, Mode Between"). `README.md#L25-L31` does carry the Koopmans et al. (2022) citation with its DOI on line 31, and `R/normalize_vwmb.R#L5-L20` documents the two-step algorithm and the assumptions (log-transformed input, group array, the "not recommended!" ways of ignoring groups). Assumptions of the entry point are documented at `R/util_normalization.R#L43-L49` (input must be log2, values below 1 are thresholded at 1, `group_by_rows` required for `modebetween_protein`). The ✓ holds.

Two caveats I did not turn into disputes. First, `median` has no primary reference at all in the docstring; it is a textbook operation and the report's phrasing ("where published") covers it, but a stricter reading of "each method is documented with a primary reference" would not. Second, the `mw` note at line 30 ends "Same recommendations/notes as with 'vm' apply" and no `vm` algorithm exists in `normalization_algorithms()` (line 36) — the report already lists this under Defects noticed, so it does not need to move the verdict.

- [normalization_algorithms() docstring and ID list](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L2-L37)
- [MS-DAP manuscript citation with DOI](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/README.md#L25-L31)
- [normalize_vwmb() algorithm description and assumptions](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/normalize_vwmb.R#L5-L20)

## 2. NRM-UNB-LABELS: group labels used, consequence undocumented

The code half of the verdict checks out exactly. `R/filter_peptides.R#L787-L794` builds `m_groups` from `dataset$samples$group` and passes it as `group_by_cols` to `normalize_matrix()` for every algorithm in the loop. In `R/util_normalization.R`, `vwmb` (L88-93), `mwmb` (L95-100), `vw` (L103-108), `mw` (L111-116), `modebetween` (L119-124), `modebetween_protein` (L126-135), `msempire` (L137-146) and `pairscale_mode_protein` (L148-153) all consume `group_by_cols` for within- or between-group scaling, and the first seven abort via `append_log(..., type = "error")` when `valid_mask` is false. The cited range L88-L153 does contain all of that.

For the ✗ I searched the documentation under other names than the report used. Beyond the files the report lists, I grepped all nine `doc/*.md` files plus `README.md` for `p-value`, `statistic`, `false discovery`, `type i error`, `balanced`, `balance`, and `foldchange distribution`. The closest statements I found are `doc/userguide.md#L231` ("modebetween_protein ... this balances foldchanged between sample groups. Highly recommended, see MS-DAP manuscript") and `doc/intro.md#L670-L679` ("inspect the protein foldchange distributions from all statistical testing to check if the null hypothesis holds ... If the mode is far from 0, consider alternative normalization strategies"). Both are recommendations and QC diagnostics about the normalisation choice; neither states what using group labels does to the downstream test. The report's ✗ stands, though it should be read as "no such statement in the in-repository documentation", which is the same limitation the report records under Not run for the MS-DAP manuscript. I note that `doc/intro.md#L670-L679` is the nearest miss and the session shows the reviewer read `doc/intro.md` only at offsets 140-210 and 280-350, so this passage was never opened by the reviewer; it does not change the outcome, but the report's wording ("I searched ... and found no statement") overstates coverage by one file section.

- [group array derived from sample metadata and passed to normalize_matrix()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L787-L794)
- [group-aware algorithms requiring group_by_cols](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L88-L153)
- [closest documented statement: foldchange mode QC and normalisation strategy](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/intro.md#L670-L679)

## 3. NRM-PRV-RAW: raw values kept alongside normalised ones

The report's mechanism claim is stronger than the two links it cites, and it holds. `R/filter_peptides.R#L400` sets `cols_intensity = grep("^intensity_", colnames(dataset$peptides), ignore.case = T, value=T)`, which cannot match the bare column `intensity`, and the normalisation loop at L436-L441 iterates only over `cols_intensity`. The filtered columns are copies of the raw column (`intensity_all_group = dataset$peptides$intensity` at L336, `intensity_<contrast>` at L386-L387, `intensity_by_group_*` at L321), so normalisation writes into new columns. `normalize_peptide_intensity_column()` at L812-L815 removes only `col_intensity` and full-joins the result back. `R/plot_normalization.R#L80` states the contract explicitly: the peptide tibble "must hold raw intensity data in 'intensity' column and filtered and normalized data in the column 'intensity_qc_basic'". I also grepped the whole `R/` directory for assignments to `peptides$intensity`; the only one is `R/parse_longformat_generic.R#L315`, which swaps in Spectronaut's vendor-normalised values at import time when the user asks for them, not MS-DAP normalisation. The ✓ is confirmed.

- [normalisation restricted to ^intensity_ columns](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L400-L441)
- [only the target column is replaced](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L812-L815)
- [documented raw vs normalised column contract](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_normalization.R#L80)

## 4. NRM-STD-TEST: no correctness test, no fixed seed

`tests/testthat/test_normalization.R` is 45 lines and every line after the first comment is commented out; the commented body is a naive `rnorm` data generator, `normalize_intensities()` calls, and `boxplot()`/`hist()` QC plots with no `testthat` assertion, so it tests nothing. The live test `tests/testthat/test_normalization_reproducibility.R#L15-L21` computes `m_log2_norm_1` once, then inside `test_that()` draws `rng = rnorm(1)` (line 19, deliberately, per the comment on line 14) and asserts `expect_equal(m_log2_norm_1, m_log2_norm_2)`. That is seed-independence, not correctness against known results, and no `set.seed()` appears in it. I looked for what the reviewer might have missed: `grep -rn "expect_"` over `tests/` shows the other assertions are in `test_dea_reproducibility.R` (repeatability of DEA), `test_pipeline-vs-msqrob.R` and `test_pipeline-vs-msempire.R`. Neither pipeline test applies normalisation — `test_pipeline-vs-msqrob.R#L70` sets `norm_algorithm = ""`, and `test_pipeline-vs-msempire.R` imports an ExpressionSet and calls `dea()` directly, with `set.seed(123)` used for MS-EmpiRe's `de.ana()` at L37-L41, not for normalisation. `tests/prepare_test_datasets.R#L46` likewise uses `norm_algorithm = ""`. `tests/exploration/` holds only exploration scripts. So no correctness test for the normalisation methods exists and the ✗ is confirmed.

- [commented-out correctness test](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_normalization.R#L2-L45)
- [reproducibility-only test with an intentional random draw between calls](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_normalization_reproducibility.R#L12-L26)
- [pipeline-vs-msqrob test disables normalisation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msqrob.R#L70)

## 5. Feature: choice among several normalisation methods

`normalization_algorithms()` at `R/util_normalization.R#L35-L37` returns the twelve IDs `"median", "loess", "vsn", "rlr", "msempire", "vwmb", "mwmb", "modebetween", "modebetween_protein", "vw", "mw", "pairscale_mode_protein"`, matching the Headline's list exactly. `normalize_matrix()` (L55-L176) dispatches on each and additionally accepts a custom function name or `pkg::fun` (L156-L172), erroring on unknown input (L175). The choice is exposed to users: `@param norm_algorithm` at `R/filter_peptides.R#L213` (the line the report's feature table cites) and the Normalization section of `analysis_quickstart()` at `R/quickstart.R#L50-L59`. The cited documentation link `doc/userguide.md#L230-L238` shows the option list, the sequential-combination note and the benchmark recommendation. Minor point, not a false claim: the option lists in `R/filter_peptides.R#L213` and `R/quickstart.R#L52` name only seven of the twelve algorithms and omit `modebetween_protein`'s siblings (`mwmb`, `vw`, `mw`, `pairscale_mode_protein`), but both defer to `normalization_algorithms()`, which is complete. Confirmed.

- [algorithm ID list](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L35-L37)
- [dispatch in normalize_matrix()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L55-L176)
- [norm_algorithm parameter of filter_dataset()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L213-L214)
- [userguide on normalisation options](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L230-L238)

## 6. Feature: median or mean centring

`R/util_normalization.R#L69-L71` is exactly `if (algorithm == "median") { return(threshold_numerics(normalize_median(x_as_log2), 1)) }`. `normalize_median()` at L185-L190 computes `matrixStats::colMedians(x_as_log2, na.rm=T)`, subtracts the mean of those, and subtracts the per-sample vector from the matrix — median centring, with the mean used only as the centring constant. The cited documentation link L6 describes it as "scale each sample such that median abundance values are the same for all samples in the dataset", which is what the code does. There is no mean-centring option, but the label is "median or mean centring" and the median branch satisfies it. Confirmed.

- [median branch of the dispatch](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L69-L71)
- [normalize_median() implementation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L185-L190)

## 7. Feature: variance-stabilising normalisation

`R/util_normalization.R#L83-L86` is `if (algorithm == "vsn") { return(threshold_numerics(suppressMessages(vsn::justvsn(2^x_as_log2)), 1)) }`, with the inline comment "justvsn wants non-log input", so the log2 input is exponentiated before the variance-stabilising transform — consistent with the label. `vsn::justvsn` is declared in `@importFrom` at L52, and the documentation link L10 gives PMID:12169536 plus the Bioconductor description of the calibration step, the mean-variance dependence and the variance-stabilising transformation. Confirmed.

- [vsn branch of the dispatch](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L83-L86)
- [vsn documentation with PMID](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L10)

# Not run

- The MS-DAP manuscript (Koopmans et al. 2022) is not in the repository, so as in the reviewed report I could not check whether it documents the consequence of group-aware normalisation for the downstream test; both my NRM-UNB-LABELS check and the report's rest on in-repository documentation only.
- The two `"unclear"` feature rows of the report (quantile normalisation, robust scaling) were not checked, per the skill's instruction to check only entries with status `"found"` and the new-feature entries; the report proposes no new features.
- No tool code was installed or executed. Nothing was verified by running msdap, its tests, or its examples; all conclusions come from reading source, documentation and tests at commit 8af39053b3b0df82601ee63d75eda275b7cedf6a.
- Whether `vsn::justvsn()`, `msEmpiRe::normalize()` and `pairscale::pairscale_mode()` are themselves deterministic could not be checked, since the wrapped packages are not in this repository and were not installed.