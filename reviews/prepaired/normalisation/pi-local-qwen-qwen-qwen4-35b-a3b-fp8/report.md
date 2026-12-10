---
title: "prepaired — Normalisation: AI-assisted part review"
author: "wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: prepaired
  part: normalisation
  components:
    - name: PrePAIReD
      repository: https://github.com/Ralser-lab/PrePAIReD
      version: 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
      commit: 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: NRM-STD-DOC
      verdict: "✗"
      reason: "Method table gives references for delayed, cyclic LOESS and VSN but '-' for all five Python methods, and no method's assumptions are documented. See 1."
    - criterion: NRM-UNB-LABELS
      verdict: "✓"
      reason: "No normalisation estimator receives group labels; metadata is loaded at module level but never enters any estimator. See 2."
    - criterion: NRM-PRV-RAW
      verdict: "✓"
      reason: "Each step publishes its own data matrix into its own numbered folder, so the unnormalised input matrix remains in the output tree, and the normalisation factors are published with the step. See 3."
    - criterion: NRM-STD-TEST
      verdict: "✗"
      reason: "The repository contains no test files at all; no method is tested against known results, although seeds are fixed. See 4."
  features:
    - label: "choice among several normalisation methods"
      status: "found"
      implementation: "`normalization_method` parameter; Python dispatch in module_normalisation.py `__main__` (quantile, quantile_ranked, median_scaling, median, mean, delayed) and R dispatch in `normalize()` (vsn, cyclic_loess)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L654-L727 and https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_normalisation.R#L203-L223"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L2-L7 and https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L49-L49"
    - label: "median or mean centring"
      status: "found"
      implementation: "`normalization_method` = `median` or `mean`, dispatching to `median_centering()` and `mean_centering()`"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L339-L382"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L2-L2 and https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L6-L6"
    - label: "quantile normalisation"
      status: "found"
      implementation: "`normalization_method` = `quantile` (sklearn `QuantileTransformer`, normal or uniform target distribution) or `quantile_ranked` (rank-ordered quantile normalisation)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L24-L99"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L3-L4"
    - label: "variance-stabilising normalisation"
      status: "found"
      implementation: "R `normalize_vsn()` with `normalization_method` = `vsn`, wrapping `limma::normalizeVSN()`"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_normalisation.R#L50-L95"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L40-L40"
    - label: "robust scaling (e.g. z-score with robust estimators)"
      status: "not found"
  new_features:
    - label: "delayed normalisation (Cox et al.)"
      implementation: "`normalization_method` = `delayed`, `normalize_delayed()` / `get_normalization_factors_delayed()`"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L496-L576"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L7-L7"
    - label: "cyclic LOESS normalisation"
      implementation: "R `normalize_cyclic_loess()` with `normalization_method` = `cyclic_loess`, wrapping `limma::normalizeCyclicLoess()`"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_normalisation.R#L118-L189"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L39-L39"
    - label: "normalisation from a user-selected peptide or precursor subset (e.g. internal standard)"
      implementation: "`median_scaling` with `on_peptide_list` = 1, `normalize_from_peptide_list()`"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L247-L336"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L5-L5"
  defects:
    - summary: "`get_normalization_factors_delayed()` computes the result three times and unconditionally overwrites it: the `method`/`bounds` branch and the `minimize` fallback are discarded, contradicting the documented parameters and docstring"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L522-L542"
    - summary: "`normalize_from_peptide_list()` references `normprecursors_trim_df.coluns` (typo for `columns`) in the documented `exclude_outlier_nfs` branch, so that branch cannot run as documented"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L330-L332"
  not_run:
    - "docs/Manual_PrePAIReD.pdf (the user manual in the repository) is a binary PDF and was not inspected as text; the NRM-STD-DOC verdict is based on the repository's text documentation (docs/Method_description.tsv, Initialization/Parameter_Overview.tsv, README.md, example/)."
    - "The Nextflow execution of the modules and the example Jupyter notebook were read, not run; all behaviour claims are source-traced only."
    - "The R module header says 'Tested on R version 4.5.1' but no test code accompanies it; whether any out-of-repository testing exists could not be checked."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: prepaired
> Part: normalisation
> Components, each to be cloned at the given version:
> - PrePAIReD: https://github.com/Ralser-lab/PrePAIReD at 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin (skill directory `<repository>/skills/qpda-review`); commit unknown.

# Method

- Components cloned: PrePAIReD at 5269d1639d8ce5c39d3073b47224da1f4b5d1df4 (`git rev-parse HEAD` confirms this SHA).
- Commands run, verbatim, with their exit status (all exit 0):
  - `git init -q src/PrePAIReD`
  - `git -C src/PrePAIReD fetch -q --depth 1 https://github.com/Ralser-lab/PrePAIReD 5269d1639d8ce5c39d3073b47224da1f4b5d1df4`
  - `git -C src/PrePAIReD checkout -q --detach FETCH_HEAD && git -C src/PrePAIReD rev-parse HEAD`
  - `find src/PrePAIReD -maxdepth 2 -not -path '*/.git*'`
  - `wc -l` on `modules_python/module_normalisation.py`, `modules_R/module_normalisation.R`, `README.md`, `docs/Method_description.tsv`, `example/03_NORMALISATION_Parameters.json`
  - `grep -rn -i "normalis\|normaliz"` across `.py`, `.R`, `.md`, `.json` files
  - `nl -ba` reads of `modules_python/module_normalisation.py` (full, in three ranges), `modules_R/module_normalisation.R` (full), `docs/Method_description.tsv`, `docs/Package_references.tsv`, `example/03_NORMALISATION_Parameters.json`, `example/log.txt`, and `nextflow.nf` L660–730 (via line-numbered read)
  - `grep -n` on `README.md`, `Initialization/Parameter_Overview.tsv`, `Initialization/dict_parameters.json` (single-line JSON, `grep -oE` excerpts), `modules_R/helper_functions_R.R`, `example/Example_normalisation.ipynb`
  - `find src/PrePAIReD -iname "*test*" -not -path "*/.git/*"` (only example data files `data_02__test__.tsv`, `data_03__test__.tsv` matched; no test suite exists)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified (`git status --porcelain` is empty).

# Headline

PrePAIReD is a Nextflow/Docker pipeline whose normalisation step (step 03) offers seven methods across two module implementations — five Python methods (quantile, quantile_ranked, median_scaling, median, mean, delayed) and two R methods (vsn, cyclic_loess), plus median scaling from a user-supplied peptide list. The part is well covered feature-wise, is free of group-label use, and keeps the unnormalised matrix in the output tree, but documentation of the methods is thin (no primary references for the five Python methods, no documented assumptions) and the repository contains no tests for any method.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| NRM-STD-DOC | ✗ | References exist for delayed, cyclic LOESS and VSN, but the five Python methods are listed with "-" and no method's assumptions are documented. See 1. |
| NRM-UNB-LABELS | ✓ | No estimator receives group labels or sample metadata. See 2. |
| NRM-PRV-RAW | ✓ | Each step publishes its matrix into its own numbered folder, keeping the unnormalised input in the output tree; factors are published too. See 3. |
| NRM-STD-TEST | ✗ | No test files exist anywhere in the repository; no method is checked against known results. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| choice among several normalisation methods | found | [`normalization_method` parameter, Python dispatch](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L654-L727), [R dispatch](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_normalisation.R#L203-L223), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L2-L7) |
| median or mean centring | found | [`median_centering()` / `mean_centering()`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L339-L382), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L2-L2) |
| quantile normalisation | found | [`normalize_quantile()` / `normalize_quantile_ranked()`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L24-L99), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L3-L4) |
| variance-stabilising normalisation | found | [R `normalize_vsn()` wrapping `limma::normalizeVSN()`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_normalisation.R#L50-L95), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L40-L40) |
| robust scaling (e.g. z-score with robust estimators) | not found | |

No method divides intensities by a robust estimate of spread (no robust z-score); the median-based factors of `median_scaling` are location-only and are recorded under "median or mean centring".

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| delayed normalisation (Cox et al.) | [`normalization_method` = `delayed`, `normalize_delayed()`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L496-L576) |
| cyclic LOESS normalisation | [R `normalize_cyclic_loess()`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_normalisation.R#L118-L189) |
| normalisation from a user-selected peptide or precursor subset | [`normalize_from_peptide_list()`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L247-L336) |

# Details

## 1. NRM-STD-DOC: method references and assumptions

The method table in `docs/Method_description.tsv` documents every normalisation method with a one-sentence description and, where one exists, a reference: `delayed` cites https://doi.org/10.1074/mcp.M113.031591 (L7), the R methods `cyclic_loess` (https://doi.org/10.1093/bioinformatics/bth327, L39) and `vsn` (https://doi.org/10.2202/1544-6115.1008, L40) cite their primary references, and `docs/Package_references.tsv` adds a package-level reference for `vsn` (L13). However, the five Python methods `median`, `quantile`, `quantile_ranked`, `median_scaling` and `mean` all carry "-" in the reference column (L2–L6), and neither the method table, the parameter tables (`Initialization/Parameter_Overview.tsv` L49–L64, L155–L158; single-line `Initialization/dict_parameters.json`), the README (which mentions the normalisation step only at L671 and L685) nor the docstrings state the assumptions of any method (e.g. that most of the measured precursors are not differentially abundant, the assumption shared by median, mean, quantile and median scaling). Standard G1.0 (primary reference per method) and G1.3 (assumptions) are therefore not met for most methods. The repository also ships `docs/Manual_PrePAIReD.pdf`, which could not be read as text (see Not run); the verdict rests on the readable documentation.

- [docs/Method_description.tsv, Python normalisation rows](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L2-L7)
- [docs/Method_description.tsv, R normalisation rows](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L39-L40)
- [Initialization/Parameter_Overview.tsv, Python normalisation parameters](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L49-L64)
- [README.md, mention of the normalisation step folder](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L671-L685)

## 2. NRM-UNB-LABELS: group labels never enter the estimators

I traced every documented entry point of the normalisation step. In Python, `__main__` loads the data matrix, parameters, metadata and ID mapping via `helper.init_module` (L606–L634), checks that metadata loaded (L642–L649), and then calls the estimators with the data matrix and parameters only: `normalize_quantile(data_df, distribution, seed)` (L656), `normalize_quantile_ranked(data_df)` (L660), `normalize_median_scaling(data_df, ...)` (L698–L706), `median_centering(data_df)` (L715), `mean_centering(data_df)` (L719), `normalize_delayed(data_arr, ...)` (L724). None of these signatures or bodies receives a condition, group or contrast column; the metadata DataFrame is loaded but never passed to an estimator. In R, `main()` reads the data and parameters and calls `normalize(data = DM_df, method = ..., params = parameter_list)` (L257–L265), whose branches call `normalize_vsn(data)` / `normalize_cyclic_loess(data, params)` (L212–L217) — again no label enters. There is no within-group scaling anywhere in the part, so there is no label-driven consequence to document. The criterion is met.

- [modules_python/module_normalisation.py, estimator calls](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L654-L727)
- [modules_R/module_normalisation.R, normalize() and main()](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_normalisation.R#L203-L265)

## 3. NRM-PRV-RAW: unnormalised values kept alongside normalised ones

The pipeline is file-per-step: the `publish_current_step()` function in `nextflow.nf` copies `data_<counter>.tsv` (plus logs, mask and report) into the currently published step folder (L680–L689), and `Normalization_factors.tsv` — written by `normalize_median_scaling` at L150–L152 of the Python module — is published only by the step that created it (L691–L697), then removed from the task folder (L1305–L1308). Because the step folders are numbered and all are kept in the output tree (README L660–L685), the unnormalised matrix that fed step 03 remains as the previous step's `data_02.tsv` in `02_FILTERING_WIDE/`, next to the normalised `data_03.tsv` in `03_NORMALISATION/`, and the exact per-sample factors are published alongside the normalised matrix. The example output ships a `Normalization_factors.tsv` (`example/Normalization_factors.tsv`) and the example log records the method and its parameters (`example/log.txt` L24–L37). What the design does not keep is a same-file pairing: the normalised matrix is a new file with no column or flag linking individual values to their unnormalised counterparts; provenance is at matrix and run level, not per value. I judge this as meeting the criterion as designed (raw values kept and recoverable alongside), with that limitation noted.

- [nextflow.nf, publish_current_step](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L680-L697)
- [modules_python/module_normalisation.py, writing Normalization_factors.tsv](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L149-L152)
- [README.md, folder structure and extra files](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L660-L685)

## 4. NRM-STD-TEST: no tests for any method

A repository-wide search for test files (`find src/PrePAIReD -iname "*test*" -not -path "*/.git/*"`) returns only the example input tables `example/data_02__test__.tsv` and `example/data_03__test__.tsv`; there is no test directory, no test framework configuration and no test script for any normalisation method. Nothing compares any method against known results or reference implementations (G5.4). Randomness is seeded where it exists — `QuantileTransformer(random_state=seed)` at L50–L52 with the pipeline seed passed at L656, and `set.seed(parameter_list[["seed"]] + counter)` in the R module at L246–L248 — but a fixed seed without a correctness test does not satisfy the criterion (G5.5 is about demonstrated reproducibility by test; none exists here). The verdict is ✗.

- [modules_python/module_normalisation.py, seeded quantile normalisation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L49-L54)
- [modules_R/module_normalisation.R, seed setting in main()](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_normalisation.R#L242-L248)

# Defects noticed

- `get_normalization_factors_delayed()` documents `method` and `bounds` parameters and branches on them, but then unconditionally recomputes `res` twice with fixed arguments, discarding the selected method, the bounds and the `minimize` fallback; the function's result always comes from the last hard-coded `least_squares` call. See [module_normalisation.py L522–L542](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L522-L542). (The function itself warns it is preliminary and not sufficiently tested.)
- `normalize_from_peptide_list()` documents that with `exclude_outlier_nfs` it returns the normalised data frame, but that branch indexes `normprecursors_trim_df.coluns` (a typo for `columns`), which would raise an `AttributeError`; the documented behaviour cannot occur as written. See [module_normalisation.py L330–L332](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L330-L332).

# Not run

- `docs/Manual_PrePAIReD.pdf` (in-repository user manual) is a binary PDF and was not inspected as text; NRM-STD-DOC is judged on the repository's text documentation only.
- The Nextflow workflow, Docker setup and the example Jupyter notebook (`example/Example_normalisation.ipynb`) were read, not executed; no code of the tool was installed or run, per the skill's ground rules.
- The R module header says "Tested on R version 4.5.1" but no test code accompanies it; whether any out-of-repository testing exists could not be checked.