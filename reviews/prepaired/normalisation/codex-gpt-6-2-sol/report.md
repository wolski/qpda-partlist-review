---
title: "prepaired — Normalisation: AI-assisted part review"
author: "none (AI-assisted, codex-cli 0.174.0 / GPT-6)"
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
  harness: codex-cli 0.174.0
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: NRM-STD-DOC
      verdict: "✗"
      reason: "Method references and statistical assumptions are incomplete. See 1."
    - criterion: NRM-UNB-LABELS
      verdict: "✓"
      reason: "The normalisation routines compute adjustments without experimental group labels. See 2."
    - criterion: NRM-PRV-RAW
      verdict: "✓"
      reason: "The documented workflow retains pre-normalisation and normalised tables in separate step folders. See 3."
    - criterion: NRM-STD-TEST
      verdict: "✗"
      reason: "The example demonstrates normalisation and plots its effect without checking results against known values. See 4."
  features:
    - label: "choice among several normalisation methods"
      status: "found"
      implementation: "normalization_method in the Python and R modules"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L654-L724"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/example/Example_normalisation.ipynb#L233-L242"
    - label: "median or mean centring"
      status: "found"
      implementation: "normalization_method: median, mean or median_scaling (including on_peptide_list)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L339-L382"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L339-L356"
    - label: "quantile normalisation"
      status: "found"
      implementation: "normalization_method: quantile or quantile_ranked"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L49-L99"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/example/Example_normalisation.ipynb#L233-L242"
    - label: "variance-stabilising normalisation"
      status: "found"
      implementation: "normalization_method: vsn"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_normalisation.R#L71-L88"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_normalisation.R#L43-L48"
    - label: "robust scaling (e.g. z-score with robust estimators)"
      status: "found"
      implementation: "normalization_method: median_scaling (median-based location adjustment)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L223-L245"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L102-L136"
  new_features:
    - label: "cyclic LOESS normalisation"
      implementation: "normalization_method: cyclic_loess"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_normalisation.R#L176-L188"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_normalisation.R#L99-L117"
    - label: "delayed normalisation for fractionated data"
      implementation: "normalization_method: delayed or normalize_delayed()"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L545-L576"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L496-L519"
  defects:
    - summary: "The centring return descriptions specify zero column medians or means, but each function adds back the corresponding overall centre."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L339-L382"
    - summary: "Peptide-list scaling can index a peptide subset with all input precursor IDs when overlap filtering is disabled, and its outlier-trimmed return uses the misspelled attribute coluns."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L294-L336"
    - summary: "Delayed normalisation overwrites the solver results obtained with the documented algorithm and bounds before returning coefficients from a hard-coded LM call."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L496-L542"
    - summary: "The cyclic LOESS wrapper docstring lists a NULL span default, while the wrapper supplies 0.7 if the parameter is omitted."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_normalisation.R#L99-L114"
  not_run:
    - "Pipeline, scripts, notebook and tests were not executed under the source-only review. Runtime results and output files were not independently verified."
    - "The bundled PDF manual was not inspected with the skill's permitted read-only commands. Documentation coverage was assessed from repository text, configuration, the example notebook and source comments."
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

qpda-review, from local plugin.

# Method

- Components cloned: PrePAIReD at `5269d1639d8ce5c39d3073b47224da1f4b5d1df4`.
- Commands run, verbatim, with their exit status

    - `cat .agents/skills/qpda-review/SKILL.md; ls -a` (exit 0)
    - `git init -q src/PrePAIReD` (exit 0)
    - `cat input/scope.json` (exit 0)
    - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
    - `rg -n -i 'normalisation' .agents/skills/qpda-review/references/partlist.md` (exit 0)
    - `git -C src/PrePAIReD fetch -q --depth 1 https://github.com/Ralser-lab/PrePAIReD 5269d1639d8ce5c39d3073b47224da1f4b5d1df4` (exit 0)
    - `sed -n '56,84p' .agents/skills/qpda-review/references/partlist.md` (exit 0)
    - `ls -a input` (exit 0)
    - `head -30 harness.log` (exit 0)
    - `git -C src/PrePAIReD checkout -q --detach FETCH_HEAD` (exit 0)
    - `rg -n -A 7 'G1\.0|G1\.3|G5\.4|G5\.5' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
    - `rg --files src/PrePAIReD` (exit 0)
    - `rg -n -i 'normali[sz]|quantile|\bvsn\b|\bmad\b|scale\(' src/PrePAIReD -g '*.R' -g '*.md' -g '*.Rmd' -g '*.Rd' -g '*.py'` (exit 0)
    - `git -C src/PrePAIReD rev-parse HEAD` (exit 0)
    - `rg -n '^def |group|reference|doi|seed|to_csv|assert' src/PrePAIReD/modules_python/module_normalisation.py` (exit 0)
    - `rg -n -i 'normalisation|normalization|publishDir' src/PrePAIReD/nextflow.nf` (exit 0)
    - `rg --files --hidden -g '!.git' src/PrePAIReD` (exit 0)
    - `rg -n -i 'normalisation|normalization' src/PrePAIReD/Initialization/dict_parameters.json src/PrePAIReD/README.md src/PrePAIReD/example/README.md src/PrePAIReD/REPRODUCIBILITY.md` (exit 0)
    - `grep -n '^' src/PrePAIReD/modules_python/module_normalisation.py` (exit 0)
    - `rg -n 'save_module|def .*output|preprocessed|processed_data' src/PrePAIReD/modules_python/module_helper.py` (exit 0)
    - `rg -n -i 'assert|reference|bolstad|huber|delayed|cyclic_loess' src/PrePAIReD/example/Example_normalisation.ipynb --max-columns 220` (exit 1)
    - `grep -n '^' src/PrePAIReD/modules_R/module_normalisation.R` (exit 0)
    - `grep -n '^' src/PrePAIReD/example/README.md` (exit 0)
    - `rg -n -i 'output|manual|test|intermediate' src/PrePAIReD/README.md --max-count 35` (exit 0)
    - `rg -n '"source"|normalize_|median_centering|mean_centering|Normalisation' src/PrePAIReD/example/Example_normalisation.ipynb --max-columns 120 --max-count 65` (exit 0)
    - `nl -ba src/PrePAIReD/modules_python/module_normalisation.py | sed -n '496,662p'` (exit 0)
    - `nl -ba src/PrePAIReD/modules_python/module_normalisation.py | sed -n '172,391p'` (exit 0)
    - `nl -ba src/PrePAIReD/nextflow.nf | sed -n '650,706p'` (exit 0)
    - `nl -ba src/PrePAIReD/modules_python/module_helper.py | sed -n '1464,1524p'` (exit 0)
    - `rg -n -o '"normalization_method".{0,230}|"delayed".{0,260}|"median_scaling".{0,430}|"quantile_ranked".{0,130}' src/PrePAIReD/Initialization/dict_parameters.json` (exit 0)
    - `nl -ba src/PrePAIReD/README.md | sed -n '648,704p'` (exit 0)
    - `nl -ba src/PrePAIReD/example/Example_normalisation.ipynb | sed -n '215,310p'` (exit 0)
    - `nl -ba src/PrePAIReD/example/Example_normalisation.ipynb | sed -n '120,190p'` (exit 0)
    - `rg -n -i 'assert|testthat|expect_equal|allclose|pytest|unittest|bolstad|huber' src/PrePAIReD -g '!*.log' -g '!*.pdf' --max-columns 180` (exit 0)
    - `rg -n 'publish_current_step|PREV|data_in|seed_data' src/PrePAIReD/nextflow.nf` (exit 0)
    - `git -C src/PrePAIReD status --short` (exit 0)
    - `codex --version` (exit 0)
    - `nl -ba src/PrePAIReD/modules_python/module_normalisation.py | sed -n '654,760p'` (exit 0)
    - `rg -n -o '.{0,65}"cyclic_loess".{0,210}' src/PrePAIReD/Initialization/dict_parameters.json` (exit 0)
    - `rg -n 'current_data=|script.*module_|current_data.*data_' src/PrePAIReD/nextflow.nf` (exit 0)
    - `nl -ba src/PrePAIReD/modules_python/module_normalisation.py | sed -n '23,99p'` (exit 0)
    - `rg -n '"source"|plot_|assert' src/PrePAIReD/example/Example_normalisation.ipynb --max-columns 145` (exit 0)
    - `nl -ba src/PrePAIReD/nextflow.nf | sed -n '1256,1303p'` (exit 0)
    - `nl -ba src/PrePAIReD/example/Example_normalisation.ipynb | sed -n '330,391p'` (exit 0)
    - `rg -n 'module_.*(lower|tr)|Language|current_data.*--|--data.*current_data' src/PrePAIReD/nextflow.nf` (exit 0)
    - `rg -n -i 'normalize|normalise|normalization|normalisation' src/PrePAIReD/modules_R/README.md src/PrePAIReD/modules_python/README.md src/PrePAIReD/Initialization/README.md` (exit 1)

- Nothing of the tool was installed or executed. The example and available test-related material were read only. All evidence is source-traced.
- No files in the cloned repository were modified after checkout.

# Headline

PrePAIReD offers location alignment by mean or median, quantile normalisation, variance-stabilising normalisation, cyclic LOESS and preliminary delayed normalisation. The normalisation calculations use no experimental group labels, and the workflow retains pre-normalisation tables alongside the normalised outputs. Method references and assumptions are incomplete, and the example provides no known-result assertions.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| NRM-STD-DOC | ✗ | Method references and statistical assumptions are incomplete. See 1. |
| NRM-UNB-LABELS | ✓ | The normalisation routines compute adjustments without experimental group labels. See 2. |
| NRM-PRV-RAW | ✓ | The documented workflow retains pre-normalisation and normalised tables in separate step folders. See 3. |
| NRM-STD-TEST | ✗ | The example demonstrates normalisation and plots its effect without checking results against known values. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| choice among several normalisation methods | found | [`normalization_method in the Python and R modules`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L654-L724), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/example/Example_normalisation.ipynb#L233-L242), [R method dispatch](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_normalisation.R#L203-L222) |
| median or mean centring | found | [`normalization_method: median, mean or median_scaling (including on_peptide_list)`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L339-L382), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L339-L356), [Median scaling dispatch and peptide-list option](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L661-L719), [Mean centring documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L362-L379) |
| quantile normalisation | found | [`normalization_method: quantile or quantile_ranked`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L49-L99), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/example/Example_normalisation.ipynb#L233-L242), [Python dispatch](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L654-L660) |
| variance-stabilising normalisation | found | [`normalization_method: vsn`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_normalisation.R#L71-L88), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_normalisation.R#L43-L48) |
| robust scaling (e.g. z-score with robust estimators) | found | [`normalization_method: median_scaling (median-based location adjustment)`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L223-L245), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L102-L136), [Application of median offsets](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L172-L176) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| cyclic LOESS normalisation | [`normalization_method: cyclic_loess`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_normalisation.R#L176-L188), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_normalisation.R#L99-L117) |
| delayed normalisation for fractionated data | [`normalization_method: delayed or normalize_delayed()`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L545-L576), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L496-L519) |

# Details

## 1. NRM-STD-DOC: Method references and assumptions

The delayed normalisation helper names Cox et al. and gives a DOI. The VSN and cyclic LOESS comments describe input scale, and the wrappers flag missingness. The quantile and centring docstrings describe operations and arguments. The reviewed descriptions for these main methods omit primary literature references and leave statistical assumptions unstated, such as when aligning sample locations or distributions preserves biological shifts.

- [Delayed normalisation reference](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L496-L519)
- [Quantile method descriptions](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L23-L87)
- [Centring descriptions](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L339-L382)
- [VSN input and missingness](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_normalisation.R#L43-L65)
- [Cyclic LOESS input and parameters](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_normalisation.R#L99-L117)

## 2. NRM-UNB-LABELS: Use of experimental group labels

The Python runner loads and checks metadata. Its normalisation calls pass the intensity matrix or array, method settings and, for peptide-list scaling, precursor-to-peptide identifiers and selected sequences. The calculations use sample columns or array dimensions. The MAD option filters samples by their normalisation factors. The R runner passes the numeric data table and method parameters, and the wrappers pass transformed matrices to limma. Experimental condition and contrast labels do not enter the fitting calls.

- [Python metadata checks and dispatch](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L636-L724)
- [Median factors and outlier filtering](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L178-L245)
- [Delayed normalisation input and factors](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L545-L576)
- [R dispatch and input](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_normalisation.R#L194-L265)
- [R VSN call](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_normalisation.R#L71-L88)
- [R cyclic LOESS call](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_normalisation.R#L176-L188)

## 3. NRM-PRV-RAW: Retention of pre-normalisation values

The documented workflow keeps step outputs in separate folders. Nextflow publishes each numbered intensity table and then uses that table as input for the following step. The example directly loads separate before and after tables. This meets the criterion at workflow level. The standalone Python and R modules write the transformed data and masks, with factors available for median scaling, and rely on the caller's existing input file for pre-normalisation values.

- [Documented per-step outputs](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L656-L687)
- [Table and factor publication](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L678-L697)
- [Promotion of step output to next input](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1261-L1294)
- [Example before and after tables](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/example/Example_normalisation.ipynb#L302-L306)
- [Python output](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L745-L754)
- [R output](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_normalisation.R#L267-L275)

## 4. NRM-STD-TEST: Correctness checks

The repository describes the notebook as an example using a small test dataset. It runs median scaling and plots before and after intensities. The reviewed tree yielded no normalisation assertions against fixed expected output or a reference implementation. The quantile transform accepts a seed and forwards it to the transformer. This is a runtime setting, so it supplies no evidence of seeded correctness tests.

- [Example description](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/example/README.md#L1)
- [Median scaling demonstration](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/example/Example_normalisation.ipynb#L157-L172)
- [Before and after plot](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/example/Example_normalisation.ipynb#L374-L388)
- [Quantile transformer seed](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L24-L54)
- [Preliminary delayed normalisation warning](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L496-L527)

# Defects noticed

- The centring return descriptions specify zero column medians or means, but each function adds back the corresponding overall centre. [Source](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L339-L382)
- Peptide-list scaling can index a peptide subset with all input precursor IDs when overlap filtering is disabled, and its outlier-trimmed return uses the misspelled attribute coluns. [Source](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L294-L336) [Documented peptide subset and options](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L247-L278)
- Delayed normalisation overwrites the solver results obtained with the documented algorithm and bounds before returning coefficients from a hard-coded LM call. [Source](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_normalisation.py#L496-L542)
- The cyclic LOESS wrapper docstring lists a NULL span default, while the wrapper supplies 0.7 if the parameter is omitted. [Source](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_normalisation.R#L99-L114) [Wrapper default and call](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_normalisation.R#L164-L181)

# Not run

- Pipeline, scripts, notebook and tests were not executed under the source-only review. Runtime results and output files were not independently verified.
- The bundled PDF manual was not inspected with the skill's permitted read-only commands. Documentation coverage was assessed from repository text, configuration, the example notebook and source comments.
