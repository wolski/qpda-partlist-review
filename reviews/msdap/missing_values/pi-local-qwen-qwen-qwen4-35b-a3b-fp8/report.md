---
title: "msdap — Missing values: AI-assisted part review"
author: "QPDA review process (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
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
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: MIS-STD-CHECKS
      verdict: "✓"
      reason: "The part's entry points check for missing and undefined values before and during processing (all-NA rows error in normalize_matrix; non-finite values are converted or warned about; metadata NAs are repaired with a warning). See 1."
    - criterion: MIS-STD-OPTIONS
      verdict: "✗"
      reason: "No parameter anywhere lets the user choose how missing values are handled (error, ignore with warning, or impute); missingness is handled implicitly by filtering and NA propagation. See 2."
    - criterion: MIS-UNB-LABELS
      verdict: "✓"
      reason: "The only imputation implemented (missForest in plot_variance_explained) runs on the protein x sample matrix without group labels and feeds only a QC plot, not a test. See 3."
    - criterion: MIS-PRV-MARK
      verdict: "not claimed"
      reason: "No output of this tool retains imputed values: the missForest-imputed matrix is internal to a QC plot and discarded; limpa returns statistics only, never an imputed matrix. See 4."
    - criterion: MIS-STD-TEST
      verdict: "✗"
      reason: "No test covers imputation or all-missing edge cases; the only missing-data test block in the suite is commented out, and no test references limpa or missForest. See 5."
  features:
    - label: matrix imputation
      status: "unclear"
      implementation: "plot_variance_explained (missForest imputation of the rolled-up protein matrix, internal step)"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_variance_explained.R#L117-L124"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/plot_variance_explained.Rd#L28-L36"
      note: "The only matrix imputation in the tool is an internal step of the exported QC function plot_variance_explained; the imputed matrix is passed to variancePartition for the plot and then discarded, and no imputed matrix is offered as an analysis output. The code only partly matches the row."
    - label: left-censored imputation (e.g. down-shifted normal, minimum)
      status: "not found"
    - label: kNN or random-forest imputation
      status: "unclear"
      implementation: "plot_variance_explained (missForest random-forest imputation, internal step)"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_variance_explained.R#L117-L124"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/plot_variance_explained.Rd#L28-L36"
      note: "missForest is random-forest imputation, but it exists only as an internal step of the QC function plot_variance_explained (imputed values are discarded, not returned); the code only partly matches the row."
    - label: missingness-mechanism-specific imputation, chosen per value or per protein
      status: "not found"
    - label: hierarchical or within-batch imputation
      status: "not found"
    - label: model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout)
      status: "found"
      implementation: "de_limpa, reachable as DEA algorithm \"limpa\" via dea()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L267-L285"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/de_limpa.Rd#L29-L34"
  new_features: []
  defects:
    - summary: "de_limpa is documented as taking a protein-level ExpressionSet, but dea() passes the peptide-level ExpressionSet and the inline code comment calls it a peptide matrix"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/de_limpa.Rd#L16-L17"
  not_run:
    - "Nothing was installed or executed; all evidence is source-traced (read-only inspection of documentation, source and test files)."
    - "The internals of external packages (limpa, missForest, msEmpiRe, variancePartition) were not traced; only msdap's wrappers and documentation of them were read, so what happens to missing values inside limpa::dpc/dpcQuant/dpcDE is taken from msdap's documentation, not from that package's code."
    - "The vignettes in doc/ were searched by keyword (imput, missing) but not read in full."
    - "tests/exploration/ was not inspected in detail; the testthat suite was searched by keyword for imputation and missing-value tests."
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

qpda-review, from local plugin (<repository>/skills/qpda-review), commit not recorded.

# Method

- Components cloned: msdap at 8af39053b3b0df82601ee63d75eda275b7cedf6a (release 1.2.4)
- Commands run (all exit 0 unless noted):
  - `git init -q src/msdap && git -C src/msdap fetch -q --depth 1 https://github.com/ftwkoopmans/msdap 8af39053b3b0df82601ee63d75eda275b7cedf6a && git -C src/msdap checkout -q --detach FETCH_HEAD && git -C src/msdap rev-parse HEAD`
  - `ls src/msdap`, `ls src/msdap/R src/msdap/man src/msdap/tests src/msdap/doc src/msdap/inst`
  - `grep -ril 'missing\|imput' src/msdap/R src/msdap/man src/msdap/README.md` (exit 0)
  - `grep -rin 'imput' src/msdap/R src/msdap/man src/msdap/README.md src/msdap/doc --include='*.R' --include='*.Rd' --include='*.md' -l` (exit 0)
  - `grep -rin 'imput' src/msdap/R/plot_variance_explained.R src/msdap/R/filter_peptides.R src/msdap/man/plot_variance_explained.Rd src/msdap/README.md` (exit 0)
  - `grep -rn 'minlog10\|shift_empty' src/msdap/R src/msdap/man` (exit 0)
  - `grep -rin 'missing\|NA' src/msdap/README.md` (exit 0)
  - `grep -rin 'imput' src/msdap/doc/` (no matches, exit 1); `grep -rin 'missing' src/msdap/doc/*.md` (exit 0)
  - `grep -rin 'missing' src/msdap/doc/*.Rmd` (no matches, exit 1)
  - `grep -n 'de_msempire' src/msdap/R/dea.R`; `nl -ba src/msdap/R/dea.R | sed -n '1,40p'` (exit 0)
  - `grep -rn 'de_msempire' src/msdap/R/*.R` (exit 0)
  - `nl -ba src/msdap/man/de_msempire.Rd`; `nl -ba src/msdap/man/de_limpa.Rd` (exit 0)
  - `nl -ba src/msdap/R/stats_differential_abundance.R | sed -n '300,360p'` (exit 0)
  - `nl -ba src/msdap/R/plot_missing_values.R | head -80` (exit 0)
  - `grep -rn 'plot_missing_values\|plot_variance_explained' src/msdap/NAMESPACE src/msdap/R/*.R ...` (exit 0)
  - `nl -ba src/msdap/R/stats_differential_abundance.R | sed -n '230,305p'` (exit 0)
  - `nl -ba src/msdap/R/plot_variance_explained.R | sed -n '1,140p'` (exit 0)
  - `nl -ba src/msdap/man/filter_dataset.Rd | head -80` (exit 0)
  - `grep -rn 'NA\b' src/msdap/R/rollup.R` (exit 0)
  - `ls src/msdap/tests/testthat`; `grep -rln 'imput\|missForest\|NA' src/msdap/tests/testthat` (exit 0)
  - `grep -rn 'validate_eset_fitdata' src/msdap/R/*.R`; `grep -rn 'threshold_numerics =\|replace_nonfinite =\|replace_inf_with_NA =\|replace_zero_with_NA =' src/msdap/R/*.R` (exit 0)
  - `nl -ba src/msdap/R/stats_differential_abundance.R | sed -n '1,40p'` (exit 0)
  - `nl -ba src/msdap/R/util_generic.R | sed -n '270,300p'`; `nl -ba src/msdap/R/util_generic.R | sed -n '370,420p'` (exit 0)
  - `grep -rn 'limpa' src/msdap/tests/` (no matches, exit 1)
  - `grep -n 'NA\|is.finite\|missing' src/msdap/tests/testthat/test_normalization.R`; `grep -n 'NA\|missing' src/msdap/tests/testthat/test_filtering.R`; `grep -rn 'missForest\|imput' src/msdap/tests/` (exit 0; last one no matches)
  - `nl -ba src/msdap/tests/testthat/test_normalization.R` (exit 0)
  - `grep -rn 'replace_inf_with_NA\|replace_nonfinite\|replace_zero_with_NA' src/msdap/R/*.R | grep -v 'util_generic.R'` (exit 0)
  - `nl -ba src/msdap/man/plot_variance_explained.Rd | sed -n '1,45p'` (exit 0)
  - `grep -rin 'imput' src/msdap --include='*' -l | grep -v '.git/'` (exit 0)
  - `nl -ba src/msdap/R/rollup.R | sed -n '1,20p'`; `nl -ba src/msdap/R/rollup.R | sed -n '100,130p'` (exit 0)
  - `grep -n 'de_limpa\|de_msempire\|plot_variance_explained' src/msdap/NAMESPACE`; `nl -ba src/msdap/R/dea.R | sed -n '240,275p'` (exit 0)
  - `grep -rn 'limpa' src/msdap/man/dea_algorithms.Rd src/msdap/doc/*.md src/msdap/README.md` (exit 0)
  - `grep -n 'imputation approaches' src/msdap/README.md src/msdap/README.Rmd` (exit 0)
  - `nl -ba src/msdap/R/filter_peptides.R | sed -n '1,60p'` (exit 0)
  - `nl -ba src/msdap/R/filter_peptides.R | sed -n '250,300p'`; `nl -ba src/msdap/R/filter_peptides.R | sed -n '770,860p'` (exit 0)
  - `nl -ba src/msdap/R/util_normalization.R | head -120`; `nl -ba src/msdap/R/util_normalization.R | sed -n '120,200p'` (exit 0)
  - `pi --version` (exit 0); `date +%F` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

MS-DAP has no dedicated imputation module: its README lists "implement various imputation approaches" as roadmap, and missing values are dealt with implicitly — peptides are filtered by detection/quantification counts, NAs propagate into the statistical models, and the "limpa" DEA algorithm offers model-based, probabilistic recovery of information from missing values without producing an imputed matrix. The only matrix imputation in the code is a missForest step internal to the QC function `plot_variance_explained`, whose imputed values are discarded. Checks for missing/undefined values are present (✓), no group-aware imputation exists (✓), but there is no user-selectable handling mode (✗) and no tests for imputation or all-missing edge cases (✗); per-value observed/imputed marking does not apply because no output retains imputed values (not claimed).

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| MIS-STD-CHECKS | ✓ | Entry points check for missing/undefined values and diagnose them. See 1. |
| MIS-STD-OPTIONS | ✗ | No option to choose error / ignore-with-warning / impute; handling is implicit. See 2. |
| MIS-UNB-LABELS | ✓ | The only imputation ignores group labels and never feeds a test. See 3. |
| MIS-PRV-MARK | not claimed | No output retains imputed values, so observed/imputed marking does not apply. See 4. |
| MIS-STD-TEST | ✗ | No tests for imputation or all-missing edge cases. See 5. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| matrix imputation | unclear | missForest imputation exists only as an internal step of [plot_variance_explained](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_variance_explained.R#L117-L124), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/plot_variance_explained.Rd#L28-L36); the imputed matrix is not returned or used in analysis |
| left-censored imputation (e.g. down-shifted normal, minimum) | not found | |
| kNN or random-forest imputation | unclear | missForest (random forest) in [plot_variance_explained](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_variance_explained.R#L117-L124), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/plot_variance_explained.Rd#L28-L36); internal QC step only, imputed values discarded |
| missingness-mechanism-specific imputation, chosen per value or per protein | not found | |
| hierarchical or within-batch imputation | not found | |
| model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout) | found | [de_limpa](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L267-L285) (DEA algorithm "limpa"), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/de_limpa.Rd#L29-L34) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| none | |

# Details

## 1. MIS-STD-CHECKS: checks for missing and undefined values

The functions that touch this part check for missing and undefined values rather than assuming their absence. `normalize_matrix` errors when a row consists only of NA values and converts non-finite values to NA before normalising ([util_normalization.R L61-L65](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L61-L65)). The DEA entry points validate their input via `validate_eset_fitdata`, which checks the ExpressionSet and model matrix structure ([stats_differential_abundance.R L8-L35](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L8-L35)), and `de_msempire` explicitly handles non-finite intensities before calling the external package ([stats_differential_abundance.R L334-L338](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L334-L338)). `plot_variance_explained` checks its protein matrix for NAs before imputing, and checks sample-metadata columns for NAs/non-finite values, repairing them and logging a warning that states exactly what was done ([plot_variance_explained.R L88-L111](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_variance_explained.R#L88-L111), [L122-L124](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_variance_explained.R#L122-L124)). Undefined values are handled by helpers such as `minlog10` (non-finite to NA, zeros given the maximum value, [util_generic.R L377-L382](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_generic.R#L377-L382)), `replace_nonfinite` ([util_generic.R L283-L285](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_generic.R#L283-L285)) and `threshold_numerics`, which warns when more than 1% of values are thresholded ([util_generic.R L407-L414](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_generic.R#L407-L414)). The rollup functions document "missing values should be set NA, not zero" and enforce finite/positive semantics on the output matrix ([rollup.R L105-L108](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L105-L108), [L128](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L128)). Together these satisfy G2.13, G2.15 and G2.16 for the functions of this part.

## 2. MIS-STD-OPTIONS: no user-selectable handling of missing values

No entry point of this part offers the user a choice among erroring on missing data, ignoring it with a warning, or imputing it. `filter_dataset` handles missingness only implicitly, by filtering peptides on detection/quantification counts per group and writing NA into the intensity columns of peptides that fail ([man/filter_dataset.Rd L25-L45](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/filter_dataset.Rd#L25-L45)); `normalize_matrix` has no NA-handling parameter (all-NA rows simply error, [util_normalization.R L61-L63](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L61-L63)); and the DEA functions take no missing-value parameter — the only related choice is selecting a DEA algorithm, with "limpa" as one option among six ([man/dea_algorithms.Rd](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/dea_algorithms.Rd)). The README's roadmap lists "implement various imputation approaches" as future work ([README.md L274](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/README.md#L274)), confirming that a choice of imputation options is not part of the current design. G2.14/14a/14b/14c are therefore not met.

## 3. MIS-UNB-LABELS: imputation does not use group labels

The only imputation implemented in the tool is `missForest::missForest(protein_matrix, ...)` inside `plot_variance_explained`, called on the protein x sample intensity matrix with no group information ([plot_variance_explained.R L117-L124](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_variance_explained.R#L117-L124)); the imputed matrix feeds only the variancePartition QC analysis of that plot function and is not returned to the user or passed to any differential-expression test. The model-based alternative, limpa, handles missingness inside the limpa method during testing rather than through a group-aware imputed matrix ([stats_differential_abundance.R L279-L285](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L279-L285)). No imputation in the documented design uses group labels, so there is nothing to account for in the test.

## 4. MIS-PRV-MARK: no output retains imputed values

No output of this tool contains imputed values, so per-value observed/imputed marking does not apply. The missForest-imputed matrix in `plot_variance_explained` is a local variable passed to variancePartition and discarded ([plot_variance_explained.R L122-L124](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_variance_explained.R#L122-L124)); the function returns plots, not an imputed matrix. `de_limpa` returns a table of statistics (pvalue, qvalue, foldchange, effectsize, SE) with no imputed intensities ([stats_differential_abundance.R L296-L303](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L296-L303)). It is worth noting that the filtering code anticipates imputed values arriving from custom normalisation plugins ("remove imputed values, if any", [filter_peptides.R L275-L281](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L275-L281); "now that we allow normalization functions to impute", [filter_peptides.R L806-L826](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L806-L826)), but no built-in method imputes and no such plugin behaviour is documented in the repository (keyword search of doc/ found no mention of imputation), so this stays a note rather than a verdict change.

## 5. MIS-STD-TEST: imputation and all-missing edge cases are not tested

The testthat suite (test_filtering.R, test_normalization.R, test_normalization_reproducibility.R, test_dea_reproducibility.R, test_pipeline-vs-msqrob.R, test_pipeline-vs-msempire.R, test_fragpipe_parser.R) contains no test of imputation: a keyword search for "imput"/"missForest" over tests/ returns nothing, and a search for "limpa" returns nothing. The only missing-data test code found is in test_normalization.R, where the entire block — including "add a few percent missing data, MCAR" — is commented out ([test_normalization.R L17-L18](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_normalization.R#L17-L18)), so it does not run. There is consequently no test against known imputed values and no edge-case test for all-missing rows or groups (G5.4, G5.8c). The error path for all-NA rows in `normalize_matrix` exists in code but has no test asserting it.

# Defects noticed

- `de_limpa` is documented as taking a "protein-level log2 intensity matrix stored as a Biobase ExpressionSet" ([man/de_limpa.Rd L16-L17](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/de_limpa.Rd#L16-L17)), but the pipeline dispatch passes the peptide-level ExpressionSet (`alg_result = de_limpa(eset = eset_peptides, ...)`, [dea.R L266-L267](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L266-L267)) and the inline comment in the function calls its input a "log2 peptide intensity matrix" ([stats_differential_abundance.R L279](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L279)). This does not change any verdict; it is reported for the authors.

# Not run

- Nothing was installed or executed; all evidence is source-traced (read-only inspection of documentation, source and test files).
- The internals of external packages (limpa, missForest, msEmpiRe, variancePartition) were not traced; only msdap's wrappers and documentation of them were read, so what happens to missing values inside `limpa::dpc`/`dpcQuant`/`dpcDE` is taken from msdap's documentation, not from that package's code.
- The vignettes in doc/ were searched by keyword (imput, missing) but not read in full.
- tests/exploration/ was not inspected in detail; the testthat suite was searched by keyword for imputation and missing-value tests.
