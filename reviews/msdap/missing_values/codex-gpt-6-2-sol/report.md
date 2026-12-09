---
title: "msdap — Missing values: AI-assisted part review"
author: "Codex (AI-assisted, codex-cli 0.174.0 / GPT-6)"
date: 2026-12-08
qpda:
  schema: 1
  kind: review
  tool: msdap
  part: missing_values
  components:
    - name: msdap
      repository: https://github.com/ftwkoopmans/msdap
      version: 8af39053b3b0df82601ee63d75eda275b7cedf6a
      commit: 8af39053b3b0df82601ee63d75eda275b7cedf6a
  harness: codex-cli 0.174.0
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: MIS-STD-CHECKS
      verdict: "✗"
      reason: "The QC imputation checks for NA, but the direct limpa and PCA entry points lack explicit checks for non-finite intensities. See 1."
    - criterion: MIS-STD-OPTIONS
      verdict: "✗"
      reason: "Users can choose a differential model, but the missing-value policies are fixed within the reviewed entry points. See 2."
    - criterion: MIS-UNB-LABELS
      verdict: "✓"
      reason: "The imputer receives only the rolled-up intensity matrix, and limpa fits its detection curve before using the design matrix. See 3."
    - criterion: MIS-PRV-MARK
      verdict: "✗"
      reason: "The imputed matrix stays internal and the variance-explained result contains no per-cell provenance. See 4."
    - criterion: MIS-STD-TEST
      verdict: "✗"
      reason: "The repository has no located assertions for known imputed values or all-missing rows or groups. See 5."
  features:
    - label: "matrix imputation"
      status: "found"
      implementation: "plot_variance_explained() via missForest"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_variance_explained.R#L117-L124"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/plot_variance_explained.Rd#L23-L33"
    - label: "left-censored imputation (e.g. down-shifted normal, minimum)"
      status: "not found"
    - label: "kNN or random-forest imputation"
      status: "found"
      implementation: "plot_variance_explained() via missForest"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_variance_explained.R#L117-L124"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/plot_variance_explained.Rd#L23-L33"
    - label: "missingness-mechanism-specific imputation, chosen per value or per protein"
      status: "not found"
    - label: "hierarchical or within-batch imputation"
      status: "not found"
    - label: "model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout)"
      status: "found"
      implementation: "dea(dea_algorithm = \"limpa\") via de_limpa(); sample QC via probabilistic PCA"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L267-L285"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/dea_algorithms.Rd#L25-L28"
  new_features: []
  defects:
    - summary: "The de_limpa() help describes protein-level input and says the design matrix is supplied to lmFit(), while the wrapper consumes peptide intensities and passes the design to dpcDE()."
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L279-L285"
    - summary: "The analysis_quickstart() options list omits limpa even though quickstart forwards the argument to dea(), which dispatches it."
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L266-L267"
  not_run:
    - "Runtime behavior and test results were not checked because the review is source-only. No package, dependency, test, example or build was installed or executed."
    - "Dependency internals and their tests were outside the pinned component and were not inspected. The review traces the msdap wrapper calls and outputs."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: msdap
> Part: missing_values
> Components, each to be cloned at the given version:
> - msdap: https://github.com/ftwkoopmans/msdap at 8af39053b3b0df82601ee63d75eda275b7cedf6a
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin.

# Method

- Components cloned: msdap at `8af39053b3b0df82601ee63d75eda275b7cedf6a`.
- Commands run, verbatim, with their exit status

  - `cat .agents/skills/qpda-review/SKILL.md; ls -a` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -A 105 'id: missing_values' .agents/skills/qpda-review/references/partlist.yaml` (exit 0)
  - `git init -q src/msdap` (exit 0)
  - `git -C src/msdap fetch -q --depth 1 https://github.com/ftwkoopmans/msdap 8af39053b3b0df82601ee63d75eda275b7cedf6a` (exit 0)
  - `rg -n 'G2\.1[3-6]|G5\.4|G5\.8c' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `head -30 harness.log` (exit 0)
  - `git -C src/msdap checkout -q --detach FETCH_HEAD` (exit 0)
  - `ls src/msdap` (exit 0)
  - `sed -n '374,395p;484,487p;527,535p' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `rg --files src/msdap | rg -i 'test|imput|proda'` (exit 0)
  - `git -C src/msdap rev-parse HEAD` (exit 0)
  - `rg -in 'imput|proDA|hurdle|dropout|missing values' src/msdap/R src/msdap/man src/msdap/vignettes src/msdap/README.md` (exit 2)
  - `codex --version` (exit 0)
  - `nl -ba src/msdap/R/plot_variance_explained.R` (exit 0)
  - `grep -n -E '^.{0,120}
- Nothing of the tool was installed or executed. Tests were read, and all evidence is source-traced.
- No files in the cloned repository were modified.

# Headline

MS-DAP imputes protein intensities with missForest for variance-explained QC and offers probabilistic detection modeling through limpa for differential analysis. The imputation step itself uses no group labels. The design falls short on input checks, selectable missing-value policies, per-value provenance, and imputation-specific correctness and edge-case tests.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| MIS-STD-CHECKS | ✗ | The QC imputation checks for NA, but the direct limpa and PCA entry points lack explicit checks for non-finite intensities. See 1. |
| MIS-STD-OPTIONS | ✗ | Users can choose a differential model, but the missing-value policies are fixed within the reviewed entry points. See 2. |
| MIS-UNB-LABELS | ✓ | The imputer receives only the rolled-up intensity matrix, and limpa fits its detection curve before using the design matrix. See 3. |
| MIS-PRV-MARK | ✗ | The imputed matrix stays internal and the variance-explained result contains no per-cell provenance. See 4. |
| MIS-STD-TEST | ✗ | The repository has no located assertions for known imputed values or all-missing rows or groups. See 5. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| matrix imputation | found | [plot_variance_explained() via missForest](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_variance_explained.R#L117-L124), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/plot_variance_explained.Rd#L23-L33) |
| left-censored imputation (e.g. down-shifted normal, minimum) | not found |  |
| kNN or random-forest imputation | found | [plot_variance_explained() via missForest](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_variance_explained.R#L117-L124), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/plot_variance_explained.Rd#L23-L33) |
| missingness-mechanism-specific imputation, chosen per value or per protein | not found |  |
| hierarchical or within-batch imputation | not found |  |
| model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout) | found | [dea(dea_algorithm = "limpa") via de_limpa()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L267-L285), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/dea_algorithms.Rd#L25-L28); [probabilistic PCA for sample QC](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_sample_pca.R#L16-L30), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/intro.Rmd#L239-L241) |

New features (no row yet):

none

The README places broader imputation development on the roadmap. The normalization hook can accept a user-supplied function and merge newly filled cells back into the peptide table. The built-in imputation recorded above is the documented variance-explained workflow. Group-based peptide eligibility filters and zero sentinels for MS-EmpiRe do not supply additional intensity imputation methods. Differential detection compares observation counts as its own outcome. [Roadmap](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/README.md#L272-L275), [Normalization hook](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L156-L172), [Peptide table merge](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L797-L818), [MS-EmpiRe input conversion](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L329-L348), [Differential detection counts and thresholds](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_detect.R#L18-L47).

# Details

## 1. MIS-STD-CHECKS: Missing and undefined inputs

The variance-explained path filters NA peptide entries, and its default MaxLFQ rollup removes non-finite intensities and normalizes undefined rollup results to NA. The resulting protein matrix is checked with `anyNA()` before calling missForest. The direct limpa wrapper validates identifiers and design dimensions and hands the intensity matrix to `dpc()`. The PCA helper centers and passes the input matrix to PPCA. Neither direct path implements a general check or policy for undefined intensity values at its entry point.

- [Rollup input screening](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L163-L175)
- [MaxLFQ matrix output](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L190-L198)
- [NA check before missForest](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_variance_explained.R#L117-L124)
- [ExpressionSet validation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L8-L35)
- [limpa handoff](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L267-L285)
- [PPCA input handling](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_sample_pca.R#L16-L30)

## 2. MIS-STD-OPTIONS: User control over missing-value policy

The variance-explained function automatically applies missForest when the protein matrix contains NA. Its public arguments cover input, metadata, rollup and verbosity. Selecting `dea_algorithm = "limpa"` selects probabilistic detection modeling for differential analysis. These interfaces lack user-selectable policies to error on missing intensities, ignore them with a warning, or impute them within the same analysis.

- [Variance-explained arguments](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/plot_variance_explained.Rd#L6-L13)
- [Automatic imputation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_variance_explained.R#L117-L124)
- [Differential algorithm selection](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L134-L140)
- [limpa dispatch](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L266-L267)

## 3. MIS-UNB-LABELS: Group labels and imputation

The variance-explained pipeline uses a group-filtered input, so group membership can influence which peptides reach the rollup. The missForest call uses the pooled protein matrix with no separate condition, batch, or metadata inputs. Metadata enters the subsequent variance partition model. In the limpa wrapper, the detection curve uses peptide intensities, quantification additionally uses protein identifiers, and the experimental design enters at `dpcDE()`.

- [Pre-filtered input and rollup](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_variance_explained.R#L2-L10)
- [Protein matrix construction](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_variance_explained.R#L58-L65)
- [Imputation and subsequent model](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_variance_explained.R#L117-L143)
- [limpa call sequence](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L279-L285)

## 4. MIS-PRV-MARK: Observed versus imputed output

The function replaces its local protein matrix with missForest's `ximp` and supplies it to variancePartition. The successful return contains a plot, a summary table and sorted variance components. It exposes neither the completed intensity matrix nor an observed/imputed mask.

- [Internal matrix replacement and fit](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_variance_explained.R#L117-L143)
- [Returned objects](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_variance_explained.R#L150-L160)

## 5. MIS-STD-TEST: Imputation correctness and edge-case tests

I searched the test tree for the variance-explained entry point, missForest, imputation and all-missing cases, and inspected the available test assertions. The normalization reproducibility test converts non-finite inputs to NA and compares repeated runs of built-in normalizers. It supplies no expected values for missForest and exercises neither the QC imputation nor its all-missing row or group behavior.

- [Normalization reproducibility assertions](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_normalization_reproducibility.R#L6-L25)
- [DEA reproducibility assertions](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_dea_reproducibility.R#L6-L26)
- [Imputation under review](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_variance_explained.R#L117-L124)

# Defects noticed

- The de_limpa() help describes protein-level input and says the design matrix is supplied to lmFit(), while the wrapper consumes peptide intensities and passes the design to dpcDE(). [Code](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L279-L285), [Documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/de_limpa.Rd#L16-L23).
- The analysis_quickstart() options list omits limpa even though quickstart forwards the argument to dea(), which dispatches it. [Code](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L266-L267), [Documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/analysis_quickstart.Rd#L155-L161). [Quickstart forwarding](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L249-L252).

# Not run

- Runtime behavior and test results were not checked because the review is source-only. No package, dependency, test, example or build was installed or executed.
- Dependency internals and their tests were outside the pinned component and were not inspected. The review traces the msdap wrapper calls and outputs.
 src/msdap/man/de_limpa.Rd src/msdap/man/plot_variance_explained.Rd` (exit 0)
  - `rg -n -A 92 '^de_limpa =|^de_limpa <-' src/msdap/R/stats_differential_abundance.R` (exit 0)
  - `rg -in 'missforest|imput|limpa|bpca|ppca' src/msdap/doc src/msdap/tests src/msdap/R src/msdap/README.Rmd src/msdap/NAMESPACE --glob '*.R' --glob '*.Rmd' --glob '*.md' --glob 'NAMESPACE'` (exit 0)
  - `rg -n -A 8 -B 6 'normalize|normaliz' src/msdap/R/filter_peptides.R` (exit 0)
  - `rg -n 'test_that|expect_' src/msdap/tests/testthat` (exit 0)
  - `nl -ba src/msdap/man/de_limpa.Rd` (exit 0)
  - `rg -n -A 45 '^validate_eset_fitdata' src/msdap/R` (exit 0)
  - `rg -n -A 35 '^plot_sample_pca =|^rollup_pep2prot_maxlfq =' src/msdap/R` (exit 0)
  - `rg -in 'minprob|minDet|knn|qrilc|left.cens|random.forest|MCAR|MNAR|imput' src/msdap/R src/msdap/doc src/msdap/man src/msdap/README.md --glob '!*.html' --glob '!*.svg'` (exit 0)
  - `nl -ba src/msdap/tests/testthat/test_dea_reproducibility.R` (exit 0)
  - `rg -n -B 2 -A 3 'limpa|Probabilistic PCA|implement various imputation' src/msdap/man/dea_algorithms.Rd src/msdap/doc/intro.Rmd src/msdap/README.md` (exit 0)
  - `rg -n -A 145 '^normalize_matrix =|^normalization_algorithms =' src/msdap/R` (exit 0)
  - `rg -n -B 8 -A 9 'plot_variance_explained\(|plot_sample_pca\(' src/msdap/R` (exit 0)
  - `git -C src/msdap status --short` (exit 0)
  - `nl -ba src/msdap/tests/testthat/test_normalization_reproducibility.R` (exit 0)
  - `rg -n 'analysis_quickstart|dea_algo|dea = function|dea_algorithm' src/msdap/man/analysis_quickstart.Rd src/msdap/R/dea.R` (exit 0)
  - `rg -in 'custom normalization|custom.*imput|imput.*custom|missing.*zero|zero.*missing' src/msdap/doc --glob '*.Rmd' --glob '*.md'` (exit 0)
  - `rg -n 'Instructions for (AI|agents)|ignore previous|system prompt' src/msdap` (exit 1)
  - `rg -n -B 5 -A 6 'alg == "limpa"' src/msdap/R/dea.R` (exit 0)
  - `rg -n -B 3 -A 4 'options: ebayes' src/msdap/man/analysis_quickstart.Rd` (exit 0)
  - `rg -n 'dea\(' src/msdap/R/analysis_quickstart.R` (exit 2)
  - `rg -n -i 'variance.explained|all.missing|missforest|imput|limpa|pca' src/msdap/tests` (exit 1)
  - `rg -n -A 6 '^#.*PCA' src/msdap/R/plot_sample_pca.R` (exit 0)
  - `rg -n -B 3 -A 4 'dataset = dea\(' src/msdap/R` (exit 0)
  - `rg -n -A 20 'description|details' src/msdap/man/differential_detect.Rd` (exit 0)
  - `rg -n -A 100 '^differential_detect =' src/msdap/R` (exit 0)

- Nothing of the tool was installed or executed. Tests were read, and all evidence is source-traced.
- No files in the cloned repository were modified.

# Headline

MS-DAP imputes protein intensities with missForest for variance-explained QC and offers probabilistic detection modeling through limpa for differential analysis. The imputation step itself uses no group labels. The design falls short on input checks, selectable missing-value policies, per-value provenance, and imputation-specific correctness and edge-case tests.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| MIS-STD-CHECKS | ✗ | The QC imputation checks for NA, but the direct limpa and PCA entry points lack explicit checks for non-finite intensities. See 1. |
| MIS-STD-OPTIONS | ✗ | Users can choose a differential model, but the missing-value policies are fixed within the reviewed entry points. See 2. |
| MIS-UNB-LABELS | ✓ | The imputer receives only the rolled-up intensity matrix, and limpa fits its detection curve before using the design matrix. See 3. |
| MIS-PRV-MARK | ✗ | The imputed matrix stays internal and the variance-explained result contains no per-cell provenance. See 4. |
| MIS-STD-TEST | ✗ | The repository has no located assertions for known imputed values or all-missing rows or groups. See 5. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| matrix imputation | found | [plot_variance_explained() via missForest](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_variance_explained.R#L117-L124), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/plot_variance_explained.Rd#L23-L33) |
| left-censored imputation (e.g. down-shifted normal, minimum) | not found |  |
| kNN or random-forest imputation | found | [plot_variance_explained() via missForest](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_variance_explained.R#L117-L124), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/plot_variance_explained.Rd#L23-L33) |
| missingness-mechanism-specific imputation, chosen per value or per protein | not found |  |
| hierarchical or within-batch imputation | not found |  |
| model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout) | found | [dea(dea_algorithm = "limpa") via de_limpa()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L267-L285), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/dea_algorithms.Rd#L25-L28); [probabilistic PCA for sample QC](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_sample_pca.R#L16-L30), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/intro.Rmd#L239-L241) |

New features (no row yet):

none

The README places broader imputation development on the roadmap. The normalization hook can accept a user-supplied function and merge newly filled cells back into the peptide table. The built-in imputation recorded above is the documented variance-explained workflow. Group-based peptide eligibility filters and zero sentinels for MS-EmpiRe do not supply additional intensity imputation methods. Differential detection compares observation counts as its own outcome. [Roadmap](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/README.md#L272-L275), [Normalization hook](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L156-L172), [Peptide table merge](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L797-L818), [MS-EmpiRe input conversion](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L329-L348), [Differential detection counts and thresholds](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_detect.R#L18-L47).

# Details

## 1. MIS-STD-CHECKS: Missing and undefined inputs

The variance-explained path filters NA peptide entries, and its default MaxLFQ rollup removes non-finite intensities and normalizes undefined rollup results to NA. The resulting protein matrix is checked with `anyNA()` before calling missForest. The direct limpa wrapper validates identifiers and design dimensions and hands the intensity matrix to `dpc()`. The PCA helper centers and passes the input matrix to PPCA. Neither direct path implements a general check or policy for undefined intensity values at its entry point.

- [Rollup input screening](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L163-L175)
- [MaxLFQ matrix output](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L190-L198)
- [NA check before missForest](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_variance_explained.R#L117-L124)
- [ExpressionSet validation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L8-L35)
- [limpa handoff](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L267-L285)
- [PPCA input handling](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_sample_pca.R#L16-L30)

## 2. MIS-STD-OPTIONS: User control over missing-value policy

The variance-explained function automatically applies missForest when the protein matrix contains NA. Its public arguments cover input, metadata, rollup and verbosity. Selecting `dea_algorithm = "limpa"` selects probabilistic detection modeling for differential analysis. These interfaces lack user-selectable policies to error on missing intensities, ignore them with a warning, or impute them within the same analysis.

- [Variance-explained arguments](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/plot_variance_explained.Rd#L6-L13)
- [Automatic imputation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_variance_explained.R#L117-L124)
- [Differential algorithm selection](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L134-L140)
- [limpa dispatch](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L266-L267)

## 3. MIS-UNB-LABELS: Group labels and imputation

The variance-explained pipeline uses a group-filtered input, so group membership can influence which peptides reach the rollup. The missForest call uses the pooled protein matrix with no separate condition, batch, or metadata inputs. Metadata enters the subsequent variance partition model. In the limpa wrapper, the detection curve uses peptide intensities, quantification additionally uses protein identifiers, and the experimental design enters at `dpcDE()`.

- [Pre-filtered input and rollup](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_variance_explained.R#L2-L10)
- [Protein matrix construction](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_variance_explained.R#L58-L65)
- [Imputation and subsequent model](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_variance_explained.R#L117-L143)
- [limpa call sequence](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L279-L285)

## 4. MIS-PRV-MARK: Observed versus imputed output

The function replaces its local protein matrix with missForest's `ximp` and supplies it to variancePartition. The successful return contains a plot, a summary table and sorted variance components. It exposes neither the completed intensity matrix nor an observed/imputed mask.

- [Internal matrix replacement and fit](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_variance_explained.R#L117-L143)
- [Returned objects](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_variance_explained.R#L150-L160)

## 5. MIS-STD-TEST: Imputation correctness and edge-case tests

I searched the test tree for the variance-explained entry point, missForest, imputation and all-missing cases, and inspected the available test assertions. The normalization reproducibility test converts non-finite inputs to NA and compares repeated runs of built-in normalizers. It supplies no expected values for missForest and exercises neither the QC imputation nor its all-missing row or group behavior.

- [Normalization reproducibility assertions](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_normalization_reproducibility.R#L6-L25)
- [DEA reproducibility assertions](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_dea_reproducibility.R#L6-L26)
- [Imputation under review](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_variance_explained.R#L117-L124)

# Defects noticed

- The de_limpa() help describes protein-level input and says the design matrix is supplied to lmFit(), while the wrapper consumes peptide intensities and passes the design to dpcDE(). [Code](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L279-L285), [Documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/de_limpa.Rd#L16-L23).
- The analysis_quickstart() options list omits limpa even though quickstart forwards the argument to dea(), which dispatches it. [Code](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L266-L267), [Documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/analysis_quickstart.Rd#L155-L161). [Quickstart forwarding](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L249-L252).

# Not run

- Runtime behavior and test results were not checked because the review is source-only. No package, dependency, test, example or build was installed or executed.
- Dependency internals and their tests were outside the pinned component and were not inspected. The review traces the msdap wrapper calls and outputs.
