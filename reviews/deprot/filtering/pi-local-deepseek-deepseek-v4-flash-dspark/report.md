---
title: "DEprot — Filtering: AI-assisted part review"
author: "AI-assisted review (pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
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
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: FLT-STD-DOC
      verdict: "✓"
      reason: "Each filter's rule is documented (roxygen/man/vignette) and the package cites a primary reference. See 1."
    - criterion: FLT-UNB-LABELS
      verdict: "✓"
      reason: "The core value/feature filters (q-value, detection count, protein list) do not use group labels; the optional group-aware sample-outlier detection is documented. See 2."
    - criterion: FLT-PRV-RECORD
      verdict: "✗"
      reason: "Removed values/features/samples are not recorded with the rule that removed them, nor recoverable from the object. See 3."
    - criterion: FLT-STD-TEST
      verdict: "✗"
      reason: "The q-value filter is tested against known results and some edge cases are covered, but the detection-count filter is only smoke-tested and all-missing/all-removed inputs are not asserted. See 4."
  features:
    - label: filter by q-value or score
      status: "found"
      implementation: "import.external(..., source = \"diann\"/\"spectronaut\", q.value, pg.q.value) -> .filter.long.report()"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L311-L318"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L27-L33"
    - label: filter by number of peptides per protein
      status: "not found"
    - label: filter by detection count across all samples
      status: "found"
      implementation: "remove.undetected.proteins(DEprot.object, min.n.samples, which.data)"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/remove.undetected.proteins.R#L84-L93"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/remove.undetected.proteins.Rd#L16-L24"
    - label: filter by detection count per group
      status: "not found"
  new_features:
    - label: contaminant and decoy removal
      implementation: "import.external(..., remove.contaminants = TRUE)"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L321-L328"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L31-L33"
    - label: sample filtering by identifier list
      implementation: "samples.filter(DEprot.object, samples, mode = \"remove\"/\"keep\")"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/samples.filter.R#L1-L27"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2505-L2515"
    - label: automatic sample-outlier detection
      implementation: "detect.outliers(DEprot.object, which.data, group.column, min.flags)"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/detect.outliers.R#L1-L8"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L1108-L1161"
    - label: filtering by an explicit list of features
      implementation: "proteins.filter(DEprot.object, proteins, mode = \"keep\"/\"remove\")"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/proteins.filter.R#L1-L7"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2457-L2498"
  defects:
    - summary: "remove.undetected.proteins accepts which.data=\"imputed\", but imputed counts contain no missing values, so the detection-count rule can never remove any protein on that data type."
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/remove.undetected.proteins.R#L58-L66"
  not_run:
    - "The tool and its dependencies were never installed or executed; no tests, scripts or examples were run. All evidence is source-traced."
    - "The DEprot web-manual and the online overview/time-course vignettes were not consulted; only the repository files at the pinned commit (R sources, man pages, docs/, vignettes/) were read."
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

qpda-review, from a local plugin (`<repository>/skills/qpda-review`); commit not known.

# Method

- Components cloned: `DEprot` at `aadef39325590ac0bb627adf658de331054ec857` (`git rev-parse HEAD` = `aadef39325590ac0bb627adf658de331054ec857`).
- Commands run, verbatim, with their exit status:
  - `git init -q src/DEprot && git -C src/DEprot fetch -q --depth 1 https://github.com/sebastian-gregoricchio/DEprot aadef39325590ac0bb627adf658de331054ec857 && git -C src/DEprot checkout -q --detach FETCH_HEAD && echo "OK"` → `OK` (exit 0)
  - `git -C src/DEprot rev-parse HEAD` → `aadef39325590ac0bb627adf658de331054ec857` (exit 0)
  - Read-only inspection only: `ls`, `nl -ba`, `grep`, `rg` over the cloned repository.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

DEprot implements filtering mainly at the import boundary (q-value cut-offs and contaminant/decoy removal for DIA-NN, Spectronaut, MaxQuant and the other supported tools) and through explicit protein/sample selection (`proteins.filter`, `samples.filter`), plus a single detection-count filter (`remove.undetected.proteins`). There is no filter by number of peptides per protein and no per-group detection-count filter. The filtering rules are documented, but the tool does not record what was removed and why, and the detection-count filter is only smoke-tested rather than tested against known results.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| FLT-STD-DOC | ✓ | Each filter's rule is documented (roxygen/man/vignette) and the package cites a primary reference. See 1. |
| FLT-UNB-LABELS | ✓ | The core value/feature filters (q-value, detection count, protein list) do not use group labels; the optional group-aware sample-outlier detection is documented. See 2. |
| FLT-PRV-RECORD | ✗ | Removed values/features/samples are not recorded with the rule that removed them, nor recoverable from the object. See 3. |
| FLT-STD-TEST | ✗ | The q-value filter is tested against known results and some edge cases are covered, but the detection-count filter is only smoke-tested and all-missing/all-removed inputs are not asserted. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| filter by q-value or score | found | [import.external q.value / pg.q.value → .filter.long.report](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L311-L318), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L27-L33) |
| filter by number of peptides per protein | not found | |
| filter by detection count across all samples | found | [remove.undetected.proteins](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/remove.undetected.proteins.R#L84-L93), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/remove.undetected.proteins.Rd#L16-L24) |
| filter by detection count per group | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| contaminant and decoy removal | [import.external remove.contaminants](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L321-L328) |
| sample filtering by identifier list | [samples.filter](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/samples.filter.R#L1-L27) |
| automatic sample-outlier detection | [detect.outliers](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/detect.outliers.R#L1-L8) |
| filtering by an explicit list of features | [proteins.filter](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/proteins.filter.R#L1-L7) |

# Details

## 1. FLT-STD-DOC: each filter is documented with its rule, and the package cites a primary reference

The detection-count filter documents its rule in the man page and the roxygen block: "the minimum number of sample in which a protein must be detected to be kept" (`min.n.samples`) and the counts used (`which.data`).

- [remove.undetected.proteins man page, rule](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/remove.undetected.proteins.Rd#L16-L24)
- [remove.undetected.proteins roxygen, rule](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/remove.undetected.proteins.R#L3-L7)

The q-value filter documents its rule as "run-specific precursor q-value cutoff applied to long reports" and "protein-group q-value cutoff applied to long reports", with `NULL` to skip.

- [import.external roxygen, q.value / pg.q.value](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L27-L33)
- [import.external man page, q.value / pg.q.value](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/import.external.Rd#L55-L64)

The whole package lists a primary reference from the published literature (the DEprot method paper) in `DESCRIPTION`, and the README reproduces it.

- [DESCRIPTION, primary reference](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/DESCRIPTION#L7-L11)

The overview vignette documents the import-time filters ("contaminants and decoys are dropped, q-value cutoffs are applied") and the protein/sample filters.

- [overview vignette, import filters](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2826)
- [overview vignette, Filter proteins](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2457-L2463)
- [overview vignette, Filter samples](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2505-L2515)

The filter rules are therefore documented and the terminology used (q-value cutoff, detection in at least n samples) is stated. G1.0 and G1.3 are met.

## 2. FLT-UNB-LABELS: the core filters do not use group labels; the group-aware outlier detection is documented

The detection-count filter computes the number of detected values per protein over all samples (`rowSums(!is.na(mat))`) and compares it to `min.n.samples`; no group label enters the rule.

- [remove.undetected.proteins, label-free detection count](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/remove.undetected.proteins.R#L84-L93)

The q-value filter operates purely on per-report q-value columns; no group label is involved.

- [import.external .filter.long.report, q-value rule](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L311-L318)

The protein-list filter (`proteins.filter`) and the sample-list filter (`samples.filter`) select by identifiers, not by group.

The one place group labels are used in this part is the optional sample-outlier detection: `detect.outliers` accepts `group.column` to compute replicate correlations within a group. The function documents that the robust Z-scores used for the flags are always computed across all samples, and the overview vignette describes the behaviour and its caveats (relative thresholds, `min.flags`).

- [detect.outliers roxygen, group.column and Z-scores](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/detect.outliers.R#L1-L8)
- [detect.outliers roxygen, Z-scores across all samples](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/detect.outliers.R#L28-L39)
- [overview vignette, outlier detection and caveats](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L1108-L1161)

The feature/value filters that define this part are label-free, and the group-aware sample-outlier path is documented; the criterion is met.

## 3. FLT-PRV-RECORD: removed values/features/samples are not recorded with the rule that removed them

The `DEprot` class has no slot that records filtering provenance (it records normalization, randomization and imputation methods, but no filter history).

- [DEprot class slots](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/classes.and.methods.R#L5-L26)

The detection-count filter only prints a message listing the proteins to be removed and then sub-sets via `proteins.filter`; the removed rows are not stored anywhere in the object.

- [remove.undetected.proteins, message only, no record](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/remove.undetected.proteins.R#L87-L93)

The import-time q-value/contaminant filter reports the number of rows removed in a message but does not keep the removed rows or the threshold that removed them.

- [import.external .filter.long.report, message only](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L330-L338)

`samples.filter` also only reports how many samples were retained/removed in a message.

- [samples.filter, message only](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/samples.filter.R#L229-L231)

No removed value, feature or sample can be recovered from the object, and no rule is persisted with the output. The criterion is not met.

## 4. FLT-STD-TEST: the q-value filter is tested against known results and some edge cases are covered, but the detection-count filter is only smoke-tested

The q-value filter has a correctness test that asserts a known outcome: with `q.value = 0.01` two of three proteins survive, and with the q-value filters disabled all three are kept.

- [test-import.readers.R, q-value correctness](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-import.readers.R#L183-L211)

Edge cases are covered for the import helpers and for sample filtering: an empty wide/long table and a table left empty by the filters are reported, and `samples.filter` refuses empty `samples`, refuses removing every sample and warns when a single sample would be kept.

- [test-import.internals.extra.R, empty tables](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-import.internals.extra.R#L216-L243)
- [test-samples.filter.R, empty / remove-all / single-sample edge cases](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-samples.filter.R#L33-L72)

However, the detection-count filter (`remove.undetected.proteins`) is only exercised with `expect_no_error` at `min.n.samples = 1` (which removes nothing), so no test asserts a known number of removed proteins, and there is no edge-case test for an input where every protein (or all rows) would be removed.

- [test-data.manipulation.R, detection-count smoke tests](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-data.manipulation.R#L60-L89)

The all-missing-row removal performed at load time is mentioned in a test but not asserted against a known count.

- [test-load.counts2.R, all-NA row removal mention](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-load.counts2.R#L110-L114)

Because the part's main detection-count filter is not tested against known results or all-removed/all-missing edge cases, the criterion is only partly met (✗).

# Defects noticed

- `remove.undetected.proteins` documents `which.data = "imputed"` as a valid input and the tests exercise it, but imputed counts are complete (no missing values), so `rowSums(!is.na(mat))` equals the number of samples for every protein and the "detected in at least n samples" rule can never remove a protein on that data type; this makes a documented option a no-op. See [remove.undetected.proteins.R#L58-L66](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/remove.undetected.proteins.R#L58-L66) and the completeness of imputed counts in [impute.counts.R#L839-L842](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L839-L842).

# Not run

- The tool and its dependencies were never installed or executed; no tests, scripts, examples or build were run. All evidence is source-traced from read-only inspection.
- The `DEprot` web-manual (pkgdown `docs/`) and the online overview/time-course vignettes were not consulted for behaviour beyond what is in the repository files at the pinned commit; only the repository files (R sources, man pages, `vignettes/`) were read.
- Whether `remove.undetected.proteins` with `which.data = "imputed"` would in practice never remove a protein was inferred from the imputation code (which produces complete matrices); it was not confirmed by running the function.
