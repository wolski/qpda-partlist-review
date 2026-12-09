---
title: "alphapeptstats — Transparency: adversary review"
author: "W. Wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: "2026-12-09"
qpda:
  schema: 1
  kind: adversary
  tool: alphapeptstats
  part: transparency
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: TRN-PRV-VALUE
      outcome: "confirmed"
      reason: "Imputation overwrites the whole matrix and stores only the method; filtering stores only counts; plot_imputed_values is commented out. See 1."
    - criterion: TRN-PRV-STEP
      outcome: "confirmed"
      reason: "preprocessing_info is initialised, updated by each step, returned with the matrices, stored on DataSet, displayed and downloadable. See 2."
    - criterion: TRN-STD-REPRO
      outcome: "confirmed"
      reason: "Three reproduction notebooks and the example data they load are present at the pinned commit; the report's own Not run caveat covers the unverified link to specific paper figures. See 3."
  feature_checks: []
  not_run:
    - "No feature checks were performed: the report has no feature with status \"found\" and no new_features (entries are \"not found\" or \"unclear\"), which the skill does not check."
    - "Which specific figures/claims of Krismer et al. 2023 (btad461) the reproduction notebooks correspond to could not be checked, since the paper is not in the repository; this matches the reviewed report's own Not run entry."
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
- Session read: the session shows the reviewer cloned the repository at the pinned SHA, then read (with `read`/`nl`) preprocessing.py, dataset.py, plotting.py, the GUI pages 03_Data Overview, 04_Preprocessing, 05_Analysis, 07_Results and 08_Upload Custom Analysis, the GUI helpers analysis_helper.py, preprocessing_helper.py, overview_helper.py, state_keys.py, session_manager.py, result.py, analysis.py, cli.py, the docs (Introduction.md, data_preprocessing.md), tests/test_dataset.py and tests/gui/test_04_preprocessing.py, the README, the three notebooks in nbs/ (parsed with python3 json and grepped with line numbers), and the testfiles/ listing. It ran only read-only commands and git; the tool was never installed or executed. Every file cited as evidence in the report was opened by the reviewer.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

All three verdicts are confirmed: 3 confirmed, 0 disputed. There are no false feature claims to check, because the report marks no feature "found" and proposes no new features. All cited evidence ranges match the code at the pinned commit, and the reviewer opened every file it cited.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TRN-PRV-VALUE | ✗ | confirmed | No per-value history is recorded anywhere in the output; imputation overwrites the matrix storing only the method, filtering stores counts only. See 1. |
| TRN-PRV-STEP | ✓ | confirmed | Steps and parameters are recorded in preprocessing_info, returned with the output, displayed in the GUI and included in the downloadable analysis info. See 2. |
| TRN-STD-REPRO | ✓ | confirmed | Reproduction notebooks and the example data they load are present at the pinned commit. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |

The report contains no feature with status "found" (the three rows are "not found", "unclear", "not found") and no new features, so there are no feature checks to perform.

# Details

## 1. TRN-PRV-VALUE: per-value history is not recorded — verdict ✗ confirmed

I opened all four cited ranges. `_imputation` (preprocessing.py L185-235) replaces `self.mat` with `pd.DataFrame(imputation_array, ...)` and updates `preprocessing_info` only with the method name (L235); no mask of imputed cells is stored. `_remove_na_values` (L105-146) and `_filter` (L148-183) record only counts and flags (number of protein groups removed, cutoff, contamination columns). `plot_imputed_values` in plotting.py L174-205 is indeed fully commented out with a `# TODO not used` marker. dataset.py L102-106 stores `rawmat` and `mat` as separate attributes. One nuance the report could have noted against its own ✗: because `rawmat` (and the loader's `rawinput`) is kept, imputed-vs-observed cells are *derivable* by comparison, but nothing in the output *records* each value's history as the criterion requires, and filtered values are not flagged individually; the ✗ stands.

- [preprocessing.py `_imputation`](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L185-L235)
- [preprocessing.py `_remove_na_values` and `_filter`](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L105-L183)
- [plotting.py commented-out `plot_imputed_values`](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/plotting.py#L174-L205)
- [dataset.py keeps `rawmat` and `mat`](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L102-L106)

## 2. TRN-PRV-STEP: steps and parameters recorded with the output — verdict ✓ confirmed

`init_preprocessing_info` (preprocessing.py L63-88) initialises the dictionary with the raw counts, intensity column, contamination filter columns and False/None defaults for each step; `subset`, `_remove_na_values`, `_filter`, `_imputation`, `_log2_transform`, the zero-replacement in `preprocess` (L436-442) and `drop_unmeasured_features` (L461-469) each update it, and `preprocess` ends by setting `PREPROCESSING_DONE: True` and returning `self.mat, self.metadata, self.preprocessing_info` (L471-478). `DataSet.preprocess` (dataset.py L184-197) stores the dictionary back on `self.preprocessing_info`. The GUI displays it via `display_preprocessing_info` (preprocessing_helper.py L298-310, called from 04_Preprocessing.py L66) and analysis_helper.py L210-234 merges preprocessing info into the downloadable analysis-info CSV (for plotting results). All cited ranges show what the report claims. The report's Defects entry also checks out: `Preprocess.batch_correction` (preprocessing.py L341-361) computes pyComBat-corrected data and returns it without touching `preprocessing_info`, and `DataSet.batch_correction` (dataset.py L211-213) then assigns the result to `self.mat`, so this step's parameters are indeed unrecorded; the report keeps this as a defect rather than counting it against the ✓, which is the right scope treatment since `batch_correction` is a GUI-side optional step outside `preprocess()`.

- [preprocessing.py `init_preprocessing_info`](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L63-L103)
- [preprocessing.py `preprocess`](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L364-L480)
- [dataset.py stores `self.preprocessing_info`](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L102-L106)
- [analysis_helper.py analysis-info download](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis_helper.py#L215-L234)
- [preprocessing_helper.py `display_preprocessing_info`](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/preprocessing_helper.py#L298-L310)

## 3. TRN-STD-REPRO: reproduction code available — verdict ✓ confirmed

The README citation block (L178-182) cites Krismer et al. 2023, Bioinformatics, doi 10.1093/bioinformatics/btad461. `nbs/` contains exactly three notebooks at the pinned commit. `liu_2019.ipynb` L8-11 states it reproduces Liu et al. 2019 (MSB); `getting_started.ipynb` L26-33 is a MaxQuant workflow example; `ramus_2016.ipynb` L5706-5712 carries the figure caption "ROC curves plotted from MaxQuant LFQ intensity dataset (PXD001819) ... for different preprocessing settings", a performance-style comparison, and L5718 links the notebook back to the alphapeptstats repository. `testfiles/maxquant/` holds `proteinGroups.txt` and `metadata.xlsx`, the input the workflow notebooks load. G1.5 asks that the software include code to reproduce results forming the basis of performance-claim publication results; the notebooks and data are present, and the report's Not run entry already discloses that the mapping to specific figures of the paper could not be verified against the paper itself. No counter-evidence found; verdict confirmed.

- [README citation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/README.md#L178-L182)
- [nbs/ramus_2016.ipynb ROC caption](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/nbs/ramus_2016.ipynb#L5706-L5718)
- [nbs/liu_2019.ipynb](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/nbs/liu_2019.ipynb#L8-L12)
- [nbs/getting_started.ipynb](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/nbs/getting_started.ipynb#L26-L33)

# Not run

- No feature checks: the report has no feature with status "found" and no new features; per the skill, "not found" and "unclear" entries are not checked.
- Which specific figures/claims of Krismer et al. 2023 (btad461) the reproduction notebooks reproduce could not be checked, because the paper is not in the repository (same limitation the reviewed report records).