---
title: "deprot — Filtering: AI-assisted part review"
author: "wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: deprot
  part: filtering
  components:
    - name: DEprot
      repository: https://github.com/sebastian-gregoricchio/DEprot
      version: aadef39325590ac0bb627adf658de331054ec857
      commit: aadef39325590ac0bb627adf658de331054ec857
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: FLT-STD-DOC
      verdict: "✓"
      reason: "Every filter (proteins.filter, remove.undetected.proteins, samples.filter, the import.external q-value cutoffs, reapply.thresholds) is documented with its rule in man pages and the overview vignette; no filter implements a published method that would require its own primary reference. See 1."
    - criterion: FLT-UNB-LABELS
      verdict: "✗"
      reason: "The protein-level filters are label-free, but the documented sample-removal route (detect.outliers with group.column, then samples.filter) lets group labels enter the flagging rule, and the consequence for the test is not documented anywhere. See 2."
    - criterion: FLT-PRV-RECORD
      verdict: "✗"
      reason: "Removed proteins and samples are dropped from the object with no record of the rule that removed them; only a transient console message exists and the DEprot class has no provenance slot. See 3."
    - criterion: FLT-STD-TEST
      verdict: "✗"
      reason: "Known-result tests exist for the detection-count filter, the q-value filter and samples.filter, and empty-input cases are tested for samples.filter, but no test covers all-missing rows in a filter and proteins.filter has no edge-case tests. See 4."
  features:
    - label: filter by q-value or score
      status: "found"
      implementation: "import.external(q.value = , pg.q.value = ) — run-specific precursor and protein-group q-value cutoffs applied to long reports by the internal helper .filter.long.report"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L298-L341"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/import.external.Rd#L55-L59"
    - label: filter by number of peptides per protein
      status: "not found"
    - label: filter by detection count across all samples
      status: "found"
      implementation: "remove.undetected.proteins(DEprot.object, min.n.samples = , which.data = ) — removes proteins detected (non-NA) in fewer than min.n.samples of all samples"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/remove.undetected.proteins.R#L84-L93"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/remove.undetected.proteins.Rd#L13-L25"
    - label: filter by detection count per group
      status: "not found"
  new_features:
    - label: "sample removal by quality-metric outlier flagging"
      implementation: "detect.outliers() flags samples on robust-Z-scored median correlation, Mahalanobis distance and missing rate; the flagged vector is passed to samples.filter(mode = \"remove\"), which re-derives the whole pipeline on the retained samples"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/detect.outliers.R#L66-L83"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L1108-L1161"
  defects:
    - summary: "proteins.filter accepts undocumented abbreviations of 'mode' ('k', 'rm', 'r', 'rmv') although both its @param documentation and its own error message say the mode must be 'keep' or 'remove'"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/proteins.filter.R#L45-L49"
  not_run:
    - "No part of the package was installed or executed, including its test suite (read-only review constraint); all statements about tests come from reading the test files."
    - "Whether the vignette code chunks produce the printed output as shipped was not checked; the vignettes were read as source only."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: deprot
> Part: filtering
> Components, each to be cloned at the given version:
> - DEprot: https://github.com/sebastian-gregoricchio/DEprot at aadef39325590ac0bb627adf658de331054ec857
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin at commit 2c63b1af1b4dad75cfd023c2ca8f2d67ddba5f95 (qpda-partlist-review working copy, <repository>/skills/qpda-review).

# Method

- Components cloned: DEprot at aadef39325590ac0bb627adf658de331054ec857 (`git init -q src/DEprot && git -C src/DEprot fetch -q --depth 1 <url> <sha> && git -C src/DEprot checkout -q --detach FETCH_HEAD`; `git -C src/DEprot rev-parse HEAD` → aadef39325590ac0bb627adf658de331054ec857, exit 0)
- Commands run, verbatim, with their exit status (all exit 0): `ls src/DEprot`; `ls src/DEprot/R src/DEprot/man`; `grep -riln "filter" src/DEprot/R src/DEprot/man src/DEprot/vignettes`; `nl -ba src/DEprot/R/proteins.filter.R`; `nl -ba src/DEprot/R/samples.filter.R`; `nl -ba src/DEprot/R/remove.undetected.proteins.R`; `nl -ba src/DEprot/R/reapply.thresholds.R`; `nl -ba src/DEprot/R/detect.outliers.R` (head); `nl -ba src/DEprot/R/import.external.R` (selected ranges); `nl -ba src/DEprot/R/load.counts2.R` (selected range); `grep -n ...` over README.md, vignettes, NAMESPACE, man pages and tests/testthat; `nl -ba` over tests/testthat/test-data.manipulation.R, test-samples.filter.R, test-protein.info.R (selected range), test-plots-arguments.R (selected range), test-import.readers.R (selected range); `nl -ba` over vignettes/articles/DEprot.overview.vignette.Rmd (selected ranges); `grep -rn -i "peptide" src/DEprot/R`; `grep -rn -i "detected in\|detection" src/DEprot/R`.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

DEprot offers protein filtering by an arbitrary ID list (`proteins.filter`), by a detection-count threshold over all samples (`remove.undetected.proteins`), sample removal that re-derives the whole pipeline on the retained samples (`samples.filter`, fed by `detect.outliers` flags), and q-value cutoffs at import time (`import.external`). Documentation of the rules is good and the detection-count filter has a genuine known-result test, but removed features and samples leave no provenance record in the object, the outlier-flagging route lets group labels enter the removal decision without documenting the consequence for the test, and edge-case coverage (all-missing rows, `proteins.filter` edge cases) is absent.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| FLT-STD-DOC | ✓ | Every filter is documented with its rule in man pages and the overview vignette; none implements a published method needing its own primary reference. See 1. |
| FLT-UNB-LABELS | ✗ | Protein filters are label-free, but `detect.outliers` (the documented flagging step feeding `samples.filter`) optionally uses `group.column`, and the consequence for the test is not documented. See 2. |
| FLT-PRV-RECORD | ✗ | Removed proteins/samples are dropped with no stored record of the removing rule; only a transient message, and no class slot exists for it. See 3. |
| FLT-STD-TEST | ✗ | Known-result tests exist for several filters and empty-input cases for `samples.filter`, but no all-missing-row test exists and `proteins.filter` has no edge-case tests. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| filter by q-value or score | found | [`import.external(q.value, pg.q.value)` / `.filter.long.report`](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L298-L341), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/import.external.Rd#L55-L59) |
| filter by number of peptides per protein | not found | |
| filter by detection count across all samples | found | [`remove.undetected.proteins(min.n.samples, which.data)`](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/remove.undetected.proteins.R#L84-L93), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/remove.undetected.proteins.Rd#L13-L25) |
| filter by detection count per group | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| sample removal by quality-metric outlier flagging | [`detect.outliers()` → [`samples.filter()`](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/detect.outliers.R#L66-L83)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/samples.filter.R#L142-L151) |

# Details

## 1. FLT-STD-DOC: filters documented with their rule

I read every filter entry point and its in-repository documentation. `proteins.filter` is documented in its man page (rule: a protein-ID vector, mode `keep`/`remove`) and in the vignette section "Filter proteins", including an explicit caveat that filtering before normalization/batch correction/imputation is discouraged. `remove.undetected.proteins` is documented in its man page ("removal of all the proteins that occur below a certain threshold (detected in at least n samples)", with `min.n.samples` and `which.data` explained) and mentioned in the vignette where annotation synchronization is described. `samples.filter` has an extensive man page (rule: remove/keep listed samples, every prior step re-derived) and a vignette section "Filter samples". The q-value cutoffs of `import.external` are documented in the man page (`q.value`, `pg.q.value`) and in the vignette's "Import from external tools" section. `reapply.thresholds` (re-classification of DE status by fold-change/p-adjusted thresholds) is documented in its man page and vignette. None of these filters implements a published method — they are simple rules over counts or metadata — so no per-filter primary reference is required; the methods that `samples.filter` replays (MBQN, ComBat/HarmonizR, missForest) are linked and documented in their own steps elsewhere in the package. Terminology used by the filters (detection, non-NA, robust Z-score) is defined in the documentation I read.

- [proteins.filter man page](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/proteins.filter.Rd#L9-L21)
- [vignette: Filter proteins](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2457-L2463)
- [remove.undetected.proteins man page](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/remove.undetected.proteins.Rd#L13-L25)
- [samples.filter man page](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/samples.filter.Rd#L19-L28)
- [import.external man page, q-value parameters](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/import.external.Rd#L55-L59)

## 2. FLT-UNB-LABELS: group labels in the filtering rules

The protein-level filters do not use group labels: `remove.undetected.proteins` counts non-NA values per row with `rowSums(!is.na(mat))` over all samples of the chosen counts table, with no reference to metadata; `proteins.filter` acts on a user-supplied ID vector; the `import.external` q-value cutoffs are applied per report row. However, the part also covers removal of *samples*, and the documented sample-removal route is `detect.outliers` → `samples.filter`: the man page of `detect.outliers` states that "the vector of flagged samples can be passed directly to samples.filter", and its optional `group.column` argument changes the flagging rule itself — when provided, "the median correlation of a sample is computed only against the other samples of the same group" — and the vignette's own example passes `group.column = "condition"`. So group labels do enter a removal decision in the tool's documented workflow. The documentation explains what `group.column` does mechanistically, but I found no statement, in the man page or the vignette, of the consequence of using group-informed flags for the subsequent differential test, and no accounting for it (the part's example of accounting would be e.g. independent filtering). The criterion is therefore not met, even though the protein filters are label-free.

- [remove.undetected.proteins: detection counted over all samples](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/remove.undetected.proteins.R#L84-L93)
- [detect.outliers man-page description and group.column parameter](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/detect.outliers.R#L3-L13)
- [vignette: detect.outliers example with group.column and removal via samples.filter](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L1108-L1161)

## 3. FLT-PRV-RECORD: no record of what was removed and why

Nothing in the output object records removed features or samples together with the rule that removed them. `proteins.filter` subsets the counts, `protein.info` and the analyses results and returns the object; removed IDs are not stored. `remove.undetected.proteins` prints a console message listing the proteins it will remove, but that message is not attached to the returned object. `samples.filter` likewise prints how many samples are retained/removed and rebuilds a fresh object; the removed samples are not recorded. The `DEprot` and `DEprot.analyses` class definitions have no slot for filtering provenance (slots are metadata, protein.info, the four counts tables, log/normalization/randomization/imputation flags and parameters, boxplots, analyses). All-NA rows removed at load time by `load.counts2` are also only reported via a message. Removed values are therefore neither recorded with their rule nor recoverable from the object.

- [DEprot class slots (no provenance slot)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/classes.and.methods.R#L6-L23)
- [proteins.filter: subsetting without recording](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/proteins.filter.R#L52-L70)
- [remove.undetected.proteins: removal announced only by message](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/remove.undetected.proteins.R#L84-L93)
- [samples.filter: retention count only via message](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/samples.filter.R#L229-L231)

## 4. FLT-STD-TEST: partial test coverage of the filters

What is met: the detection-count filter is tested against a known result — a protein set to NA in all but one sample must be removed at `min.n.samples = 3`, and at `min.n.samples = 1` the number of retained rows is asserted equal to an independently computed count of proteins detected at least once; the `import.external` q-value filter is tested against a hand-built report asserting exactly which proteins survive; `proteins.filter` is tested for annotation/counts alignment after keep and remove; `samples.filter` is tested for remove/keep complementarity and for counts following the metadata, plus edge cases of empty/missing sample vectors and refusal to remove all samples. What is not met: no test feeds a filter an all-missing (all-NA) matrix or an empty counts table — the closest is the near-all-NA protein above — and the all-NA-row removal in `load.counts2` is itself untested; `proteins.filter` has no edge-case tests at all (its dedicated test is a single `expect_no_error`, plus the alignment tests). Per the skill's rule there is no partial verdict, so this is ✗.

- [test-plots-arguments.R: known-result tests for remove.undetected.proteins](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-plots-arguments.R#L514-L539)
- [test-import.readers.R: known-result test for the q-value filters](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-import.readers.R#L183-L211)
- [test-protein.info.R: alignment tests for proteins.filter / remove.undetected.proteins](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-protein.info.R#L282-L304)
- [test-samples.filter.R: empty-input and all-removed edge cases](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-samples.filter.R#L33-L64)
- [test-data.manipulation.R: proteins.filter has only a smoke test](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-data.manipulation.R#L1-L3)

# Defects noticed

- `proteins.filter` accepts the mode abbreviations `"k"`, `"rm"`, `"r"`, `"rmv"` (line 46), but both its `@param mode` documentation ("String indicating the mode ... 'keep' ... 'remove'") and its own error message ("The 'mode' must be one among: 'keep', 'remove'.", line 47) list only `keep` and `remove` — the code accepts values its documentation contradicts. [proteins.filter.R L45-L49](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/proteins.filter.R#L45-L49)

# Not run

- No part of the package was installed or executed, including its test suite (read-only review constraint of the skill); all statements about tests come from reading the test files, not from running them.
- The rendered output of the vignettes (figures, printed objects) was not checked; the vignettes were read as source only.