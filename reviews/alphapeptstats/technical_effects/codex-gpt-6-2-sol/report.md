---
title: "alphapeptstats — Technical-effect correction: AI-assisted part review"
author: "Codex (AI-assisted, codex-cli 0.174.0 / GPT-6)"
date: 2026-12-08
qpda:
  schema: 1
  kind: review
  tool: alphapeptstats
  part: technical_effects
  components:
    - name: alphapeptstats
      repository: https://github.com/MannLabs/alphapeptstats
      version: cfcaf9092a3b45b701d24519ac5be031032f5b06
      commit: cfcaf9092a3b45b701d24519ac5be031032f5b06
  harness: codex-cli 0.174.0
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: TEC-STD-DOC
      verdict: "✗"
      reason: "The pyComBat docstring cites the method but omits its assumptions. The covariate interfaces also omit assumptions. See 1."
    - criterion: TEC-UNB-BIOLOGY
      verdict: "✗"
      reason: "pyComBat receives batch labels alone, and the default t-test uses the corrected matrix without a degrees-of-freedom adjustment. See 2."
    - criterion: TEC-PRV-RAW
      verdict: "✓"
      reason: "The same dataset retains the original raw abundance matrix alongside the corrected working matrix. See 3."
    - criterion: TEC-STD-TEST
      verdict: "✗"
      reason: "The test checks one corrected cell against a fixed value without establishing or measuring a known batch effect. See 4."
  features:
    - label: technical effects handled as a corrected matrix
      status: "found"
      implementation: "DataSet.batch_correction(batch); GUI Preprocessing → Batch"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L211-L213"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L341-L351"
    - label: technical effects handled as a model term
      status: "found"
      implementation: "DataSet.multicova_analysis(covariates=...); DataSet.ancova(covar=..., between=...) for a numeric covariate"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/multicova/multicova.py#L654-L674"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/statistics.py#L124-L143"
    - label: run-order drift correction
      status: "not found"
  new_features: []
  defects: []
  not_run:
    - "The package, dependencies, tests, examples, and GUI were not run under the source-only review protocol."
    - "The MaxQuant metadata workbook was not decoded under the read-only text inspection protocol. Its batch assignments and the origin or magnitude of any fixture batch effect were not independently verified."
    - "The external combat and Pingouin implementations were outside the pinned checkout. Only AlphaPeptStats' calls into them were reviewed."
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

# Skill

qpda-review, from local plugin.

# Method

- Components cloned: alphapeptstats at `cfcaf9092a3b45b701d24519ac5be031032f5b06`.
- Commands run, verbatim, with their exit status
  - `cat .agents/skills/qpda-review/SKILL.md; ls -a` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -A 53 'id: technical_effects' .agents/skills/qpda-review/references/partlist.yaml` (exit 0)
  - `git init -q src/alphapeptstats` (exit 0)
  - `git -C src/alphapeptstats fetch -q --depth 1 https://github.com/MannLabs/alphapeptstats cfcaf9092a3b45b701d24519ac5be031032f5b06` (exit 0)
  - `rg -n -A 6 'G1\.0|G1\.3|G5\.4|G5\.6' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `cat harness.log` (exit 0)
  - `ls -a .agents/skills/qpda-review` (exit 0)
  - `git -C src/alphapeptstats checkout -q --detach FETCH_HEAD` (exit 0)
  - `git -C src/alphapeptstats rev-parse HEAD` (exit 0)
  - `rg -in 'combat|batch.effect|batch.correction|run.order|drift|covariate' src/alphapeptstats -g '!*.ipynb' -g '!*.csv' -g '!*.tsv' -g '!*.html' -g '!*.svg'` (exit 0)
  - `rg --files src/alphapeptstats -g '*test*' -g '*.ipynb' -g '*Differential*'` (exit 0)
  - `codex --version` (exit 0)
  - `rg -n -i -C 14 'def batch_correction|rawmat|def reset_preprocessing|def diff_expression_analysis' src/alphapeptstats/alphastats/dataset/{dataset,preprocessing}.py` (exit 0)
  - `rg -n -i -C 13 'test_batch_correction|batch_artifical_added' src/alphapeptstats/tests` (exit 0)
  - `rg -n -i -C 5 'batch.effect|batch.correction|run.order|drift|ancova|multicova' src/alphapeptstats/docs src/alphapeptstats/nbs -g '!*.svg'` (exit 0)
  - `rg --files src/alphapeptstats/alphastats -g '*differential*' -g '*ancova*' -g '*anova*'` (exit 0)
  - `rg -n -i 'blocking|adjust.*batch|batch.*adjust|loess|lowess|batch|drift' src/alphapeptstats/alphastats/gui/utils/preprocessing_helper.py src/alphapeptstats/tests/gui/test_04_preprocessing.py` (exit 0)
  - `rg -n -A 23 'def batch_correction' src/alphapeptstats/alphastats/dataset/preprocessing.py` (exit 0)
  - `rg -n -A 48 'def ancova|def multicova_analysis' src/alphapeptstats/alphastats/dataset/{statistics,dataset}.py` (exit 0)
  - `rg -n -i 'batch_artifical_added' src/alphapeptstats -l --hidden` (exit 0)
  - `rg -n 'formula|ttest|degrees|self.mat|design|ancova' src/alphapeptstats/alphastats/{statistics,tl}/differential_expression_analysis.py` (exit 0)
  - `rg -n -A 32 'def create_matrix_from_rawinput' src/alphapeptstats/alphastats` (exit 0)
  - `rg -n -A 23 'batch = st.selectbox|if settings\[PREPROCESSING_STEPS.BATCH\]' src/alphapeptstats/alphastats/gui/utils/preprocessing_helper.py` (exit 0)
  - `rg -n -A 16 'setUp|test_ancova' src/alphapeptstats/tests/test_dataset.py` (exit 0)
  - `rg -n -A 10 'TEC-PRV-RAW|TEC-UNB-BIOLOGY' .agents/skills/qpda-review/references/criteria.md` (exit 0)
  - `rg -n -A 45 'def diff_expression_analysis' src/alphapeptstats/alphastats/dataset/statistics.py` (exit 0)
  - `rg -n -A 55 'mat_transpose = self.mat.transpose' src/alphapeptstats/alphastats/statistics/differential_expression_analysis.py` (exit 0)
  - `rg -n -A 45 'X = np.array\(annotation\[covariates\]\)' src/alphapeptstats/alphastats/multicova/multicova.py` (exit 0)
  - `rg -n -A 39 'def _encode|def calculate|def _convert' src/alphapeptstats/alphastats/statistics/multicova_analysis.py` (exit 0)
  - `rg -n -i 'combat|batch|drift|run.order|lowess|loess|injection.order' src/alphapeptstats/nbs src/alphapeptstats/docs src/alphapeptstats/README.md -g '!*.svg'` (exit 0)
  - `rg -n -A 16 'def _get_preprocess' src/alphapeptstats/alphastats/dataset/dataset.py` (exit 0)
  - `git -C src/alphapeptstats status --short` (exit 0)
  - `rg -in --max-columns 220 'combat|batch.correction|run.order|drift correction|injection.order|\bloess\b|\blowess\b' src/alphapeptstats/docs src/alphapeptstats/nbs src/alphapeptstats/README.md` (exit 0)
  - `rg -n -A 39 'dataset.preprocess\(' src/alphapeptstats/alphastats/gui/utils/preprocessing_helper.py` (exit 0)
  - `rg -n -A 14 'class Preprocess|def __init__' src/alphapeptstats/alphastats/dataset/preprocessing.py` (exit 0)
  - `ls -lh src/alphapeptstats/testfiles/maxquant/metadata.xlsx` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

AlphaPeptStats applies pyComBat to the working intensity matrix and retains the original raw matrix. Its covariate-based analyses can include technical terms, and the repository search found no dedicated run-order drift correction. The matrix-correction workflow lacks documented assumptions, protection of biological effects in the correction fit, a degrees-of-freedom adjustment in the default downstream test, and a test that verifies removal of a known effect.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TEC-STD-DOC | ✗ | The pyComBat docstring cites the method but omits its assumptions. The covariate interfaces also omit assumptions. See 1. |
| TEC-UNB-BIOLOGY | ✗ | pyComBat receives batch labels alone, and the default t-test uses the corrected matrix without a degrees-of-freedom adjustment. See 2. |
| TEC-PRV-RAW | ✓ | The same dataset retains the original raw abundance matrix alongside the corrected working matrix. See 3. |
| TEC-STD-TEST | ✗ | The test checks one corrected cell against a fixed value without establishing or measuring a known batch effect. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| technical effects handled as a corrected matrix | found | [`DataSet.batch_correction(batch)`](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L211-L213), [GUI Batch](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/preprocessing_helper.py#L293-L295), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L341-L351) |
| technical effects handled as a model term | found | [`DataSet.multicova_analysis(covariates=...)`](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L265-L276), [regression design](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/multicova/multicova.py#L654-L674), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/statistics.py#L124-L143). [`DataSet.ancova(covar=..., between=...)`](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L259-L263) also accepts a numeric technical covariate for a single protein. [ANCOVA documentation and implementation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/statistics.py#L95-L121) |
| run-order drift correction | not found | |

New features (no row yet):

none

# Details

## 1. TEC-STD-DOC: References and assumptions

The pyComBat docstring gives the Behdenna et al. preprint and identifies the batch metadata column. It leaves the intensity-scale requirements, handling of missing intensities, and assumptions about the relationship between batches and biological groups unspecified. MultiCova documents its interface without giving a primary reference or model assumptions there. ANCOVA names Pingouin and links to its API documentation, with no explanation of the model assumptions in the AlphaPeptStats docstring.

- [pyComBat docstring](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L341-L351)
- [MultiCova docstring](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/statistics.py#L124-L143)
- [ANCOVA docstring](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/statistics.py#L95-L117)

## 2. TEC-UNB-BIOLOGY: Biological effects and downstream tests

The pyComBat wrapper aligns the specified batch column to the matrix by sample ID. That batch vector is the only metadata passed to pyComBat, so the correction has no biological design terms to protect condition effects. In the default differential-expression path, the current matrix is carried into an independent t-test that receives the two groups of values and a missing-value policy. The call has no adjustment for degrees of freedom used by correction.

MultiCova provides a separate route that fits metadata covariates jointly. This allows a technical covariate and a biological covariate to enter the same regression on an uncorrected matrix. That route does not change what happens when the default t-test follows pyComBat.

- [pyComBat inputs](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L341-L361)
- [Corrected matrix passed to statistics](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L211-L238)
- [Differential-expression dispatch](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/statistics.py#L28-L69)
- [Default independent t-test](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L168-L209)
- [Joint regression design](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/multicova/multicova.py#L654-L674)

## 3. TEC-PRV-RAW: Retention of uncorrected values

The factory supplies the initial raw abundance matrix, and the dataset stores it as `rawmat`. Batch correction replaces `mat` with the corrected matrix. This design keeps the original uncorrected intensities available on the dataset. If preprocessing has already changed the working matrix, correction overwrites that intermediate rather than storing a separate snapshot of the exact matrix passed to pyComBat.

- [Initial abundance matrices](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/factory.py#L28-L51)
- [Dataset attributes](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L102-L106)
- [Assignment of corrected matrix](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L211-L213)

## 4. TEC-STD-TEST: Correctness and recovery tests

The test uses the MaxQuant fixture, preprocesses it with k-nearest-neighbor imputation, and applies pyComBat using the metadata column `batch_artifical_added`. It checks one corrected cell with `np.isclose`, providing a fixed-output regression check. The test code supplies no known magnitude or pattern for the technical effect and makes no assertion about its removal. The ANCOVA test checks a p-value for a triglyceride measurement covariate.

- [MaxQuant fixture setup](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L385-L396)
- [Batch-correction assertion](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L781-L788)
- [ANCOVA assertion](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L553-L562)

# Defects noticed

- none

# Not run

- The package, dependencies, tests, examples, and GUI were not run under the source-only review protocol.
- The MaxQuant metadata workbook was not decoded under the read-only text inspection protocol. Its batch assignments and the origin or magnitude of any fixture batch effect were not independently verified.
- The external combat and Pingouin implementations were outside the pinned checkout. Only AlphaPeptStats' calls into them were reviewed.
