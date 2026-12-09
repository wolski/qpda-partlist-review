---
title: "normalyzerde — Missing values: AI-assisted part review"
author: "qpda review harness (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: normalyzerde
  part: missing_values
  components:
    - name: NormalyzerDE
      repository: https://github.com/ComputationalProteomics/NormalyzerDE
      version: 172959e0bd190b656dd78f94e7cf3799df61f06d
      commit: 172959e0bd190b656dd78f94e7cf3799df61f06d
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: MIS-STD-CHECKS
      verdict: "✓"
      reason: "Input validation, all-NA-row filtering, per-sample non-NA counts and NA-aware statistics are all present and tested. See 1."
    - criterion: MIS-STD-OPTIONS
      verdict: "✗"
      reason: "Error/warn/omit choices exist for low-count samples and the row-filter threshold, but there is no imputation option and no user choice for missing values themselves; the documented zeroToNA switch is inert. See 2."
    - criterion: MIS-UNB-LABELS
      verdict: "not claimed"
      reason: "The tool performs no imputation, so the criterion's subject does not arise. See 3."
    - criterion: MIS-PRV-MARK
      verdict: "not claimed"
      reason: "No values are imputed, so there are no imputed values to mark. See 4."
    - criterion: MIS-STD-TEST
      verdict: "not claimed"
      reason: "No imputation exists to test against known values or edge cases. See 5."
  features:
    - label: matrix imputation
      status: "not found"
    - label: left-censored imputation (e.g. down-shifted normal, minimum)
      status: "not found"
    - label: kNN or random-forest imputation
      status: "not found"
    - label: missingness-mechanism-specific imputation, chosen per value or per protein
      status: "not found"
    - label: hierarchical or within-batch imputation
      status: "not found"
    - label: model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout)
      status: "not found"
  new_features:
    - label: "zero/empty/null-to-missing conversion at input"
      implementation: "preprocessData (unconditional, called by getVerifiedNormalyzerObject); the documented normalyzer()/setupRawDataObject() option zeroToNA"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L449-L477"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzer.Rd#L70-L70"
  defects:
    - summary: "The documented zeroToNA option is accepted and passed through normalyzer() into setupRawDataObject(), but setupRawDataObject() never uses it; zero-to-NA conversion instead happens unconditionally in preprocessData(), and a test passes zeroToNA=TRUE while expecting data to be unchanged."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L86-L108"
  not_run:
    - "Whether limma::lmFit accepts rows that still contain NA values when leastRepCount=1 (filterLowRep then retains rows with NAs and passes them to lmFit) was not checked, because running the code is outside this review."
    - "The online NormalyzerDE server (https://quantitativeproteomics.org/normalyzerde) is a separate codebase not provided as a component, so its missing-value handling (if any) was not reviewed."
    - "The tool's tests were read, not executed."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: normalyzerde
> Part: missing_values
> Components, each to be cloned at the given version:
> - NormalyzerDE: https://github.com/ComputationalProteomics/NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, local plugin at <repository>/skills/qpda-review (commit not recorded).

# Method

- Components cloned: NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d
- Commands run, verbatim, with their exit status:
  - `git init -q src/NormalyzerDE && git -C src/NormalyzerDE fetch -q --depth 1 https://github.com/ComputationalProteomics/NormalyzerDE 172959e0bd190b656dd78f94e7cf3799df61f06d && git -C src/NormalyzerDE checkout -q --detach FETCH_HEAD && git -C src/NormalyzerDE rev-parse HEAD` (exit 0)
  - `ls src/NormalyzerDE`, `ls src/NormalyzerDE/R`, `ls src/NormalyzerDE/man src/NormalyzerDE/vignettes src/NormalyzerDE/tests src/NormalyzerDE/tests/testthat` (exit 0)
  - `grep -rn` / `nl -ba` / `sed -n` / `cat` reads of R/, man/, tests/testthat/, vignettes/, NEWS, README.md, NAMESPACE (all exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

At this commit NormalyzerDE offers no missing-value imputation of any kind — no matrix imputation, no MinProb-style left-censored imputation, no kNN/RF, and no model-based dropout handling. What it does offer is a chain of missing-value checks and filters: zeros/empty/null fields converted to NA, all-NA rows dropped with a message, samples with too few non-NA values rejected or omitted, and rows filtered per condition group before limma/Welch/ANOVA testing. Consequently the imputation-specific criteria (unbiasedness of imputation, marking imputed values, testing imputation) are not claimed, the checking criterion is met, and the options criterion fails because users cannot choose among error/ignore/impute for missing values and the one documented missing-value option (`zeroToNA`) is inert.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| MIS-STD-CHECKS | ✓ | Missing values are checked and never assumed absent in the main paths. See 1. |
| MIS-STD-OPTIONS | ✗ | Error/warn/omit exists for low-count samples and the row-filter threshold, but no imputation option and no general choice for missing values; `zeroToNA` is documented but unused. See 2. |
| MIS-UNB-LABELS | not claimed | No imputation is performed. See 3. |
| MIS-PRV-MARK | not claimed | No imputed values exist to mark. See 4. |
| MIS-STD-TEST | not claimed | No imputation to test. See 5. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| matrix imputation | not found | |
| left-censored imputation (e.g. down-shifted normal, minimum) | not found | |
| kNN or random-forest imputation | not found | |
| missingness-mechanism-specific imputation, chosen per value or per protein | not found | |
| hierarchical or within-batch imputation | not found | |
| model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| zero/empty/null-to-missing conversion at input | [preprocessData](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L449-L477) |

Search performed for the six rows: `grep -rn -i "imput\|imputation\|minprob\|miss"` over the whole repository at the checked-out commit, plus reading `NAMESPACE` (no imputation-related export), `R/` (all 15 files), `man/` (all pages), `vignettes/vignette.Rmd`, `README.md` and `NEWS`. The only imputation-related text in the repository is a NEWS entry about robustness to externally imputed data (v1.3.4) and a plot title "Total missing"; no imputation code or documentation exists.

# Details

## 1. MIS-STD-CHECKS: missing and undefined values are checked, not assumed absent

The main entry points check for missing values explicitly at every stage. In the normalisation path, `getVerifiedNormalyzerObject` first runs `preprocessData`, which counts and converts `0`, empty-string and `null` fields to `NA` with status messages ([R/inputVerification.R#L449-L477](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L449-L477), called at [#L190-L191](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L190-L191)), then `filterOnlyNARows`, which removes rows that are entirely `NA` and reports how many were omitted ([#L256-L267](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L256-L267)). `verifyValidNumbers` accepts only numeric, `NA`/`null`/empty fields and aborts with a diagnostic on anything else, including values that would become negative after log transformation ([#L307-L345](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L307-L345)); note that `NaN` is caught by `is.na()` and therefore treated as missing rather than rejected ([#L313-L315](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L313-L315)). `getLowCountSampleFiltered` counts non-`NA` values per sample and stops or warns, with the `omitLowAbundSamples` switch deciding ([#L488-L525](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L488-L525)).

In the statistics path, `calculateContrasts` filters rows by per-condition non-NA counts via `filterLowRep` before fitting, and stops with a diagnostic if no rows remain ([R/NormalyzerStatistics.R#L234-L248](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L234-L248), [R/utils.R#L186-L203](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L186-L203)). The Welch test counts non-`NA` values per group and returns `NA` when fewer than two are present, and averages use `na.rm=TRUE` ([R/NormalyzerStatistics.R#L388-L416](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L388-L416)). The evaluation ANOVA uses `getRowNAFilterContrast` and pads results with `NA` where filtering removed a row ([R/analyzeResults.R#L298-L326](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/analyzeResults.R#L298-L326), [R/utils.R#L107-L126](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L107-L126)), and `reduceTechnicalReplicates` collapses replicates with `rowMeans(..., na.rm=TRUE)` ([R/calculateStatistics.R#L50-L53](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L50-L53)). Missing-value counts are even visualised in the report ("Total missing" barplot, [R/generatePlots.R#L380-L387](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/generatePlots.R#L380-L387)). Undefined-value handling is limited to input validation (invalid non-numeric fields are rejected); no option exists for ignoring or removing `NaN`/`Inf` inside numeric inputs beyond the `NaN`-as-missing behaviour above, which I note but do not treat as assuming non-missingness.

- [preprocessData](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L449-L477)
- [filterOnlyNARows](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L256-L267)
- [verifyValidNumbers](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L307-L345)
- [getLowCountSampleFiltered](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L488-L525)
- [calculateContrasts NA filtering](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L234-L248)
- [calculateWelch](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L388-L416)
- [getRowNAFilterContrast](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L107-L126)

## 2. MIS-STD-OPTIONS: no user choice among error / ignore-with-warning / impute for missing values

The criterion asks that users can choose how missing values are handled, minimally with error, ignore-with-warning, or imputation options (G2.14, G2.14a–c). What the tool provides: `omitLowAbundSamples` switches low-count samples between stopping with an error and warning while omitting them ([R/inputVerification.R#L507-L525](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L507-L525), option documented at [R/NormalyzerDE.R#L31-L34](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L31-L34)); `leastRepCount` controls the per-condition NA filter and accepts 0 to disable it ([R/utils.R#L186-L203](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L186-L203), [R/NormalyzerStatistics.R#L234-L248](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L234-L248)); `requireReplicates` similarly toggles error vs warning ([R/inputVerification.R#L559-L565](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L559-L565)). These are choices about samples and rows, not about individual missing values.

What is missing: there is no imputation option anywhere (G2.14c), and no option to error on, or ignore with a warning, missing values themselves — all-NA rows are always dropped with a message and partial-NA rows are always filtered per condition, with no switch ([R/inputVerification.R#L256-L267](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L256-L267)). The one documented option that concerns missing values, `zeroToNA` ("Convert zero values to NA", [R/NormalyzerDE.R#L43](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L43), [man/normalyzer.Rd#L70](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzer.Rd#L70), [man/setupRawDataObject.Rd#L25-L26](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/setupRawDataObject.Rd#L25-L26)), is passed into `setupRawDataObject` but never used in its body ([R/NormalyzerDE.R#L127](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L127), [R/inputVerification.R#L86-L108](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L86-L108)); the conversion happens unconditionally in `preprocessData` instead. Half of the criterion (error/warning choices at the sample level) is met; the imputation and per-value handling parts are not, so the verdict is ✗.

- [normalyzer() options](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L31-L43)
- [setupRawDataObject (zeroToNA unused)](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L86-L108)
- [getLowCountSampleFiltered error/warning](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L507-L525)

## 3. MIS-UNB-LABELS: no imputation, so group labels cannot enter an imputation step

The criterion concerns imputation using group labels. At this commit the package contains no imputation code at all: a repository-wide search for "imput", "imputation" and "minprob" finds only a NEWS robustness note and a plot title, and `NAMESPACE` exports no imputation function. Group labels do enter missing-value handling, but only as row filters: `filterLowRep` retains a row only if every condition group has at least `leastRepCount` non-NA values, and `getRowNAFilterContrast` does the equivalent for the evaluation ANOVA ([R/utils.R#L186-L203](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L186-L203), [R/utils.R#L107-L126](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L107-L126)). Since no imputed values are produced, there is nothing for the criterion to judge; verdict "not claimed".

- [filterLowRep](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L186-L203)
- [NAMESPACE (no imputation exports)](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/NAMESPACE#L1-L35)

## 4. MIS-PRV-MARK: no imputed values exist to mark as observed or imputed

The criterion requires each output value to be marked as observed or imputed. Because the tool never imputes, no such marking applies. The closest related design choice is that rows filtered out before testing keep their position in the output with `NA` statistics rather than being dropped silently (`naFilterContrast` indexing in `calculateContrasts`, [R/NormalyzerStatistics.R#L250](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L250) and [#L322-L324](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L322-L324); the same pattern in `calculateANOVAPValues`, [R/analyzeResults.R#L326-L328](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/analyzeResults.R#L326-L328)). That is provenance of filtering, not of imputation, so the verdict is "not claimed".

- [calculateContrasts result padding](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L322-L324)
- [calculateANOVAPValues NA padding](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/analyzeResults.R#L326-L328)

## 5. MIS-STD-TEST: no imputation is tested because none exists

The criterion requires imputation to be tested against known values and edge cases such as all-missing rows or groups (G5.4, G5.8c). With no imputation implemented, there is nothing to test, so the verdict is "not claimed". For completeness, the NA-filter logic that replaces imputation is tested: `filterLowRep` is tested against a hand-computed expected matrix including all-NA-style edge rows and a `leastRep=0` case ([tests/testthat/test_calculateStatistics.R#L6-L41](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_calculateStatistics.R#L6-L41)), `getRowNAFilterContrast` is tested on example data ([tests/testthat/test_utils.R#L12-L23](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_utils.R#L12-L23)), and the Welch test returns `NA` p-values for rows with too few observations, asserted in `calculateWelch_limited` ([tests/testthat/test_calculateStatistics.R#L207-L229](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_calculateStatistics.R#L207-L229)). No test exercises all-NA rows through `filterOnlyNARows` or `preprocessData`.

- [filterLowRep test](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_calculateStatistics.R#L6-L41)
- [getRowNAFilterContrast test](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_utils.R#L12-L23)

# Defects noticed

- The documented `zeroToNA` option ("Convert zero values to NA") is declared in `normalyzer()` ([R/NormalyzerDE.R#L43](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L43), default `FALSE` at [#L100](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L100)) and forwarded to `setupRawDataObject` ([#L127](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L127)), and documented again in [man/setupRawDataObject.Rd#L25-L26](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/setupRawDataObject.Rd#L25-L26), but the body of `setupRawDataObject` never references it ([R/inputVerification.R#L86-L108](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L86-L108)). The zero-to-NA conversion instead runs unconditionally inside `preprocessData`, which `getVerifiedNormalyzerObject` applies to every input ([#L190](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L190), [#L449-L460](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L449-L460)). The test "Parsed input data is same as raw input" passes `zeroToNA=TRUE` and asserts the data are unchanged ([tests/testthat/test_inputVerification.R#L22-L38](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_inputVerification.R#L22-L38)), i.e. the test codifies the option's inertness rather than the documented behaviour. This does not change any verdict.

# Not run

- Whether `limma::lmFit` accepts rows that still contain `NA` values was not checked; with the default `leastRepCount=1`, `filterLowRep` retains rows that have at least one non-`NA` value per group (so rows containing `NA` can remain) and passes them to `lmFit` ([R/NormalyzerStatistics.R#L234-L260](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L234-L260)). Determining the runtime behaviour would require executing the code, which this review does not do.
- The online NormalyzerDE server referenced in the README is a separate codebase not provided as a component; its missing-value handling was not reviewed.
- The tool's test suite was read, not executed; pass/fail status of tests is unknown.