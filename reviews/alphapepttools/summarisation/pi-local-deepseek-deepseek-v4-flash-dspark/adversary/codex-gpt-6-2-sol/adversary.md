---
title: "alphapepttools — Summarisation: adversary review"
author: "wolski (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: alphapepttools
  part: summarisation
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: "Codex version unavailable"
  model: "GPT-6"
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: "SUM-STD-DOC"
      outcome: "disputed"
      reason: "The public AlphaQuant workflow documents tree-based differential quantification and returns protein-level results from a precursor report. See 1."
    - criterion: "SUM-UNB-LABELS"
      outcome: "disputed"
      reason: "The AlphaQuant wrapper supplies group labels and the requested comparison to the quantification pipeline. See 2."
    - criterion: "SUM-PRV-LINK"
      outcome: "disputed"
      reason: "The AlphaQuant wrapper returns computed protein results, so the absence of a roll-up output cannot justify this verdict. See 3."
    - criterion: "SUM-STD-TEST"
      outcome: "disputed"
      reason: "The AlphaQuant integration test exercises the precursor-to-protein workflow and checks its output contract. See 4."
  feature_checks:
    - label: "peptide-level model without summarisation"
      outcome: "false claim"
      reason: "The t-test and eBayes support the feature, but the bundled AlphaQuant claim misstates its AnnData input and cites documentation for the other two methods. See 5."
    - label: "first-value selection from a PSM table (search-engine pre-computed feature intensity)"
      outcome: "false claim"
      reason: "The code selects the first nonmissing intensity, but the cited documentation describes metadata and the operation is a table reshape outside the part’s scope. See 6."
  not_run:
    - "No tool code, tests, notebooks, examples, or builds were run. The skill requires read-only source inspection."
    - "External dependencies were outside the pinned clone. AlphaQuant’s internal algorithm, its assumptions, and how the backend uses labels during individual computations were not verified."
    - "The Codex harness version and exact model identifier were unavailable."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: alphapepttools
> Part: summarisation
> Components, each to be cloned at the given version:
> - alphapepttools: https://github.com/MannLabs/alphapepttools at v0.5.1
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: alphapepttools at a72c02b051954b2bc63b8b3abf89d58c2fad7445.
- Session read: The reviewer opened the review skill, part list, template and general standards. The session records the clone, HEAD check, file inventory and source searches. The reviewer opened the README, API, index, tutorials, changelog, references and bibliography, package exports, PSM and protein-group readers, reader defaults, AnnData factory, MuLink reader, AlphaQuant wrapper, t-test, eBayes excerpt, utilities and differential-expression, factory and AlphaQuant integration tests. Python extracted cells or line references from the data-sources tutorial, basic workflow, biomarker study and PELSA study. Every cited repository file was opened, although some were read as plain files or notebook cells. The reviewer also wrote and reread the report, attempted a YAML parse, and checked Git status. The YAML parse failed because PyYAML was unavailable, and one search exited 1 with no matches, contrary to the report’s blanket exit-0 claim. The session does not substantiate the claim that all tutorial and study notebooks were opened.
- Prompt check: passed. “passed: the session's first user message equals the rendered prompt”

# Headline

Zero verdicts were confirmed and four were disputed because the public AlphaQuant workflow performs protein-level differential quantification from a precursor report. Two feature claims were false as written, with direct peptide-level testing verified for the t-test and eBayes. The session shows no tool installation or execution, and the inspected repository evidence contained no instructions directed at reviewers.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| SUM-STD-DOC | not claimed | disputed | The public AlphaQuant workflow documents tree-based differential quantification and returns protein-level results from a precursor report. See 1. |
| SUM-UNB-LABELS | not claimed | disputed | The AlphaQuant wrapper supplies group labels and the requested comparison to the quantification pipeline. See 2. |
| SUM-PRV-LINK | not claimed | disputed | The AlphaQuant wrapper returns computed protein results, so the absence of a roll-up output cannot justify this verdict. See 3. |
| SUM-STD-TEST | not claimed | disputed | The AlphaQuant integration test exercises the precursor-to-protein workflow and checks its output contract. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| peptide-level model without summarisation | false claim | The t-test and eBayes support the feature, but the bundled AlphaQuant claim misstates its AnnData input and cites documentation for the other two methods. See 5. |
| first-value selection from a PSM table (search-engine pre-computed feature intensity) | false claim | The code selects the first nonmissing intensity, but the cited documentation describes metadata and the operation is a table reshape outside the part’s scope. See 6. |

# Details

## 1. SUM-STD-DOC: Documented AlphaQuant workflow

The data-sources tutorial and protein-group reader describe importing existing protein intensities, including selection of an existing LFQ column. The factory and PSM reader describe pivoting input data. The API also exposes AlphaQuant, and PELSA identifies it by reference as a differential quantification method and shows its tree-based workflow on the full report. The wrapper invokes the backend and reads protein, proteoform and peptide results. This brings the delegated method within scope for G1.0 and G1.3. The local documentation does not establish that the protein quantification assumptions are fully explained.

- [Data-sources tutorial](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_00_data_sources.ipynb#L497-L501)
- [Protein-group reader](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L19-L24)
- [LFQ column selection](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L51-L54)
- [Public API](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L40-L44)
- [PELSA method overview](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_02_peptidomics_pelsa.ipynb#L25-L31)
- [PELSA AlphaQuant example](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_02_peptidomics_pelsa.ipynb#L581-L619)
- [Quantification call and results](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L286-L326)

## 2. SUM-UNB-LABELS: Group labels enter the quantification pipeline

The first-value intensity pivot uses sample and feature identifiers. The public AlphaQuant route filters the sample map by the selected groups, writes the condition labels, and supplies both the sample map and comparison to the backend. This disputes the claim that there is no qualifying path to audit. Source inspection of the wrapper establishes the data flow to the backend, with the internal use of labels unverified.

- [First-value pivot](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L188-L196)
- [Sample map and quantification call](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L243-L308)

## 3. SUM-PRV-LINK: Protein-level results and provenance

MuLink reconstructs feature relationships from existing modality metadata and leaves input intensities intact. The AlphaQuant wrapper separately returns quantified protein results. Its public result contract identifies protein rows by accession, and its output assembly reads separate result tables and leaves parsing the precursor tree as a TODO. The returned protein rows do not expose a per-value link to the contributing precursors or peptides.

- [MuLink feature mapping](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/mulink_reader.py#L96-L133)
- [Public result contract](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L180-L195)
- [Quantification output assembly](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L310-L326)

## 4. SUM-STD-TEST: Quantification integration coverage

The factory tests verify duplicate-intensity selection and empty input. The AlphaQuant integration test passes a peptide report and sample metadata into the public wrapper and checks the result schema, row counts by level and comparison identifiers. Its assertions do not establish expected numerical protein results or the single-peptide and all-missing cases called for by the criterion and its G5.4, G5.8a and G5.8c references. The test still contradicts the stated reason that there is no applicable workflow to test.

- [Factory tests](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/io/test_anndata_factory.py#L188-L231)
- [Integration fixture](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/integration/test_alphaquant_pipeline.py#L20-L35)
- [Integration test assertions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/integration/test_alphaquant_pipeline.py#L47-L100)

## 5. peptide-level model without summarisation: Direct methods and bundled AlphaQuant claim

The cited t-test range describes per-feature testing, and its implementation computes statistics for each feature. The eBayes range describes fitting all input features. The cited PELSA cells show both methods applied directly to precursor AnnData. The AlphaQuant call requires a separate full quantification report and uses AnnData for sample metadata. The cited notebook range has no AlphaQuant call, which appears in the next section and extracts peptide results from a multilevel run. The report’s composite implementation claim therefore overstates the documented direct AnnData path. The evidence supports the feature for the t-test and eBayes.

- [T-test entry point](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L138-L180)
- [Per-feature t-test](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L238-L251)
- [eBayes entry point](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L638-L680)
- [Direct precursor-level tests](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_02_peptidomics_pelsa.ipynb#L541-L578)
- [AlphaQuant entry point](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L152-L226)
- [PELSA AlphaQuant call](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_02_peptidomics_pelsa.ipynb#L602-L619)

## 6. first-value selection from a PSM table (search-engine pre-computed feature intensity): Input pivot

The quoted implementation is real. The factory pivots the selected intensity column by sample and feature and takes the first nonmissing value. The public reader passes the selected columns to that factory, but its cited lines describe first-value selection for metadata. The intensity documentation identifies a prequantified column without specifying first-value intensity selection. The proposed label is neutral, and none of the existing rows covers a reshape of prequantified intensities. The notebook’s custom selection of the peptide with the highest significance per protein also operates on test results, whereas the sum or top-N row covers intensity aggregation. The report’s example defect is supported by the surrounding DataFrame definition, call and default level configuration, and does not affect the feature outcome.

- [Intensity pivot](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L188-L196)
- [Cited metadata note](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/psm_reader.py#L29-L34)
- [Reader intensity parameter](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/psm_reader.py#L52-L63)
- [Reader-to-factory call](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/psm_reader.py#L132-L144)
- [Notebook aggregation of test results](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_02_peptidomics_pelsa.ipynb#L638-L662)
- [Factory example](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L147-L175)
- [Precursor defaults](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/reader_columns.py#L29-L32)

# Not run

- No tool code, tests, notebooks, examples, or builds were run. The skill requires read-only source inspection.
- External dependencies were outside the pinned clone. AlphaQuant’s internal algorithm, its assumptions, and how the backend uses labels during individual computations were not verified.
- The Codex harness version and exact model identifier were unavailable.
