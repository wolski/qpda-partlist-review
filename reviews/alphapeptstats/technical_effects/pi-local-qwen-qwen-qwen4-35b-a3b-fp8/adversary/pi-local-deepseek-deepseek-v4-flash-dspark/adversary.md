---
title: "alphapeptstats — Technical-effect correction: adversary review"
author: "QPDA adversary pipeline (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: alphapeptstats
  part: technical_effects
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: TEC-STD-DOC
      outcome: "confirmed"
      reason: "batch_correction carries a Behdenna et al. 2020 citation under an open TODO but no assumptions; ancova cites only a pingouin doc page and multicova cites none; docs/ and README never mention batch/combat. See 1."
    - criterion: TEC-UNB-BIOLOGY
      outcome: "confirmed"
      reason: "pycombat is called with batch only (no biological covariate), DataSet.batch_correction rebinds self.mat, and no df for the correction is recorded; the model-term route exists but is a separate path. See 2."
    - criterion: TEC-PRV-RAW
      outcome: "confirmed"
      reason: "DataSet stores rawmat and mat side by side and batch_correction reassigns only self.mat; reset_preprocessing restores both. See 3."
    - criterion: TEC-STD-TEST
      outcome: "confirmed"
      reason: "The single batch-correction test asserts one hard-coded value and its own TODO states it does not check whether correction worked; no known-technical-effect recovery test exists. See 4."
  feature_checks:
    - label: technical effects handled as a corrected matrix
      outcome: "confirmed"
      reason: "Preprocess.batch_correction (preprocessing.py L341-361) and the DataSet wrapper (dataset.py L211-213) produce and install a corrected matrix; the GUI 'Batch' selectbox (preprocessing_helper.py L241-244) exposes it. See 5."
    - label: technical effects handled as a model term
      outcome: "confirmed"
      reason: "DataSet.ancova and DataSet.multicova_analysis delegate to Statistics methods that take a metadata covariate; the GUI AncovaAnalysis widget and functions.rst document it. See 6."
  not_run:
    - "Behaviour of the external dependency combat==0.3.3 (pycombat) was not inspected; it is not part of the reviewed repository."
    - "Tests and the tool were not executed; all evidence is source-traced. No tool code was installed or run."
    - "Whether the test data actually carries an injected technical effect was not established: the column batch_artifical_added exists in testfiles/maxquant/metadata.xlsx, but the intensity values were not analysed to confirm a known technical effect."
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

- Components cloned: alphapeptstats at cfcaf9092a3b45b701d24519ac5be031032f5b06 (`git rev-parse HEAD` = `cfcaf9092a3b45b701d24519ac5be031032f5b06`)
- Session read (from `input/session.jsonl`, pi toolCall entries): the reviewer cloned the repo, then ran `nl -ba` over `alphastats/dataset/preprocessing.py`, `alphastats/dataset/dataset.py`, `alphastats/dataset/statistics.py`, `alphastats/statistics/multicova_analysis.py`, `alphastats/multicova/multicova.py`, `alphastats/gui/utils/preprocessing_helper.py`, `alphastats/gui/utils/analysis.py`, `tests/test_dataset.py`, `docs/api_reference/dataset.rst`, `docs/api_reference/statistics.rst`, `docs/api_reference/other.rst`, `docs/functions.rst`, `docs/data_preprocessing.md`; greps for `batch`, `combat`, `drift`, `run_order` over `alphastats`, `docs`, `tests`, `nbs`, `requirements.txt`, `README.md`; and `git rev-parse HEAD`. No install, build, or execution of the tool appears in the session.
- Prompt check: passed (from `input/prompt_check.txt`: "passed: the session's first user message equals the rendered prompt")

# Headline

All four verdicts (TEC-STD-DOC ✗, TEC-UNB-BIOLOGY ✗, TEC-PRV-RAW ✓, TEC-STD-TEST ✗) are confirmed against the code at the pinned commit, and both "found" features (corrected matrix, model term) are confirmed with no false claims. No new features were proposed, so no duplicate or false-claim concerns arise. The one nuance found is that the reviewer listed `testfiles/maxquant/metadata.xlsx` as unverifiable in "Not run", but the column `batch_artifical_added` does exist in that file; this does not change any verdict because the test still asserts a single hard-coded value and admits it does not verify correction.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TEC-STD-DOC | ✗ | confirmed | Citation exists in a docstring under an open TODO; no assumptions documented for any method; docs/ and README never mention batch/combat. |
| TEC-UNB-BIOLOGY | ✗ | confirmed | pycombat called with batch only; no biological covariate; df not recorded; model-term route is a separate, parallel path. |
| TEC-PRV-RAW | ✓ | confirmed | rawmat kept beside mat; batch_correction reassigns only self.mat; reset restores both. |
| TEC-STD-TEST | ✗ | confirmed | Single test asserts one hard-coded value; its TODO states it does not check whether correction worked. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| technical effects handled as a corrected matrix | confirmed | batch_correction produces and installs a corrected matrix; GUI 'Batch' selectbox exposes it. |
| technical effects handled as a model term | confirmed | ancova/multicova_analysis take a metadata covariate; GUI ANCOVA widget documents it. |

# Details

## 1. TEC-STD-DOC: primary references and assumptions

I read `alphastats/dataset/preprocessing.py` L341-361. `batch_correction` does carry the primary reference (Behdenna A, Haziza J, Azencot CA and Nordor A. (2020) pyComBat ... bioRxiv doi: 10.1101/2020.03.17.995431) at L348-350, but it sits directly below a `# TODO should the employed methods (and citations) be made transparent in the UI?` at L347, and no assumptions of the method are stated. I confirmed that `docs/data_preprocessing.md` (L1-14) enumerates contaminants, normalisation, imputation, subsetting and sample removal but never mentions batch correction, and that `grep -rn -i "batch|combat" docs/ README.md` returns nothing. `Statistics.ancova` (statistics.py L95-104) documents itself only as "Wrapper around = https://pingouin-stats.org/generated/pingouin.ancova.html" (a software doc page, not a published-academic primary reference), and `multicova.py` L20 only says "code taken from Isabel Bludau - multicova" with no citation. `requirements.txt` L2 pins `combat==0.3.3`. The criterion requires both a primary reference and the assumptions for each method; only one method has a reference (and no assumptions), and none state assumptions. The ✗ verdict holds.

- [Preprocess.batch_correction](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L341-L361)
- [docs/data_preprocessing.md](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L1-L14)
- [Statistics.ancova docstring](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/statistics.py#L95-L104)
- [multicova module header](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/multicova/multicova.py#L18-L20)
- [combat pinned in requirements.txt](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/requirements.txt#L2)

## 2. TEC-UNB-BIOLOGY: protection of biology and degrees of freedom

I read `preprocessing.py` L352-361: `batch_correction` transposes the matrix, builds `series_of_batches` from the single metadata column named by `batch`, and calls `pycombat(data=data, batch=series_of_batches)` with no covariate/design argument. `DataSet.batch_correction` (dataset.py L211-213) then rebinds `self.mat`, so the corrected matrix feeds every downstream statistic. Nothing in `preprocessing_info` records the correction (the `PreprocessingStateKeys` class at preprocessing.py L16-40 has no batch key), and the GUI `run_preprocessing` (preprocessing_helper.py L293-295) calls `dataset.batch_correction(batch=...)` after `preprocess` without recording it. The model-term route exists — `DataSet.ancova` (dataset.py L259-263) and `DataSet.multicova_analysis` (dataset.py L265-276) delegate to `Statistics` methods taking metadata covariates, and the GUI `AncovaAnalysis` widget is present (analysis.py L510-540) — but it is a parallel alternative, not a repair of the ComBat path. The criterion's first clause ("correction protects biological differences") fails on the corrected-matrix path, so ✗ is supported despite the model-term alternative.

- [batch_correction calls pycombat with batch only](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L352-L361)
- [DataSet.batch_correction replaces self.mat](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L211-L213)
- [GUI run_preprocessing batch_correction](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/preprocessing_helper.py#L280-L295)
- [Model-term route: Statistics.ancova](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/statistics.py#L95-L121)
- [Model-term route: MultiCovaAnalysis.calculate](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/multicova_analysis.py#L132-L155)

## 3. TEC-PRV-RAW: uncorrected values kept

I read dataset.py L102-106 (`self.rawmat` and `self.mat` stored side by side from `_get_init_dataset`), L211-213 (`batch_correction` reassigns only `self.mat`), L200-209 (`reset_preprocessing` restores both from `_get_init_dataset`), and L537 (`self.rawmat` read passed to the `Plot` object). `grep -n "rawmat" dataset.py` shows writes only at construction (L102-103), inside `_get_init_dataset` (L124, L135) and the reset (L203), plus the read at L537. The uncorrected original is therefore kept alongside the batch-corrected matrix for the DataSet lifetime. The report's caveat that `rawmat` also predates normalisation/log2/imputation is accurate and does not undermine the ✓ verdict, since the criterion asks only that uncorrected values be kept.

- [DataSet stores rawmat and mat side by side](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L102-L106)
- [batch_correction touches only self.mat](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L211-L213)
- [reset_preprocessing restores both matrices](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L200-L209)

## 4. TEC-STD-TEST: correction tested against data with a known technical effect

I read tests/test_dataset.py L781-788. `test_batch_correction` preprocesses the MaxQuant test data, calls `self.obj.batch_correction(batch="batch_artifical_added")`, then asserts `np.isclose(150490495.32554176, self.obj.mat.values[0, 0])`. Its own comment at L786 reads "TODO: check if batch correction worked, but not by np.isclose, as this will change whenever something else about preprocessing is changed". No simulated or known-technical-effect data is constructed and no parameter-recovery assertion exists. I searched the repository for other batch-correction tests (`grep -rln "batch_correction|batch_artifical"`) and found only `tests/test_dataset.py`. I also verified `test_ancova` (L553-562) asserts a stored `p-unc` value, and `test_multicova_analysis_invalid_covariates` (L790-801) asserts `res.shape[1] == 45` — the latter checks a shape, not a stored numeric value, a small inaccuracy in the report's wording, but neither tests recovery of an injected effect. I confirmed the `batch_artifical_added` column does exist in `testfiles/maxquant/metadata.xlsx` (the report listed this as unverifiable), which slightly strengthens the test's validity but does not turn it into a known-technical-effect recovery test. ✗ holds.

- [test_batch_correction with its TODO](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L781-L788)
- [test_ancova](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L553-L562)
- [test_multicova_analysis_invalid_covariates](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L790-L801)

## 5. Feature: technical effects handled as a corrected matrix

`Preprocess.batch_correction` (preprocessing.py L341-361) returns `batch_corrected_data`; `DataSet.batch_correction` (dataset.py L211-213) installs it as `self.mat`. The GUI exposes a "Batch" `selectbox` with options `[False] + dataset.metadata.columns.to_list()` (preprocessing_helper.py L241-244), and `run_preprocessing` calls `dataset.batch_correction(batch=...)` (L293-295). The cited documentation link is the autodoc Preprocessing section of `docs/api_reference/dataset.rst` (L25-29), which pulls in `alphastats.dataset.preprocessing` with `:members:` and so renders the batch_correction docstring. The method exists at the pinned commit and does what the label says.

- [Preprocess.batch_correction](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L341-L361)
- [GUI Batch selectbox](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/preprocessing_helper.py#L241-L244)
- [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/api_reference/dataset.rst#L25-L29)

## 6. Feature: technical effects handled as a model term

`DataSet.ancova` (dataset.py L259-263) delegates to `Statistics.ancova` (statistics.py L95-121), which calls `pingouin.ancova(df, dv=protein_id, covar=covar, between=between)` — a metadata covariate becomes a model term. `DataSet.multicova_analysis` (dataset.py L265-276) delegates to `Statistics.multicova_analysis` (statistics.py L123-156), which runs `multicova.full_regression_analysis` over the covariates. The GUI exposes an `AncovaAnalysis` widget (analysis.py L510-540), and `docs/functions.rst` L65-71 lists ANCOVA. The evidence link (statistics.py L95-L156) shows the underlying Statistics methods that the DataSet wrappers call. The feature exists at the pinned commit and does what the label says.

- [Statistics.ancova / multicova_analysis](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/statistics.py#L95-L156)
- [GUI ANCOVA widget](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis.py#L510-L540)
- [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/functions.rst#L65-L71)

## 7. Feature: run-order drift correction (status "not found")

Per the skill, "not found" entries are not checked as features. I did however search the repository (`grep -rn -i "drift|run.order|run_order"` over `alphastats`, and a broader `grep -rn -i "drift"` over the whole tree) and found no drift/run-order code, consistent with the report's "not found" status.

# Not run

- Behaviour of the external dependency `combat==0.3.3` (`pycombat`) was not inspected; it is not part of the reviewed repository.
- Tests and the tool were not executed; all evidence is source-traced. No tool code was installed or run.
- Whether the test data actually carries an injected technical effect was not established: the column `batch_artifical_added` exists in `testfiles/maxquant/metadata.xlsx`, but the intensity values were not analysed to confirm a known technical effect.
