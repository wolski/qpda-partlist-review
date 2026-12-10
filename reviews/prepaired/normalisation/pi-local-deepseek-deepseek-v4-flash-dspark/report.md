---
title: "prepaired — normalisation: AI-assisted part review"
author: "wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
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
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: NRM-STD-DOC
      verdict: "✗"
      reason: "Not every normalisation method carries a primary reference and per-method assumptions are not documented. See 1."
    - criterion: NRM-UNB-LABELS
      verdict: "✓"
      reason: "Normalisation operates on the intensity matrix only; group labels do not enter the step. See 2."
    - criterion: NRM-PRV-RAW
      verdict: "✓"
      reason: "Unnormalised values are retained in the preceding step folder, which the workflow keeps. See 3."
    - criterion: NRM-STD-TEST
      verdict: "✗"
      reason: "No test files exist for the normalisation module. See 4."
  features:
    - label: choice among several normalisation methods
      status: "found"
      implementation: "normalization_method parameter; dispatch in module_normalisation.py main and module_normalisation.R normalize()"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L654-L727"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L2-L7 and https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L39-L40"
    - label: median or mean centring
      status: "found"
      implementation: "median_centering() and mean_centering(); dispatched via normalization_method 'median'/'mean'"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L339-L382"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L2-L6"
    - label: quantile normalisation
      status: "found"
      implementation: "normalize_quantile() and normalize_quantile_ranked(); dispatched via normalization_method 'quantile'/'quantile_ranked'"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L24-L98"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L3-L4"
    - label: variance-stabilising normalisation
      status: "found"
      implementation: "normalize_vsn(); dispatched via normalization_method 'vsn'"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_normalisation.R#L50-L95"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L40"
    - label: robust scaling (e.g. z-score with robust estimators)
      status: "not found"
  new_features:
    - label: cyclic LOESS normalisation
      implementation: "normalize_cyclic_loess(); dispatched via normalization_method 'cyclic_loess'"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_normalisation.R#L118-L189"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L39"
    - label: delayed normalisation (Cox et al.)
      implementation: "normalize_delayed() / get_normalization_factors_delayed(); dispatched via normalization_method 'delayed'"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L496-L570"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L7"
  defects:
    - summary: "get_normalization_factors_delayed() recomputes the least-squares solution three times, discarding the caller's method and bounds in favour of a hardcoded 'lm' call, contradicting its documented parameters."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L526-L542"
    - summary: "normalize_from_peptide_list() uses the misspelled attribute 'normprecursors_trim_df.coluns' in the outlier-exclusion branch, so that path raises an AttributeError instead of returning the documented normalised data frame."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L332"
    - summary: "The 'delayed' normalisation method entry in Initialization/dict_parameters.json has no 'Language' key, but Initialization/gui_funcs.py reads ['Language'] to pick the engine, so selecting it through the GUI would raise a KeyError."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/gui_funcs.py#L242"
  not_run:
    - "The tool was not installed or executed; no runtime behaviour was verified."
    - "The manual PDF (docs/Manual_PrePAIReD.pdf) was read via pdftotext extraction; page-level text was inspected but no line-anchored repository link could be made for it."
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

qpda-review, from https://github.com/wolski/qpda-partlist-review at 3213704b8b3f06fe532b7f77087bb3a966a178ca.

# Method

- Components cloned: PrePAIReD at 5269d1639d8ce5c39d3073b47224da1f4b5d1df4 (git rev-parse HEAD).
- Commands run, verbatim, with their exit status:
  - `git init -q src/PrePAIReD` → exit 0
  - `git -C src/PrePAIReD fetch -q --depth 1 https://github.com/Ralser-lab/PrePAIReD 5269d1639d8ce5c39d3073b47224da1f4b5d1df4` → exit 0
  - `git -C src/PrePAIReD checkout -q --detach FETCH_HEAD` → exit 0
  - `git -C src/PrePAIReD rev-parse HEAD` → `5269d1639d8ce5c39d3073b47224da1f4b5d1df4`
  - `pdftotext -layout src/PrePAIReD/docs/Manual_PrePAIReD.pdf /tmp/prepaired_manual.txt` → exit 0
  - read-only inspection: `ls`, `grep`, `rg`, `find`, `wc`, `nl -ba`, `cat`.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

PrePAIReD offers normalisation as a pipeline step (`03_NORMALISATION`) with a user-selectable `normalization_method` covering mean, median, median scaling (on auto-selected or preselected precursors), quantile, rank-based quantile, cyclic LOESS, VSN and delayed (Cox) normalisation, split across a Python module and an R module. The design is documented (manual section 5.5 and `docs/Method_description.tsv`), does not use group labels, and retains the unnormalised table in the preceding step folder; however not every method carries a primary reference or documented assumptions, and there are no tests for the normalisation module at all.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| NRM-STD-DOC | ✗ | Not every method has a primary reference; per-method assumptions are not documented. See 1. |
| NRM-UNB-LABELS | ✓ | Normalisation runs on the intensity matrix only; group labels never enter. See 2. |
| NRM-PRV-RAW | ✓ | Unnormalised table is kept in the preceding step folder. See 3. |
| NRM-STD-TEST | ✗ | No tests exist for the normalisation module. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| choice among several normalisation methods | found | [normalization_method dispatch](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L654-L727), [R normalize() switch](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_normalisation.R#L203-L223), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L2-L7 and #L39-L40) |
| median or mean centring | found | [median_centering()/mean_centering()](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L339-L382), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L2-L6) |
| quantile normalisation | found | [normalize_quantile()/normalize_quantile_ranked()](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L24-L98), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L3-L4) |
| variance-stabilising normalisation | found | [normalize_vsn()](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_normalisation.R#L50-L95), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L40) |
| robust scaling (e.g. z-score with robust estimators) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| cyclic LOESS normalisation | [normalize_cyclic_loess()](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_normalisation.R#L118-L189), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L39) |
| delayed normalisation (Cox et al.) | [normalize_delayed()/get_normalization_factors_delayed()](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L496-L570), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L7) |

# Details

## 1. NRM-STD-DOC: primary references and assumptions

The normalisation methods are documented in `docs/Method_description.tsv`, which is passed into the pipeline (`nextflow.nf` reads `docs/Method_description.tsv` as the method-doc file). The `Reference (Method)` column is populated only for some methods. For `delayed` a Cox et al. DOI is given ([Method_description.tsv#L7](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L7)); for the R methods `cyclic_loess` and `vsn` DOIs are given ([#L39](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L39), [#L40](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L40)). But `median`, `quantile`, `quantile_ranked`, `median_scaling` and `mean` carry no reference (the column is `-`): [#L2](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L2), [#L3](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L3), [#L4](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L4), [#L5](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L5), [#L6](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L6). So under G1.0 not every method lists a primary reference.

Under G1.3 (terminology clarified), the manual gives each method a short description and a parameter table (e.g. the quantile and VSN sections), but does not state the statistical assumptions of each method; e.g. the VSN code notes that the data should be raw (non-log2) intensities and warns about missingness ([module_normalisation.R#L60-L77](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_normalisation.R#L60-L77)), and the cyclic-LOESS code notes the data should be log2-transformed ([#L145-L151](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_normalisation.R#L145-L151)), yet these assumptions are not reflected in the method descriptions in `Method_description.tsv`. Because some methods lack references and assumptions are not documented per method, the criterion is not fully met.

## 2. NRM-UNB-LABELS: group labels do not enter normalisation

The Python module loads metadata via `init_module(..., get_metadata=True)` but only uses it for validation (`metadata_df is None` and the `metadata_filename_column` check); the metadata frame is never referenced again in the normalisation computations ([module_normalisation.py#L606-L649](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L606-L649)). The normalisation functions themselves take only the intensity `DataFrame` (e.g. `normalize_median_scaling(df, ...)` [#L102](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L102), `median_centering(df)` [#L339](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L339)) and operate column-wise across all samples. The R module reads only the data table and the parameter JSON, and its `main()` does not load any metadata ([module_normalisation.R#L236-L265](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_normalisation.R#L236-L265)). No group/condition/contrast factor is used, so no consequence for a downstream test needs to be documented.

## 3. NRM-PRV-RAW: unnormalised values are retained

The normalisation step reads the previous step's table (e.g. `02_FILTERING_WIDE/data_02.tsv`) and writes only the normalised table plus mask and mask description to its own step folder (`close_module` writes `data_<counter>.tsv`, the mask and the mask description — [module_helper.py#L1493-L1507](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_helper.py#L1493-L1507)). The input table is not overwritten, and the workflow keeps every numbered step folder, as documented in the README's folder-structure example ([README.md#L656-L675](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L656-L675)). Consequently the unnormalised values remain available (in the preceding step folder) alongside the normalised ones (in the `03_NORMALISATION` folder), satisfying the provenance intent. Note that the normalisation module output itself does not carry the raw values; they live in a separate retained step folder.

## 4. NRM-STD-TEST: no tests

A search of the repository found no test suite: no `tests/` directory, no `test_*.py`/`*_test.py`/`test_*.R`/`*_test.R` files, and no pytest/unittest/testthat assertions. The only files whose name contains "test" are the example data tables `example/data_02__test__.tsv` and `example/data_03__test__.tsv` ([data_02__test__.tsv](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/example/data_02__test__.tsv#L1)), which are quantification data, not test code. The only normalisation-related verification artifact is the `example/Example_normalisation.ipynb` notebook, which is a manual walk-through of the module call with no assertions ([Example_normalisation.ipynb](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/example/Example_normalisation.ipynb#L1)). There is therefore no correctness test against known results and no fixed-seed test, so G5.4/G5.5 are not met.

# Defects noticed

- `get_normalization_factors_delayed()` computes `least_squares(...)` three times in sequence, each overwriting the previous result, and the last call hardcodes `method="lm"` with `max_nfev=2, ftol=10000`, so the `method` and `bounds` arguments the caller passes (documented in the docstring) are discarded. [module_normalisation.py#L526-L542](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L526-L542)
- In `normalize_from_peptide_list()`, the outlier-exclusion branch uses the misspelled attribute `normprecursors_trim_df.coluns`; this would raise an `AttributeError` instead of returning the documented normalised data frame. [module_normalisation.py#L332](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L332)
- The `delayed` method is listed in `Initialization/dict_parameters.json` (a single-line file) but its entry has no `Language` key, while `Initialization/gui_funcs.py` reads `params_dict["normalization_method"][...]["Language"]` to choose the engine for a `Normalisation` step, so selecting `delayed` through the GUI config generation would raise a `KeyError`. [gui_funcs.py#L242](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/gui_funcs.py#L242)

# Not run

- The tool was not installed or executed; no runtime behaviour, actual numeric output or end-to-end run was verified.
- The manual PDF (`docs/Manual_PrePAIReD.pdf`) was read via `pdftotext`; its text was inspected but it is a binary PDF, so no line-anchored repository link can be made for it. All line-anchored documentation evidence is therefore from `docs/Method_description.tsv`.
- The repository contains no CI workflow and no test suite, so no test results could be checked.
