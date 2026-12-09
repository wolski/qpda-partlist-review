---
title: "msdap — Missing values: adversary review"
author: "QPDA adversary review process (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-08
qpda:
  schema: 1
  kind: adversary
  tool: msdap
  part: missing_values
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: MIS-STD-CHECKS
      outcome: "confirmed"
      reason: "Entry points do check missing/undefined values as cited (all-NA rows error in normalize_matrix, non-finite to NA, metadata NAs repaired with a warning). See 1."
    - criterion: MIS-STD-OPTIONS
      outcome: "confirmed"
      reason: "No user-facing parameter offers error/ignore-with-warning/impute; handling is implicit via filtering, NA propagation and a DEA-algorithm choice only. See 2."
    - criterion: MIS-UNB-LABELS
      outcome: "confirmed"
      reason: "The only built-in imputation (missForest in plot_variance_explained) runs on the protein x sample matrix with no group labels and feeds only a QC plot, not a test. See 3."
    - criterion: MIS-PRV-MARK
      outcome: "confirmed"
      reason: "No output retains imputed values (missForest matrix is local and discarded; de_limpa returns statistics only), so per-value observed/imputed marking does not apply. See 4."
    - criterion: MIS-STD-TEST
      outcome: "confirmed"
      reason: "No test references imputation, missForest or limpa; the only missing-data block in test_normalization.R is commented out, and no all-missing edge case is asserted. See 5."
  feature_checks:
    - label: "model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout)"
      outcome: "confirmed"
      reason: "de_limpa exists at the pinned commit, the cited lines show the limpa::dpc/dpcQuant/dpcDE calls, and the documentation describes probabilistic recovery of information from missing values without an imputed matrix. See 6."
  not_run:
    - "The internals of the external packages (limpa, missForest, msEmpiRe, variancePartition) were not traced; only msdap's wrappers and documentation were inspected, as in the checked report."
    - "The vignettes in doc/ and tests/exploration/ were not read in full; doc/ was keyword-searched for imputation and missing-value mentions only."
    - "No code of msdap was installed, built or executed; only read-only inspection (ls, nl, grep, git) was performed."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: msdap
> Part: missing_values
> Components, each to be cloned at the given version:
> - msdap: https://github.com/ftwkoopmans/msdap at 8af39053b3b0df82601ee63d75eda275b7cedf6a
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: msdap at 8af39053b3b0df82601ee63d75eda275b7cedf6a (release 1.2.4)
- Session read: the reviewer opened the skill, partlist.yaml, report-template.md and standards/general.md; cloned the repo and ran grep searches for imputation/missing across R/, man/, README, doc/ and tests/; and opened with `nl -ba` the cited ranges in util_normalization.R (1-120, 120-200), stats_differential_abundance.R (1-40, 230-305, 300-360), plot_variance_explained.R (1-140), util_generic.R (270-300, 370-420), rollup.R (1-20, 100-130), filter_peptides.R (1-60, 250-300, 770-860), dea.R (1-40, 240-275), man/de_limpa.Rd, man/de_msempire.Rd, man/filter_dataset.Rd (1-80), man/plot_variance_explained.Rd (1-45), README.md (260-290) and test_normalization.R in full. It also ran `Rscript` only to parse the report's own YAML front matter, never the tool's code.
- Prompt check: passed (quoted from input/prompt_check.txt: "passed: the session's first user message equals the rendered prompt")

# Headline

All five verdicts of the checked report are confirmed against the code at the pinned commit, and none are disputed: the entry points do check missing/undefined values (MIS-STD-CHECKS ✓), there is no user-selectable missing-value handling mode (MIS-STD-OPTIONS ✗), the only built-in imputation ignores group labels and feeds only a QC plot (MIS-UNB-LABELS ✓), no output retains imputed values so observed/imputed marking does not apply (MIS-PRV-MARK not claimed), and there is no test of imputation or all-missing edge cases (MIS-STD-TEST ✗). The single "found" feature (model-based handling of missing values via the limpa DEA algorithm) is confirmed; there are no false feature claims. The reported defect about de_limpa's protein/peptide documentation mismatch is also accurate.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| MIS-STD-CHECKS | ✓ | confirmed | Entry points check missing/undefined values as cited; no counter-evidence found. |
| MIS-STD-OPTIONS | ✗ | confirmed | No user-facing error/ignore/impute option exists; handling is implicit. |
| MIS-UNB-LABELS | ✓ | confirmed | missForest imputation uses no group labels and feeds only a QC plot. |
| MIS-PRV-MARK | not claimed | confirmed | No output retains imputed values, so observed/imputed marking does not apply. |
| MIS-STD-TEST | ✗ | confirmed | No imputation/all-missing test; the only missing-data block is commented out. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout) | confirmed | de_limpa exists at the pinned commit and does probabilistic recovery of missing values without an imputed matrix. |

# Details

## 1. MIS-STD-CHECKS: checks for missing and undefined values

I re-opened each cited range. `normalize_matrix` errors when any row has no finite value and converts non-finite to NA before normalising ([util_normalization.R L61-L65](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L61-L65)). `de_msempire` replaces non-finite intensities before calling the external package ([stats_differential_abundance.R L334-L338](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L334-L338)). `plot_variance_explained` checks the protein matrix for NAs before imputing and repairs NA/non-finite sample-metadata columns with a warning describing exactly what was done ([plot_variance_explained.R L88-L111](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_variance_explained.R#L88-L111), [L122-L124](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_variance_explained.R#L122-L124)). Helpers `minlog10` (non-finite to NA), `replace_nonfinite` and `threshold_numerics` (warning over 1% thresholded) behave as stated ([util_generic.R L283-L285](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_generic.R#L283-L285), [L377-L382](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_generic.R#L377-L382), [L407-L414](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_generic.R#L407-L414)). The rollup path removes non-finite intensities and forces non-finite/non-positive output to NA ([rollup.R L105-L108](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L105-L108), [L128](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L128)). One small note: `validate_eset_fitdata` ([stats_differential_abundance.R L8-L35](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L8-L35)) primarily checks the ExpressionSet/model-matrix structure and non-NA identifiers rather than the expression matrix itself, but the other cited functions independently establish the check behaviour. The ✓ stands.

## 2. MIS-STD-OPTIONS: no user-selectable handling of missing values

No entry point exposes a parameter for how missing values are handled. `filter_dataset` has no NA-handling parameter; it only filters by detection/quantification counts and writes NA into failed intensity columns ([man/filter_dataset.Rd L25-L45](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/filter_dataset.Rd#L25-L45)). `normalize_matrix` has no NA-handling argument (all-NA rows simply error, [util_normalization.R L61-L63](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L61-L63)). The DEA dispatch offers only a choice of algorithm, with "limpa" one of six ([man/dea_algorithms.Rd](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/dea_algorithms.Rd)). A repository-wide search found no `na.action`, `na_method`, `impute=` or equivalent user option, and the README lists "implement various imputation approaches" under Roadmap ([README.md L274](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/README.md#L274)). The ✗ is confirmed.

## 3. MIS-UNB-LABELS: imputation does not use group labels

`plot_variance_explained` imputes with `missForest::missForest(protein_matrix, verbose=F)$ximp` on the protein x sample intensity matrix, with no group information passed to the imputation ([plot_variance_explained.R L117-L124](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_variance_explained.R#L117-L124)). The imputed matrix feeds only the variancePartition QC analysis and is not returned or passed to any DEA test (the function returns plots/`ve_data`, not the matrix). The model-based alternative, limpa, handles missingness inside the method during testing ([stats_differential_abundance.R L279-L285](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L279-L285)). No group-aware imputation exists, so there is nothing to account for in a test. The ✓ is confirmed.

## 4. MIS-PRV-MARK: no output retains imputed values

The missForest-imputed `protein_matrix` is a local variable passed to variancePartition and discarded ([plot_variance_explained.R L122-L124](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_variance_explained.R#L122-L124)); the function returns plots and a table, not the imputed matrix. `de_limpa` returns a statistics table (protein_id, pvalue, qvalue, foldchange.log2, effectsize, tstatistic, standarddeviation, standarderror) with no imputed intensities ([stats_differential_abundance.R L296-L303](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L296-L303)). The filter path does anticipate imputation arriving from custom normalisation plugins ([filter_peptides.R L275-L281](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L275-L281), [L806-L826](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L806-L826)), but no built-in method imputes and no such plugin behaviour is documented in the repo (`grep -ril 'imput' src/msdap/doc/` returns nothing). The "not claimed" verdict is confirmed.

## 5. MIS-STD-TEST: imputation and all-missing edge cases are not tested

A search of `tests/` returns no match for "imput", "missForest" or "limpa". `test_dea_reproducibility.R` exercises only ebayes, msqrob and msempire, not limpa. The only missing-data block in the suite is entirely commented out, including "add a few percent missing data, MCAR" ([test_normalization.R L17-L18](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_normalization.R#L17-L18)); the whole file is a commented block. `test_normalization_reproducibility.R` tests determinism, not missing-value handling. There is no test asserting the all-NA-row error path in `normalize_matrix`. The ✗ is confirmed.

## 6. model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout): found

`de_limpa` exists at the pinned commit and calls `limpa::dpc`, `limpa::dpcQuant` and `limpa::dpcDE` on the peptide matrix, returning only a statistics table ([stats_differential_abundance.R L267-L285](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L267-L285)). The documentation describes limpa as "quantification and differential analysis ... with probabilistic recovery of information from missing values" ([man/de_limpa.Rd L29-L34](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/de_limpa.Rd#L29-L34)). It is reachable as the DEA algorithm "limpa" via `dea()` ([dea.R L266-L267](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L266-L267)), and it handles missingness model-based without producing an imputed matrix. The feature and its label are confirmed.

# Not run

- The internals of the external packages (limpa, missForest, msEmpiRe, variancePartition) were not traced; only msdap's wrappers and documentation of them were inspected, as in the checked report.
- The vignettes in doc/ and tests/exploration/ were not read in full; doc/ was keyword-searched for imputation and missing-value mentions only, and the testthat suite was searched by keyword.
- No code of msdap was installed, built or executed; the only commands used were read-only inspection (ls, nl, grep, git) and the report's own YAML was not re-executed.
