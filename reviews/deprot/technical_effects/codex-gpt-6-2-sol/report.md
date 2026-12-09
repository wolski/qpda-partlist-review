---
title: "deprot — Technical-effect correction: AI-assisted part review"
author: "Accountable reviewer unspecified (AI-assisted, Codex / GPT-6)"
date: 2026-12-08
qpda:
  schema: 1
  kind: review
  tool: deprot
  part: technical_effects
  components:
    - name: DEprot
      repository: https://github.com/sebastian-gregoricchio/DEprot
      version: aadef39325590ac0bb627adf658de331054ec857
      commit: aadef39325590ac0bb627adf658de331054ec857
  harness: "Codex (version unavailable)"
  model: "GPT-6"
  skill: qpda-review
  verdicts:
    - criterion: TEC-STD-DOC
      verdict: "✗"
      reason: "Primary references and several algorithm assumptions are documented, but the correction guidance omits the need to distinguish batch from biological condition. See 1."
    - criterion: TEC-UNB-BIOLOGY
      verdict: "✗"
      reason: "The correction receives no biological design, and the limma test uses fit degrees of freedom without accounting for the preceding correction. See 2."
    - criterion: TEC-PRV-RAW
      verdict: "✓"
      reason: "The returned object keeps uncorrected values for retained samples and proteins alongside the corrected matrix. See 3."
    - criterion: TEC-STD-TEST
      verdict: "✗"
      reason: "Tests exercise correction and its output structure, but do not verify recovery against a known technical effect. See 4."
  features:
    - label: "technical effects handled as a corrected matrix"
      status: "found"
      implementation: "harmonize.batches(algorithm = \"ComBat\" or \"limma\")"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/harmonize.batches.R#L110-L126"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/harmonize.batches.Rd#L18-L44"
    - label: "technical effects handled as a model term"
      status: "unclear"
      implementation: "run.diff.analyses.proDA() and run.diff.analyses.limma() with include.rep.model"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L425-L435"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/run.diff.analyses.proDA.Rd#L39-L41"
      note: "A metadata column can supply a fixed replicate effect in proDA or a correlation block in limma. The documentation describes replicate IDs and does not describe using either entry point for technical batches."
    - label: "run-order drift correction"
      status: "not found"
  new_features: []
  defects:
    - summary: "The overview calls HarmonizR optional and promises an installation warning, but DESCRIPTION lists it in Imports."
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/DESCRIPTION#L18-L44"
    - summary: "The generated methods text says the correction avoids protein loss, but the correction explicitly removes proteins absent from the corrected matrix."
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/generate.mm.R#L441-L448"
    - summary: "The generated methods text calls the block setting a variable, but the help defines it as a number of batches grouped together."
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/generate.mm.R#L441-L450"
  not_run:
    - "Package installation, examples, tests, and numerical verification of correction and downstream inference were not run under the source-only review protocol."
    - "HarmonizR, ComBat, and limma internals were outside the pinned DEprot component. The review traces DEprot’s calls and output handling."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: deprot
> Part: technical_effects
> Components, each to be cloned at the given version:
> - DEprot: https://github.com/sebastian-gregoricchio/DEprot at aadef39325590ac0bb627adf658de331054ec857
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin at an unknown commit.

# Method

- Components cloned: DEprot at `aadef39325590ac0bb627adf658de331054ec857`.
- Commands run, verbatim, with their exit status
  - `cat .agents/skills/qpda-review/SKILL.md` (exit 0)
  - `ls -a` (exit 0)
  - `git init -q src/DEprot` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -A 95 'id: technical_effects' .agents/skills/qpda-review/references/partlist.yaml` (exit 0)
  - `git -C src/DEprot fetch -q --depth 1 https://github.com/sebastian-gregoricchio/DEprot aadef39325590ac0bb627adf658de331054ec857` (exit 0)
  - `rg -n -A 4 'G1\.0|G1\.3|G5\.4|G5\.6' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `git -C src/DEprot checkout -q --detach FETCH_HEAD` (exit 0)
  - `git -C src/DEprot rev-parse HEAD` (exit 0)
  - `git -C src/DEprot ls-files` (exit 0)
  - `rg -in 'batch|run.order|drift|covariate|removeBatchEffect|combat|technical effect' src/DEprot -g '*.R' -g '*.md' -g '*.Rmd' -g '*.Rd' -g '*.qmd'` (exit 0)
  - `nl -ba src/DEprot/R/harmonize.batches.R` (exit 0)
  - `nl -ba src/DEprot/man/harmonize.batches.Rd` (exit 0)
  - `rg -n 'batch|covariate|paired|lmFit|model.matrix|norm.counts|df.residual' src/DEprot/R/run.diff.analyses.limma.R src/DEprot/R/run.diff.analyses.proDA.R src/DEprot/R/run.diff.analyses.prolfqua.R` (exit 0)
  - `rg -in 'run.order|injection.order|drift|loess|HarmonizR|random.effect' src/DEprot/R src/DEprot/man src/DEprot/vignettes src/DEprot/README.md -l` (exit 0)
  - `rg -n 'harmoniz|ComBat|batch.effect' src/DEprot/tests -l` (exit 0)
  - `rg -n 'version|model|author' harness.log` (exit 0)
  - `rg -in -m 15 'HarmonizR|ComBat|batch correction|batch effect' src/DEprot/vignettes src/DEprot/README.md src/DEprot/NEWS.md src/DEprot/R/generate.mm.R` (exit 0)
  - `rg -n 'test_that|expect_|harmoniz|offset' src/DEprot/tests/testthat/test-harmonize.outliers.R src/DEprot/tests/testthat/test-normalizations.R` (exit 0)
  - `rg -n 'replicate.column|duplicateCorrelation|lmFit|df.residual|which.data|normalization.method' src/DEprot/R/run.diff.analyses.limma.R src/DEprot/man/diff.analyses.limma.Rd` (exit 2)
  - `rg -n 'formula|lm\(|model.matrix|batch|covariate' src/DEprot/R/run.diff.analyses.prolfqua.R src/DEprot/R/timecourse.R` (exit 0)
  - `rg -n 'raw.counts|norm.counts' src/DEprot/R/proteins.filter.R` (exit 0)
  - `rg -in 'batch|block' src/DEprot/man/run.diff.analyses*.Rd src/DEprot/vignettes/DEprot.Rmd` (exit 0)
  - `rg -n 'limma|Smyth|Ritchie' src/DEprot/R/generate.mm.R` (exit 0)
  - `rg -n -A 46 '^## Batch effect correction' src/DEprot/vignettes/articles/DEprot.overview.vignette.Rmd` (exit 0)
  - `rg -n 'HarmonizR' src/DEprot/DESCRIPTION src/DEprot/NAMESPACE` (exit 0)
  - `rg -n -A 44 'a batch-corrected object re-runs' src/DEprot/tests/testthat/test-samples.filter.R` (exit 0)
  - `rg -n -A 23 'HarmonizR batch correction' src/DEprot/tests/testthat/test-generate.mm.engines.R` (exit 0)
  - `rg -n -i 'run[ _.-]*order|injection[ _.-]*order|signal drift|loess|lowess' src/DEprot/R src/DEprot/man src/DEprot/vignettes src/DEprot/README.md` (exit 1)
  - `rg -n -A 31 '^Package:' src/DEprot/DESCRIPTION` (exit 0)
  - `rg -n -A 15 '^    Imports|^Imports' src/DEprot/DESCRIPTION` (exit 0)
  - `rg -n -A 18 'design = model.matrix' src/DEprot/R/run.diff.analyses.proDA.R` (exit 0)
  - `rg -n -A 17 'design = model.matrix' src/DEprot/R/run.diff.analyses.limma.R` (exit 0)
  - `rg -n -A 14 'HarmonizR\[\[HarmonizR\]\]' src/DEprot/R/generate.mm.R` (exit 0)
  - `rg -in -m 2 'batch|harmoniz' src/DEprot/tests/testthat/test-filter.samples.rebuild.R src/DEprot/tests/testthat/test-combine.enrichments.R src/DEprot/tests/testthat/test-PCoA.R` (exit 0)
  - `rg -n 'normalize|limma|differential' src/DEprot/vignettes/DEprot.Rmd` (exit 0)
  - `git -C src/DEprot status --short` (exit 0)
  - `rg -n 'harness|model' .agents -g '*.md' -l` (exit 0)
  - `rg -n -A 85 'Replay of the batch correction' src/DEprot/tests/testthat/test-filter.samples.rebuild.R` (exit 0)
  - `rg -n -A 16 'for \(i in seq_along|fit <- proDA|fit = proDA|proDA::proDA' src/DEprot/R/run.diff.analyses.proDA.R` (exit 0)
  - `rg -n -B 28 -A 4 'HarmonizR,' src/DEprot/DESCRIPTION` (exit 0)
  - `rg -n -A 8 'which.data.*c\("norm"' src/DEprot/R/run.diff.analyses.limma.R` (exit 0)
  - `rg -n -A 19 'df.prior \+ fitted.data' src/DEprot/R/run.diff.analyses.limma.R` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

DEprot uses HarmonizR with ComBat or limma to produce a corrected matrix and keeps the original values for retained samples and proteins. The review found gaps in the documentation of assumptions, protection of biological differences and downstream inference, and tests against a known batch effect.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TEC-STD-DOC | ✗ | Primary references and several algorithm assumptions are documented, but the correction guidance omits the need to distinguish batch from biological condition. See 1. |
| TEC-UNB-BIOLOGY | ✗ | The correction receives no biological design, and the limma test uses fit degrees of freedom without accounting for the preceding correction. See 2. |
| TEC-PRV-RAW | ✓ | The returned object keeps uncorrected values for retained samples and proteins alongside the corrected matrix. See 3. |
| TEC-STD-TEST | ✗ | Tests exercise correction and its output structure, but do not verify recovery against a known technical effect. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| technical effects handled as a corrected matrix | found | [harmonize.batches()](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/harmonize.batches.R#L110-L126), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/harmonize.batches.Rd#L18-L44) |
| technical effects handled as a model term | unclear | A metadata column can supply a fixed replicate effect in proDA or a correlation block in limma. The documentation describes replicate IDs and does not describe using either entry point for technical batches. [proDA design](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L425-L435), [limma design](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.limma.R#L278-L293), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/run.diff.analyses.proDA.Rd#L39-L41) |
| run-order drift correction | not found | |

New features (no row yet):

none

# Details

## 1. TEC-STD-DOC: Method references and assumptions

The overview cites the primary HarmonizR paper, explains the replication needed for ComBat scale estimation, and describes limma’s mean-only adjustment. The help defines the four ComBat modes by prior and adjustment target, and `generate.mm()` supplies published references for HarmonizR, ComBat, and limma.

The correction guidance tells users to supply the batch column. It does not explain the need to distinguish biological condition from batch, or when an imbalance between the two can cause the correction to remove biological signal. The references satisfy G1.0. The assumptions guidance is incomplete for G1.3.

- [Overview and primary HarmonizR citation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L318-L327)
- [ComBat and limma assumptions in the overview](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L353-L361)
- [ComBat modes in the help](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/harmonize.batches.Rd#L18-L44)
- [Published references](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/generate.mm.R#L102-L125)
- [References selected for each correction algorithm](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/generate.mm.R#L429-L450)

## 2. TEC-UNB-BIOLOGY: Biological differences and degrees of freedom

`harmonize.batches()` accepts a batch column. It builds a sample-and-batch descriptor and sends it with the raw matrix to HarmonizR. The documented path supplies no biological group or contrast design to preserve biological differences during correction.

With `which.data = "normalized"`, `run.diff.analyses.limma()` reads the corrected matrix. Its fit uses the contrast condition and optional replicate blocking, and the reported degrees of freedom come from that fit’s prior and residual degrees of freedom. This path does not carry forward degrees of freedom from HarmonizR or automatically fit the stored batch column. The separately documented replicate-blocking interface does not establish a documented batch workflow.

- [Correction interface](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/harmonize.batches.R#L53-L60)
- [Descriptor and delegated correction](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/harmonize.batches.R#L100-L126)
- [Normalized matrix selection](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.limma.R#L205-L213)
- [Contrast design and optional replicate blocking](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.limma.R#L278-L293)
- [Reported degrees of freedom](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.limma.R#L326-L336)
- [proDA replicate blocking](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L425-L435)

## 3. TEC-PRV-RAW: Paired raw and corrected values

The function copies the input object, writes corrected values to `norm.counts`, and keeps `raw.counts` for the retained samples and proteins. When correction drops samples or proteins, the function subsets the raw data accordingly. The tests assert equality of the raw slots on a fixture where the original raw matrix is retained.

- [Raw-slot retention and corrected-slot assignment](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/harmonize.batches.R#L154-L177)
- [Filtering of proteins absent from the corrected matrix](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/harmonize.batches.R#L193-L221)
- [Raw-row filtering](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/proteins.filter.R#L64-L69)
- [Raw matrix equality assertion](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-harmonize.outliers.R#L31-L40)

## 4. TEC-STD-TEST: Tests with known technical effects

The correction tests assign batch labels to an existing fixture and check output class, dimensions or sample order, raw-slot retention, method metadata, and sparse-design behavior. The sample-filter tests also exercise repeated correction. The batch labels define a grouping for the tests, and the assertions give no known batch-effect magnitude or expected corrected values to check. The suite therefore does not establish the known-effect correctness or recovery called for by G5.4 and G5.6.

- [Fixture construction and output assertions](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-harmonize.outliers.R#L5-L53)
- [Algorithm modes, blocking and sparse designs](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-harmonize.outliers.R#L57-L108)
- [Normalization tests for both algorithms](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-normalizations.R#L83-L125)
- [Correction replay after sample filtering](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-filter.samples.rebuild.R#L260-L304)

# Defects noticed

- The overview calls HarmonizR optional and promises an installation warning, but DESCRIPTION lists it in Imports. [Evidence](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/DESCRIPTION#L18-L44), [Related source](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L318-L324).
- The generated methods text says the correction avoids protein loss, but the correction explicitly removes proteins absent from the corrected matrix. [Evidence](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/generate.mm.R#L441-L448), [Related source](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/harmonize.batches.R#L193-L221).
- The generated methods text calls the block setting a variable, but the help defines it as a number of batches grouped together. [Evidence](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/generate.mm.R#L441-L450), [Related source](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/harmonize.batches.Rd#L42-L44).

# Not run

- Package installation, examples, tests, and numerical verification of correction and downstream inference were not run under the source-only review protocol.
- HarmonizR, ComBat, and limma internals were outside the pinned DEprot component. The review traces DEprot’s calls and output handling.
