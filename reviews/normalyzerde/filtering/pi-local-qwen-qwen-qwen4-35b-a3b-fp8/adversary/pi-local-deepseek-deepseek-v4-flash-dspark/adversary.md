---
title: "normalyzerde — Filtering: adversary review"
author: "qpda partlist maintainers (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: normalyzerde
  part: filtering
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: FLT-STD-DOC
      outcome: "confirmed"
      reason: "Every filter's rule is documented (filterLowRep and getLowCountSampleFiltered in roxygen/man, filterOnlyNARows in NEWS) and none implements a published method needing a primary reference; the tool cites its own publication in the README. See 1."
    - criterion: FLT-UNB-LABELS
      outcome: "confirmed"
      reason: "filterLowRep is driven by condition (and optionally batch) labels built in calculateContrasts, and neither the consequence for the test nor any accounting is documented or present. See 2."
    - criterion: FLT-PRV-RECORD
      outcome: "confirmed"
      reason: "No output records the rule that removed a feature or sample; the slots documented to record filtering (filteredDataMat, filteringContrast) are absent from the class and never assigned. See 3."
    - criterion: FLT-STD-TEST
      outcome: "confirmed"
      reason: "Only filterLowRep and getRowNAFilterContrast have known-result tests; the sample filter, the all-NA-row filter and the cited edge cases are untested. See 4."
  feature_checks:
    - label: filter by detection count per group
      outcome: "confirmed"
      reason: "calculateContrasts(leastRepCount=) / normalyzerDE(leastRepCount=) drives filterLowRep, which keeps a row only if every condition group has at least leastRep non-NA values; the cited evidence and documentation show it. See 5."
    - label: removal of samples with too few valid values
      outcome: "confirmed"
      reason: "normalyzer(omitLowAbundSamples=, sampleAbundThres=) maps to getLowCountSampleFiltered, which drops sample columns below the threshold; the evidence and documentation lines show it and no existing filtering row covers it. See 6."
  not_run:
    - "No tool code was executed (per ground rules): the test assertions were read, not run, so whether they pass at this commit was not checked, and runtime behaviour (e.g. getLowCountSampleFiltered's exact return path) was verified statically only."
    - "The online server (quantitativeproteomics.org/normalyzerde) and the external input-format help page linked from the README were not inspected; they are outside the repository."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: normalyzerde
> Part: filtering
> Components, each to be cloned at the given version:
> - NormalyzerDE: https://github.com/ComputationalProteomics/NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d
- Session read: the review session (pi JSONL, 100 messages) cloned NormalyzerDE via `git init/fetch/checkout`, then ran read-only inspection: `ls` of the repo and `R/`, `tests/testthat/`, `vignettes/`, `man/`; `grep -rn -i filter` over `R/`, `vignettes/`, `README.md`, `NEWS`; targeted greps for `filteredDataMat|filteringContrast` (exit 1, no matches outside NormalyzerStatistics.R), `getLowCountSampleFiltered`, `filterOnlyNARows`, `qvalue`, `leastRep`; `nl -ba`/`sed -n` reads of `R/utils.R`, `R/inputVerification.R`, `R/NormalyzerStatistics.R`, `R/NormalyzerDE.R`, `R/NormalyzerDataset.R`, `R/calculateStatistics.R`, `R/outputUtils.R`, `R/analyzeResults.R`, `R/NormalyzerResults.R`, `vignettes/vignette.Rmd`, `man/filterLowRep.Rd`, `man/getLowCountSampleFiltered.Rd`, `man/getRowNAFilterContrast.Rd`, `man/NormalyzerStatistics.Rd`, `NEWS`, `tests/testthat/test_calculateStatistics.R`, `tests/testthat/test_utils.R`, `tests/testthat/test_inputVerification.R`; `read` of `R/utils.R`, `R/NormalyzerDataset.R`, `R/NormalyzerStatistics.R`, `R/calculateStatistics.R`, `tests/testthat/test_calculateStatistics.R`, `tests/testthat/test_utils.R`; `cat README.md`; `python3` to parse the report YAML; `env`, `date -u +%F`, `pi --version`. No R, no install, no test run.
- Prompt check: passed (quoted from `input/prompt_check.txt`: "passed: the session's first user message equals the rendered prompt").

# Headline

All four verdicts in the report are confirmed by the code at the pinned commit; the report's two checked findings (the "filter by detection count per group" feature and the new "removal of samples with too few valid values" feature) are both confirmed. No false feature claims were found. The only minor imprecision is that the FLT-STD-DOC reason says every filter rule is in "roxygen/man pages", whereas the all-NA-row filter `filterOnlyNARows` is documented only in NEWS; this does not change the verdict because the rule is nonetheless documented and no published method is implemented.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| FLT-STD-DOC | ✓ | confirmed | Rules documented (filterLowRep/getLowCountSampleFiltered in roxygen+man, filterOnlyNARows in NEWS); no published method; README cites the primary publication. See 1. |
| FLT-UNB-LABELS | ✗ | confirmed | filterLowRep is fed condition/batch combinations from calculateContrasts; consequence for the test is neither documented nor accounted for. See 2. |
| FLT-PRV-RECORD | ✗ | confirmed | No rule is recorded with any removal; the documented recording slots do not exist and are never assigned. See 3. |
| FLT-STD-TEST | ✗ | confirmed | Only filterLowRep and getRowNAFilterContrast have known-result tests; the sample filter, the all-NA-row filter and the edge cases are untested. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| filter by detection count per group | confirmed | Exists and does what the label says; evidence and documentation lines show it. See 5. |
| removal of samples with too few valid values | confirmed | Exists and does what the label says; not covered by an existing filtering row. See 6. |

# Details

## 1. FLT-STD-DOC: filters are documented with their rules

I confirmed each filter's rule is documented. `calculateContrasts` documents `leastRepCount` ("Least replicates in each group to be retained for contrast calculations", [NormalyzerStatistics.R L198-L199](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L198-L199)); `normalyzerDE` documents it ("Minimum required replicate count", [NormalyzerDE.R L242](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L242)); the vignette shows `leastRepCount=2` in the DE workflow ([vignette.Rmd L304](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L304)); `filterLowRep` spells out the rule in roxygen ([utils.R L178-L185](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L178-L185)) and man ([filterLowRep.Rd L14-L15](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/filterLowRep.Rd#L14-L15)); `getLowCountSampleFiltered` is documented in roxygen ([inputVerification.R L479-L487](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L479-L487)) and man ([getLowCountSampleFiltered.Rd L1-L30](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/getLowCountSampleFiltered.Rd#L1-L30)), and its user-facing options `omitLowAbundSamples`/`sampleAbundThres` are documented on `normalyzer` ([NormalyzerDE.R L31-L35](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L31-L35)). The one nuance: `filterOnlyNARows` has no roxygen block or man page (it is not exported), but its rule ("If full rows contains only NA values they are filtered and a warning is generated") is documented in NEWS ([NEWS L177](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/NEWS#L177)), so it is still documented with its rule. No filter implements a named published method, so no per-method primary reference is expected, and the tool cites its own primary publication in the README ([README L27-L32](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L27-L32)). The verdict ✓ holds.

## 2. FLT-UNB-LABELS: the main filter uses group labels without accounting for the consequence

Confirmed. `calculateContrasts` builds `conditionCombs` from the condition column, pasted with the batch column when `batchCol` is given ([NormalyzerStatistics.R L224-L231](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L224-L231)), and passes it to `filterLowRep` ([NormalyzerStatistics.R L234-L238](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L234-L238)), which keeps a row only if every condition group holds at least `leastRepCount` non-NA values ([utils.R L186-L203](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L186-L203)). The retained-row contrast is built from `rownames(dataMat) %in% rownames(dataMatNAFiltered)` ([NormalyzerStatistics.R L250](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L250)) and statistics for filtered rows are left `NA` ([NormalyzerStatistics.R L322-L325](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L322-L325)). A search for "independent filt", "consequence" or any treatment of the selection effect found nothing in `R/`, `man/`, `vignettes/` or `README.md`. The label-free filters (`filterOnlyNARows`, `getLowCountSampleFiltered`) indeed do not use group labels. The verdict ✗ holds.

## 3. FLT-PRV-RECORD: removals are not recorded with their rule

Confirmed. For features, `generateAnnotatedMatrix` builds the output from the full `dataMat(nst)` plus per-contrast statistics that are `NA` for filtered rows ([calculateStatistics.R L94-L108](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L94-L108), [NormalyzerStatistics.R L322-L325](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L322-L325)), so rows are recoverable but the rule/threshold is not recorded. The documented slots `filteredDataMat` ("Filtered matrix with low-count rows removed") and `filteringContrast` ("Vector showing which entries are filtered (due to low count)") appear in the roxygen and man pages ([NormalyzerStatistics.R L10-L13](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L10-L13), [man/NormalyzerStatistics.Rd L33-L38](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/NormalyzerStatistics.Rd#L33-L38)) but are absent from the class representation ([NormalyzerStatistics.R L22-L37](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L22-L37)) and never assigned anywhere; only the getters reference them ([NormalyzerStatistics.R L117-L119, L132-L134](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L117-L134)), and a grep for assignments outside the getters returns nothing. For samples, `getLowCountSampleFiltered` only warns/errors and drops the columns ([inputVerification.R L488-L533](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L488-L533)); the design matrix is subset to retained samples ([inputVerification.R L224](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L224)) and the written raw-data file is built from `filterrawdata(nds)`, which is subset to the retained sample columns ([outputUtils.R L81-L88](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/outputUtils.R#L81-L88), [NormalyzerDataset.R L71-L72](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDataset.R#L71-L72)). For all-NA rows, `filterOnlyNARows` emits a count message and drops rows with no persistent record ([inputVerification.R L256-L267](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L256-L267)). The verdict ✗ holds.

## 4. FLT-STD-TEST: only two of the filters have tests

Confirmed. `filterLowRep` is tested against a hand-built matrix with known output, including a `leastRep=0` pass-through case ([test_calculateStatistics.R L6-L44](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_calculateStatistics.R#L6-L44)), and `getRowNAFilterContrast` is tested against a stored example with a known contrast vector ([test_utils.R L12-L23](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_utils.R#L12-L23)). No test references `getLowCountSampleFiltered`, `filterOnlyNARows`, `omitLowAbundSamples` or `sampleAbundThres` (a grep over `tests/` returns no matches), and `test_inputVerification.R` only covers `setupRawDataObject` ([test_inputVerification.R L22-L41](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_inputVerification.R#L22-L41)). No test exercises the `stop` when zero rows remain after `filterLowRep` ([NormalyzerStatistics.R L240-L248](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L240-L248)) or the empty-input / all-NA edge cases (a grep for "No rows remained", "zero rows", "all NA", "empty" in `tests/testthat/` returns nothing). The verdict ✗ holds.

## 5. filter by detection count per group: confirmed

The feature exists and does what the label says. `calculateContrasts` (leastRepCount=) and `normalyzerDE` (leastRepCount=) both feed `filterLowRep`, which retains a row only if every condition group has at least `leastRep` non-NA values ([NormalyzerStatistics.R L234-L238](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L234-L238), [utils.R L186-L203](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L186-L203), [NormalyzerDE.R L270, L307](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L270)). The cited evidence and documentation lines show it ([NormalyzerStatistics.R L233-L250](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L233-L250), [vignette.Rmd L297-L305](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L297-L305), [NormalyzerDE.R L242](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L242)). Confirmed.

## 6. removal of samples with too few valid values: confirmed

The proposed new feature exists and does what the label says. `normalyzer(omitLowAbundSamples=, sampleAbundThres=)` passes `threshold=sampleAbundThres` and `stopIfTooFew=!omitLowAbundSamples` to `getVerifiedNormalyzerObject` ([NormalyzerDE.R L138-L147](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L138-L147)), which calls `getLowCountSampleFiltered` ([inputVerification.R L217-L222](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L217-L222)); that function drops the sample columns whose non-NA count is below `threshold`, warning instead of stopping when `omitLowAbundSamples` is set ([inputVerification.R L488-L533](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L488-L533)). The evidence and documentation lines show it ([NormalyzerDE.R L31-L35](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L31-L35), [getLowCountSampleFiltered.Rd L1-L30](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/getLowCountSampleFiltered.Rd#L1-L30)). The label is neutral and descriptive, and no existing filtering row ("filter by q-value or score", "filter by number of peptides per protein", "filter by detection count across all samples", "filter by detection count per group") covers sample-level removal, so it is not a duplicate. Confirmed.

# Not run

- No tool code was executed (per ground rules): the test assertions were read, not run, so whether they pass at this commit was not checked, and runtime behaviour (e.g. `getLowCountSampleFiltered`'s exact return path) was verified statically only.
- The online server (quantitativeproteomics.org/normalyzerde) and the external input-format help page linked from the README were not inspected; they are outside the repository.
