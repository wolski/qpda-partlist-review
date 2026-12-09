---
title: "proteinbatcher — Missing values: AI-assisted part review"
author: "Accountable reviewer unspecified (AI-assisted, Codex CLI, version unspecified / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: proteinbatcher
  part: missing_values
  components:
    - name: ProteinBatcher
      repository: https://github.com/bioc/ProteinBatcher
      version: ffbf19397bf870f036fd6920889c236a320c6e35
      commit: ffbf19397bf870f036fd6920889c236a320c6e35
  harness: "Codex CLI (version unspecified)"
  model: "GPT-6"
  skill: qpda-review
  verdicts:
    - criterion: "MIS-STD-CHECKS"
      verdict: "✗"
      reason: "The code checks for NA and uses an SD fallback, but does not screen assay infinities or guard against an empty LDV reference. See 1."
    - criterion: "MIS-STD-OPTIONS"
      verdict: "✗"
      reason: "Users can configure imputation, but cannot choose to error on missing intensities or skip them with a warning. See 2."
    - criterion: "MIS-UNB-LABELS"
      verdict: "✓"
      reason: "Condition labels drive imputation, and the contrast procedure uses the resulting flags to exclude LDV/LDV proteins from BH adjustment. See 3."
    - criterion: "MIS-PRV-MARK"
      verdict: "✓"
      reason: "The returned object records the imputation method for each assay cell and provides a protein-level imputation flag. See 4."
    - criterion: "MIS-STD-TEST"
      verdict: "✗"
      reason: "Tests exercise all-missing protein-by-condition groups and helper behavior, but do not assert the expected mean or LDV values in the output matrix. See 5."
  features:
    - label: "matrix imputation"
      status: "found"
      implementation: "impute_se(); run_proteomics_pipeline()"
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L249-L267"
      documentation: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/impute_se.Rd#L34-L47"
    - label: "left-censored imputation (e.g. down-shifted normal, minimum)"
      status: "found"
      implementation: "impute_se(); run_proteomics_pipeline()"
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L62-L102"
      documentation: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/impute_se.Rd#L34-L47"
    - label: "kNN or random-forest imputation"
      status: "not found"
    - label: "missingness-mechanism-specific imputation, chosen per value or per protein"
      status: "found"
      implementation: "impute_se(); run_proteomics_pipeline()"
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L38-L56"
      documentation: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L339-L343"
    - label: "hierarchical or within-batch imputation"
      status: "not found"
    - label: "model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout)"
      status: "not found"
  new_features:
    - label: "within-condition mean imputation"
      implementation: "impute_se(); run_proteomics_pipeline()"
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L38-L56"
      documentation: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/impute_se.Rd#L34-L47"
  defects:
    - summary: "The standalone help and signature use per_condition, but the validator accepts per-condition. The standalone default vector also differs from the validator’s choices."
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L4-L17"
    - summary: "The standalone help describes lower_bound as a minimum for imputed values, but only the LDV step applies it."
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L89-L102"
    - summary: "The test named as a seeded reproducibility check sets the seed once and never compares the two imputed matrices."
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-impute_se.R#L26-L61"
  not_run:
    - "Runtime behavior, package tests, examples, and generated outputs were not checked because the skill requires source-only inspection."
    - "The harness version and the name of the accountable reviewer were unavailable in the supplied review metadata."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteinbatcher
> Part: missing_values
> Components, each to be cloned at the given version:
> - ProteinBatcher: https://github.com/bioc/ProteinBatcher at ffbf19397bf870f036fd6920889c236a320c6e35
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin.

# Method

- Components cloned: ProteinBatcher at `ffbf19397bf870f036fd6920889c236a320c6e35`.
- Commands run, verbatim, with their exit status
  - `cat .agents/skills/qpda-review/SKILL.md; ls -a` (0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (0)
  - `rg -n -i 'missing.values|^#' .agents/skills/qpda-review/references/partlist.md` (0)
  - `git init -q src/ProteinBatcher` (0)
  - `git -C src/ProteinBatcher fetch -q --depth 1 https://github.com/bioc/ProteinBatcher ffbf19397bf870f036fd6920889c236a320c6e35` (0)
  - `sed -n '83,112p' .agents/skills/qpda-review/references/partlist.md` (0)
  - `rg -n 'G2\.14' .agents/skills/qpda-review/references/standards/general.md` (0)
  - `head -30 harness.log` (0)
  - `git -C src/ProteinBatcher checkout -q --detach FETCH_HEAD` (0)
  - `git -C src/ProteinBatcher rev-parse HEAD` (0)
  - `rg --files src/ProteinBatcher` (0)
  - `sed -n '366,400p' .agents/skills/qpda-review/references/standards/general.md` (0)
  - `rg -n -A 8 'G5\.4|G5\.8' .agents/skills/qpda-review/references/standards/general.md` (0)
  - `rg -ni 'imput|missing|is\.na|na\.rm|is\.finite|dropout' src/ProteinBatcher/R src/ProteinBatcher/man src/ProteinBatcher/vignettes src/ProteinBatcher/tests src/ProteinBatcher/README.md` (0)
  - `nl -ba src/ProteinBatcher/man/impute_se.Rd` (0)
  - `nl -ba src/ProteinBatcher/R/Step1_Filter_Imputation.R` (0)
  - `nl -ba src/ProteinBatcher/R/Wrapper_Imputation_helpers.R` (0)
  - `nl -ba src/ProteinBatcher/tests/testthat/test-impute_se.R` (0)
  - `rg -n -C 5 'adjust|cond_imp_map|lmFit|\bldv\b' src/ProteinBatcher/R/test_limma_helpers.R src/ProteinBatcher/R/Step2_DE_limma.R` (0)
  - `rg -n -A 70 'Lower-level imputation' src/ProteinBatcher/tests/testthat/test-wrapper_imputation_helpers.R` (0)
  - `rg -n -A 36 '^run_proteomics_pipeline <-' src/ProteinBatcher/R/Step6_Wrapper_Workflow.R` (0)
  - `rg -n -i 'knn|random.forest|hurdle|dropout|MAR\b|MNAR\b|within.batch|hierarch' src/ProteinBatcher/R src/ProteinBatcher/man src/ProteinBatcher/vignettes src/ProteinBatcher/tests src/ProteinBatcher/README.md` (0)
  - `rg -n -A 6 -B 3 'ldv_source|se_imp' src/ProteinBatcher/man/run_proteomics_pipeline.Rd` (0)
  - `rg -n -A 9 -B 5 'hurdle|essentially absent|ldv_source' src/ProteinBatcher/vignettes/Vignette.Rmd` (0)
  - `rg -n -A 9 -B 3 'LDV|ldv|p.adj' src/ProteinBatcher/tests/testthat/test-test_limma_customized.R` (0)
  - `git -C src/ProteinBatcher status --short` (0)
  - `rg -n -A 9 -B 4 'se_imp\s*=' src/ProteinBatcher/R/Step6_Wrapper_Workflow.R` (0)
  - `rg -n -A 18 'se_out <- ProteinBatcher::test_limma_customized' src/ProteinBatcher/tests/testthat/test-test_limma_customized.R` (0)
  - `rg -n -i 'maintainer|authors@r' src/ProteinBatcher/DESCRIPTION` (0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

ProteinBatcher uses the missing fraction for each protein within each condition as a proxy for the missingness mechanism. It fills missing intensities with a within-condition mean below the threshold and low-intensity normal draws otherwise. Its per-cell flags feed a contrast-specific FDR adjustment, while undefined-value handling, choice of missing-data policy and tests against known imputed values fall short of the criteria.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| MIS-STD-CHECKS | ✗ | The code checks for NA and uses an SD fallback, but does not screen assay infinities or guard against an empty LDV reference. See 1. |
| MIS-STD-OPTIONS | ✗ | Users can configure imputation, but cannot choose to error on missing intensities or skip them with a warning. See 2. |
| MIS-UNB-LABELS | ✓ | Condition labels drive imputation, and the contrast procedure uses the resulting flags to exclude LDV/LDV proteins from BH adjustment. See 3. |
| MIS-PRV-MARK | ✓ | The returned object records the imputation method for each assay cell and provides a protein-level imputation flag. See 4. |
| MIS-STD-TEST | ✗ | Tests exercise all-missing protein-by-condition groups and helper behavior, but do not assert the expected mean or LDV values in the output matrix. See 5. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| matrix imputation | found | [`impute_se()`](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L249-L267), [documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/impute_se.Rd#L34-L47), [`run_proteomics_pipeline()`](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L291-L301), [workflow documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/run_proteomics_pipeline.Rd#L45-L53) |
| left-censored imputation (e.g. down-shifted normal, minimum) | found | [`impute_se()`](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L62-L102), [documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/impute_se.Rd#L34-L47), [`run_proteomics_pipeline()`](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L291-L301), [workflow documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/run_proteomics_pipeline.Rd#L45-L53) |
| kNN or random-forest imputation | not found |  |
| missingness-mechanism-specific imputation, chosen per value or per protein | found | [`impute_se()`](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L38-L56), [documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L339-L343), [`run_proteomics_pipeline()`](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L291-L301), [workflow documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/run_proteomics_pipeline.Rd#L45-L53) |
| hierarchical or within-batch imputation | not found |  |
| model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout) | not found |  |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| within-condition mean imputation | [`impute_se()`](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L38-L56), [`run_proteomics_pipeline()`](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L291-L301) |

# Details

## 1. MIS-STD-CHECKS: Missing and undefined values

The imputer checks the assay type, finds missing intensities with `is.na()` (which also detects `NaN`), and explicitly drops missing entries from the mean, minimum and SD calculations. The SD helper guards against non-finite or zero estimates. The input validator accepts numeric assays containing infinities, and the LDV minimum has no check that the reference contains a finite observation. For instance, the per-condition reference can be empty of observations when a whole condition is missing.

- [Input validation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L4-L17)
- [Missingness checks and numerical summaries](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L38-L83)
- [Use of the LDV reference](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L89-L102)

## 2. MIS-STD-OPTIONS: User control over missing intensities

The standalone entry point exposes the mean-to-LDV switch, the source of the LDV reference, the fallback SD and a clipping parameter. The workflow applies a missingness filter and then calls the imputer. Its threshold settings tune those operations. The exclusion message concerns missing condition labels, while neither imputation entry point offers an error or warn-and-ignore policy for missing assay intensities.

- [Standalone arguments and imputation flow](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L249-L267)
- [Workflow filter and imputation calls](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L274-L301)
- [Missing condition labels](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L23-L32)

## 3. MIS-UNB-LABELS: Condition labels and contrast testing

The mean stage computes missingness and fills cells using each protein’s observations from the same condition. The condition-specific LDV option also uses those labels to choose the reference intensity. The limma step aggregates the per-cell flags by condition and uses them in each contrast. A protein flagged LDV in both contrast groups receives an `NA` adjusted p-value, and BH adjustment is computed on the retained proteins. The adjustment is limited to that LDV/LDV case. The fit uses the imputed assay directly and raw p-values are calculated before that exclusion.

- [Condition labels in both imputation stages](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L38-L70)
- [Assay and flags passed to testing](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L157-L168)
- [Aggregation of cell flags](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L35-L45)
- [Contrast-level adjustment](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L110-L124)

## 4. MIS-PRV-MARK: Per-cell provenance

The returned `SummarizedExperiment` carries an assay-aligned `metadata(se)$imputation_map` initialized to `none`, with replacements marked `mean` or `ldv`. The write-back stores the map and derives `rowData(se)$imputed` from it. Samples with missing condition labels are restored unchanged with `none` entries, so in those columns `none` means no imputation was applied and can accompany a still-missing intensity. The workflow returns the annotated object as `se_imp`.

- [Map initialization and returned object](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L254-L267)
- [Mean and LDV marks](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L38-L56)
- [LDV cell marks and write-back](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L89-L123)
- [Workflow return value](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L364-L370)

## 5. MIS-STD-TEST: Known values and edge cases

The main fixture includes one protein with a partially missing condition and two proteins with all entries missing in one condition. It checks that the output has no `NA` and that the metadata exists with allowed labels. It does not compare the expected mean of 10 or expected seeded LDV values against the output. The helpers test an explicit SD fallback and check an LDV lower-bound inequality and the `ldv` cell flag. The wholly missing protein appears in the documentation example, while the imputation test fixture covers all-missing groups within proteins.

- [Imputation fixture and assertions](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-impute_se.R#L26-L61)
- [Fallback and lower-bound tests](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-wrapper_imputation_helpers.R#L360-L389)
- [Example with an all-missing protein](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/impute_se.Rd#L55-L66)

# Defects noticed

- The standalone help and signature use per_condition, but the validator accepts per-condition. The standalone default vector also differs from the validator’s choices. [Standalone help](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/impute_se.Rd#L19-L28) [Standalone signature](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L249-L253) [Validator](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L4-L17)
- The standalone help describes lower_bound as a minimum for imputed values, but only the LDV step applies it. [Parameter documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/impute_se.Rd#L25-L28) [Mean assignment](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L43-L52) [LDV clipping](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L89-L102)
- The test named as a seeded reproducibility check sets the seed once and never compares the two imputed matrices. [Test name, calls and assertions](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-impute_se.R#L26-L61)

# Not run

- Runtime behavior, package tests, examples, and generated outputs were not checked because the skill requires source-only inspection.
- The harness version and the name of the accountable reviewer were unavailable in the supplied review metadata.
