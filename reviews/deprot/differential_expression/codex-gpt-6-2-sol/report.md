---
title: "deprot — Differential expression: AI-assisted part review"
author: "Codex (AI-assisted, Codex, version unavailable / GPT-6)"
date: "2026-12-08"
qpda:
  schema: 1
  kind: "review"
  tool: "deprot"
  part: "differential_expression"
  components:
    - name: "DEprot"
      repository: "https://github.com/sebastian-gregoricchio/DEprot"
      version: "aadef39325590ac0bb627adf658de331054ec857"
      commit: "aadef39325590ac0bb627adf658de331054ec857"
  harness: "Codex (version unavailable)"
  model: "GPT-6"
  skill: "qpda-review"
  verdicts:
    - criterion: "DEA-STD-SPEC"
      verdict: "✗"
      reason: "The fitted designs and settings are retained, but the model wrappers use preset designs without a user formula interface or documented rationale. See 1."
    - criterion: "DEA-STD-OUTPUT"
      verdict: "✗"
      reason: "Pairwise workflows report log2 effects and usually standard errors, but observation counts are uneven and time-course effects lack standard errors. See 2."
    - criterion: "DEA-UNB-MULTIPLE"
      verdict: "✗"
      reason: "All workflows document adjustment, and the pairwise methods explain imputation, but the time-course workflow does not document its influence on the test statistic. See 3."
    - criterion: "DEA-PRV-INPUT"
      verdict: "✓"
      reason: "The returned objects link protein results to their test or fitted design, contrast groups and selected input values. See 4."
    - criterion: "DEA-STD-TEST"
      verdict: "✗"
      reason: "Tests check execution, result identities and recovery of simulated temporal patterns, but do not establish coefficient recovery across the pairwise engines. See 5."
    - criterion: "DEA-UNC-REPORT"
      verdict: "✗"
      reason: "Several engines document model-based standard errors and degrees of freedom, but calibration is not established. See 6."
  features:
    - label: "differential-expression testing"
      status: "found"
      implementation: "run.diff.analyses(), run.diff.analyses.limma(), run.diff.analyses.prolfqua(), run.diff.analyses.proDA(), analyze.timecourse()"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.R#L266-L311"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L1189-L1194"
    - label: "moderated t-test (limma or equivalent)"
      status: "found"
      implementation: "run.diff.analyses.limma(), run.diff.analyses.prolfqua(moderate.variance = TRUE)"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.limma.R#L278-L308"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.limma.R#L24-L37"
    - label: "linear or mixed-effects models"
      status: "found"
      implementation: "run.diff.analyses.prolfqua(), run.diff.analyses.limma(), run.diff.analyses.proDA(), analyze.timecourse()"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.prolfqua.R#L272-L276"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L1191-L1203"
    - label: "peptide-level models"
      status: "not found"
    - label: "Bayesian models"
      status: "not found"
  new_features:
    - label: "dropout-aware differential expression without imputation"
      implementation: "run.diff.analyses.proDA()"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L480-L529"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L34-L47"
    - label: "group-by-time interaction testing with natural splines"
      implementation: "analyze.timecourse(group.column = ...)"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/timecourse.R#L650-L708"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/timecourse.R#L458-L468"
  defects:
    - summary: "The overview advertises logistic regression for prolfqua, but the wrapper exposes linear, robust linear and mixed-effects strategies."
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.prolfqua.R#L272-L276"
    - summary: "The proDA which.data parameter lists imputed and randomized layers, but the implementation rejects both."
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L299-L306"
  not_run:
    - "Package installation, builds, examples, scripts and tests were not run under the read-only review protocol. Runtime estimates, interval coverage and nested backend object contents were not verified."
    - "The harness version and exact model variant were unavailable in the review environment."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: deprot
> Part: differential_expression
> Components, each to be cloned at the given version:
> - DEprot: https://github.com/sebastian-gregoricchio/DEprot at aadef39325590ac0bb627adf658de331054ec857
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from the local plugin.

# Method

- Components cloned: DEprot at `aadef39325590ac0bb627adf658de331054ec857`
- Commands run, verbatim, with exit status:
  - `cat .agents/skills/qpda-review/SKILL.md` (exit 0)
  - `ls -a` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -A 80 'id: differential_expression' .agents/skills/qpda-review/references/partlist.yaml` (exit 0)
  - `git init -q src/DEprot` (exit 0)
  - `git -C src/DEprot fetch -q --depth 1 https://github.com/sebastian-gregoricchio/DEprot aadef39325590ac0bb627adf658de331054ec857` (exit 0)
  - `git -C src/DEprot checkout -q --detach FETCH_HEAD` (exit 0)
  - `git -C src/DEprot rev-parse HEAD` (exit 0)
  - `rg --files src/DEprot` (exit 0)
  - `rg -n 'RE1\.0|RE1\.4|RE4\.[2345]|RE7\.[01]' .agents/skills/qpda-review/references/standards/regression.md` (exit 0)
  - `rg -n 'G5\.6' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `head -n 25 harness.log` (exit 0)
  - `ls src/DEprot/R src/DEprot/tests/testthat src/DEprot/vignettes` (exit 0)
  - `rg -n 'RE1\.0|RE1\.4|RE4\.[2345]|RE7\.[01]' .agents/skills/qpda-review/references/standards/regression.md` (exit 0)
  - `rg -n 'G5\.6' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `rg -n 'limma|proDA|prolfqua|SAINTq|differential' src/DEprot/README.md` (exit 0)
  - `nl -ba src/DEprot/R/run.diff.analyses.R` (exit 0)
  - `nl -ba src/DEprot/R/run.diff.analyses.limma.R` (exit 0)
  - `nl -ba src/DEprot/R/run.diff.analyses.proDA.R` (exit 0)
  - `nl -ba src/DEprot/R/run.diff.analyses.prolfqua.R` (exit 0)
  - `rg -n '(^#.*(@details|@param|imput|confidence))|lmFit|eBayes|topTable|duplicateCorrelation|p.adjust|lfcSE|counts.used|model.matrix|proDA::|prolfqua::|strategy.id|\.out =|return\(' src/DEprot/R/run.diff.analyses.limma.R src/DEprot/R/run.diff.analyses.proDA.R src/DEprot/R/run.diff.analyses.prolfqua.R` (exit 0)
  - `rg -n 'expect_|simulat|rnorm|set.seed' src/DEprot/tests/testthat/test-run.diff.analyses* src/DEprot/tests/testthat/test-timecourse.R` (exit 0)
  - `rg -ni 'bayes|peptide.level|SAINTq|run.diff.analyses|analyze.timecourse' src/DEprot/vignettes -g '*.Rmd' -m 15` (exit 0)
  - `sed -n '77,115p;185,197p;295,311p' .agents/skills/qpda-review/references/standards/regression.md` (exit 0)
  - `sed -n '503,513p' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `rg -n 'test_that|expect_equal|expect_lt|expect_gt' src/DEprot/tests/testthat/test-run.diff.analyses*` (exit 0)
  - `rg -n 'proDA::|proDA.out|counts.used|n.obs|lfcSE|model.matrix|p.adjust|censor|imputed' src/DEprot/R/run.diff.analyses.proDA.R` (exit 0)
  - `rg -n 'limma.out|fitted.data =|contrasts =|counts.used|stat.test =|replicate.column =' src/DEprot/R/run.diff.analyses.limma.R` (exit 0)
  - `rg -n 'p.adjust\(|lfcSE|n.samples|counts.used|contrasts =|stat.test =' src/DEprot/R/run.diff.analyses.R` (exit 0)
  - `rg -ni 'peptide.level|bayesian|empirical bayes' src/DEprot/R src/DEprot/man -m 4` (exit 0)
  - `rg -n 'group|F-test|limma::|p.adjust|counts.used' src/DEprot/R/timecourse.R -m 45` (exit 0)
  - `rg -n 'interaction|probabilit|mixture|peptide' src/DEprot/R/SAINTq.R -m 25` (exit 0)
  - `rg -n -A 20 '### Build list|## Build list|diff.analyses.list\[\[i\]\] = list' src/DEprot/R/run.diff.analyses.limma.R src/DEprot/R/run.diff.analyses.proDA.R src/DEprot/R/run.diff.analyses.R` (exit 0)
  - `rg -n -A 13 'diff.tb\$lfcSE =|### Determine|modelFunction = switch' src/DEprot/R/run.diff.analyses.proDA.R src/DEprot/R/run.diff.analyses.prolfqua.R src/DEprot/R/run.diff.analyses.limma.R` (exit 0)
  - `rg -n 'p.adjust|imput|effective FDR|uncertainty|calibrat' src/DEprot/vignettes/articles/DEprot.overview.vignette.Rmd -m 8` (exit 0)
  - `git -C src/DEprot status --short` (exit 0)
  - `rg -n -i 'effective fdr|fdr.*prolfqua|prolfqua.*fdr' src/DEprot/vignettes src/DEprot/R/generate.mm.R` (exit 0)
  - `rg -n 'design = design|fit = fit|counts.used =|params = list|padj.method|which.data' src/DEprot/R/timecourse.R -m 30` (exit 0)
  - `rg -n 'expect_|test_that' src/DEprot/tests/testthat/test-timecourse.R -m 30` (exit 0)
  - `rg -n -A 13 'simulat|parameter recovery' src/DEprot/tests/testthat/test-run.diff.analyses*` (exit 1)
  - `rg -n -A 12 '### Collect|differential.analyses.params = list' src/DEprot/R/run.diff.analyses.R src/DEprot/R/run.diff.analyses.limma.R src/DEprot/R/run.diff.analyses.proDA.R` (exit 0)
  - `rg -n -A 5 'Feature|' .agents/skills/qpda-review/references/features.md -m 1` (exit 0)
  - `rg -n 'codex [0-9]|gpt-6' harness.log -m 1 -o` (exit 1)
  - `rg -n -A 12 'effective fdr' src/DEprot/R/generate.mm.R` (exit 0)
  - `rg -n -A 22 'counts.used = mat' src/DEprot/R/timecourse.R` (exit 0)
  - `rg -n 'logistic|logistf|which.data|^#.*imput' src/DEprot/R/run.diff.analyses.prolfqua.R -m 18` (exit 0)
  - `rg -n -A 9 'vignette|protein level|protein_Id' src/DEprot/R/run.diff.analyses.prolfqua.R -m 6` (exit 0)
  - `rg -n -A 5 'only the non-flat|most of the|sensitivity|false positive|archetypes !=' src/DEprot/tests/testthat/test-timecourse.R -m 8` (exit 0)
  - `rg -n -A 7 'results =|data.frame\(' src/DEprot/R/timecourse.R -m 16` (exit 0)
  - `rg -n -A 10 'statistic =|df =|topTable\(' src/DEprot/R/run.diff.analyses.limma.R -m 7` (exit 0)
  - `rg -n -A 13 'proDA::proDA|Test the contrast' src/DEprot/R/run.diff.analyses.proDA.R` (exit 0)
  - `rg -ni 'imput|coverage|confidence' src/DEprot/vignettes/articles/DEprot.timecourse.vignette.Rmd -m 18` (exit 0)
  - `rg -n -A 9 'n.samples.group1 =|diff.tb\$statistic =|new\(Class = "DEprot.analyses"' src/DEprot/R/run.diff.analyses.R` (exit 0)
  - `rg -n -A 10 'expect_no_error|expect_equal' src/DEprot/tests/testthat/test-run.diff.analyses.limma.R src/DEprot/tests/testthat/test-run.diff.analyses.prolfqua.R -m 2` (exit 0)
  - `rg -n -A 13 'which.data.*String|@details' src/DEprot/R/run.diff.analyses.proDA.R -m 2` (exit 0)
  - `nl -ba src/DEprot/R/run.diff.analyses.R` (exit 0)
  - `nl -ba src/DEprot/vignettes/articles/DEprot.overview.vignette.Rmd` (exit 0)
  - `nl -ba src/DEprot/R/run.diff.analyses.limma.R` (exit 0)
  - `nl -ba src/DEprot/R/run.diff.analyses.prolfqua.R` (exit 0)
  - `nl -ba src/DEprot/R/run.diff.analyses.proDA.R` (exit 0)
  - `nl -ba src/DEprot/R/timecourse.R` (exit 0)
  - `nl -ba src/DEprot/tests/testthat/test-run.diff.analyses.limma.R` (exit 0)
  - `nl -ba src/DEprot/tests/testthat/test-run.diff.analyses.prolfqua.R` (exit 0)
  - `nl -ba src/DEprot/tests/testthat/test-run.diff.analyses.proDA.R` (exit 0)
  - `nl -ba src/DEprot/tests/testthat/test-timecourse.R` (exit 0)
  - `nl -ba src/DEprot/vignettes/articles/DEprot.timecourse.vignette.Rmd` (exit 0)
  - `nl -ba src/DEprot/R/SAINTq.R` (exit 0)
  - `head -n 19 report.md` (exit 0)
  - `cat report.md` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

DEprot tests pairwise protein abundance differences with t or Wilcoxon tests, limma, prolfqua and dropout-aware proDA. It also tests group-by-time interactions with limma. The returned objects preserve inputs and contrast metadata, while feature-level observation counts, uncertainty calibration and parameter-recovery coverage vary or are missing.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| DEA-STD-SPEC | ✗ | The fitted designs and settings are retained, but the model wrappers use preset designs without a user formula interface or documented rationale. See 1. |
| DEA-STD-OUTPUT | ✗ | Pairwise workflows report log2 effects and usually standard errors, but observation counts are uneven and time-course effects lack standard errors. See 2. |
| DEA-UNB-MULTIPLE | ✗ | All workflows document adjustment, and the pairwise methods explain imputation, but the time-course workflow does not document its influence on the test statistic. See 3. |
| DEA-PRV-INPUT | ✓ | The returned objects link protein results to their test or fitted design, contrast groups and selected input values. See 4. |
| DEA-STD-TEST | ✗ | Tests check execution, result identities and recovery of simulated temporal patterns, but do not establish coefficient recovery across the pairwise engines. See 5. |
| DEA-UNC-REPORT | ✗ | Several engines document model-based standard errors and degrees of freedom, but calibration is not established. See 6. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| differential-expression testing | found | [run.diff.analyses(), run.diff.analyses.limma(), run.diff.analyses.prolfqua(), run.diff.analyses.proDA(), analyze.timecourse()](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.R#L266-L311), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L1189-L1194) |
| moderated t-test (limma or equivalent) | found | [run.diff.analyses.limma(), run.diff.analyses.prolfqua(moderate.variance = TRUE)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.limma.R#L278-L308), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.limma.R#L24-L37) |
| linear or mixed-effects models | found | [run.diff.analyses.prolfqua(), run.diff.analyses.limma(), run.diff.analyses.proDA(), analyze.timecourse()](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.prolfqua.R#L272-L276), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L1191-L1203) |
| peptide-level models | not found |  |
| Bayesian models | not found |  |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| dropout-aware differential expression without imputation | [run.diff.analyses.proDA()](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L480-L529) |
| group-by-time interaction testing with natural splines | [analyze.timecourse(group.column = ...)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/timecourse.R#L650-L708) |

# Details

## 1. DEA-STD-SPEC: Model specification and assumptions

The wrappers document how conditions and replicate IDs enter comparisons. limma builds group indicators and optionally estimates within-replicate correlation. prolfqua fixes group-only formulas or adds a replicate random intercept. proDA documents its intensity-dependent dropout assumption and returns both the design and the contrast. The time-course result also stores its design. These interfaces take column names and model options, with no documented rationale for omitting a formula interface. Distributional assumptions and consequences of violations are documented unevenly across methods.

- [Prespecified designs and pairing](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L1189-L1203)
- [limma design and fitting](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.limma.R#L278-L300)
- [prolfqua model formulas](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.prolfqua.R#L272-L276)
- [proDA censoring assumptions](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L34-L47)
- [proDA design and contrast output](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L852-L865)
- [Time-course design output](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/timecourse.R#L944-L964)

## 2. DEA-STD-OUTPUT: Effects, uncertainty and observation counts

The pairwise tests report log2 mean differences and the t-test standard error. Their within-group nonmissing counts are used to compute standard errors of the means and are omitted from the results table. Wilcoxon has no standard error for the reported mean difference. The prolfqua result table also omits the counts computed for the group summaries. proDA reports the model contrast, its standard error, observed counts by contrast group and an approximate effective sample size. Time-course results give kinetic descriptors alongside p-values without feature-level observation counts or uncertainty for the descriptors.

- [Pairwise effect](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.R#L266-L273)
- [Pairwise uncertainty and counts used for group summaries](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.R#L381-L391)
- [prolfqua count calculation and output fields](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.prolfqua.R#L478-L512)
- [proDA contrast uncertainty and counts](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L654-L677)
- [Time-course result columns](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/timecourse.R#L787-L805)

## 3. DEA-UNB-MULTIPLE: Multiple testing and imputation

The metadata levels determine the groups or fitted design before testing. The pairwise t and Wilcoxon workflow adjusts protein p-values separately for each contrast. limma and proDA expose adjustment choices, and prolfqua uses the FDR estimated by its backend. The pairwise documentation warns that imputed intensities can shrink variance and understate standard errors. proDA instead rejects imputed and randomized layers and models missing values through sample-specific dropout. Time-course testing adjusts across proteins and defaults to the imputed layer. Its documentation does not explain the influence of imputed values on the moderated interaction test.

- [Pairwise groups](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.R#L191-L198)
- [Pairwise adjustment and imputation documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.R#L6-L29)
- [Per-contrast p-value adjustment](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.R#L333-L338)
- [limma adjustment and empirical null](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.limma.R#L36-L44)
- [prolfqua adjustment documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L1357-L1357)
- [proDA adjustment](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L516-L529)
- [proDA rejects replacement layers](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L299-L310)
- [Time-course data and adjustment defaults](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/timecourse.R#L458-L468)
- [Interaction test and adjustment](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/timecourse.R#L650-L708)

## 4. DEA-PRV-INPUT: Traceability to model, contrast and inputs

The named pairwise result lists map to stored contrast records with sample IDs. The base result object retains the abundance layers and log base, and records the selected layer, test and pairing settings. limma stores the contrast fit, proDA stores the fitted object with its design and numeric contrast, and prolfqua retains the transformed LFQ input, scaling factors, model and contrast. The time-course result keeps the actual input matrix, sample metadata and design, from which the group-by-time hypothesis is identified.

- [Named sample groups](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.R#L191-L198)
- [Pairwise result keys and stored provenance](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.R#L547-L591)
- [limma fitted contrast](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.limma.R#L594-L608)
- [proDA fit and contrast](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L852-L865)
- [prolfqua fit and transformed values](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.prolfqua.R#L669-L682)
- [Time-course input and design](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/timecourse.R#L939-L964)

## 5. DEA-STD-TEST: Exact relations and parameter recovery

The limma and prolfqua tests exercise the fitted workflows on packaged examples. proDA tests check the reported detected counts, the statistic-to-effect-to-standard-error identity and contrast weights. Those checks do not compare coefficients against known truths. The grouped time-course simulation checks discrimination of non-flat trajectories and group-specific output. The reviewed tests do not establish recovery of known model coefficients within tolerance across the main entry points or test exact predictor and response relationships for the pairwise models.

- [limma smoke test](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-run.diff.analyses.limma.R#L24-L31)
- [prolfqua smoke test](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-run.diff.analyses.prolfqua.R#L20-L26)
- [proDA count and statistic assertions](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-run.diff.analyses.proDA.R#L134-L149)
- [proDA contrast weights](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-run.diff.analyses.proDA.R#L172-L177)
- [Grouped time-course simulation assertions](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-timecourse.R#L325-L343)

## 6. DEA-UNC-REPORT: Uncertainty reporting and calibration

The Welch and paired t tests expose standard errors and degrees of freedom, with a documented recipe for confidence intervals. limma returns a moderated standard error, prolfqua documents the standard error used for its contrast, and proDA describes how censoring uncertainty enters the contrast standard error. The proDA identity test checks internal consistency. The reviewed material gives no interval coverage or equivalent calibration checks for these quantities. The time-course result gives significance and fitted trajectory descriptors without uncertainty for those descriptors.

- [t-test interval and imputation caveat](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.R#L21-L29)
- [limma moderated uncertainty](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.limma.R#L24-L37)
- [prolfqua contrast uncertainty](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.prolfqua.R#L21-L27)
- [proDA censoring uncertainty](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L34-L43)
- [proDA internal consistency test](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-run.diff.analyses.proDA.R#L145-L149)
- [Time-course uncertainty caveat](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.timecourse.vignette.Rmd#L425-L425)

The differential abundance wrappers operate on protein rows. Empirical Bayes moderation is covered by the moderated-test row. SAINTq estimates posterior probabilities of protein interactions and is outside the differential abundance review. [Protein-level model input](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.prolfqua.R#L302-L309), [empirical Bayes moderation in proDA](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L16-L19), [SAINTq scope](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/SAINTq.R#L4-L19).

# Defects noticed

- The overview advertises logistic regression for prolfqua, but the wrapper exposes linear, robust linear and mixed-effects strategies. [Overview](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L1189-L1194), [strategy selection](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.prolfqua.R#L272-L276).
- The proDA which.data parameter lists imputed and randomized layers, but the implementation rejects both. [Parameter documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L29-L29), [input check](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L299-L306).

# Not run

- Package installation, builds, examples, scripts and tests were not run under the read-only review protocol. Runtime estimates, interval coverage and nested backend object contents were not verified.
- The harness version and exact model variant were unavailable in the review environment.
