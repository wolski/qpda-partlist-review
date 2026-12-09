---
title: "proteinbatcher — Missing values: adversary review"
author: "Codex (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteinbatcher
  part: missing_values
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: Codex (version unavailable)
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: MIS-STD-CHECKS
      outcome: "confirmed"
      reason: "The documented assay path handles NA but provides no check or handling option for infinite intensities. See 1."
    - criterion: MIS-STD-OPTIONS
      outcome: "confirmed"
      reason: "The public API lacks selectable error and warn-and-ignore modes for missing assay entries. See 2."
    - criterion: MIS-UNB-LABELS
      outcome: "confirmed"
      reason: "The documented limma path uses the condition-specific imputation map to exclude LDV/LDV features from contrast-wise BH adjustment. See 3."
    - criterion: MIS-PRV-MARK
      outcome: "disputed"
      reason: "The map records imputation method, and its none code also covers unprocessed cells whose observed status is unspecified. See 4."
    - criterion: MIS-STD-TEST
      outcome: "confirmed"
      reason: "The imputation tests lack an expected-value assertion for the public assay output and do not pass a wholly missing protein row or assay-wide condition to it. See 5."
  feature_checks:
    - label: "matrix imputation"
      outcome: "confirmed"
      reason: "The documented entry point fills missing assay cells and writes the imputed matrix back. See 6."
    - label: "left-censored imputation (e.g. down-shifted normal, minimum)"
      outcome: "false claim"
      reason: "The cited implementation lines compute the LDV reference and omit the actual draw and replacement. See 7."
    - label: "missingness-mechanism-specific imputation, chosen per value or per protein"
      outcome: "false claim"
      reason: "The cited design selects by the fraction missing within a protein and condition without establishing an inferred missingness mechanism. See 8."
  not_run:
    - "Package code, tests, examples, builds, and installation were not run by design. Numerical behavior on all-missing input was assessed only from source and test assertions."
    - "The exact Codex harness version was unavailable in the supplied environment metadata."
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

# Method

- Components cloned: ProteinBatcher at `ffbf19397bf870f036fd6920889c236a320c6e35`.
- Session read: Every linked evidence file was opened with numbered lines. The generated limma manual was mentioned without a link and was not opened directly, though the reviewer read the source docstring and README. The session contains every inspection described in the report, with some command strings shortened there. It also records the following calls, including checks omitted from the report’s command list. The original Python YAML check failed because PyYAML was unavailable. The Ruby YAML check then succeeded.
  - read `<repository>/skills/qpda-review/SKILL.md`
  - read `<repository>/skills/qpda-review/references/partlist.md`
  - read `<repository>/skills/qpda-review/references/report-template.md`
  - read `<repository>/skills/qpda-review/references/standards/general.md`
  - bash `git init -q src/ProteinBatcher && git -C src/ProteinBatcher fetch -q --depth 1 https://github.com/bioc/ProteinBatcher ffbf19397bf870f036fd6920889c236a320c6e35 && git -C src/ProteinBatcher checkout -q --detach FETCH_HEAD && git -C src/ProteinBatcher rev-parse HEAD`
  - bash `cd src/ProteinBatcher && ls -la && echo "---" && git log --oneline -1`
  - bash `cd src/ProteinBatcher && cat DESCRIPTION && echo "=====README=====" && cat README.md && echo "=====NAMESPACE=====" && cat NAMESPACE`
  - bash `cd src/ProteinBatcher && ls -la R/ && echo "---man---" && ls -la man/ && echo "---tests---" && find tests -type f && echo "---vignettes---" && find vignettes -type f && echo "---inst---" && find inst -type f`
  - bash `cd src/ProteinBatcher && nl -ba R/Step1_Filter_Imputation.R`
  - bash `cd src/ProteinBatcher && nl -ba R/Wrapper_Imputation_helpers.R`
  - bash `cd src/ProteinBatcher && nl -ba R/Step6_Wrapper_Workflow.R`
  - bash `cd src/ProteinBatcher && nl -ba tests/testthat/test-impute_se.R`
  - bash `cd src/ProteinBatcher && nl -ba tests/testthat/test-filter_se_missing.R && echo "=====WRAPPER IMPUTATION HELPER TESTS=====" && nl -ba tests/testthat/test-wrapper_imputation_helpers.R`
  - bash `cd src/ProteinBatcher && nl -ba R/Step2_DE_limma.R`
  - bash `cd src/ProteinBatcher && nl -ba R/test_limma_helpers.R`
  - bash `cd src/ProteinBatcher && nl -ba man/impute_se.Rd && echo "=====FILTER MAN=====" && nl -ba man/filter_se_missing.Rd`
  - bash `cd src/ProteinBatcher && nl -ba vignettes/Vignette.Rmd`
  - bash `cd src/ProteinBatcher && grep -rn "is.na\|is.finite\|is.infinite\|is.nan\|na.rm" R/`
  - bash `cd src/ProteinBatcher && grep -rn "imputed\|imputation_map" R/ man/ tests/`
  - bash `cd src/ProteinBatcher && nl -ba tests/testthat/test-test_limma_customized.R`
  - bash `cd src/ProteinBatcher && nl -ba tests/testthat/test-run_proteomics_pipeline.R && echo "=====NEWS=====" && nl -ba NEWS.md`
  - bash `cd src/ProteinBatcher && grep -rin "knn\|k-nearest\|random forest\|randomforest\|ranger\|missForest\|hurdle\|dropout\|probabilistic\|batch" R/ | head -50`
  - bash `cd src/ProteinBatcher && nl -ba README.md | sed -n '1,80p'`
  - bash `cd src/ProteinBatcher && git rev-parse HEAD && pwd`
  - bash `env | grep -i "PI_" | sort`
  - bash `pi --version 2>/dev/null || echo "pi version not available"`
  - bash `date +%Y-%m-%d`
  - write `<run-dir>/report.md`
  - bash `cd <run-dir> && python3 -c "import yaml,sys; d=yaml.safe_load(open('report.md').read().split('---')[1]); print('YAML OK'); print('verdicts:',len(d['qpda']['verdicts'])); print('features:',len(d['qpda']['features'])); print('new_features:',len(d['qpda']['new_features'])); print('defects:',len(d['qpda']['defects'])); print('not_run:',len(d['qpda']['not_run']))"` (exit 1)
  - bash `cd <run-dir> && grep -c "criterion: MIS-" report.md && echo "---feature labels---" && grep -n "label: " report.md`
  - bash `cd <repository>/skills/qpda-review/references && grep -n "^- " partlist.md | sed -n '1,200p'`
  - bash `cd <run-dir> && ruby -ryaml -e 't=File.read("report.md"); fm=t.split(/^---\s*$/)[1]; d=YAML.load(fm); puts "YAML OK"; puts "verdicts=#{d["qpda"]["verdicts"].length}"; puts "features=#{d["qpda"]["features"].length}"; puts "new_features=#{d["qpda"]["new_features"].length}"; puts "defects=#{d["qpda"]["defects"].length}"; puts "not_run=#{d["qpda"]["not_run"].length}"' 2>&1 || echo "ruby yaml not available"`
  - bash `cd <run-dir> && grep -n 'verdict: "' report.md && echo "---statuses---" && grep -n 'status: "' report.md`
  - bash `cd <run-dir> && grep -o 'https://github.com/[^)]*' report.md | sort -u | sed 's/#.*//' | sort | uniq -c`
  - read `<run-dir>/report.md`
  - bash `cd <run-dir> && git -C src/ProteinBatcher status --short && echo "---report exists---" && ls -la report.md`
- Prompt check: “passed: the session's first user message equals the rendered prompt”

# Headline

Four verdicts are confirmed and one is disputed. Two feature checks return false claims, one for the cited lines and one for the capability claimed. The session shows source inspection and report checks with no package installation or execution.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| MIS-STD-CHECKS | ✗ | confirmed | The documented assay path handles NA but provides no check or handling option for infinite intensities. See 1. |
| MIS-STD-OPTIONS | ✗ | confirmed | The public API lacks selectable error and warn-and-ignore modes for missing assay entries. See 2. |
| MIS-UNB-LABELS | ✓ | confirmed | The documented limma path uses the condition-specific imputation map to exclude LDV/LDV features from contrast-wise BH adjustment. See 3. |
| MIS-PRV-MARK | ✓ | disputed | The map records imputation method, and its none code also covers unprocessed cells whose observed status is unspecified. See 4. |
| MIS-STD-TEST | ✗ | confirmed | The imputation tests lack an expected-value assertion for the public assay output and do not pass a wholly missing protein row or assay-wide condition to it. See 5. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| matrix imputation | confirmed | The documented entry point fills missing assay cells and writes the imputed matrix back. See 6. |
| left-censored imputation (e.g. down-shifted normal, minimum) | false claim | The cited implementation lines compute the LDV reference and omit the actual draw and replacement. See 7. |
| missingness-mechanism-specific imputation, chosen per value or per protein | false claim | The cited design selects by the fraction missing within a protein and condition without establishing an inferred missingness mechanism. See 8. |

# Details

## 1. MIS-STD-CHECKS: Undefined assay values

G2.13 and G2.15 are addressed on the cited preprocessing path through missingness checks and NA-aware summaries. The input validator checks the assay type, and the mean, minimum, and fill paths check for NA or remove NA from summaries. The finite-value checks guard derived standard deviations. The documented arguments provide no policy for infinite assay intensities, leaving G2.16 unmet.

- [Missingness filter](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L99-L164)
- [Imputation entry point](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L249-L267)
- [Input validation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L4-L18)
- [Mean, minimum, and SD calculations](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L38-L84)
- [Public options](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/impute_se.Rd#L16-L28)

## 2. MIS-STD-OPTIONS: User-selectable handling

G2.14 calls for selectable error, warn-and-ignore, and impute behavior where possible. The report’s description of imputation as the only form of handling is too broad. The documented filter can remove proteins by their observed fraction and emits a message when missing condition labels are excluded from the calculation. The workflow filters and then imputes. The message concerns sample annotations, and the filter threshold and imputation controls do not supply the two missing assay-level modes.

- [Filtering and missing-label message](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/filter_se_missing.Rd#L20-L54)
- [Imputation signature](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L249-L251)
- [Workflow signature and imputation call](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L274-L301)
- [Imputation parameters](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/impute_se.Rd#L16-L31)

## 3. MIS-UNB-LABELS: Imputation-aware testing

Group labels enter the within-condition mean step and the optional per-condition LDV reference. The exported limma entry point aggregates the cell map by condition and passes it to contrast testing. The BH adjustment omits proteins marked LDV in both contrast groups and leaves their adjusted p-values missing. The dedicated test allows either a missing adjusted p-value or one at least 0.05, so the test alone does not establish the exact exclusion rule. The implementation and README establish that rule.

- [Group-aware means and LDV reference](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L38-L70)
- [Cell map and row flag](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L108-L124)
- [Exported limma path](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L157-L169)
- [Condition-level aggregation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L34-L45)
- [Contrast-wise adjustment](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L100-L124)
- [Documented behavior](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/README.md#L33-L36)
- [LDV/LDV test](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-test_limma_customized.R#L158-L216)

## 4. MIS-PRV-MARK: Meaning of the cell map

The manual promises a per-cell imputation method and a row-level flag. For samples omitted from imputation because their condition label is missing, write-back keeps the original assay cells and fills their map positions with `"none"` regardless of assay content. The expansion test verifies that default. The evidence supports an imputation-status map, but does not establish the report’s interpretation that every `"none"` marks an observation. The row flag only summarizes whether any cell in a protein row was imputed.

- [Documented map semantics](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/impute_se.Rd#L49-L51)
- [Missing-condition exclusion](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L20-L33)
- [Write-back and row flag](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L108-L124)
- [Map expansion test](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-wrapper_imputation_helpers.R#L391-L409)
- [Map and row metadata assertions](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-impute_se.R#L53-L60)

## 5. MIS-STD-TEST: Correctness and edge-case tests

The main test sets the seed once before two successive calls and never compares their assays. The fixture does cover proteins missing within one condition, and its no-NA assertion exercises those cells. Each protein has an observation somewhere, and each condition has observations across the assay. The helper tests check a fixed fallback SD, a lower-bound inequality, and a method label. The pipeline asserts numeric output, absence of NA, and metadata presence. A separate filtering test asserts removal of an all-NA row, and the imputation manual illustrates an all-NA row without an expected-value assertion. These checks leave the combined G5.4 and G5.8c criterion unmet for imputation.

- [Imputation fixture and assertions](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-impute_se.R#L26-L61)
- [Helper assertions](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-wrapper_imputation_helpers.R#L360-L389)
- [Pipeline assertions](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-run_proteomics_pipeline.R#L71-L81)
- [All-missing row in filtering test](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-filter_se_missing.R#L35-L71)
- [All-missing row in manual example](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/impute_se.Rd#L55-L67)

## 6. matrix imputation: Assay imputation

The cited entry point calls mean and LDV fill helpers and writes the resulting assay into the returned object. Its manual describes the two passes over the quantification matrix, and the pipeline calls the same function.

- [Imputation entry point](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L249-L267)
- [Method documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/impute_se.Rd#L34-L51)
- [Pipeline call](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L292-L301)

## 7. left-censored imputation (e.g. down-shifted normal, minimum): LDV reference versus fill

The manual describes drawing a normal variate centered on the global or per-condition minimum and using it to replace a missing intensity. The report’s evidence ends at line 70, where the helper has only calculated the reference. The pinned implementation does offer LDV imputation, with the draw and replacement at lines 89–102. This outcome concerns the cited implementation range, which does not show the step claimed.

- [Report’s reference calculation citation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L62-L70)
- [Draw and replacement implementation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L89-L102)
- [Method documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/impute_se.Rd#L40-L47)

## 8. missingness-mechanism-specific imputation, chosen per value or per protein: Threshold-based selection

The cited helper selects cells for the within-condition mean by comparing the fraction of NAs in a protein-condition slice with the threshold. The manual sends residual NAs to LDV. This documents a switch based on observed missingness frequency. The cited code and documentation do not show that the tool infers a mechanism for individual missing values or proteins and chooses the method using that inference, as the feature row requires.

- [Missingness fraction and mean branch](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L38-L57)
- [Fill for residual NAs](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L89-L102)
- [Documented selection rule](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/impute_se.Rd#L34-L50)

The report’s blocking documentation discrepancy is also present at the pinned commit. The README points to a fixed `block` column, while the helper reads the column named by `block_var`, which defaults to `"donor_id"`. This is outside the missing-values criteria.

- [README blocking description](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/README.md#L43)
- [Configurable blocking column](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L79-L94)

# Not run

- Package code, tests, examples, builds, and installation were not run by design. Numerical behavior on all-missing input was assessed only from source and test assertions.
- The exact Codex harness version was unavailable in the supplied environment metadata.
