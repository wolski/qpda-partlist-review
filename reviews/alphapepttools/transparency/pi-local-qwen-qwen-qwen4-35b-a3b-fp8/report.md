---
title: "alphapepttools — Transparency: AI-assisted part review"
author: "qpda maintainers (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: alphapepttools
  part: transparency
  components:
    - name: alphapepttools
      repository: https://github.com/MannLabs/alphapepttools
      version: v0.5.1
      commit: a72c02b051954b2bc63b8b3abf89d58c2fad7445
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: TRN-PRV-VALUE
      verdict: "✗"
      reason: "Imputation overwrites the data matrix in place by default and no mask records which values were imputed; filtering with `drop` returns a subset without recording what was removed; only feature-level flagging exists. See 1."
    - criterion: TRN-PRV-STEP
      verdict: "✗"
      reason: "No mechanism records processing steps or their parameters with the output; `adata.uns` is used only for PCA variance and metric results, and call parameters are not persisted. See 2."
    - criterion: TRN-STD-REPRO
      verdict: "✓"
      reason: "End-to-end study notebooks in the repository reproduce published analyses with alphapepttools and are executed in CI. See 3."
  features:
    - label: "per-value filtering and imputation provenance"
      status: "not found"
    - label: "automated per-step visual QC"
      status: "not found"
    - label: "analysis report (HTML or PDF)"
      status: "not found"
  new_features:
    - label: "QC metric computation for samples and features"
      implementation: "metrics.calculate_qc_metrics (plus metrics.coefficient_of_variation, pooled_coefficient_of_variation, pooled_median_absolute_deviation)"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/metrics/sample_and_feature_level.py#L212-L249"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L53-L66"
  defects: []
  not_run:
    - "The bioRxiv preprint (https://www.biorxiv.org/content/10.64898/2026.09.11.750886v1) was not fetched (network restricted to cloning the given repository); the correspondence between the results claimed in the preprint and the study notebooks shipped in the repository could not be verified."
    - "Notebooks and tests were read, not executed, per the skill's rules; whether the study notebooks currently execute cleanly against the released dependencies was not checked."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: alphapepttools
> Part: transparency
> Components, each to be cloned at the given version:
> - alphapepttools: https://github.com/MannLabs/alphapepttools at v0.5.1
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin (skill directory `<repository>/skills/qpda-review`).

# Method

- Components cloned: alphapepttools at a72c02b051954b2bc63b8b3abf89d58c2fad7445 (tag v0.5.1)
- Commands run, verbatim, with their exit status (all exited 0):
  - `git clone --depth 1 --branch v0.5.1 https://github.com/MannLabs/alphapepttools src/alphapepttools`
  - `git -C src/alphapepttools rev-parse HEAD`
  - `env | grep -E '^PI_'`
  - `ls src/alphapepttools`
  - `pi --version`
  - `find src/alphapepttools/src -type d | head -50`
  - `ls src/alphapepttools/docs src/alphapepttools/tests`
  - `rg -il "qc|quality|report" src/alphapepttools/src src/alphapepttools/docs src/alphapepttools/README.md | head -30`
  - `ls src/alphapepttools/src/alphapepttools src/alphapepttools/src/alphapepttools/pp src/alphapepttools/src/alphapepttools/pl src/alphapepttools/src/alphapepttools/tl src/alphapepttools/src/alphapepttools/io`
  - `nl -ba src/alphapepttools/src/alphapepttools/pp/impute.py | head -120`
  - `rg -n "layers|obs\[|var\[" src/alphapepttools/src/alphapepttools/pp/impute.py | head -30`
  - `rg -rn -i "report|session_info|provenance|params|\.uns\[" src/alphapepttools/src --type py -l`
  - `rg -n "uns\[" src/alphapepttools/src --type py | head -40`
  - `rg -n -i "qc|quality control|report" src/alphapepttools/README.md src/alphapepttools/docs/index.md src/alphapepttools/docs/api.md | head -30`
  - `rg -n "def " src/alphapepttools/src/alphapepttools/pp/data.py src/alphapepttools/src/alphapepttools/pp/norm.py src/alphapepttools/src/alphapepttools/pp/transform.py src/alphapepttools/src/alphapepttools/pp/batch_correction.py | head -40`
  - `nl -ba src/alphapepttools/README.md | sed -n '1,120p'`
  - `rg -n -i "html|pdf|report" src/alphapepttools/src --type py | head -20`
  - `rg -n "def |class " src/alphapepttools/src/alphapepttools/metrics/*.py src/alphapepttools/src/alphapepttools/pl/*.py | head -50`
  - read `docs/api.md`
  - `rg -n "def calculate_qc_metrics" -A 60 src/alphapepttools/src/alphapepttools/metrics/sample_and_feature_level.py | head -90`
  - `rg -n "mask|observed|imputed" src/alphapepttools/src/alphapepttools/pp/impute.py | head -20`
  - `nl -ba src/alphapepttools/src/alphapepttools/pp/data.py | sed -n '367,450p'`
  - `nl -ba src/alphapepttools/src/alphapepttools/pp/data.py | sed -n '1048,1160p'`
  - `ls src/alphapepttools/docs/notebooks src/alphapepttools/docs/notebooks/studies src/alphapepttools/docs/notebooks/tutorials src/alphapepttools/docs/notebooks/supplementary`
  - `jq -r '.cells[] | select(.cell_type=="markdown") | .source | join("")' <notebook>` (markdown cells of all six tutorials, all five study notebooks, and `supplementary_01_filtering_demo.ipynb`, grepped for QC/imputation/report terms)
  - `rg -n "preprint" src/alphapepttools/README.md src/alphapepttools/docs/*.md src/alphapepttools/docs/*.bib`
  - `rg -n -i "qc|quality" src/alphapepttools/docs/notebooks/tutorials/tutorial_00_data_sources.ipynb`
  - `rg -n -i "study|studies|notebook|preprint|paper" src/alphapepttools/docs/contributing.md src/alphapepttools/docs/tutorials.md`
  - read `docs/tutorials.md`
  - `ls src/alphapepttools/tests/pp src/alphapepttools/tests/io src/alphapepttools/tests/integration`
  - `rg -n "uns|layers\[|\.X" src/alphapepttools/src/alphapepttools/io/anndata_factory.py | head -20`
  - `rg -n "uns" src/alphapepttools/src/alphapepttools/io/ ; rg -n "def test" src/alphapepttools/tests/pp/test_impute.py | head -30`
  - `rg -n "flag|passed_threshold" src/alphapepttools/tests/pp/test_data.py | head -15`
  - `nl -ba src/alphapepttools/src/alphapepttools/pp/batch_correction.py | sed -n '122,200p'`
  - `rg -n -i "session|__version__|parameters|params" src/alphapepttools/src --type py`
  - `nl -ba src/alphapepttools/docs/tutorials.md | sed -n '1,20p'`
  - `nl -ba src/alphapepttools/tests/run_notebook_tests.sh`
  - `rg -n "Metrics|calculate_qc_metrics|coefficient_of_variation" src/alphapepttools/docs/api.md`
  - `nl -ba src/alphapepttools/README.md | sed -n '120,131p'`
  - `nl -ba src/alphapepttools/src/alphapepttools/pp/impute.py | sed -n '285,300p;445,460p;570,582p'`
  - `nl -ba src/alphapepttools/src/alphapepttools/metrics/sample_and_feature_level.py | sed -n '212,250p'`
  - `nl -ba src/alphapepttools/src/alphapepttools/metrics/feature_level.py | sed -n '335,375p'`
  - `nl -ba src/alphapepttools/src/alphapepttools/pp/data.py | sed -n '1160,1240p'`
  - `date -u +%Y-%m-%d`
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

alphapepttools is a scverse-native, AnnData-based toolkit deliberately built without a closed end-to-end pipeline; its transparency story consists of the AnnData container itself (obs/var/uns metadata, layers) plus user-invoked QC metric functions. It offers no per-value provenance recording, no recording of processing steps and parameters with the output, and no automated per-step QC or analysis reports, so both provenance criteria fail. The one strength is reproducibility: five end-to-end study notebooks reproducing published analyses ship in the repository and are executed in CI.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TRN-PRV-VALUE | ✗ | Imputation overwrites the matrix in place by default and no mask marks imputed values; filtering drops values without recording them; only feature-level flagging exists. See 1. |
| TRN-PRV-STEP | ✗ | No step or parameter recording exists; `uns` is used only for PCA variance and metric results. See 2. |
| TRN-STD-REPRO | ✓ | End-to-end study notebooks reproducing published analyses are in the repository and run in CI. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| per-value filtering and imputation provenance | not found | |
| automated per-step visual QC | not found | |
| analysis report (HTML or PDF) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| QC metric computation for samples and features | [metrics.calculate_qc_metrics](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/metrics/sample_and_feature_level.py#L212-L249), plus [metrics.coefficient_of_variation / pooled_coefficient_of_variation / pooled_median_absolute_deviation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L53-L66) |

# Details

## 1. TRN-PRV-VALUE: no per-value history of observed, filtered or imputed values

I searched the whole `src/` tree for any recording of value-level history (searches for `uns`, `layers`, `mask`, `observed`, `imputed`, provenance terms) and read the entry points of filtering and imputation.

Imputation functions (`impute_gaussian`, `impute_median`, `impute_knn`, `impute_bpca`) write the imputed matrix into `adata.X` when no layer is given, overwriting the original values, and into the named layer otherwise; in no case is a mask or any other record added that marks which individual values were imputed. The same pattern is visible at the end of all four imputation functions ([impute_gaussian](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L179-L184), [impute_median](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L294-L299), [impute_knn](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L451-L456), [impute_bpca](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L575-L580)). Only if the user explicitly passes a `layer` do the imputed values sit beside the untouched `X`, and even then no explicit per-value mark is written.

Filtering likewise keeps no record of what was removed: [`filter_by_metadata`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L434-L447) computes a boolean mask and returns the subsetted object, discarding the removed rows/columns. [`filter_data_completeness`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1217-L1227) either drops features outright or, in its default `flag` mode, writes one boolean column per feature (`var_colname`) — feature-level pass/fail, not per-value provenance, and the flag does not record the threshold rule with the data. The removal count is only emitted to the log. Therefore the output does not record each value's history (observed, filtered, imputed), and the criterion is not met.

## 2. TRN-PRV-STEP: no recording of processing steps and parameters

I looked for any mechanism that persists the steps taken and the parameters used with the output: searches for `uns`, `session_info`, `params`, `provenance` across `src/`, and reads of the functions that build `uns` entries. The only `uns` writes in the package are PCA/BPCA variance ratios ([tl/embeddings.py](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/embeddings.py#L184)) and metric results such as `uns["metrics"]["pcv"]` ([metrics/feature_level.py](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/metrics/feature_level.py#L341-L348)). The IO factory writes no provenance entries into `uns` (search of `src/alphapepttools/io/` for `uns` returns nothing).

Preprocessing functions accept parameters (e.g. `random_state`, `std_offset`, `group_column`, thresholds) but return only the modified AnnData; nothing is stored with it. Logging via `logging.getLogger(__name__)` exists (e.g. [filter_data_completeness](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1223-L1227)) but is not attached to the output object or any result artifact. This is consistent with the README's design choice of standalone functions without an end-to-end implementation ([README](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/README.md#L23-L27)), but it means each processing step and its parameters are not recorded with the output, so the criterion is not met.

## 3. TRN-STD-REPRO: published analyses are reproduced by notebooks shipped in the repository

The repository ships five "studies" notebooks under `docs/notebooks/studies/` that reanalyse published datasets end-to-end with alphapepttools (Bader et al. 2020 CSF biomarkers, Li et al. 2025 PELSA, Stadler et al. 2025 skin batch effects, Weiss et al. 2026 liver zonation, Lehtiö et al. 2021 multimodal NSCLC), each with cited references ([docs/tutorials.md](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/tutorials.md#L5-L18)). These notebooks are part of the rendered documentation and are executed by a dedicated CI script: [`tests/run_notebook_tests.sh`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/run_notebook_tests.sh#L1-L16) runs them with `pytest --nbmake` (with study_03, study_04, study_05 and one supplementary notebook explicitly excluded for data-availability and dependency reasons, documented in the script). The tool's own publication is the bioRxiv preprint cited in the README ([README](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/README.md#L121-L130)); the study notebooks are the reproduction code available for the analyses the tool demonstrates. Caveat: the preprint itself was not fetched (network restricted to the given repositories), so the exact correspondence between every claim in the preprint and these notebooks could not be verified — see Not run.

# Defects noticed

- none

# Not run

- The bioRxiv preprint (https://www.biorxiv.org/content/10.64898/2026.09.11.750886v1) was not fetched, because the skill permits network access only for cloning the given repositories; the correspondence between the results claimed in the preprint and the study notebooks shipped in the repository could not be verified.
- Notebooks and tests were read, not executed, per the skill's rules; whether the study notebooks currently execute cleanly against the released dependencies was not checked.