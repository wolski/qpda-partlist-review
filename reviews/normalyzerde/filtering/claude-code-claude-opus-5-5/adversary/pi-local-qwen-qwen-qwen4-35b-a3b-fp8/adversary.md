---
title: "normalyzerde — Filtering: adversary review"
author: "witold (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: normalyzerde
  part: filtering
  reviewed_report:
    harness: claude-code
    model: claude-opus-5-5
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: FLT-STD-DOC
      outcome: "confirmed"
      reason: "The all-NA-row filter has no man-page, vignette or README documentation (NEWS only), and leastRepCount docs do not state the all-groups/batch rule; no reference anywhere. See 1."
    - criterion: FLT-UNB-LABELS
      outcome: "confirmed"
      reason: "filterLowRep is called with condition (or condition×batch) labels and BH FDR is computed on the filtered matrix only; nothing documents or accounts for this. See 2."
    - criterion: FLT-PRV-RECORD
      outcome: "confirmed"
      reason: "No output column names the filter rule; all-NA rows and omitted samples leave the outputs with only a message/warning. See 3."
    - criterion: FLT-STD-TEST
      outcome: "confirmed"
      reason: "Only the known-result test of filterLowRep exists; no edge-case tests and no tests for filterOnlyNARows or getLowCountSampleFiltered. See 4."
  feature_checks:
    - label: "filter by detection count per group"
      outcome: "confirmed"
      reason: "leastRepCount in normalyzerDE/calculateContrasts reaches filterLowRep, which keeps rows with at least leastRepCount non-NA values in every group; cited lines show it. See 5."
    - label: "filter samples by number of detected features"
      outcome: "confirmed"
      reason: "sampleAbundThres/omitLowAbundSamples in normalyzer() reach getLowCountSampleFiltered, which drops samples with too few non-NA values; label is neutral and no existing row covers sample filtering. See 6."
  not_run:
    - "The 'not found' and 'unclear' feature entries were not checked, per the skill (only found and new features are checked)."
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
- Session read: Claude Code session; the reviewer ran only `git` clone/fetch, `find`, `grep`, `nl`, `sed -n` and one `Read` of its own skill template, then `Write` of report.md. It opened R/utils.R (90–205), R/inputVerification.R (160–290, 470–540, 540–625), R/NormalyzerDE.R (1–330), R/NormalyzerDataset.R (1–100), R/NormalyzerStatistics.R (1–60, 190–345), R/analyzeResults.R (280–330), tests/testthat/test_calculateStatistics.R (1–45), test_utils.R (1–30), a grep of test_inputVerification.R, vignettes/vignette.Rmd (280–306 and a grep), NEWS (20–30, 170–180), man/normalyzer.Rd (48–64), man/calculateContrasts.Rd (44–48), man/normalyzerDE.Rd (60–62), R/outputUtils.R (60–100), plus README/man greps and a generateAnnotatedMatrix grep. Nothing was installed or executed.
- Prompt check: passed, quoted from input/prompt_check.txt: "passed: the session's first user message equals the rendered prompt"

# Headline

All four verdict checks are confirmed and both feature checks are confirmed; no false claims were found. Every evidence link the report cites was opened by the review session except NormalyzerStatistics.R L117–134, which is cited only in the Defects noticed section (not a verdict or feature) and which I verified is correct anyway. The session ran no tool code, and the repository contains no instruction-like text addressed to agents or reviewers.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| FLT-STD-DOC | ✗ | confirmed | All-NA filter documented only in NEWS; leastRepCount rule incomplete (all groups, batch); no references. See 1. |
| FLT-UNB-LABELS | ✗ | confirmed | Label-dependent filter with no documented consequence and no independent-filtering handling. See 2. |
| FLT-PRV-RECORD | ✗ | confirmed | No column records the rule; all-NA rows and omitted samples are dropped with only a message/warning. See 3. |
| FLT-STD-TEST | ✗ | confirmed | Known-result test only; no empty-input/all-missing-row tests; other filters untested. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| filter by detection count per group | confirmed | leastRepCount → filterLowRep exists, does per-group non-NA filtering; cited lines and docs match. See 5. |
| filter samples by number of detected features | confirmed | sampleAbundThres/omitLowAbundSamples → getLowCountSampleFiltered exists and drops low-count samples; neutral label, not covered by an existing row. See 6. |

# Details

## 1. FLT-STD-DOC: filter documentation is thin and unreferenced

The report's verdict rests on: the per-group filter documented only as "Least replicates in each group to be retained for contrast calculations" ([calculateContrasts.Rd L46–47](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/calculateContrasts.Rd#L46-L47)) and "Minimum required replicate count" ([normalyzerDE.Rd L61](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzerDE.Rd#L61)); the sample filter with its two-line doc ([normalyzer.Rd L51–56](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzer.Rd#L51-L56)); the actual rule in [filterLowRep](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L186-L203) (every group level must have ≥ leastRep non-NA values, `|| minCount == 0` escape); the condition×batch grouping appearing only in the error message ([NormalyzerStatistics.R L224–248](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L224-L248)); the vignette using `leastRepCount=2` without explanation ([vignette.Rmd L297–305](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L297-L305)); and the all-NA filter appearing only in [NEWS L173–177](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/NEWS#L173-L177). My own greps for "only NA", "all NA" and citation terms (citation, doi, et al) over man/, vignettes/ and README.md returned nothing, so the all-NA row filter indeed has no user-facing documentation and no filter cites a reference. The criterion fails on "each filter is documented with its rule". ✗ supported. The session opened every cited range.

## 2. FLT-UNB-LABELS: label-dependent filter without accounting

[NormalyzerStatistics.R L222–238](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L222-L238) builds `conditionCombs` from the condition column (pasted with batch when given) and passes it to `filterLowRep` — confirmed at L234–238. The tests then run on `dataMatNAFiltered` ([L256–317](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L256-L317)), and BH FDR is computed on the filtered matrix only (`stats::p.adjust(..., "BH")` at [L406](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L406) for Welch, limma's `adj.P.Val` at L430). A grep for "independent filt" over man/, vignettes/ and README.md returned nothing, so neither the documentation requirement nor the accounting half of the criterion is met. ✗ supported. The per-group count rule ([utils.R L188–192](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L188-L192)) and the label-free all-NA filter ([inputVerification.R L256–267](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L256-L267)) are as described.

## 3. FLT-PRV-RECORD: removals only partly recoverable

Statistics are written back at full-length positions via the boolean `naFilterContrast` ([NormalyzerStatistics.R L250, L322–325](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L250-L325)), and [generateAnnotatedMatrix](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L79-L110) binds them to the full `dataMat` — so leastRep-filtered rows stay in the stats table with NA statistics, but no column names the rule. All-NA rows are removed from the SummarizedExperiment with only a `message` ([filterOnlyNARows](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L256-L267), called at L191). Omitted samples leave the design matrix before `NormalyzerDataset` is built ([inputVerification.R L224](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L224)), so `filterrawdata <- rawData[, sampleNames]` ([NormalyzerDataset.R L64–72](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDataset.R#L64-L72)) excludes them, and that is what the raw output is written from ([outputUtils.R L81–90](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/outputUtils.R#L81-L90)). The documented `filteringContrast` slot that would have recorded this is absent from the class ([NormalyzerStatistics.R L10–37](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L10-L37)). ✗ supported. All cited ranges were opened by the session.

## 4. FLT-STD-TEST: only a known-result test of the per-group filter

[test_calculateStatistics.R L6–44](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_calculateStatistics.R#L6-L44) tests `filterLowRep` against an expected 2-row output for `leastRep=2` and input equality for `leastRep=0`; the test data has no all-NA row and the input is not empty, so G5.8a/G5.8c edge cases are untested. A grep over all seven test files shows `filterOnlyNARows` and `getLowCountSampleFiltered` appear only in R/, never in tests; `test_analyzeResults.R` calls `getVerifiedNormalyzerObject` (L25) but only to set up objects for other assertions, never asserting filter behaviour. `getRowNAFilterContrast` is tested ([test_utils.R L12–23](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_utils.R#L12-L23)) and used in the ANOVA evaluation ([analyzeResults.R L298–328](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/analyzeResults.R#L298-L328)), as the report says. ✗ supported. The session opened all cited ranges; my check of test_analyzeResults.R adds support the session had not gathered but does not contradict it.

## 5. filter by detection count per group: found feature

The implementation exists at the pinned commit: `normalyzerDE(..., leastRepCount=)` ([NormalyzerDE.R L270, L307](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L270-L307)) and `calculateContrasts(..., leastRepCount=)` ([NormalyzerStatistics.R L215–238](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L215-L238)) both reach [filterLowRep, utils.R L186–203](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L186-L203), which keeps rows with at least `leastRep` non-NA values in every group — i.e. filtering by detection count per group. The cited evidence lines match, and the documentation link ([calculateContrasts.Rd L46–47](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/calculateContrasts.Rd#L46-L47)) describes it. The label does what it says. Confirmed.

## 6. filter samples by number of detected features: new feature

`normalyzer(sampleAbundThres=, omitLowAbundSamples=)` ([NormalyzerDE.R L31–35, L93–94](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L31-L35)) and `getVerifiedNormalyzerObject(threshold=, omitSamples=)` reach [getLowCountSampleFiltered, inputVerification.R L488–533](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L488-L533), which counts non-NA values per sample column and drops those below the threshold (with stop/warning). The cited evidence and documentation links ([normalyzer.Rd L51–56](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzer.Rd#L51-L56)) match the code. The label is neutral. It is not a duplicate: the existing rows in the part ("filter by q-value or score", "filter by number of peptides per protein", "filter by detection count across all samples", "filter by detection count per group") all describe removing features by a detection rule, while this removes samples by how many features they have — a different object. Confirmed. (The report's defects on this function — the 15-vs-5 default mismatch at [NormalyzerDE.R L34–35 vs L94](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L34-L35), the unfiltered `groups` vector passed to the replicate checks at [L217–239](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L217-L239), and the messages naming `normalyzer()` arguments at [L495–517](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L495-L517) — all check out against the code, though defects are not part of the verdict checks.)

# Not run

- The two "not found" and one "unclear" feature entries were not checked, per the skill's rule that only "found" features and new features are verified.
- The report's Defects noticed section was not formally checked as verdicts or features; I only cross-read the defect evidence (all accurate), except that the reviewer's session never opened NormalyzerStatistics.R L117–134 (the accessor lines cited in one defect) — I verified those lines myself and the defect stands.
- No code, tests or vignettes were executed, following the skill's ground rule.