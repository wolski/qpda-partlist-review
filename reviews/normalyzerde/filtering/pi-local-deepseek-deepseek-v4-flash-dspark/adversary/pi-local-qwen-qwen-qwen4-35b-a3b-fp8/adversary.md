---
title: "normalyzerde — filtering: adversary review"
author: "wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: normalyzerde
  part: filtering
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: FLT-STD-DOC
      outcome: "confirmed"
      reason: "All filter functions are @keywords internal, filterOnlyNARows has no roxygen block and no man page, and the vignette uses leastRepCount=2 with no rule explanation. See 1."
    - criterion: FLT-UNB-LABELS
      outcome: "confirmed"
      reason: "filterLowRep is called with conditionCombs and getRowNAFilterContrast with minCount=2 in the ANOVA path; no independent filtering and no consequence documentation exists anywhere in the repo. See 2."
    - criterion: FLT-PRV-RECORD
      outcome: "confirmed"
      reason: "The filteringContrast and filteredDataMat slots have getters but no setters or assignments, and filterOnlyNARows records only a message; one sub-claim about the return path is inaccurate but the verdict stands. See 3."
    - criterion: FLT-STD-TEST
      outcome: "confirmed"
      reason: "Tests exist only for filterLowRep and getRowNAFilterContrast; getLowCountSampleFiltered and filterOnlyNARows are referenced nowhere in tests and there are no empty-input or all-missing edge cases. See 4."
  feature_checks:
    - label: filter by detection count per group
      outcome: "confirmed"
      reason: "filterLowRep (utils.R L186-203) and getRowNAFilterContrast (minCount=2 in calculateANOVAPValues) exist at the pinned commit and implement per-group detection-count filtering as documented. See 5."
    - label: sample filtering by minimum detection count
      outcome: "confirmed"
      reason: "getLowCountSampleFiltered (inputVerification.R L488-533) is wired to normalyzer via sampleAbundThres/omitLowAbundSamples, is documented, and no existing part row covers sample-level filtering. See 6."
  not_run:
    - "The tool's code was not installed or executed, consistent with the report; runtime behaviour of the filter return paths was re-checked by reading only."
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

- Components cloned: NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d (`git -C src/NormalyzerDE rev-parse HEAD` returned 172959e0bd190b656dd78f94e7cf3799df61f06d)
- Session read: the session (pi format, 141 lines) shows the reviewer cloned the repo at the pinned SHA, then listed and read via `read` or `nl -ba | sed -n`/`grep`: DESCRIPTION, NAMESPACE, README.md, vignettes/vignette.Rmd (L296-308), R/NormalyzerDE.R (L25-60, 190-262), R/NormalyzerDataset.R (L10-16), R/NormalyzerStatistics.R (L1-25, 215-330), R/analyzeResults.R (L290-400), R/calculateStatistics.R, R/inputVerification.R (L180-270, 470-540), R/outputUtils.R, R/preparsers.R, R/utils.R (L100-205), man/filterLowRep.Rd, man/findLowlyVariableFeaturesCVs.Rd, man/getLowCountSampleFiltered.Rd, man/getRowNAFilterContrast.Rd, tests/testthat/test_analyzeResults.R, test_calculateStatistics.R, test_inputVerification.R, test_utils.R, plus greps for filter-related names across R/, man/, tests/, vignettes/. Two `read` calls targeted R/filterLowRep.R and R/getLowCountSampleFiltered.R, which do not exist as separate files (those functions live in utils.R / inputVerification.R); the functions were read via the file ranges that do exist. Report-writing used `write`/`edit` on report.md and ruby/node/python one-liners to validate the report YAML — none of these ran the tool's code. No tool installation, no tool tests or scripts executed. Every evidence link cited in the report appears in the session as opened. No instruction-like or prompt-injection text was found in the repository.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

All four verdict checks are confirmed and both feature checks are confirmed; there are no false feature claims and no disputed verdicts. The reviewer opened every cited evidence link and ran no tool code. One sub-claim in the FLT-PRV-RECORD rationale ("the omitted matrix is not returned on the omission path") is contradicted by the cited code, which does return the omitted matrix, but the verdict itself rests on verified grounds (never-populated provenance slots, message-only records).

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| FLT-STD-DOC | ✗ | confirmed | Filter rules exist only in @keywords internal man pages; filterOnlyNARows has no roxygen and no man page; the vignette shows leastRepCount=2 with no rule description. See 1. |
| FLT-UNB-LABELS | ✗ | confirmed | Both group-label-dependent filters verified on their call paths; no independent filtering and no consequence documentation anywhere in the repo. See 2. |
| FLT-PRV-RECORD | ✗ | confirmed | filteringContrast/filteredDataMat slots have getters only, never assigned; filterOnlyNARows records a message only. One inaccurate sub-claim about the return path, verdict unaffected. See 3. |
| FLT-STD-TEST | ✗ | confirmed | Only filterLowRep and getRowNAFilterContrast have tests; the other two filters are untested and no edge-case tests exist. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| filter by detection count per group | confirmed | filterLowRep and getRowNAFilterContrast exist at the pinned commit, evidence and documentation links show the rule, and the label matches the behaviour. See 5. |
| sample filtering by minimum detection count | confirmed | getLowCountSampleFiltered is reachable from normalyzer via sampleAbundThres/omitLowAbundSamples, documented at NormalyzerDE.R L31-35, label is neutral, and no existing part row covers sample-level filtering. See 6. |

# Details

## 1. FLT-STD-DOC: filter rules documented only as internal pages, all-NA filter undocumented

Checked at the pinned commit: `filterLowRep` ([man/filterLowRep.Rd](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/filterLowRep.Rd#L5-L23), `\keyword{internal}` at L23), `getLowCountSampleFiltered` ([man/getLowCountSampleFiltered.Rd](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/getLowCountSampleFiltered.Rd#L5-L30), `\keyword{internal}` at L30) and `getRowNAFilterContrast` ([man/getRowNAFilterContrast.Rd](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/getRowNAFilterContrast.Rd#L5-L30), `\keyword{internal}` at L30) all carry the internal keyword, and the roxygen blocks in R/utils.R (L178-185) and R/inputVerification.R (L479-487) confirm it. `filterOnlyNARows` ([R/inputVerification.R#L256-L267](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L256-L267)) has no roxygen block (the preceding line is blank; the next roxygen starts at L269 for a different function) and no man/getRowNAFilter... style page exists for it — `ls man` shows no filterOnlyNARows.Rd. The vignette's only filter mention is the bare `leastRepCount=2` at [vignette.Rmd#L304](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L297-L305), and the README ([README.md#L72-L80](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L72-L80)) lists only normalisation/DE references. The report's cited ranges match the code. Verdict ✗ confirmed.

## 2. FLT-UNB-LABELS: group labels enter the filters, no accounting

`calculateContrasts` builds `conditionCombs` from the design's condition column (and condition-batch combination when batchCol is given) and passes it to `filterLowRep` ([R/NormalyzerStatistics.R#L224-L238](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L224-L238)); the function body counts non-NA values per group ([R/utils.R#L186-L203](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L186-L203)). `getRowNAFilterContrast` is called with `minCount=2` inside `calculateANOVAPValues` ([R/analyzeResults.R#L304-L309](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/analyzeResults.R#L304-L309)) and requires `nbrNonNA >= minCount` per replicate group ([R/utils.R#L107-L126](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L107-L126)). `leastRepCount` is documented only as "Minimum required replicate count" ([R/NormalyzerDE.R#L242](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L242)). A grep for "independent filter"/"indep" across R/, vignettes/ and README.md returns nothing, so no independent filtering or consequence documentation exists. Verdict ✗ confirmed.

## 3. FLT-PRV-RECORD: no record of removed items; provenance slots never populated

The `filteringContrast` and `filteredDataMat` slots are documented ([R/NormalyzerStatistics.R#L10-L13](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L10-L13)) and have getters (L117-119, L132-134), but a grep for `setReplaceMethod` and for slot assignments finds no setter and no assignment for either slot anywhere in R/ — the report's claim holds. `naFilterContrast` is computed locally at [R/NormalyzerStatistics.R#L250](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L250) and used only to place NA values in the result vectors (L324). `filterOnlyNARows` records removals only via a `message()` ([R/inputVerification.R#L256-L267](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L256-L267)). One inaccuracy: the report states "the omitted matrix is not returned on the omission path" of `getLowCountSampleFiltered`, but [R/inputVerification.R#L527-L532](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L527-L532) does return the omitted matrix as the function's last expression (via the `naSamplesOmittedDf` assignment); removed samples are still only named in a transient warning, not recorded with the rule in any output. Since the criterion requires a record with the rule and the never-populated provenance slots are verified, verdict ✗ is confirmed despite this sub-claim error.

## 4. FLT-STD-TEST: two filters tested, two untested, no edge cases

`filterLowRep` has a correctness test against a hand-built matrix with known output plus a `leastRep=0` trivial case ([tests/testthat/test_calculateStatistics.R#L6-L44](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_calculateStatistics.R#L6-L44)) and `getRowNAFilterContrast` a known TRUE/FALSE vector test ([tests/testthat/test_utils.R#L12-L23](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_utils.R#L12-L23)). A grep across tests/ for the four filter names returns hits only in those two files: `getLowCountSampleFiltered` and `filterOnlyNARows` appear nowhere in tests, and `test_inputVerification.R` contains no empty-input or all-missing edge-case tests. Verdict ✗ confirmed.

## 5. filter by detection count per group (found): exists and matches the label

`filterLowRep` at [R/utils.R#L186-L203](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L186-L203) keeps rows with at least `leastRep` non-NA values in every condition group, is invoked from `calculateContrasts` with `leastRep=leastRepCount` (R/NormalyzerStatistics.R L234-238), and `getRowNAFilterContrast` (minCount) is used in `calculateANOVAPValues` (R/analyzeResults.R L304-309). The cited evidence link shows the implementation and the documentation link ([man/filterLowRep.Rd#L5-L22](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/filterLowRep.Rd#L5-L22)) states the rule. The feature does per-group detection-count filtering as labelled. Confirmed.

## 6. sample filtering by minimum detection count (new feature): exists, documented, not a duplicate

`getLowCountSampleFiltered` ([R/inputVerification.R#L488-L533](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L488-L533)) counts non-NA values per sample column and stops/warns/omits samples below `threshold`; it is called from input verification (R/inputVerification.R L217) and wired to the exported `normalyzer` entry point via `sampleAbundThres`/`omitLowAbundSamples` (R/NormalyzerDE.R L93-94, L141-142), documented at [R/NormalyzerDE.R#L31-L35](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L31-L35). The label is neutral. The part's existing rows are "filter by q-value or score", "filter by number of peptides per protein", "filter by detection count across all samples" and "filter by detection count per group"; all describe filtering of features/rows, whereas this feature removes samples (columns) by their own detection count, so no existing row covers it. Confirmed.

# Not run

- The tool's code was not installed or executed (same as the report); all re-verification is by reading the pinned checkout, so runtime behaviour (e.g. the exact return path and warning formatting of `getLowCountSampleFiltered`) was assessed by code reading only.
- The online NormalyzerDE server / web UI at quantitativeproteomics.org is outside the cloned repository and was not inspected.