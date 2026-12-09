---
title: "normalyzerde — Filtering: AI-assisted part review"
author: "witold (AI-assisted, claude-code / claude-opus-5-5)"
date: 2026-12-08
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
  harness: claude-code (version not recorded)
  model: claude-opus-5-5
  skill: qpda-review
  verdicts:
    - criterion: FLT-STD-DOC
      verdict: "✗"
      reason: "leastRepCount and sampleAbundThres/omitLowAbundSamples have one-line parameter docs; the all-NA row filter is documented only in NEWS, the batch-combination behaviour of leastRepCount is undocumented, and no filter cites a reference. See 1."
    - criterion: FLT-UNB-LABELS
      verdict: "✗"
      reason: "filterLowRep uses the condition (or condition×batch) labels to keep features with at least leastRepCount values in every group; no documentation of the consequence for the test and no independent-filtering adjustment. See 2."
    - criterion: FLT-PRV-RECORD
      verdict: "✗"
      reason: "Rows removed by leastRepCount stay in the stats table with NA statistics, but no column names the rule; all-NA rows and omitted samples are dropped from outputs with only a message/warning. See 3."
    - criterion: FLT-STD-TEST
      verdict: "✗"
      reason: "filterLowRep has a known-result test (including leastRep=0) but no empty-input or all-missing-row test; filterOnlyNARows and getLowCountSampleFiltered have no tests. See 4."
  features:
    - label: filter by q-value or score
      status: "not found"
    - label: filter by number of peptides per protein
      status: "not found"
    - label: filter by detection count across all samples
      status: "unclear"
      implementation: "automatic in normalyzer() / getVerifiedNormalyzerObject() via internal filterOnlyNARows()"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L256-L267"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/NEWS#L177"
      note: "Only rows with zero detections across all samples are removed, with a fixed threshold the user cannot change; no option and no user-facing documentation beyond a NEWS entry, so it only partly matches a configurable detection-count filter."
    - label: filter by detection count per group
      status: "found"
      implementation: "normalyzerDE(leastRepCount=), calculateContrasts(leastRepCount=) via internal filterLowRep()"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L186-L203"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/calculateContrasts.Rd#L46-L47"
  new_features:
    - label: "filter samples by number of detected features"
      implementation: "normalyzer(sampleAbundThres=, omitLowAbundSamples=), getVerifiedNormalyzerObject(threshold=, omitSamples=) via internal getLowCountSampleFiltered()"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L488-L533"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzer.Rd#L51-L56"
  defects:
    - summary: "sampleAbundThres is documented as 'by default set to 15' but normalyzer() defaults it to 5."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L34-L35"
    - summary: "After omitting low-count samples, the replicate checks receive the unfiltered groups vector, so they do not reflect the omitted samples."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L217-L239"
    - summary: "NormalyzerStatistics documents slots filteredDataMat and filteringContrast (with accessors) that the class definition does not contain."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L10-L37"
    - summary: "filterLowRep's @return says 'Reduced design matrix' but the function returns the filtered data rows."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L178-L203"
  not_run:
    - "No code was executed; the actual contents of written output files (e.g. *_stats.tsv) were inferred from the code that builds them, not observed."
    - "Behaviour of the NA-padding assignment in calculateContrasts when trailing rows are filtered was not checked (would require execution)."
    - "Harness version was not recorded (only git and read-only inspection commands were allowed)."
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

qpda-review, from local plugin (commit not known).

# Method

- Components cloned: NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d
- Commands run, verbatim, with their exit status:
  - `git init -q src/NormalyzerDE && git -C src/NormalyzerDE fetch -q --depth 1 https://github.com/ComputationalProteomics/NormalyzerDE 172959e0bd190b656dd78f94e7cf3799df61f06d && git -C src/NormalyzerDE checkout -q --detach FETCH_HEAD && git -C src/NormalyzerDE rev-parse HEAD` (0)
  - `find src/NormalyzerDE -type f -not -path "*/.git/*"` (0)
  - `grep -rn -i -E "filter|leastRepCount|sampleCountFilter|requireReplicate|naFilter|lowCount" src/NormalyzerDE/R src/NormalyzerDE/vignettes src/NormalyzerDE/README.md src/NormalyzerDE/tests src/NormalyzerDE/NEWS` (0)
  - `nl -ba src/NormalyzerDE/R/utils.R | sed -n 90,205p` (0)
  - `nl -ba src/NormalyzerDE/R/inputVerification.R | sed -n 160,290p`, `... sed -n 470,540p`, `... sed -n 540,625p` (0)
  - `nl -ba src/NormalyzerDE/R/NormalyzerDE.R | sed -n 1,330p` (0)
  - `nl -ba src/NormalyzerDE/R/NormalyzerDataset.R | sed -n 1,100p` (0)
  - `nl -ba src/NormalyzerDE/R/NormalyzerStatistics.R | sed -n 1,60p`, `... sed -n 190,345p` (0)
  - `grep -n -i -E "NA|filter|leastRep|replicate|sampleAbund|omitLow|threshold|remov|omit" src/NormalyzerDE/vignettes/vignette.Rmd` (0)
  - `grep -n -A40 "^generateAnnotatedMatrix\|generateAnnotatedMatrix <-" src/NormalyzerDE/R/*.R` (0)
  - `nl -ba src/NormalyzerDE/tests/testthat/test_calculateStatistics.R | sed -n 1,45p` (0)
  - `nl -ba src/NormalyzerDE/tests/testthat/test_utils.R | sed -n 1,30p` (0)
  - `grep -n -i -E "LowCount|OnlyNA|omit|getVerifiedNormalyzerObject|NA" src/NormalyzerDE/tests/testthat/test_inputVerification.R` (0)
  - `nl -ba src/NormalyzerDE/R/analyzeResults.R | sed -n 280,330p` (0)
  - `grep -n -i -E "filter|NA|replicate|leastRep" src/NormalyzerDE/README.md src/NormalyzerDE/man/normalyzerDE.Rd src/NormalyzerDE/man/calculateContrasts.Rd src/NormalyzerDE/man/normalyzer.Rd` (0)
  - `nl -ba src/NormalyzerDE/NEWS | sed -n 20,30p; nl -ba src/NormalyzerDE/NEWS | sed -n 170,180p; grep -n -i "citation\|doi\|bibentry" src/NormalyzerDE/inst/CITATION src/NormalyzerDE/README.md` (0)
  - `nl -ba src/NormalyzerDE/man/normalyzer.Rd | sed -n 48,64p; nl -ba src/NormalyzerDE/man/calculateContrasts.Rd | sed -n 44,48p; nl -ba src/NormalyzerDE/man/normalyzerDE.Rd | sed -n 60,62p; nl -ba src/NormalyzerDE/vignettes/vignette.Rmd | sed -n 280,306p` (0)
  - `nl -ba src/NormalyzerDE/R/outputUtils.R | sed -n 60,100p` (0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

NormalyzerDE filters in three places: it automatically drops all-NA features on input, it can drop samples with too few detected values (`sampleAbundThres`/`omitLowAbundSamples`), and before testing it keeps only features with at least `leastRepCount` non-missing values in every condition (or condition×batch) group. These filters work and are configurable. But their documentation is minimal and cites no references. The per-group filter uses group labels, and the tool does not discuss or adjust for that. Removals are only partly traceable in the outputs, and tests cover only the known-result case of the per-group filter. All four criteria are ✗.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| FLT-STD-DOC | ✗ | One-line parameter docs only; all-NA row filter documented only in NEWS; batch behaviour of leastRepCount undocumented; no references. See 1. |
| FLT-UNB-LABELS | ✗ | Per-group detection filter uses condition labels; consequence for the test not documented or accounted for. See 2. |
| FLT-PRV-RECORD | ✗ | leastRepCount-filtered rows kept with NA stats but rule not recorded; all-NA rows and omitted samples dropped from outputs. See 3. |
| FLT-STD-TEST | ✗ | filterLowRep tested against known result; no empty-input/all-NA-row tests; other filters untested. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| filter by q-value or score | not found | |
| filter by number of peptides per protein | not found | |
| filter by detection count across all samples | unclear | Automatic removal of all-NA rows in [filterOnlyNARows](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L256-L267). The threshold is fixed and not user-settable, and the only documentation is a [NEWS entry](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/NEWS#L177) |
| filter by detection count per group | found | [normalyzerDE / calculateContrasts `leastRepCount` → filterLowRep](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L186-L203), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/calculateContrasts.Rd#L46-L47) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| filter samples by number of detected features | [normalyzer `sampleAbundThres`/`omitLowAbundSamples` → getLowCountSampleFiltered](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L488-L533), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzer.Rd#L51-L56) |

# Details

## 1. FLT-STD-DOC: filter rules are thinly documented and unreferenced

The per-group filter is documented as "Least replicates in each group to be retained for contrast calculations" in `calculateContrasts`. In `normalyzerDE` it is only "Minimum required replicate count". In the code, the filter keeps a row only if every level of the grouping has at least `leastRepCount` non-NA values. With `batchCol`, the grouping is condition×batch, and that is mentioned only in an error message (`NormalyzerStatistics.R` L224-L248). The `normalyzerDE` documentation does not say that the filter applies to all groups rather than only the two being compared. The sample filter has a two-line description, and its stated default (15) disagrees with the code (5). The automatic all-NA row removal appears only in NEWS. The vignette uses `leastRepCount=2` without explaining it. None of these filters cites a reference (G1.0), and "replicate" is used to mean "non-missing value", which is not defined (G1.3).

- [calculateContrasts.Rd leastRepCount](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/calculateContrasts.Rd#L46-L47)
- [normalyzerDE.Rd leastRepCount](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzerDE.Rd#L61)
- [filterLowRep rule](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L186-L203)
- [condition×batch grouping passed to filter](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L224-L248)
- [normalyzer.Rd sample filter](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzer.Rd#L51-L56)
- [vignette usage](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L297-L305)
- [NEWS all-NA filter](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/NEWS#L173-L177)

## 2. FLT-UNB-LABELS: per-group filter uses labels without accounting

`calculateContrasts` passes the condition labels (or condition×batch combinations) to `filterLowRep`, which counts non-NA values per group. The tool then runs limma or Welch tests and computes BH FDR on the filtered matrix only. Nothing in the man pages, vignette or README discusses how this label-dependent filter affects the null distribution or the FDR. The code applies no independent-filtering correction and does not adjust the multiple-testing denominator. The all-NA row filter and the sample filter do not use labels.

- [labels into filterLowRep](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L222-L238)
- [tests run on filtered matrix](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L256-L317)
- [per-group count rule](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L188-L192)
- [label-free all-NA filter](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L256-L267)

## 3. FLT-PRV-RECORD: removals only partly recoverable

In the DE step, statistics are written back to the filtered rows' positions with `naFilterContrast`. `generateAnnotatedMatrix` then binds them to the full `dataMat` and annotation, so rows the filter removed are still present but have NA statistics. However, no column says that a row was filtered or which rule removed it. NA values can also have other causes. The class documents a `filteringContrast` slot, but the class does not define it. In the normalisation step, all-NA rows are removed from the SummarizedExperiment before anything is stored, with only a message. Omitted samples are left out of `filterrawdata`, which is what `writeNormalizedDatasets` writes, and are reported only through a `warning`.

- [stats written back with NA padding](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L250-L325)
- [annotated output table](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L79-L110)
- [all-NA rows dropped with a message](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L256-L267)
- [omitted samples removed from design; filterrawdata built from it](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDataset.R#L64-L72)
- [raw output written from filterrawdata](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/outputUtils.R#L81-L90)

## 4. FLT-STD-TEST: only a known-result test of the per-group filter

`test_calculateStatistics.R` checks `filterLowRep` on a 4×6 data frame against the expected rows for `leastRep=2`, and checks that `leastRep=0` returns the input unchanged (G5.4). The input already contains a row that the filter removes. It has no all-NA row and no zero-row input (G5.8a, G5.8c). `getRowNAFilterContrast` is tested on example data, but it is the internal filter for the ANOVA evaluation in the normalisation report, not a user filter. I found no tests for `filterOnlyNARows` or `getLowCountSampleFiltered`.

- [filterLowRep test](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_calculateStatistics.R#L6-L44)
- [getRowNAFilterContrast test](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_utils.R#L12-L23)
- [getRowNAFilterContrast use in ANOVA evaluation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/analyzeResults.R#L298-L328)

# Defects noticed

- The documentation says `sampleAbundThres` "Is by default set to 15", but the default in the signature is 5: [NormalyzerDE.R L34-L35](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L34-L35) vs [L94](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L94).
- After low-count samples are omitted, `verifyMultipleSamplesPresent` and `validateSampleReplication` still receive the original `groups` vector, so the replicate checks ignore the omission: [inputVerification.R L217-L239](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L217-L239).
- The `getLowCountSampleFiltered` messages tell users to change `sampleAbundThres`/`omitLowAbundSamples`, which are `normalyzer()` arguments. A user calling the exported `getVerifiedNormalyzerObject` would need `threshold`/`omitSamples`: [inputVerification.R L495-L517](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L495-L517).
- `NormalyzerStatistics` documents slots `filteredDataMat` and `filteringContrast`, and defines accessors for them, but the class definition has neither slot: [NormalyzerStatistics.R L10-L37](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L10-L37), [L117-L134](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L117-L134).
- `filterLowRep`'s `@return` says "Reduced design matrix", but the function returns filtered data rows: [utils.R L178-L203](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L178-L203).

# Not run

- No code was executed. The contents of the written output files (e.g. `*_stats.tsv`) were inferred from the code that builds them, not observed.
- I did not check what the NA-padding assignment in `calculateContrasts` does when trailing rows are filtered, because that would require running the code.
- The harness version was not recorded, because only git and read-only inspection commands were allowed.
