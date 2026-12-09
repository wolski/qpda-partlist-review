---
title: "alphapeptstats — Technical-effect correction: adversary review"
author: "wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: alphapeptstats
  part: technical_effects
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: TEC-STD-DOC
      outcome: "disputed"
      reason: "The primary reference is present and rendered in the docstring and HISTORY.md; the report's own admission that G1.0 is met contradicts its all-or-nothing ✗, and its cited docstring range 341-350 does not show the citation as documented. See 1."
    - criterion: TEC-UNB-BIOLOGY
      outcome: "confirmed"
      reason: "pycombat is called with only data and batch, no biological covariates, and the corrected matrix feeds the tests unmodified. See 2."
    - criterion: TEC-PRV-RAW
      outcome: "confirmed"
      reason: "batch_correction overwrites self.mat and no attribute keeps the uncorrected preprocessed matrix. See 3."
    - criterion: TEC-STD-TEST
      outcome: "confirmed"
      reason: "test_batch_correction is a single hardcoded-value assertion with an explicit TODO admitting it does not check the correction. See 4."
  feature_checks:
    - label: technical effects handled as a corrected matrix
      outcome: "confirmed"
      reason: "Preprocess.batch_correction exists at the pinned commit, calls pyComBat, and is wired into DataSet and the GUI step. See 5."
  not_run:
    - "The binary metadata files testfiles/alphapept/metadata.xlsx and testfiles/maxquant/metadata.xlsx were not inspected, so it could not be checked whether they carry a batch column; the text metadata files carry only sample and disease."
    - "The tool was not installed or executed; no test was run, so the behaviour of test_batch_correction is assessed from source reading only."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: alphapeptstats
> Part: technical_effects
> Components, each to be cloned at the given version:
> - alphapeptstats: https://github.com/MannLabs/alphapeptstats at cfcaf9092a3b45b701d24519ac5be031032f5b06
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: alphapeptstats at cfcaf9092a3b45b701d24519ac5be031032f5b06
- Session read: the session shows a read-only inspection session. It cloned the repository at the pinned SHA and then read `alphastats/dataset/preprocessing.py`, `alphastats/dataset/dataset.py`, `alphastats/dataset/factory.py`, `alphastats/dataset/statistics.py`, `alphastats/statistics/multicova_analysis.py`, `alphastats/tl/differential_expression_analysis.py`, `alphastats/gui/utils/preprocessing_helper.py`, `alphastats/gui/utils/analysis.py`, `alphastats/gui/pages_/04_Preprocessing.py`, `docs/data_preprocessing.md`, `docs/functions.rst`, `HISTORY.md`, `README.md`, `pyproject.toml`, `requirements.txt`, `tests/test_dataset.py`, `testfiles/alphapept/metadata.csv`, `testfiles/synthetic/preprocessing_pentests_metadata.csv`, plus targeted `nl`/`grep` passes over the cited line ranges. No install or execution of the tool appears in the session, consistent with the report's Method section.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

Of the four verdicts, three are confirmed and one (TEC-STD-DOC) is disputed: the report acknowledges the primary reference is met yet renders an all-or-nothing ✗, and its cited docstring range 341-350 does not show the citation as documented. The one found feature ("corrected matrix") is confirmed. No false feature claims. The report is otherwise accurate: every cited line range shows what the report claims it shows, and every evidence link was opened by the review session.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TEC-STD-DOC | ✗ | disputed | Primary reference is present in the rendered docstring and HISTORY.md; the report's "G1.0 met" admission contradicts its ✗. See 1. |
| TEC-UNB-BIOLOGY | ✗ | confirmed | `pycombat(data=data, batch=series_of_batches)` passes no biological covariates, and `self.mat` feeds the tests unchanged. See 2. |
| TEC-PRV-RAW | ✗ | confirmed | `DataSet.batch_correction` overwrites `self.mat`; no attribute holds the uncorrected preprocessed matrix. See 3. |
| TEC-STD-TEST | ✗ | confirmed | The only test is a single `np.isclose` against a hardcoded value with an explicit TODO. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| technical effects handled as a corrected matrix | confirmed | `Preprocess.batch_correction` at preprocessing.py:341-361, wired into `DataSet.batch_correction` and the GUI "Batch correction" step. See 5. |

# Details

## 1. TEC-STD-DOC: primary reference present, verdict contradicts the report's own finding

The criterion is "Each method is documented with a primary reference and its assumptions" (G1.0, G1.3). At the pinned commit the docstring of `Preprocess.batch_correction` carries the Behdenna et al. 2020 pyComBat citation. Because the citation is prose after the `Args:` block rather than a `#` comment, docutils/Sphinx renders it in the body of the HTML docstring, so it is documented, and `HISTORY.md` line 53 repeats it in the release notes. The report itself states "the G1.0 requirement to list a primary reference is met" but then returns ✗ on the strength of the missing-assumptions half alone, with no split verdict available under the one-verdict-per-criterion template. A verdict that a required element is met cannot stand as an overall ✗ under the report's own reading; the assumption gap is real but the disputed outcome follows from the contradiction, not from the absence of a reference.

Additionally, the report's first evidence link (`preprocessing.py#L341-L350`) was opened by the session (`nl -ba alphastats/dataset/preprocessing.py | sed -n '341,365p'`), but lines 341-350 end mid-sentence (the citation runs to "data using empirical Bayes methods"), so the cited range does not fully show the primary reference it claims to show. The stronger point remains the self-contradiction.

- [Preprocess.batch_correction docstring, citation at lines 348-350](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L341-L361)
- [HISTORY.md release note with the same citation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/HISTORY.md#L53)
- [GUI help text is bare "Batch correction."](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/preprocessing_helper.py#L106-L109)

## 2. TEC-UNB-BIOLOGY: no biological protection, no accounting for correction

`Preprocess.batch_correction` builds `series_of_batches` from metadata and calls `pycombat(data=data, batch=series_of_batches)` — no covariate argument, so no biological variable is supplied to protect group structure. `DataSet.batch_correction` assigns the result to `self.mat`, and `Statistics` is constructed from `mat=self.mat` (dataset.py:215-221), so the corrected matrix feeds t-test, ANOVA, ANCOVA and plotting without any adjustment for the correction and without batch remaining a model term. No documentation states otherwise. The verdict ✗ is supported.

- [pycombat call with data and batch only](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L352-L361)
- [DataSet.batch_correction overwrites self.mat](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L211-L213)
- [Statistics built on self.mat](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L215-L221)

## 3. TEC-PRV-RAW: uncorrected preprocessed values not kept

`Preprocess.batch_correction` returns only `batch_corrected_data`, and `DataSet.batch_correction` assigns it straight to `self.mat`. `self.rawmat` is the raw input matrix returned by `DataSetFactory.create_matrix_from_rawinput` (`return rawmat, rawmat`, factory.py:46-51), built before any preprocessing; `reset_preprocessing` restores that raw matrix. Nothing holds the preprocessed-but-uncorrected matrix that existed immediately before batch correction. The verdict ✗ is supported.

- [batch_correction returns only the corrected matrix](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L359-L361)
- [rawmat is the raw input, returned twice by the factory](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/factory.py#L45-L51)

## 4. TEC-STD-TEST: single hardcoded-value assertion

`test_batch_correction` (tests/test_dataset.py:781-788) preprocesses, applies `batch_correction(batch="batch_artifical_added")` and asserts `np.isclose(150490495.32554176, first_value)` on one matrix element. The comment at line 786 explicitly states it does not check whether the correction worked. This is a fixed-value regression assertion, not a test against data with a known technical effect or a parameter-recovery test (G5.4, G5.6). It is also the only test touching batch correction anywhere in the repository. The verdict ✗ is supported.

- [test_batch_correction with TODO comment](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L781-L788)

## 5. Feature: technical effects handled as a corrected matrix

`Preprocess.batch_correction` exists at preprocessing.py:341-361, calls `pycombat` from the pinned dependency `combat==0.3.3` (requirements.txt), and both `DataSet.batch_correction` (dataset.py:211-213) and the GUI `PREPROCESSING_STEPS.BATCH` step (preprocessing_helper.py:293-295) route through it. The docstring, GUI step label and HISTORY.md entry all describe a corrected-matrix batch-correction capability, matching the label. Confirmed.

- [Preprocess.batch_correction](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L341-L361)
- [GUI batch correction step](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/preprocessing_helper.py#L293-L295)

# Not run

- The binary metadata files `testfiles/alphapept/metadata.xlsx` and `testfiles/maxquant/metadata.xlsx` were not inspected, so it could not be checked whether either carries a `batch_artifical_added` column; all text metadata files (`metadata.csv`, `metadata.tsv`, `metadata.txt`) carry only `sample` and `disease`.
- The tool was not installed or executed and no test was run; the behaviour of `test_batch_correction` (and the KeyError the report infers for `batch_artifical_added`) is assessed from source reading only.