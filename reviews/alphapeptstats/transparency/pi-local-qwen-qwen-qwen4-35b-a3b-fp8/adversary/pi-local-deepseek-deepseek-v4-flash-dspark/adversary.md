---
title: "alphapeptstats — Transparency: adversary review"
author: "QPDA adversary-review operator (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: alphapeptstats
  part: transparency
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: TRN-PRV-VALUE
      outcome: "confirmed"
      reason: "The matrix is imputed wholesale with no mask, filtering records only aggregate counts, and plot_imputed_values is commented out, so no per-value history exists. See 1."
    - criterion: TRN-PRV-STEP
      outcome: "confirmed"
      reason: "Batch correction never touches preprocessing_info and imputation hyperparameters are hard-coded, so not every step and parameter is recorded. See 2."
    - criterion: TRN-STD-REPRO
      outcome: "confirmed"
      reason: "No notebook is linked to the paper, the Ramus notebook calls a commented-out parameter, and its input files are not shipped. See 3."
  feature_checks:
    - label: processing-step and parameter provenance record
      outcome: "confirmed"
      reason: "DataSet.preprocessing_info is populated by Preprocess.preprocess(), displayed by display_preprocessing_info() and downloadable via _show_button_download_analysis_and_preprocessing_info(); evidence and documentation lines show it and no existing row covers it. See 4."
  not_run:
    - "The associated publication (doi:10.1093/bioinformatics/btad461) was not fetched, so which results form the paper's performance claims and whether the shipped notebooks correspond to them could not be independently verified."
    - "The hosted Streamlit GUI (linked from the README) was not inspected."
    - "The notebooks and tests were not executed (read-only rule); the Ramus notebook's broken call and missing inputs are established from source inspection, not from a run."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: alphapeptstats
> Part: transparency
> Components, each to be cloned at the given version:
> - alphapeptstats: https://github.com/MannLabs/alphapeptstats at cfcaf9092a3b45b701d24519ac5be031032f5b06
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: alphapeptstats at cfcaf9092a3b45b701d24519ac5be031032f5b06
- Session read: the reviewer read the qpda-review SKILL.md, the references (partlist.yaml, report-template.md, standards/general.md), then the clone. It opened in full `alphastats/dataset/preprocessing.py`, `alphastats/dataset/dataset.py`, `alphastats/gui/utils/analysis_helper.py`, and `alphastats/gui/utils/result.py`; and with line-numbered reads `alphastats/dataset/plotting.py` (170-200), `alphastats/gui/utils/preprocessing_helper.py` (95-135, 280-330), `alphastats/gui/pages_/04_Preprocessing.py` (1-100), `alphastats/gui/utils/analysis.py` (360-400, 570-615), `tests/test_dataset.py` (105-126), `README.md` (1-80, 80-200), `docs/api_reference/gui.rst`, `alphastats/gui/pages_/03_Data Overview.py` (1-80). It inspected `nbs/ramus_2016.ipynb` and `nbs/liu_2019.ipynb` by reading their JSON (`python3 -c` with `json.load`) and via `nl -ba` around line 5640, plus `grep`/`rg`/`find` for masks, batch handling, and the missing input files. No alphastats code was imported or executed; the `import alphastats` matches are notebook cell text, not commands run.
- Prompt check: passed (quoted from input/prompt_check.txt: "passed: the session's first user message equals the rendered prompt")

# Headline

All three verdicts (TRN-PRV-VALUE, TRN-PRV-STEP, TRN-STD-REPRO) are confirmed: each was re-verified against the code at the pinned commit, and every cited evidence link in the report was opened by the reviewer during the session. No false feature claims were found; the one new feature ("processing-step and parameter provenance record") is confirmed to exist. The reviewer did not install or execute the tool, and the headline carries no such report.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TRN-PRV-VALUE | ✗ | confirmed | _imputation replaces self.mat wholesale with no mask; _filter records only aggregate counts; plot_imputed_values is commented out. See 1. |
| TRN-PRV-STEP | ✗ | confirmed | preprocessing_info records most steps, but batch_correction never updates it and imputation/normalization parameters are hard-coded. See 2. |
| TRN-STD-REPRO | ✗ | confirmed | No notebook links to the paper, the Ramus notebook calls a commented-out parameter, and its input files are absent. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| processing-step and parameter provenance record | confirmed | The implementation exists at the pinned commit and does what the label says; the label is neutral and no existing transparency row covers it. See 4. |

# Details

## 1. TRN-PRV-VALUE: no per-value history

I read `alphastats/dataset/preprocessing.py` in full. `_imputation` (lines 187-235) fits a scikit-learn imputer and replaces `self.mat` wholesale with the imputed DataFrame (lines 232-234), recording only `IMPUTATION: method` (line 235); no mask or per-value record is kept. `_filter` (lines 148-183) and `_remove_na_values` (lines 105-146) record only aggregate counts (`NUM_REMOVED_PG_DUE_TO_CONTAMINATION`, `NUM_PG_REMOVED_DUE_TO_DATA_COMPLETENESS_CUTOFF`). A repository-wide search for an imputation mask found no such structure, and the only code distinguishing imputed from original values — `plot_imputed_values` in `alphastats/dataset/plotting.py` — is entirely commented out with the marker "TODO not used" (lines 174-198). The report's verdict is supported; the criterion "records each value's history" is not met.

- [_imputation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L187-L235)
- [_filter (aggregate counts only)](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L148-L183)
- [commented-out plot_imputed_values](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/plotting.py#L174-L198)

## 2. TRN-PRV-STEP: not every step and parameter recorded

`init_preprocessing_info` (preprocessing.py lines 63-88) initialises the dict, `DataSet` holds it (dataset.py line 106), the GUI displays it via `display_preprocessing_info` (preprocessing_helper.py lines 298-310) and offers "Download analysis info as .csv" (analysis_helper.py lines 210-234). However, `DataSet.batch_correction` (dataset.py lines 211-213) assigns `self.mat` without updating `preprocessing_info`, and `Preprocess.batch_correction` (preprocessing.py lines 341-361) returns the corrected matrix with no record; `run_preprocessing` executes it as a GUI step (preprocessing_helper.py lines 293-295). kNN uses a fixed `n_neighbors=2` and the random-forest imputer fixed `max_depth=10, max_iter=100` (preprocessing.py lines 210-223), none of which appear in the record; only the method label is stored. The report's gaps are accurate, supporting the ✗ verdict.

- [init_preprocessing_info](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L63-L88)
- [batch_correction records nothing](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L211-L213)
- [Download analysis info as .csv](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis_helper.py#L210-L234)

## 3. TRN-STD-REPRO: no verifiable reproduction path for the paper

README lines 178-182 cite the publication and lines 77-78 mention only the tutorial notebook; nothing links `liu_2019.ipynb` or `ramus_2016.ipynb` to the paper's figures or claims. The Ramus notebook calls `ds.plot_volcano(..., compare_preprocessing_modes=True)` (nbs/ramus_2016.ipynb line 5640), but that parameter (dataset.py line 383) and the `_compare_preprocessing_modes` helper (dataset.py lines 407-415) are commented out, so the notebook cannot run as shipped. It also reads `ProteinGroups.txt`, `metadata.csv` and `Supplementary Table 1.xlsx`; a `find` over the repo shows none of these at the working location (only `testfiles/maxquant/proteinGroups.txt` and `testfiles/maxquant/metadata.xlsx` exist). The liu_2019 notebook, by contrast, does use the bundled files. The report's observations are all verified.

- [README citation of the publication](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/README.md#L178-L182)
- [Ramus notebook calling the removed parameter](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/nbs/ramus_2016.ipynb#L5640)
- [parameter commented out in dataset.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L383)

## 4. New feature: processing-step and parameter provenance record

The implementation exists at the pinned commit: `DataSet.preprocessing_info` (dataset.py line 106) is populated by `Preprocess.preprocess()` (preprocessing.py lines 363-477), displayed by `display_preprocessing_info()` (preprocessing_helper.py lines 298-310), and offered for download as `analysis_info__<name>.csv` by `_show_button_download_analysis_and_preprocessing_info()` (analysis_helper.py lines 210-234). The evidence link (preprocessing.py lines 63-88) shows `init_preprocessing_info`, and the documentation link (preprocessing_helper.py lines 298-310) describes `display_preprocessing_info`. The label is neutral and no existing transparency row (per-value provenance, per-step visual QC, analysis report) covers recording processing steps and parameters, so it is not a duplicate. Confirmed.

- [init_preprocessing_info](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L63-L88)
- [display_preprocessing_info](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/preprocessing_helper.py#L298-L310)

# Not run

- The associated publication (doi:10.1093/bioinformatics/btad461) was not fetched, so which results form the paper's performance claims and whether the shipped notebooks correspond to them could not be independently verified.
- The hosted Streamlit GUI (linked from the README) was not inspected.
- The notebooks and tests were not executed (read-only rule); the Ramus notebook's broken call and missing inputs are established from source inspection, not from a run.
