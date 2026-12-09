---
title: "normalyzerde — Filtering: AI-assisted part review"
author: "wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: normalyzerde
  part: filtering
  components:
    - name: NormalyzerDE
      repository: https://github.com/ComputationalProteomics/NormalyzerDE
      version: 172959e0bd190b656dd78f94e7cf3799df61f06d
      commit: 172959e0bd190b656dd78f94e7cf3799df61f06d
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: FLT-STD-DOC
      verdict: "✗"
      reason: "Filter rules are documented only as @keywords internal man pages; the all-NA row filter (filterOnlyNARows) is undocumented and the filter rules are not described in the user-facing vignette. See 1."
    - criterion: FLT-UNB-LABELS
      verdict: "✗"
      reason: "filterLowRep and getRowNAFilterContrast use group labels before testing, and the consequence for the test is neither documented nor accounted for (no independent filtering). See 2."
    - criterion: FLT-PRV-RECORD
      verdict: "✗"
      reason: "Removed samples/rows are not recorded with the rule that removed them; the filteringContrast and filteredDataMat slots are declared but never populated, and omitted samples are dropped without a record. See 3."
    - criterion: FLT-STD-TEST
      verdict: "✗"
      reason: "filterLowRep and getRowNAFilterContrast have correctness tests, but getLowCountSampleFiltered and filterOnlyNARows are untested and there are no edge-case tests for empty input or all-missing rows. See 4."
  features:
    - label: filter by q-value or score
      status: "not found"
    - label: filter by number of peptides per protein
      status: "not found"
    - label: filter by detection count across all samples
      status: "unclear"
      note: "filterOnlyNARows removes rows with all-NA values across all samples, but there is no configurable detection-count threshold across all samples, and this filter is undocumented, so the code only partly matches the row."
    - label: filter by detection count per group
      status: "found"
      implementation: "normalyzerDE / calculateContrasts with leastRepCount -> filterLowRep; also getRowNAFilterContrast (minCount) used in calculateANOVAPValues"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L186-L203"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/filterLowRep.Rd#L5-L22"
  new_features:
    - label: sample filtering by minimum detection count
      implementation: "normalyzer with sampleAbundThres / omitLowAbundSamples -> getLowCountSampleFiltered"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L488-L533"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L31-L35"
  defects:
    - summary: "filterLowRep @value claims it returns 'collDesignDf Reduced design matrix' but it returns a filtered copy of the input expression data frame."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/filterLowRep.Rd#L17-L19"
    - summary: "getRowNAFilterContrast is described as checking 'at least half values are present' but the implementation only requires nbrNonNA >= minCount per replicate group."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/getRowNAFilterContrast.Rd#L5-L8"
    - summary: "NormalyzerDataset slot filterrawdata is documented as 'low abundance rows are removed' but the code only selects sample columns, performing no abundance filtering."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDataset.R#L13-L14"
    - summary: "normalyzer documents sampleAbundThres as 'by default set to 15' but the function signature default is 5."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L34-L35"
  not_run:
    - "Nothing of NormalyzerDE was installed or executed; all evidence is source-traced from the checked-out commit."
    - "The online server / web UI at quantitativeproteomics.org is outside the cloned repository and was not inspected."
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

# Skill

qpda-review, from https://github.com/wolski/qpda-partlist-review at 2c63b1af1b4dad75cfd023c2ca8f2d67ddba5f95.

# Method

- Components cloned: NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d (`git rev-parse HEAD` returned 172959e0bd190b656dd78f94e7cf3799df61f06d).
- Commands run, verbatim, with their exit status:
  - `git init -q src/NormalyzerDE && git -C src/NormalyzerDE fetch -q --depth 1 https://github.com/ComputationalProteomics/NormalyzerDE 172959e0bd190b656dd78f94e7cf3799df61f06d && git -C src/NormalyzerDE checkout -q --detach FETCH_HEAD && git -C src/NormalyzerDE rev-parse HEAD` — exit 0
  - `ls -la src/NormalyzerDE`, `ls -la R`, `ls man`, `ls vignettes`, `find inst -type f`, `find tests -type f` — exit 0
  - `grep -rn "filterLowRep|getLowCountSampleFiltered|findLowlyVariableFeaturesCVs|getRowNAFilterContrast" R/` — exit 0
  - `grep -rni "filter" R/ vignettes/ man/ tests/` — exit 0
  - `grep -rni "q.value|qval|q-val|score|PEP|peptides per protein|num.*peptide|nPeptide" R/` — exit 0
  - `nl -ba R/utils.R`, `nl -ba R/inputVerification.R`, `nl -ba R/NormalyzerStatistics.R`, `nl -ba R/analyzeResults.R`, `nl -ba R/NormalyzerDataset.R`, `nl -ba R/NormalyzerDE.R`, `nl -ba vignettes/vignette.Rmd`, `nl -ba README.md`, `nl -ba man/*.Rd`, `nl -ba tests/testthat/*.R` — exit 0
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

NormalyzerDE does not present a distinct filtering workflow; its filtering is embedded in input validation (sample-level minimum-detection removal, all-NA row removal) and in the differential-expression step (per-group minimum-replicate row removal via `leastRepCount`). The part is only weakly claimed: there is no q-value/score or peptides-per-protein filter, and the four criteria are all unmet because the filter rules are under-documented, the group-label-based filters are not accounted for, removed items are not recorded, and the filters are only partly tested.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| FLT-STD-DOC | ✗ | Filter rules are documented only as @keywords internal man pages; the all-NA row filter (filterOnlyNARows) is undocumented and the rules are not described in the user-facing vignette. See 1. |
| FLT-UNB-LABELS | ✗ | filterLowRep and getRowNAFilterContrast use group labels before testing, and the consequence for the test is neither documented nor accounted for (no independent filtering). See 2. |
| FLT-PRV-RECORD | ✗ | Removed samples/rows are not recorded with the rule that removed them; the filteringContrast and filteredDataMat slots are declared but never populated, and omitted samples are dropped without a record. See 3. |
| FLT-STD-TEST | ✗ | filterLowRep and getRowNAFilterContrast have correctness tests, but getLowCountSampleFiltered and filterOnlyNARows are untested and there are no edge-case tests for empty input or all-missing rows. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| filter by q-value or score | not found | |
| filter by number of peptides per protein | not found | |
| filter by detection count across all samples | unclear | filterOnlyNARows removes all-NA rows; no configurable global detection-count threshold exists and it is undocumented |
| filter by detection count per group | found | [normalyzerDE / calculateContrasts `leastRepCount` -> `filterLowRep`](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L186-L203), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/filterLowRep.Rd#L5-L22) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| sample filtering by minimum detection count | [normalyzer `sampleAbundThres`/`omitLowAbundSamples` -> `getLowCountSampleFiltered`](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L488-L533) |

# Details

## 1. FLT-STD-DOC: each filter documented with its rule and a primary reference where applicable

The filtering that exists in NormalyzerDE is scattered across input validation and the DE step. The rules are given in roxygen comments and generated man pages, but the relevant functions are all marked `@keywords internal`, so the rules are not exposed in the user-facing documentation (README and vignette do not describe the filters beyond a single `leastRepCount=2` in the stepwise vignette). One filter, `filterOnlyNARows`, has no roxygen block at all and no man page. The package lists academic references, but they cover the normalisation methods, not any published filtering method (the filters are simple count thresholds, so no primary reference is strictly required).

- [`filterLowRep` rule (leastRep per group)](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/filterLowRep.Rd#L5-L22)
- [`getLowCountSampleFiltered` rule (threshold per sample)](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/getLowCountSampleFiltered.Rd#L5-L25)
- [`getRowNAFilterContrast` rule (minCount per replicate group)](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/getRowNAFilterContrast.Rd#L5-L24)
- [`filterOnlyNARows` (no roxygen, no man page)](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L256-L267)
- [package references cover normalisation, not filtering](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L72-L80)

Verdict ✗: the per-group, per-sample and per-group-replicate filter rules are documented only as internal functions, the all-NA row filter is undocumented, and the filtering rules are absent from the user-facing documentation.

## 2. FLT-UNB-LABELS: group labels before testing, and how the tool accounts for it

Two filters use group labels before any test. `filterLowRep`, invoked from `calculateContrasts`, keeps a row only when every condition group has at least `leastRepCount` non-NA values; the group labels come from `conditionCombs` (the design's condition column, and condition-batch combination when a batch is given). `getRowNAFilterContrast`, used inside `calculateANOVAPValues`, requires each replicate group to have at least `minCount` (2) non-NA values before running the ANOVA. Both are detection-count-per-group filters, so they are group-label-dependent.

The consequence is not documented: the tool does not explain that only features detectable in (at least) every group are carried into the test, and it does not implement any independent filtering or otherwise account for the resulting selection. The `leastRepCount` parameter is described only as "Minimum required replicate count", and the vignette uses it without explaining the consequence.

- [`filterLowRep` called with `conditionCombs` (group labels)](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L224-L238)
- [`filterLowRep` body uses groups to count per-group non-NA](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L186-L203)
- [`getRowNAFilterContrast` used with minCount=2 in ANOVA](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/analyzeResults.R#L304-L309)
- [`leastRepCount` documented only as "Minimum required replicate count"](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L242)
- [vignette uses leastRepCount with no consequence explained](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L297-L304)

Verdict ✗: group labels enter this step, and the tool neither documents the consequence for the test nor accounts for it.

## 3. FLT-PRV-RECORD: removed items recorded with the rule, and recoverable

Removed samples and rows are not recorded in the output. `getLowCountSampleFiltered` drops samples and only reports them in a `stop()`/`warning()` message; the omitted matrix is not returned on the omission path. `filterOnlyNARows` removes all-NA rows and only prints a count message. `calculateContrasts` computes `naFilterContrast` locally and uses it to place NA values in the result vectors, but the `filteringContrast` and `filteredDataMat` slots declared on `NormalyzerStatistics` are never assigned (there are getters but no setters and no assignment anywhere), so the rule that removed each row is not carried through to the output. There is no per-value provenance of what was removed.

- [`getLowCountSampleFiltered` reports via stop/warning only](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L507-L532)
- [`filterOnlyNARows` reports a count message only](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L256-L267)
- [`filteringContrast`/`filteredDataMat` slots declared](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L10-L13)
- [`naFilterContrast` is local, used only to set NA in results](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L250-L250)

Verdict ✗: no record of which value/feature/sample was removed by which rule is kept, and the declared provenance slots are never populated.

## 4. FLT-STD-TEST: filters tested against known results and edge cases

Two filters have correctness tests. `filterLowRep` is tested against a hand-built matrix with a known expected output and a `leastRep=0` trivial case; `getRowNAFilterContrast` is tested against a known TRUE/FALSE vector on example data. `getLowCountSampleFiltered` and `filterOnlyNARows` have no dedicated tests. There are no edge-condition tests for empty (zero-length) input or for all-missing rows/columns.

- [`filterLowRep` correctness test](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_calculateStatistics.R#L6-L44)
- [`getRowNAFilterContrast` correctness test](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_utils.R#L12-L23)
- A `grep -rn "getLowCountSampleFiltered|filterOnlyNARows|getRowNAFilterContrast|filterLowRep|calculateContrasts" tests/testthat/` returns references only in [test_utils.R](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_utils.R#L12-L23) and [test_calculateStatistics.R](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_calculateStatistics.R#L6-L44); `getLowCountSampleFiltered` and `filterOnlyNARows` are not referenced anywhere in the tests.

Verdict ✗: correctness tests exist for two of the four filters, but no tests cover empty input or all-missing rows, and two filters are untested.

# Defects noticed

- `filterLowRep` man page `@value` says it returns "collDesignDf Reduced design matrix", but the function returns a filtered copy of the input expression data frame. [man/filterLowRep.Rd#L17-L19](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/filterLowRep.Rd#L17-L19)
- `getRowNAFilterContrast` is documented as indicating "whether both at least half values are present", but the implementation only requires `nbrNonNA >= minCount` per replicate group. [man/getRowNAFilterContrast.Rd#L5-L8](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/getRowNAFilterContrast.Rd#L5-L8)
- `NormalyzerDataset` slot `filterrawdata` is documented as "Reduced raw data matrix where low abundance rows are removed", but the constructor only selects sample columns, with no abundance filtering. [R/NormalyzerDataset.R#L13-L14](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDataset.R#L13-L14) vs [R/NormalyzerDataset.R#L71-L72](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDataset.R#L71-L72)
- `normalyzer` documents `sampleAbundThres` as "by default set to 15", but the function signature default is 5. [R/NormalyzerDE.R#L34-L35](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L34-L35)

# Not run

- Nothing of NormalyzerDE was installed or executed; all evidence is source-traced from the checked-out commit, so the runtime behaviour of the filters (including the `getLowCountSampleFiltered` return path) was not confirmed.
- The online NormalyzerDE server / web UI at quantitativeproteomics.org is outside the cloned repository and was not inspected.
