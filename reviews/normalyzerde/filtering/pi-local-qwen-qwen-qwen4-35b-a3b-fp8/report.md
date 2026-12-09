---
title: "normalyzerde — Filtering: AI-assisted part review"
author: "qpda partlist maintainers (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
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
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: FLT-STD-DOC
      verdict: "✓"
      reason: "Each filter's rule is documented in roxygen/man pages and, for the user-facing options, in the pipeline parameter docs and vignette; none implements a named published method. See 1."
    - criterion: FLT-UNB-LABELS
      verdict: "✗"
      reason: "The main feature filter uses group (and optionally batch) labels, but the tool does not document the consequence for the test nor account for it (no independent-filtering treatment). See 2."
    - criterion: FLT-PRV-RECORD
      verdict: "✗"
      reason: "Removed rows survive only implicitly as NA statistics with no recorded rule; removed samples appear only in transient messages; the slots documented to record filtering do not exist in the class. See 3."
    - criterion: FLT-STD-TEST
      verdict: "✗"
      reason: "filterLowRep and getRowNAFilterContrast have known-result tests, but the sample filter and the all-NA-row filter are untested and no edge-case (zero-length, all-NA) test exists for the filter entry points. See 4."
  features:
    - label: filter by q-value or score
      status: "not found"
    - label: filter by number of peptides per protein
      status: "not found"
    - label: filter by detection count across all samples
      status: "unclear"
      implementation: "filterOnlyNARows (called from getVerifiedNormalyzerObject)"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L256-L267"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/NEWS#L177"
      note: "filterOnlyNARows removes rows whose detection count across all samples is zero — a fixed count=0 rule, not a user-settable detection-count threshold. No configurable all-sample count filter exists, so it is undecided whether this row is offered."
    - label: filter by detection count per group
      status: "found"
      implementation: "calculateContrasts(leastRepCount=) / normalyzerDE(leastRepCount=), implemented by filterLowRep"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L233-L250; https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L186-L203"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L297-L305; https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L242"
  new_features:
    - label: "removal of samples with too few valid values"
      implementation: "normalyzer(omitLowAbundSamples=, sampleAbundThres=), implemented by getLowCountSampleFiltered"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L488-L533"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L31-L35; https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/getLowCountSampleFiltered.Rd#L1-L30"
  defects:
    - summary: "The filterrawdata slot is documented as a 'Reduced raw data matrix where low abundance rows are removed', but the constructor only subsets columns; no rows are ever removed."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDataset.R#L13-L14 and #L71-L72"
    - summary: "NormalyzerStatistics documents slots filteredDataMat and filteringContrast ('record which entries are filtered') and defines getters for them, but the slots are absent from the class representation and never assigned; the getters would error if called."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L10-L13 and #L22-L37 and #L117-L119 and #L132-L134"
    - summary: "getRowNAFilterContrast's summary claims it marks rows where 'at least half values are present', but the code requires at least minCount non-NA values per group (default 1, not half)."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L98-L99 and #L107-L126"
    - summary: "filterLowRep's @return documents 'collDesignDf Reduced design matrix', but the function returns a filtered expression data frame."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L184 and #L201-L202"
    - summary: "getLowCountSampleFiltered's @return documents 'None' but the function returns the (possibly column-subset) data matrix; and the sampleAbundThres parameter doc says the default is 15 while normalyzer()'s signature default is 5."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L486-L488; https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L34-L35 and #L94"
  not_run:
    - "No code was executed: the test assertions were read, not run, so whether they pass at this commit was not checked."
    - "The online server (quantitativeproteomics.org/normalyzerde) and the external help page linked from the README were not inspected; they are outside the repository."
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

qpda-review, from local plugin (skill directory `<repository>/skills/qpda-review`).

# Method

- Components cloned: NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d
- Commands run, verbatim, with their exit status:
  - `git init -q src/NormalyzerDE && git -C src/NormalyzerDE fetch -q --depth 1 https://github.com/ComputationalProteomics/NormalyzerDE 172959e0bd190b656dd78f94e7cf3799df61f06d && git -C src/NormalyzerDE checkout -q --detach FETCH_HEAD && git -C src/NormalyzerDE rev-parse HEAD` (exit 0)
  - `ls src/NormalyzerDE`, `ls src/NormalyzerDE/R`, `ls src/NormalyzerDE/tests`, `ls src/NormalyzerDE/tests/testthat`, `ls src/NormalyzerDE/vignettes src/NormalyzerDE/inst` (exit 0)
  - `grep -rn -i "filter" src/NormalyzerDE --include="*.R" --include="*.Rmd" --include="*.md" -l` and further targeted `grep -rn`/`grep -n` over `R/`, `man/`, `vignettes/`, `tests/testthat/`, `README.md`, `NEWS` (exit 0; one grep for `filteredDataMat|filteringContrast` outside NormalyzerStatistics.R returned exit 1, i.e. no matches)
  - `nl -ba` reads of `R/utils.R`, `R/inputVerification.R`, `R/NormalyzerStatistics.R`, `R/NormalyzerDE.R`, `R/NormalyzerDataset.R`, `R/calculateStatistics.R`, `R/outputUtils.R`, `R/analyzeResults.R`, `vignettes/vignette.Rmd`, `man/filterLowRep.Rd`, `man/getLowCountSampleFiltered.Rd`, `man/getRowNAFilterContrast.Rd`, `man/NormalyzerStatistics.Rd`, `tests/testthat/test_calculateStatistics.R`, `tests/testthat/test_utils.R`, `NEWS` (exit 0)
  - `cat src/NormalyzerDE/README.md` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

NormalyzerDE's filtering consists of a group-aware per-group detection-count filter applied before the differential-expression contrasts (`filterLowRep` via `calculateContrasts(leastRepCount=)`), a fixed removal of all-NA rows at input, and a sample-level valid-value-count check (`getLowCountSampleFiltered`, exposed as `omitLowAbundSamples`/`sampleAbundThres`). The rules are documented and two of the filters have known-result tests, but the main filter uses group labels without documenting any consequence for the test, removed features and samples are not recorded with the rule that removed them, and the class slots documented for recording filtering do not exist.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| FLT-STD-DOC | ✓ | Filter rules are documented in roxygen docstrings, man pages and the vignette; none is a named published method. See 1. |
| FLT-UNB-LABELS | ✗ | The per-group filter uses condition (and optionally batch) labels; the consequence for the test is neither documented nor accounted for. See 2. |
| FLT-PRV-RECORD | ✗ | No output records which rule removed a feature or sample; the documented recording slots do not exist. See 3. |
| FLT-STD-TEST | ✗ | Only `filterLowRep` and `getRowNAFilterContrast` are tested; the sample filter, the all-NA-row filter and the edge cases are untested. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| filter by q-value or score | not found | |
| filter by number of peptides per protein | not found | |
| filter by detection count across all samples | unclear | [filterOnlyNARows](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L256-L267) removes rows with zero detections across all samples (fixed count=0 rule, not user-settable); no configurable all-sample count filter exists. |
| filter by detection count per group | found | [calculateContrasts(leastRepCount=)](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L233-L250) via [filterLowRep](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L186-L203), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L297-L305) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| removal of samples with too few valid values | [normalyzer(omitLowAbundSamples=, sampleAbundThres=)](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L488-L533), [parameter docs](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L31-L35) |

# Details

## 1. FLT-STD-DOC: filters are documented with their rules

The filtering entry points are documented where they are used. `calculateContrasts` documents `leastRepCount` as "Least replicates in each group to be retained for contrast calculations" ([NormalyzerStatistics.R L198-L199](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L198-L199)); `normalyzerDE` documents it as "Minimum required replicate count" ([NormalyzerDE.R L242](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L242)) and the vignette shows `leastRepCount=2` in the differential-expression workflow ([vignette.Rmd L297-L305](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L297-L305)). The implementing rule is spelled out in [filterLowRep](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L186-L203) (a row is kept only if every condition group has at least `leastRep` non-NA values) with a man page ([filterLowRep.Rd](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/filterLowRep.Rd#L1-L23)). The sample filter `getLowCountSampleFiltered` has a man page and its user-facing options `omitLowAbundSamples`/`sampleAbundThres` are documented on `normalyzer` ([NormalyzerDE.R L31-L35](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L31-L35)). None of the filters implements a named published method, so no per-method primary reference is expected; the tool cites its own primary publication in the README. Docstring inaccuracies noticed (wrong `@return` texts, a misleading summary line, a default value stated differently in two places) are listed under Defects noticed and do not change this verdict per the skill's design-not-defects rule.

- [calculateContrasts parameter documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L198-L199)
- [filterLowRep implementation and docstring](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L178-L203)
- [getLowCountSampleFiltered man page](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/getLowCountSampleFiltered.Rd#L1-L30)
- [normalyzer option documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L31-L35)

## 2. FLT-UNB-LABELS: the main filter uses group labels without accounting for the consequence

The only feature-level filter that reaches the differential-expression test is group-aware. `calculateContrasts` builds `conditionCombs` from the condition column (pasted with the batch column when `batchCol` is given) and passes it to `filterLowRep`, which keeps a row only if every condition combination holds at least `leastRepCount` non-NA values ([NormalyzerStatistics.R L224-L238](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L224-L238), [utils.R L186-L203](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L186-L203)). Filtering on the same labels used for testing conditions the p-values and the Benjamini–Hochberg adjustment computed afterwards, but nowhere in the roxygen docs, man pages or vignette is this consequence documented, and the code contains no treatment of it (no independent-filtering step, no flag, no note); statistics for filtered rows are simply left `NA` ([NormalyzerStatistics.R L322-L325](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L322-L325)). The criterion allows group-aware filters but requires the tool to document and account for the consequence; neither is done, so the verdict is ✗. The label-free filters (`filterOnlyNARows`, the sample-level count check) do not raise this issue.

- [filterLowRep called with condition/batch combinations](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L224-L250)
- [results assigned only to retained rows, filtered rows stay NA](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L322-L325)

## 3. FLT-PRV-RECORD: removals are not recorded with their rule

No output records that a filter removed anything. For features: `filterLowRep` drops rows before testing, but the written annotated matrix is built from the full `dataMat` with `NA` statistics where rows were filtered ([calculateStatistics.R generateAnnotatedMatrix](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L79-L118), [NormalyzerStatistics.R L322-L325](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L322-L325)) — so filtered rows are recoverable by inspection, but neither the rule nor the threshold is recorded with them. The class documentation promises exactly such a record — slots `filteredDataMat` ("Filtered matrix with low-count rows removed") and `filteringContrast` ("Vector showing which entries are filtered (due to low count)") — but those slots are absent from the class representation and never assigned; the getters that would expose them are dead code that would error if called ([NormalyzerStatistics.R L10-L13, L22-L37, L117-L119, L132-L134](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L10-L37)). For samples: `getLowCountSampleFiltered` only emits an error/warning message listing the offending samples and drops the columns; the design matrix is subset and the written raw-data file is built from `filterrawdata(nds)`, which excludes the omitted samples ([inputVerification.R L217-L224](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L217-L224), [outputUtils.R L81-L88](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/outputUtils.R#L81-L88)) — removed samples are not recoverable from any output. For all-NA rows: `filterOnlyNARows` emits a count message and drops rows with no persistent record ([inputVerification.R L256-L267](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L256-L267)).

- [filterOnlyNARows drops rows with only a message](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L256-L267)
- [omitted-sample columns dropped from the matrix and design](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L217-L224)
- [documented-but-nonexistent filtering recording slots](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L10-L37)

## 4. FLT-STD-TEST: only two of the filters have tests

`filterLowRep` is tested against a hand-built matrix with known expected output, including a `leastRep=0` pass-through case ([test_calculateStatistics.R L6-L44](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_calculateStatistics.R#L6-L44)), and `getRowNAFilterContrast` is tested against a stored example dataset with a known contrast vector ([test_utils.R L12-L23](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_utils.R#L12-L23)). Beyond those, there is no test coverage of the filtering: `getLowCountSampleFiltered` (the sample filter, including its error/warning branches and column dropping) has no test — a grep over `tests/` finds no reference to it; `filterOnlyNARows` (the all-NA-row filter) likewise has none; and no test exercises the edge conditions the criterion cites — the `stop` when zero rows remain after `filterLowRep` ([NormalyzerStatistics.R L240-L248](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L240-L248)) is untested, and no filter is tested with zero-length input or all-NA rows as input. Since the sample filter and the all-NA-row filter are untested and no edge-case test exists, the verdict is ✗ (the two tested functions meet G5.4 for known results).

- [filterLowRep known-result test](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_calculateStatistics.R#L6-L44)
- [getRowNAFilterContrast known-result test](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_utils.R#L12-L23)
- [the full test suite directory, in which no test references getLowCountSampleFiltered or filterOnlyNARows](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_inputVerification.R#L1-L22)

# Defects noticed

- The `filterrawdata` slot of `NormalyzerDataset` is documented as "Reduced raw data matrix where low abundance rows are removed" ([NormalyzerDataset.R L13-L14](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDataset.R#L13-L14)), but the constructor only subsets columns to the sample names and never removes rows ([NormalyzerDataset.R L71-L72](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDataset.R#L71-L72)).
- `NormalyzerStatistics` documents slots `filteredDataMat` and `filteringContrast` ([NormalyzerStatistics.R L10-L13](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L10-L13), also in [man/NormalyzerStatistics.Rd L33, L37-L38](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/NormalyzerStatistics.Rd#L33-L38)) and defines getters reading them ([L117-L119, L132-L134](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L117-L134)), but the slots are absent from the class representation ([L22-L37](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L22-L37)) and never assigned anywhere in the package.
- `getRowNAFilterContrast`'s summary says it indicates rows where "at least half values are present" ([utils.R L98-L99](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L98-L99)), but the code requires at least `minCount` (default 1) non-NA values per group ([utils.R L107-L126](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L107-L126)); "half" appears nowhere in the code.
- `filterLowRep`'s `@return` documents "collDesignDf Reduced design matrix" ([utils.R L184](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L184)) but the function returns a filtered expression data frame ([utils.R L201-L202](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L201-L202)); the same wrong text is rendered in its man page.
- `getLowCountSampleFiltered`'s `@return` documents "None" ([inputVerification.R L486-L488](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L486-L488)) but it returns the data matrix; and the `sampleAbundThres` parameter doc says the default is 15 ([NormalyzerDE.R L34-L35](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L34-L35)) while the `normalyzer` signature default is 5 ([NormalyzerDE.R L94](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L94)).

# Not run

- No code was executed: the test assertions were read, not run, so whether they pass at this commit was not checked.
- The online server (quantitativeproteomics.org/normalyzerde) and the external input-format help page linked from the README were not inspected; they are outside the repository.
- The git history between the Bioconductor release and this commit was not examined; only the single pinned commit was checked out.