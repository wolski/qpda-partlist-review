---
title: "prepaired — Normalisation: AI-assisted part review"
author: "unspecified (AI-assisted, claude-code unknown version / claude-opus-5-5)"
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
  harness: claude-code (version not determined)
  model: claude-opus-5-5
  skill: qpda-review
  verdicts:
    - criterion: NRM-STD-DOC
      verdict: "✗"
      reason: "Primary references are given only for delayed, cyclic LOESS and VSN; median, mean, median scaling and both quantile methods have no reference, and assumptions are not documented. See 1."
    - criterion: NRM-UNB-LABELS
      verdict: "✓"
      reason: "No normalisation function takes metadata or group labels; metadata is loaded only for a load check. See 2."
    - criterion: NRM-PRV-RAW
      verdict: "✓"
      reason: "Each step writes data_NN.tsv to its own folder, so the pre-normalisation table stays next to the normalised one, and the normalisation factors are saved. See 3."
    - criterion: NRM-STD-TEST
      verdict: "✗"
      reason: "The repository has no unit or correctness tests for any normalisation method; there is only an example notebook. See 4."
  features:
    - label: choice among several normalisation methods
      status: "found"
      implementation: "normalization_method parameter of module_normalisation.py (quantile, quantile_ranked, median_scaling, median, mean, delayed) and module_normalisation.R (vsn, cyclic_loess)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L652-L727"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L1-L7"
    - label: median or mean centring
      status: "found"
      implementation: "normalization_method = median / mean (median_centering, mean_centering); median_scaling (normalize_median_scaling)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L339-L382"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L2-L6"
    - label: quantile normalisation
      status: "found"
      implementation: "normalization_method = quantile (normalize_quantile, distribution normal or uniform) / quantile_ranked (normalize_quantile_ranked)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L23-L99"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L3-L4"
    - label: variance-stabilising normalisation
      status: "found"
      implementation: "normalization_method = vsn in module_normalisation.R (normalize_vsn, calling limma::normalizeVSN)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_normalisation.R#L43-L95"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L40-L40"
    - label: robust scaling (e.g. z-score with robust estimators)
      status: "not found"
  new_features:
    - label: "cyclic LOESS normalisation"
      implementation: "normalization_method = cyclic_loess in module_normalisation.R (normalize_cyclic_loess, calling limma::normalizeCyclicLoess)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_normalisation.R#L99-L189"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L39-L39"
    - label: "median scaling on a reference peptide subset (e.g. internal standard)"
      implementation: "normalization_method = median_scaling with on_peptide_list = 1 (normalize_from_peptide_list)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L247-L336"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L51-L55"
    - label: "delayed normalisation (MaxLFQ-style pairwise least squares)"
      implementation: "normalization_method = delayed (normalize_delayed); marked in the code as preliminary and not sufficiently tested"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L386-L576"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L7-L7"
  defects:
    - summary: "normalize_from_peptide_list writes factors to out_dir_fp, a module-level global, not its own parameter output_dir_fp; it works only when run as a script."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L247-L311"
    - summary: "Typo `.coluns` raises an AttributeError when peptide-list median scaling is combined with exclude_outlier_nfs."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L332-L332"
    - summary: "exclude_outlier_normalization_factors uses log_file, which is not one of its parameters (a global)."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L213-L216"
    - summary: "get_normalization_factors_delayed discards its first fit and overwrites it with two more least_squares calls (the last uses method lm, max_nfev=2), so the method and bounds parameters have no effect on the result."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L526-L542"
    - summary: "normalize_vsn warns about missing values every time, even when there are none, although the message is about values over 20% (cyclic LOESS checks the threshold)."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_normalisation.R#L60-L65"
    - summary: "The normalize_from_peptide_list docstring defaults (rel_threshold 2, min_nf 0.5, max_nf 2, on_mad True, nan_intersect_thresh 0.8) differ from the signature (1, -1, 1, False, 0.9)."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L247-L282"
    - summary: "The R normalization_method row lists the default as median_scaling, which is not one of its allowed values (vsn, cyclic_loess)."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L155-L155"
  not_run:
    - "docs/Manual_PrePAIReD.pdf was not read. Any references or assumptions it documents for the normalisation methods were not checked."
    - "Nothing was executed (per the skill), so the defects come from reading the source only."
    - "The Claude Code harness version could not be determined because running `claude --version` needed approval."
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

qpda-review, from local plugin (`.qpda-plugin/skills/qpda-review`), commit unknown.

# Method

- Components cloned: PrePAIReD at 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
- Commands run, verbatim, with their exit status:
  - `git init -q src/PrePAIReD && git -C src/PrePAIReD fetch -q --depth 1 https://github.com/Ralser-lab/PrePAIReD 5269d1639d8ce5c39d3073b47224da1f4b5d1df4 && git -C src/PrePAIReD checkout -q --detach FETCH_HEAD && git -C src/PrePAIReD rev-parse HEAD` (0)
  - `find src/PrePAIReD -type f -not -path "*/.git/*"` (0)
  - `nl -ba src/PrePAIReD/modules_python/module_normalisation.py` (0)
  - `nl -ba src/PrePAIReD/modules_R/module_normalisation.R` (0)
  - `grep -rn -i "normali" src/PrePAIReD --include=*.md --include=*.tsv --include=*.json --include=*.cff -l` (0)
  - `grep -n -i "normali" src/PrePAIReD/docs/Method_description.tsv src/PrePAIReD/README.md src/PrePAIReD/Initialization/Parameter_Overview.tsv src/PrePAIReD/modules_python/Figures_Captions.tsv` (0)
  - `grep -n -i -E "normalis|vsn|loess|quantile|test|group|condition" src/PrePAIReD/README.md` (0)
  - `sed -n 640,720p src/PrePAIReD/README.md` (0)
  - `grep -rn -i -E "test_|unittest|pytest|testthat|assert" src/PrePAIReD --include=*.py --include=*.R --include=*.nf -l` (0)
  - `grep -n -E "\"# |##|normali|assert|seed|median" src/PrePAIReD/example/Example_normalisation.ipynb` (0)
  - `grep -n -i -E "normali|median|step folder|data_" src/PrePAIReD/modules_python/README.md` (1, no matches)
  - `grep -n -E "metadata_df|Condition|group" src/PrePAIReD/modules_python/module_normalisation.py` (0)
  - `nl -ba src/PrePAIReD/docs/Method_description.tsv | sed -n 1,7p` (0)
  - `nl -ba src/PrePAIReD/README.md | sed -n 656,688p` (0)
  - `grep -n -A30 "^def close_module" src/PrePAIReD/modules_python/module_helper.py` (0)
  - `nl -ba src/PrePAIReD/modules_python/module_helper.py | sed -n 1494,1515p` (0)
  - read-only greps and `sed -n` reads of the skill's standards file (0)
  - `claude --version` (not run; needed approval)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

PrePAIReD runs normalisation as pipeline step `03_NORMALISATION`. A Python module offers median and mean centring, median scaling (optionally on a reference peptide subset, with outlier-factor exclusion), two quantile variants and a preliminary delayed normalisation. An R module offers VSN and cyclic LOESS. Normalisation does not use group labels, and each step's input table and normalisation factors are kept on disk. However, most methods have no primary reference or stated assumptions, and no normalisation method has a correctness test.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| NRM-STD-DOC | ✗ | Primary references are given only for delayed, cyclic LOESS and VSN; median, mean, median scaling and both quantile methods have no reference, and assumptions are not documented. See 1. |
| NRM-UNB-LABELS | ✓ | No normalisation function takes metadata or group labels; metadata is loaded only for a load check. See 2. |
| NRM-PRV-RAW | ✓ | Each step writes data_NN.tsv to its own folder, so the pre-normalisation table stays next to the normalised one, and the normalisation factors are saved. See 3. |
| NRM-STD-TEST | ✗ | The repository has no unit or correctness tests for any normalisation method; there is only an example notebook. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| choice among several normalisation methods | found | [`normalization_method` dispatch](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L652-L727), [R dispatch](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_normalisation.R#L203-L223), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L1-L7) |
| median or mean centring | found | [median_centering / mean_centering](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L339-L382), [normalize_median_scaling](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L102-L176), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L2-L6) |
| quantile normalisation | found | [normalize_quantile / normalize_quantile_ranked](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L23-L99), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L3-L4) |
| variance-stabilising normalisation | found | [normalize_vsn](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_normalisation.R#L43-L95), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L40-L40) |
| robust scaling (e.g. z-score with robust estimators) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| cyclic LOESS normalisation | [normalize_cyclic_loess](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_normalisation.R#L99-L189) |
| median scaling on a reference peptide subset (e.g. internal standard) | [normalize_from_peptide_list](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L247-L336) |
| delayed normalisation (MaxLFQ-style pairwise least squares) | [normalize_delayed](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L386-L576) |

The median-scaling outlier exclusion uses median ± k·MAD of the per-sample factors to drop samples. It does not rescale intensities by a robust spread estimate, so the robust-scaling row is "not found".

# Details

## 1. NRM-STD-DOC: references and assumptions

The method catalogue `docs/Method_description.tsv` has a "Reference (Method)" column. It cites Cox et al. 2014 (MCP) for delayed normalisation, Ballman et al. 2004 for cyclic LOESS and Huber et al. for VSN. The entries for median, quantile, quantile_ranked, median_scaling and mean have "-" in that column. Neither the docstrings nor the parameter overview state the assumptions behind any method, for example that most features do not change, or that sample distributions should be identical for quantile normalisation. The `normalize_quantile` docstring describes the procedure (mapping each sample to a normal or uniform distribution and rescaling to the grand mean and SD) but gives no reference. Some methods are referenced and none have documented assumptions, so the verdict is ✗.

- [Method_description.tsv, Python methods](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L1-L7)
- [Method_description.tsv, R methods](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L39-L40)
- [normalize_quantile docstring](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L24-L67)
- [Parameter_Overview normalisation parameters](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L49-L64)

## 2. NRM-UNB-LABELS: no group labels used

None of the normalisation functions takes metadata in its signature. Their inputs are the intensity matrix and, for some methods, a peptide list and ID mapping. The Python module loads `metadata_df` through `init_module`, but it uses it only to check that loading succeeded. The R `normalize()` takes only data, a method and parameters. Factors are computed on precursors present in a fraction of all samples (`nan_intersect_thresh`), not per group.

- [Python main: dispatch, no metadata passed](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L636-L727)
- [normalize_median_scaling, cross-sample intersection](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L139-L176)
- [R normalize / main](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_normalisation.R#L203-L265)

## 3. NRM-PRV-RAW: unnormalised values kept

The README's folder layout shows a separate folder for each step, each holding its own `data_NN.tsv`, mask and mask description. The README states that the normalisation folder also holds `Normalization_factors.tsv`. `close_module` writes the processed table to the step's own output directory, so the previous step's table (`02_FILTERING_WIDE/data_02.tsv`) is not overwritten. The R module does the same with `data_%02d.tsv` in `args$out`. The example ships both `data_02__test__.tsv` and `data_03__test__.tsv`, and the notebook compares the tables before and after. Samples dropped by outlier-factor exclusion are marked in the mask with the "Normalisation Factors" code.

- [README folder structure](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L660-L687)
- [close_module writes to step folder](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_helper.py#L1494-L1513)
- [Normalization_factors.tsv written](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L149-L152)
- [Excluded samples marked in mask](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L707-L711)
- [R output written per step](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_normalisation.R#L267-L275)

## 4. NRM-STD-TEST: no correctness tests

A search of all Python, R and Nextflow files for test frameworks or assertions (`pytest`, `unittest`, `testthat`, `assert`, `test_`) matched only `Initialization/error_check.py`, which validates parameters. The repository has no test directory. `example/Example_normalisation.ipynb` shows a median-scaling run and plots the result, but it asserts nothing against known values. The delayed normalisation code itself says it is preliminary and not sufficiently tested. A fixed seed is passed to `QuantileTransformer` and set in the R module, but no test uses it.

- [Delayed normalisation marked untested](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L386-L390)
- [Seed in quantile normalisation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L49-L54)
- [R seed](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_normalisation.R#L245-L248)

# Defects noticed

- `normalize_from_peptide_list` writes to the global `out_dir_fp`, not its own parameter `output_dir_fp`. ([L247-L311](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L247-L311))
- The typo `normprecursors_trim_df.coluns` raises an AttributeError when peptide-list median scaling is combined with outlier exclusion. ([L332](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L332-L332))
- `exclude_outlier_normalization_factors` uses the global `log_file`. ([L213-L216](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L213-L216))
- `get_normalization_factors_delayed` overwrites its first fit with two more `least_squares` calls (the last uses method `lm`, `max_nfev=2`), so `method` and `bounds` do not affect the result. ([L526-L542](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L526-L542))
- `normalize_vsn` warns about missing values on every run, whatever the proportion. ([L60-L65](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_normalisation.R#L60-L65))
- The defaults in the `normalize_from_peptide_list` docstring differ from its signature. ([L247-L282](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L247-L282))
- The R `normalization_method` row in Parameter_Overview lists the default as `median_scaling`, which is not among its allowed values `vsn;cyclic_loess`. ([L155](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L155-L155))

# Not run

- `docs/Manual_PrePAIReD.pdf` was not read. Any references or assumptions it documents for the normalisation methods were not checked.
- Nothing was executed (per the skill), so the defects come from reading the source only.
- The Claude Code harness version could not be determined because running `claude --version` needed approval.
