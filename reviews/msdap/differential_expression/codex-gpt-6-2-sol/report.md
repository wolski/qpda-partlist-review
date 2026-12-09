---
title: "msdap — Differential expression: AI-assisted part review"
author: "Codex (AI-assisted, Codex version unreported / GPT-6)"
date: 2026-12-08
qpda:
  schema: 1
  kind: review
  tool: msdap
  part: differential_expression
  components:
    - name: msdap
      repository: https://github.com/ftwkoopmans/msdap
      version: 8af39053b3b0df82601ee63d75eda275b7cedf6a
      commit: 8af39053b3b0df82601ee63d75eda275b7cedf6a
  harness: "Codex (version unreported)"
  model: "GPT-6"
  skill: qpda-review
  verdicts:
    - criterion: DEA-STD-SPEC
      verdict: "✗"
      reason: "The dataset retains the contrast design, but the main interface does not expose general formulas or return the fitted specification for each result. See 1."
    - criterion: DEA-STD-OUTPUT
      verdict: "✗"
      reason: "The results include log2 fold changes and several methods supply standard errors, but per-feature fitted observation counts are missing. See 2."
    - criterion: DEA-UNB-MULTIPLE
      verdict: "✗"
      reason: "The built-ins provide adjusted p-values, but the influence of imputation allowed through custom normalization is undocumented. See 3."
    - criterion: DEA-PRV-INPUT
      verdict: "✗"
      reason: "Result rows identify the protein, method and contrast, but omit the inputs actually used by each fitted model. See 4."
    - criterion: DEA-STD-TEST
      verdict: "✗"
      reason: "The tests compare implementations and repeated runs, with no exact or simulated parameter-recovery assertions found. See 5."
    - criterion: DEA-UNC-REPORT
      verdict: "✗"
      reason: "Several methods return moderated standard errors, but the review found no calibration evidence or complete uncertainty reporting. See 6."
  features:
    - label: "differential-expression testing"
      status: "found"
      implementation: "dea(); analysis_quickstart() via dea_algorithm"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L248-L271"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/dea.Rd#L17-L30"
    - label: "moderated t-test (limma or equivalent)"
      status: "found"
      implementation: "dea(dea_algorithm = \"ebayes\", \"deqms\" or \"limpa\"); limma_wrapper()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L141-L156"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/dea_algorithms.Rd#L12-L19"
    - label: "linear or mixed-effects models"
      status: "found"
      implementation: "dea(dea_algorithm = \"ebayes\", \"deqms\", \"msqrob\", \"msqrobsum\" or \"limpa\"); limma_wrapper()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L413-L452"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/custom_limma.Rmd#L145-L160"
    - label: "peptide-level models"
      status: "found"
      implementation: "dea(dea_algorithm = \"msqrob\" or \"msempire\")"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L255-L267"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/dea_algorithms.Rd#L21-L25"
    - label: "Bayesian models"
      status: "not found"
  new_features:
    - label: "Dropout probability modeling for differential expression"
      implementation: "dea(dea_algorithm = \"limpa\"); de_limpa()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L279-L288"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/dea_algorithms.Rd#L27-L27"
  defects:
    - summary: "The limpa help specifies protein-level input and lmFit, while the workflow passes peptide intensities to dpcQuant and fits with dpcDE."
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L279-L285"
    - summary: "The dea() help lists a tibble as the return value, while the implementation returns the dataset with the tibble in de_proteins."
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L335-L340"
    - summary: "The reproducibility test calls two legacy helpers absent from the checkout and uses obsolete argument signatures."
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_dea_reproducibility.R#L6-L11"
  not_run:
    - "MS-DAP and its dependencies were not installed. Tests and examples were read without execution, so numerical results, uncertainty calibration, runtime behavior and the effects of the observed discrepancies were not verified."
    - "Dependency internals were outside the pinned checkout, including the adjustment procedure behind MS-EmpiRe’s returned p.adj."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: msdap
> Part: differential_expression
> Components, each to be cloned at the given version:
> - msdap: https://github.com/ftwkoopmans/msdap at 8af39053b3b0df82601ee63d75eda275b7cedf6a
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin.

# Method

- Components cloned: msdap at `8af39053b3b0df82601ee63d75eda275b7cedf6a`.
- Commands run, with exit status:

  - `cat .agents/skills/qpda-review/SKILL.md; ls -a` (exit 0)
  - `git init -q src/msdap` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -A 85 'id: differential_expression' .agents/skills/qpda-review/references/partlist.yaml` (exit 0)
  - `git -C src/msdap fetch -q --depth 1 https://github.com/ftwkoopmans/msdap 8af39053b3b0df82601ee63d75eda275b7cedf6a` (exit 0)
  - `rg -n -A 5 'RE1\.[04]|RE4\.[2345]|RE7\.[01]' .agents/skills/qpda-review/references/standards/regression.md` (exit 0)
  - `rg -n -A 4 'G5\.6' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `head -25 harness.log` (exit 0)
  - `git -C src/msdap checkout -q --detach FETCH_HEAD` (exit 0)
  - `git -C src/msdap rev-parse HEAD` (exit 0)
  - `rg --files src/msdap -g '*.R' -g '*.Rmd' -g '*.Rd' -g 'README*'` (exit 0)
  - `rg -in 'bayesian|moderated|benjamini|empirical bayes|imput' src/msdap/R src/msdap/vignettes src/msdap/README.md` (exit 2)
  - `nl -ba src/msdap/R/dea.R` (exit 0)
  - `nl -ba src/msdap/doc/differential_expression_analysis.Rmd` (exit 0)
  - `nl -ba src/msdap/R/stats_differential_abundance.R` (exit 0)
  - `rg -n -i 'imput|confidence|standard.error|bayesian|p.adjust|formula|ground.truth|expect_' src/msdap/doc src/msdap/tests/testthat src/msdap/R/export_data_tables.R src/msdap/R/quickstart.R` (exit 0)
  - `rg -n '^(de_|dea|setup_contrasts|add_contrast|export_statistical)|p.adjust|topTable|standarderror|df.total|model_formula|model_matrix =|dataset\$de_proteins|return\(dataset\)|intensity_column' src/msdap/R/stats_differential_abundance.R src/msdap/R/dea.R src/msdap/R/sample_metadata.R src/msdap/R/export_data_tables.R` (exit 0)
  - `rg -in 'bayesian|imput|benchmark|fdr|standarderror|q.value|output|limpa' src/msdap/doc/differential_expression_analysis.Rmd src/msdap/doc/custom_norm_dea.Rmd src/msdap/README.md src/msdap/man/dea.Rd src/msdap/R/quickstart.R` (exit 0)
  - `nl -ba src/msdap/tests/testthat/test_dea_reproducibility.R` (exit 0)
  - `sed -n '130,470{=;p;}' src/msdap/R/stats_differential_abundance.R` (exit 0)
  - `rg -n -i 'imput|bayesian|p\.adj|fdr|return|model.matrix|write' src/msdap/man/de*.Rd src/msdap/R/dea.R src/msdap/R/export_data_tables.R src/msdap/R/sample_metadata.R` (exit 0)
  - `rg -n 'de_interface_ebayes|eset_from_peptides_to_proteins|^Version:' src/msdap/R src/msdap/NAMESPACE src/msdap/DESCRIPTION` (exit 0)
  - `rg -n 'contrast|signif|filter|select|arrange' src/msdap/R/dea.R -g '*.R'` (exit 0)
  - `rg -n 'imput|custom|intensity_norm' src/msdap/R/filter_peptides.R src/msdap/doc/custom_norm_dea.Rmd` (exit 0)
  - `rg -n 'p.adjust|qvalue|simulate|rnorm|spike' src/msdap/R/msqrobsum__bugfix.R src/msdap/tests src/msdap/doc/differential_expression_analysis.Rmd -g '*.R' -g '*.Rmd'` (exit 0)
  - `rg -n '.' src/msdap/man/de_limpa.Rd src/msdap/man/dea_algorithms.Rd src/msdap/man/limma_wrapper.Rd` (exit 0)
  - `rg -n 'model.matrix|sample_table|regression_coefficient_name|colname_additional_variables' src/msdap/R/sample_metadata.R` (exit 0)
  - `rg -n -A 24 '# store the number|# add a column with significance flag' src/msdap/R/dea.R` (exit 0)
  - `rg -n -A 36 'export_statistical_results = ' src/msdap/R/export_data_tables.R` (exit 0)
  - `rg -n -A 18 'import.*dataset|same dimensions' src/msdap/tests/testthat/test_pipeline-vs-msqrob.R src/msdap/tests/testthat/test_pipeline-vs-msempire.R` (exit 0)
  - `rg -n -A 18 'allow normalization functions to impute' src/msdap/R/filter_peptides.R` (exit 0)
  - `rg -n -A 34 'regression formula to test' src/msdap/doc/custom_limma.Rmd` (exit 0)
  - `rg -n 'de_interface_ebayes|eset_from_peptides_to_proteins' src/msdap` (exit 0)
  - `rg -n -i 'bayesian|brms|rstan|mcmc' src/msdap/R src/msdap/man src/msdap/doc src/msdap/README.md` (exit 1)
  - `rg -n -A 16 -B 3 'qvalue = p.adjust' src/msdap/R/msqrobsum__bugfix.R` (exit 0)
  - `rg -n -A 26 '^subset_protein_eset_for_dea = ' src/msdap/R/stats_differential_abundance.R` (exit 0)
  - `rg -n -A 31 '^dea_results_to_wide = ' src/msdap/R/dea.R` (exit 0)
  - `rg -n -A 12 '^# apply limma' src/msdap/doc/differential_expression_analysis.Rmd` (exit 0)
  - `rg -n -A 14 '^analysis_quickstart' src/msdap/R/quickstart.R` (exit 0)
  - `git -C src/msdap status --short` (exit 0)

- Nothing of the tool was installed or executed. Tests were read. All evidence is source-traced.
- No files in the cloned repository were modified after checkout.

# Headline

MS-DAP runs multiple protein- and peptide-level differential expression methods per contrast and reports log2 fold changes with adjusted p-values. All six criteria have gaps, including method-specific input and model traceability, treatment of imputed inputs, and documentation or tests of uncertainty calibration.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| DEA-STD-SPEC | ✗ | The dataset retains the contrast design, but the main interface does not expose general formulas or return the fitted specification for each result. See 1. |
| DEA-STD-OUTPUT | ✗ | The results include log2 fold changes and several methods supply standard errors, but per-feature fitted observation counts are missing. See 2. |
| DEA-UNB-MULTIPLE | ✗ | The built-ins provide adjusted p-values, but the influence of imputation allowed through custom normalization is undocumented. See 3. |
| DEA-PRV-INPUT | ✗ | Result rows identify the protein, method and contrast, but omit the inputs actually used by each fitted model. See 4. |
| DEA-STD-TEST | ✗ | The tests compare implementations and repeated runs, with no exact or simulated parameter-recovery assertions found. See 5. |
| DEA-UNC-REPORT | ✗ | Several methods return moderated standard errors, but the review found no calibration evidence or complete uncertainty reporting. See 6. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| differential-expression testing | found | [dea(); analysis_quickstart() via dea_algorithm](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L248-L271), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/dea.Rd#L17-L30) |
| moderated t-test (limma or equivalent) | found | [dea(dea_algorithm = "ebayes", "deqms" or "limpa"); limma_wrapper()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L141-L156), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/dea_algorithms.Rd#L12-L19) |
| linear or mixed-effects models | found | [dea(dea_algorithm = "ebayes", "deqms", "msqrob", "msqrobsum" or "limpa"); limma_wrapper()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L413-L452), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/custom_limma.Rmd#L145-L160) |
| peptide-level models | found | [dea(dea_algorithm = "msqrob" or "msempire")](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L255-L267), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/dea_algorithms.Rd#L21-L25) |
| Bayesian models | not found |  |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| Dropout probability modeling for differential expression | [dea(dea_algorithm = "limpa"); de_limpa()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L279-L288) |

# Details

## 1. DEA-STD-SPEC: Model specification and assumptions

The main workflow derives a design matrix from condition and selected sample metadata. The dataset retains this contrast definition, and the separate limma wrapper accepts formula-derived matrices and can return a fit. The main `dea()` interface constructs models internally. For MSqRob it logs the ordered candidate formulas but does not retain which one was fitted to each protein. The documentation describes selected inputs and method choices, with gaps in model assumptions and the consequences of violating them.

- [Stored contrast and design](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L788-L798)
- [Formula-derived design in the limma vignette](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/custom_limma.Rmd#L145-L160)
- [Optional limma fit return](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/limma_wrapper.Rd#L24-L36)
- [MSqRob formula construction and fallback](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L413-L469)

## 2. DEA-STD-OUTPUT: Coefficients, uncertainty and observation counts

The long table carries the contrast coefficient as `foldchange.log2`. Limma and DEqMS report standard errors, as does MSqRob. The MS-EmpiRe adapter leaves the standard error missing. The count added by `dea()` is the number of distinct peptides available before method-specific fitting. It does not give the number of observations submitted to each model. The wide export keeps fold changes, optional standardized effect sizes and p/q-values but drops standard errors.

- [Limma and DEqMS result columns](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L141-L156)
- [DEqMS standard error](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L233-L248)
- [MS-EmpiRe result columns](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L351-L376)
- [Peptide count added by dea()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L319-L340)
- [Spreadsheet column selection](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L499-L515)

## 3. DEA-UNB-MULTIPLE: Multiple testing and imputed inputs

The vignette describes the FDR cutoff. Limma and DEqMS adjust p-values within the individual method call for a contrast. MSqRob applies the default BH adjustment by contrast, and MS-EmpiRe passes through the dependency’s adjusted p-values. The workflow applies a q-value cutoff and optionally a separate fold-change cutoff. Custom normalization can supply imputed values upstream. DEA selects finite values for the contrast, with no documented adjustment or sensitivity analysis for the effect of those imputed values on test statistics. Limpa has a separate missing-data model, operating on a matrix with NAs.

- [FDR documentation and example](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/differential_expression_analysis.Rmd#L77-L88)
- [Limma FDR adjustment](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L141-L155)
- [DEqMS FDR adjustment](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L224-L244)
- [MSqRob adjustment default](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/msqrobsum__bugfix.R#L20-L37)
- [MSqRob per-contrast adjustment](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/msqrobsum__bugfix.R#L121-L125)
- [MS-EmpiRe adjusted p-values](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L343-L355)
- [Normalization merge supports imputation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L808-L825)
- [Contrast-specific input selection](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L186-L220)
- [Limpa missing-data path](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L279-L288)

## 4. DEA-PRV-INPUT: Result-to-input traceability

Result rows carry protein, algorithm and contrast identifiers, and the returned dataset retains the contrast sample table and design matrix. A caller can save contrast-level peptide and protein ExpressionSets before the method calls. Those snapshots capture inputs at dispatch. The individual adapters can subset their input further, and MSqRob can fall back to reduced models. The result rows give no record of exact method-specific observations retained or which fallback model was fitted.

- [Contrast metadata](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L788-L798)
- [ExpressionSet creation and optional saving](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L210-L238)
- [Method dispatch](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L248-L271)
- [Method-specific subsetting](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L127-L144)
- [MSqRob model fallback](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L413-L452)
- [Result assembly](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L319-L340)

## 5. DEA-STD-TEST: Known-parameter recovery

The MS-EmpiRe and MSqRob tests compare returned protein IDs, fold changes and p-values with reference implementations. The reproducibility test is written to compare repeated runs. The spike-in vignette compares foreground and background calls. These checks do not assert recovery of known coefficients or test exact predictor or predictor-response relationships.

- [MS-EmpiRe comparison assertions](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msempire.R#L83-L86)
- [MSqRob comparison assertions](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msqrob.R#L114-L117)
- [Repeat-run assertions](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_dea_reproducibility.R#L17-L28)
- [Spike-in vignette](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/differential_expression_analysis.Rmd#L77-L103)

## 6. DEA-UNC-REPORT: Uncertainty reporting and calibration

Limma and DEqMS compute standard errors using moderated variance estimates and coefficient scale factors. MSqRob uses posterior degrees of freedom for its p-values and drops them from the contrast table. The limma-style adapters request confidence intervals and omit them from the returned columns. MS-EmpiRe does not supply a coefficient standard error. The tests inspected cover repeatability and agreement on fold changes and p-values, with no assertions about interval coverage or standard-error calibration.

- [Limma uncertainty computation and returned fields](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L141-L156)
- [DEqMS uncertainty computation and returned fields](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L224-L245)
- [MSqRob posterior degrees of freedom](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/msqrobsum__bugfix.R#L121-L125)
- [MSqRob returned fields](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L458-L469)
- [MS-EmpiRe uncertainty fields](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L351-L376)
- [Reference comparison assertions](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msqrob.R#L114-L117)

# Defects noticed

- The limpa help specifies protein-level input and lmFit, while the workflow passes peptide intensities to dpcQuant and fits with dpcDE. [Help](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/de_limpa.Rd#L17-L23), [implementation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L279-L285).
- The dea() help lists a tibble as the return value, while the implementation returns the dataset with the tibble in de_proteins. [Help](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/dea.Rd#L27-L30), [implementation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L335-L340).
- The reproducibility test calls two legacy helpers absent from the checkout and uses obsolete argument signatures. [Test](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_dea_reproducibility.R#L6-L11), [current MSqRob signature](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L389-L399), [current MS-EmpiRe signature](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L315-L329).

# Not run

- MS-DAP and its dependencies were not installed. Tests and examples were read without execution, so numerical results, uncertainty calibration, runtime behavior and the effects of the observed discrepancies were not verified.
- Dependency internals were outside the pinned checkout, including the adjustment procedure behind MS-EmpiRe’s returned p.adj.
