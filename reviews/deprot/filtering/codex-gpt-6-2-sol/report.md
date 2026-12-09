---
title: "deprot — Filtering: AI-assisted part review"
author: "Codex (AI-assisted, Codex / GPT-6)"
date: 2026-12-08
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
  harness: Codex
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: FLT-STD-DOC
      verdict: "✗"
      reason: "Cutoffs and ID selection are described, but source-specific q-value and contaminant rules and bait eligibility are incompletely documented. See 1."
    - criterion: FLT-UNB-LABELS
      verdict: "✗"
      reason: "proDA documents and handles its contrast-specific eligibility rule, but SAINTq leaves the bait-specific eligibility rule and its effect on scoring undocumented. See 2."
    - criterion: FLT-PRV-RECORD
      verdict: "✗"
      reason: "Some exclusions leave messages or result placeholders, but removed data and per-item rules are not recoverable from the filtered outputs. See 3."
    - criterion: FLT-STD-TEST
      verdict: "✗"
      reason: "Tests assert selected filter results and some empty cases, but do not establish retained IDs and empty or all-missing behavior for the detection-count filter. See 4."
  features:
    - label: "filter by q-value or score"
      status: "found"
      implementation: "import.external(q.value, pg.q.value)"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L311-L319"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/import.external.Rd#L55-L59"
    - label: "filter by number of peptides per protein"
      status: "not found"
    - label: "filter by detection count across all samples"
      status: "found"
      implementation: "remove.undetected.proteins(min.n.samples); run.diff.analyses.proDA(min.detected); import.external() and import.msstats() on finalization"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/remove.undetected.proteins.R#L84-L93"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/remove.undetected.proteins.R#L3-L9"
    - label: "filter by detection count per group"
      status: "unclear"
      implementation: "SAINTq()"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/SAINTq.R#L263-L273"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2123-L2131"
      note: "The bait-specific scoring path requires at least one observed bait replicate. The documentation defines the count but leaves this eligibility rule implicit."
  new_features:
    - label: "filter by detection count across the samples of a contrast"
      implementation: "run.diff.analyses.proDA()"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L439-L450"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/run.diff.analyses.proDA.Rd#L110-L117"
    - label: "filter contaminants and decoys on import"
      implementation: "import.external(remove.contaminants, contaminant.pattern)"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L321-L328"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/import.external.Rd#L61-L64"
    - label: "filter proteins by identifier"
      implementation: "proteins.filter(proteins, mode)"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/proteins.filter.R#L52-L70"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/proteins.filter.R#L3-L9"
    - label: "filter samples by identifier"
      implementation: "samples.filter(samples, mode)"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/samples.filter.R#L212-L231"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/samples.filter.Rd#L22-L28"
    - label: "filter samples to those listed in metadata"
      implementation: "import.external(subset.to.metadata); import.msstats(subset.to.metadata)"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L470-L501"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/import.external.Rd#L69-L73"
  defects:
    - summary: "The loader reports all-missing rows but also removes rows whose observed intensities are all zero."
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/load.counts2.R#L103-L111"
    - summary: "The long-report precursor cutoff is documented as run-specific, but the DIA-NN reader can fall back to Global.Q.Value."
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L377-L382"
  not_run:
    - "Runtime behavior, examples, builds, and test outcomes were not checked because the skill requires source-only review."
    - "The exact Codex harness version and backend model identifier were unavailable."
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

qpda-review, from local plugin.

# Method

- Components cloned: DEprot at aadef39325590ac0bb627adf658de331054ec857.
- Commands run, verbatim, with exit status:
  - ``cat .agents/skills/qpda-review/SKILL.md; ls -a`` (exit 0)
  - ``cat .agents/skills/qpda-review/references/report-template.md`` (exit 0)
  - ``rg -A 47 'id: filtering' .agents/skills/qpda-review/references/partlist.yaml`` (exit 0)
  - ``git init -q src/DEprot`` (exit 0)
  - ``git -C src/DEprot fetch -q --depth 1 https://github.com/sebastian-gregoricchio/DEprot aadef39325590ac0bb627adf658de331054ec857`` (exit 0)
  - ``rg -n 'G1\.0|G1\.3|G5\.4|G5\.8a|G5\.8c' .agents/skills/qpda-review/references/standards/general.md`` (exit 0)
  - ``head -30 harness.log`` (exit 0)
  - ``sed -n '60,67p;110,115p;484,503p;520,535p' .agents/skills/qpda-review/references/standards/general.md`` (exit 0)
  - ``git -C src/DEprot checkout -q --detach FETCH_HEAD`` (exit 0)
  - ``rg --files --hidden -g '!.git/**' src/DEprot`` (exit 0)
  - ``git -C src/DEprot rev-parse HEAD`` (exit 0)
  - ``rg -in 'filter|contaminant|q.value|unique.peptide|complete.cases|rowSums' src/DEprot -g '*.R' -g '*.Rd' -g '*.md' -g '*.Rmd' -g '*.qmd'`` (exit 0)
  - ``rg --files src/DEprot/tests`` (exit 0)
  - ``rg -n 'remove.undetected|proteins.filter|samples.filter|import.external|Q.Value|q.value|contaminant' src/DEprot/tests -g '*.R' -l`` (exit 0)
  - ``rg -n 'min\.detect|min\.pept|remove\.undetected|rowSums\(!is.na|rowMeans\(is.na|\.filter.long.report|^import.external' src/DEprot/R -g '*.R'`` (exit 0)
  - ``git -C src/DEprot rev-parse HEAD`` (exit 0)
  - ``nl -ba src/DEprot/R/remove.undetected.proteins.R`` (exit 0)
  - ``nl -ba src/DEprot/R/proteins.filter.R`` (exit 0)
  - ``rg -n 'test_that|expect_' src/DEprot/tests/testthat/test-data.manipulation.R src/DEprot/tests/testthat/test-import.external.R src/DEprot/tests/testthat/test-samples.filter.R`` (exit 0)
  - ``rg -in 'peptide.?count|unique peptides|razor.*peptide|min.{0,12}peptides|at least.{0,15}peptides|peptides per protein' src/DEprot/R src/DEprot/man src/DEprot/vignettes`` (exit 0)
  - ``rg -n 'keep|return\(|removed|group' src/DEprot/R/samples.filter.R -m 43`` (exit 0)
  - ``rg -n 'keep|return\(|filter|contaminant|decoy' src/DEprot/R/import.external.R`` (exit 0)
  - ``rg -n 'min.detected|contrast|independent filtering' src/DEprot/man/run.diff.analyses.proDA.Rd`` (exit 0)
  - ``rg -n 'min.detected|prot.usable|prot.order|NA_real_|test_diff' src/DEprot/R/run.diff.analyses.proDA.R`` (exit 0)
  - ``rg -n 'min.detected|filter|all.missing' src/DEprot/tests/testthat/test-run.diff.analyses.proDA.R src/DEprot/tests/testthat/test-import.readers.R src/DEprot/tests/testthat/test-protein.info.R`` (exit 0)
  - ``sed -n '160,221p;298,340p;368,382p;510,525p;715,729p' src/DEprot/R/import.external.R`` (exit 0)
  - ``rg -n 'q.value|all rows|empty|filter' src/DEprot/tests/testthat/test-import.internals.R src/DEprot/tests/testthat/test-import.internals.extra.R src/DEprot/tests/testthat/test-import.readers.R`` (exit 0)
  - ``rg -n '.' src/DEprot/man/import.external.Rd -m 100`` (exit 0)
  - ``rg -n '^[^#].*(keep|rowSums|all.na|all.missing|> 0|< 2)' src/DEprot/R/load.counts2.R src/DEprot/R/load.counts.R src/DEprot/R/impute.counts.R src/DEprot/R/internal_functions.import.R -m 22`` (exit 0)
  - ``rg -n '.' src/DEprot/R/internal_functions.import.R -m 600`` (exit 0)
  - ``rg -n 'subset.to.metadata|only.counts|^.*cnt = cnt' src/DEprot/R/internal_functions.import.R`` (exit 0)
  - ``rg -n '.' src/DEprot/R/load.counts2.R -m 115`` (exit 0)
  - ``rg -n '.' src/DEprot/man/samples.filter.Rd -m 32`` (exit 0)
  - ``rg -n 'all.NA|all.zero|all.missing|zero.rows|empty|undetected' src/DEprot/tests/testthat/test-load.counts2.R src/DEprot/tests/testthat/test-load.counts.R`` (exit 0)
  - ``git -C src/DEprot status --short`` (exit 0)
  - ``rg -n 'min.samples.per.group|contrasts.info|adj.*p|p.adjust' src/DEprot/R/run.diff.analyses.proDA.R -m 38`` (exit 0)
  - ``rg -n 'n.present.values|remove|filter' src/DEprot/R/impute.counts.R -m 28`` (exit 0)
  - ``rg -n '410|.' src/DEprot/tests/testthat/test-import.internals.extra.R -m 12`` (exit 0)
  - ``rg -n 'test_that|all-NA' src/DEprot/tests/testthat/test-import.internals.R -m 30`` (exit 0)
  - ``rg -in 'ignore previous|instructions for (agents|reviewers)|prompt injection' src/DEprot -g '*.md' -g '*.R'`` (exit 1)
  - ``rg -n 'all-NA|all-NA|only NA|all NA' src/DEprot/man/load.counts*.Rd src/DEprot/vignettes/articles/DEprot.overview.vignette.Rmd`` (exit 1)
  - ``nl -ba src/DEprot/R/run.diff.analyses.proDA.R`` (exit 0)
  - ``nl -ba src/DEprot/R/import.external.R`` (exit 0)
  - ``nl -ba src/DEprot/man/run.diff.analyses.proDA.Rd`` (exit 0)
  - ``nl -ba src/DEprot/R/samples.filter.R`` (exit 0)
  - ``nl -ba src/DEprot/vignettes/articles/DEprot.overview.vignette.Rmd`` (exit 0)
  - ``nl -ba src/DEprot/R/SAINTq.R`` (exit 0)
  - ``nl -ba src/DEprot/man/SAINTq.Rd`` (exit 0)
  - ``nl -ba src/DEprot/tests/testthat/test-import.readers.R`` (exit 0)
  - ``nl -ba src/DEprot/tests/testthat/test-import.internals.extra.R`` (exit 0)
  - ``nl -ba src/DEprot/tests/testthat/test-protein.info.R`` (exit 0)
  - ``rg -n 'test_that|absent|missing|BFDR' src/DEprot/tests/testthat/test-SAINTq.R -m 24`` (exit 0)
  - ``rg -in 'reference|doi:|Ahlmann' src/DEprot/man/run.diff.analyses.proDA.Rd`` (exit 0)
  - ``rg -n -A 17 'remove.undetected.proteins keeps' src/DEprot/tests/testthat/test-protein.info.R`` (exit 0)
  - ``rg -in 'saintq|detected in.*bait' src/DEprot/vignettes/articles/DEprot.overview.vignette.Rmd -m 26`` (exit 0)
  - ``rg -n -A 12 'Matching.*metadata|subset.to.metadata' src/DEprot/man/import.msstats.Rd`` (exit 0)
  - ``rg -n 'missing|detected' src/DEprot/tests/testthat/test-run.diff.analyses.proDA.R -m 24`` (exit 0)
  - ``rg -n -A 21 'one element per bait' src/DEprot/vignettes/articles/DEprot.overview.vignette.Rmd`` (exit 0)
  - ``rg -n '\.finalize.import|subset.to.metadata' src/DEprot/R/import.msstats.R`` (exit 0)
  - ``rg -n 'q.value|filter|remove.undetected' src/DEprot/README.md`` (exit 1)
  - ``rg -n 'rowSums\(abs|only NA' src/DEprot/R/load.counts.R`` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

DEprot filters imported measurements by q-value and contaminant status, subsets proteins and samples by identifier, and filters proteins by observed sample count. The filters have gaps in rule documentation, handling of group-dependent eligibility, removal provenance, and test coverage.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| FLT-STD-DOC | ✗ | Cutoffs and ID selection are described, but source-specific q-value and contaminant rules and bait eligibility are incompletely documented. See 1. |
| FLT-UNB-LABELS | ✗ | proDA documents and handles its contrast-specific eligibility rule, but SAINTq leaves the bait-specific eligibility rule and its effect on scoring undocumented. See 2. |
| FLT-PRV-RECORD | ✗ | Some exclusions leave messages or result placeholders, but removed data and per-item rules are not recoverable from the filtered outputs. See 3. |
| FLT-STD-TEST | ✗ | Tests assert selected filter results and some empty cases, but do not establish retained IDs and empty or all-missing behavior for the detection-count filter. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| filter by q-value or score | found | [import.external(q.value, pg.q.value)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L311-L319), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/import.external.Rd#L55-L59) |
| filter by number of peptides per protein | not found | |
| filter by detection count across all samples | found | [remove.undetected.proteins(min.n.samples)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/remove.undetected.proteins.R#L84-L93), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/remove.undetected.proteins.R#L3-L9); [run.diff.analyses.proDA(min.detected)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L358-L364), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/run.diff.analyses.proDA.Rd#L55-L55); [import finalization](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L496-L502), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/import.external.Rd#L91-L96) |
| filter by detection count per group | unclear | [SAINTq() gates scoring on bait detections](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/SAINTq.R#L263-L273), [vignette](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2123-L2131). The vignette defines the count and leaves the eligibility rule implicit. |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| filter by detection count across the samples of a contrast | [run.diff.analyses.proDA()](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L439-L450) |
| filter contaminants and decoys on import | [import.external(remove.contaminants, contaminant.pattern)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L321-L328) |
| filter proteins by identifier | [proteins.filter(proteins, mode)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/proteins.filter.R#L52-L70) |
| filter samples by identifier | [samples.filter(samples, mode)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/samples.filter.R#L212-L231) |
| filter samples to those listed in metadata | [import.external(subset.to.metadata); import.msstats(subset.to.metadata)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L470-L501) |

# Details

## 1. FLT-STD-DOC: Filtering rule documentation

The manuals describe the sample and protein ID rules, the minimum number of detected samples, and the two long-report q-value cutoffs. The import help gives defaults and the option to disable each cutoff, but does not specify the source-specific q-value column selection, the handling of missing q-values, or which flags and patterns are used for contaminants and decoys. For instance, the MaxQuant path also checks the site-only flag. The SAINTq help cites the published scoring method and explains the per-bait model. The vignette defines the number of quantified bait replicates, but leaves the minimum of one implicit.

- [Minimum detections and count layers](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/remove.undetected.proteins.R#L3-L9)
- [Import filter options](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/import.external.Rd#L55-L73)
- [Cutoff comparisons, missing q-values and default long-report contaminant rule](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L311-L328)
- [DIA-NN column selection](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L377-L382)
- [Spectronaut column selection](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L519-L524)
- [MaxQuant source-specific flags](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L716-L729)
- [SAINTq citation and scoring model](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/SAINTq.Rd#L62-L78)
- [Bait replicate count documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2123-L2131)
- [Bait eligibility threshold](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/SAINTq.R#L263-L273)

## 2. FLT-UNB-LABELS: Group labels before testing

The standalone detection-count filter sums non-missing entries across the selected counts matrix. The q-value and contaminant filters read report columns and identifiers, and sample exclusion by ID uses set membership. In proDA, contrast labels resolve to sample IDs before the detection tally. The filter combines a minimum across all model samples with at least one observation across the two compared groups pooled. The documentation explains that zero observations across the contrast leave a flat likelihood, and the fit excludes those rows while keeping proteins detected in just one of the groups. When sample filtering rebuilds a differential analysis, contrasts with too few retained samples are skipped with a warning.

SAINTq uses bait-group labels to select the counts columns and omits preys without a bait detection before scoring. Its vignette explains the per-bait scores and Bayesian FDR calculation but does not explain how the detection requirement defines the scored population or address the effect of that selection on the resulting scores.

- [Standalone count rule](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/remove.undetected.proteins.R#L84-L93)
- [Sample ID selection](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/samples.filter.R#L212-L231)
- [Contrast viability checks after sample removal](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/samples.filter.R#L555-L585)
- [Mapping contrast labels to samples](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L231-L237)
- [Pooled contrast eligibility](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L439-L450)
- [proDA rationale and effect on results](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/run.diff.analyses.proDA.Rd#L103-L117)
- [Bait-specific scoring gate](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/SAINTq.R#L263-L273)
- [Documented counts and scoring outputs](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2130-L2144)

## 3. FLT-PRV-RECORD: Removal records and recovery

The standalone detection rule prints removed protein IDs and then delegates to protein subsetting, which drops the counts and aligned annotation from the returned object. The sample filter reports the number of exclusions and rebuilds from retained columns and metadata. Import can report the aggregate number of removed rows or list discarded sample IDs, but builds the object from the retained data. The filtered outputs do not carry discarded values and their rules.

proDA preserves input protein IDs in the results and joins in fitted statistics, leaving NA statistics for excluded rows. It records the overall minimum-detection setting, but the result construction has no explicit per-protein exclusion code distinguishing low overall detection from absence in the contrast.

- [Removed protein IDs in a message](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/remove.undetected.proteins.R#L84-L93)
- [Annotation and raw counts subset](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/proteins.filter.R#L52-L78)
- [Filtered protein object returned](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/proteins.filter.R#L218-L223)
- [Counts and metadata passed to the sample rebuild](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/samples.filter.R#L311-L324)
- [Rebuilt sample object returned](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/samples.filter.R#L733-L740)
- [Import deletion and aggregate message](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L321-L340)
- [Discarded sample IDs and retained-table construction](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L483-L502)
- [Import output built from retained counts](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L527-L539)
- [Fitted results joined onto all input protein IDs](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L549-L562)
- [Stored proDA threshold](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L900-L909)

## 4. FLT-STD-TEST: Expected results and edge cases

The Spectronaut fixture asserts that one of three proteins is lost with the precursor cutoff enabled. All protein-group q-values in that fixture pass. Protein-ID tests assert annotation alignment and expected retained or excluded IDs, and sample-ID tests assert exact retained IDs and rejection of an empty sample list or removal of every sample. Import helper tests also cover an empty wide table and a long table with no usable values after zero conversion.

The standalone detection-count tests check successful calls on stored inputs, unavailable count layers, and annotation alignment. Those assertions do not compare the retained protein set with a known expected set or pin behavior on an empty input or a deliberately all-missing protein row.

- [Precursor cutoff fixture](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-import.readers.R#L183-L211)
- [Empty wide table and no usable long values](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-import.internals.extra.R#L216-L243)
- [Protein-ID assertions and detection-filter alignment test](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-protein.info.R#L282-L304)
- [Empty sample vector](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-samples.filter.R#L33-L36)
- [Removal of all samples](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-samples.filter.R#L55-L60)
- [Complementary keep and remove results](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-samples.filter.R#L91-L103)
- [Detection-count smoke tests and unavailable layers](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-data.manipulation.R#L60-L88)

# Defects noticed

- The loader classifies its removals as all-NA rows. The absolute row sum also evaluates to zero for rows with observed zeros only, so those rows are removed under the same message. [Loader predicate and message](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/load.counts2.R#L103-L111)
- The precursor cutoff is documented as run-specific. If `Q.Value` is absent, the DIA-NN reader can apply it to `Global.Q.Value`. [Documented cutoff](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/import.external.Rd#L55-L59) · [DIA-NN column selection](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L377-L382)

# Not run

- Runtime behavior, examples, builds, and test outcomes were not checked because the skill requires source-only review.
- The exact Codex harness version and backend model identifier were unavailable.
