---
title: "DEprot — Differential expression: adversary review"
author: "wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-08
qpda:
  schema: 1
  kind: adversary
  tool: deprot
  part: differential_expression
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: DEA-STD-SPEC
      outcome: "confirmed"
      reason: "The vignette documents the model of each of the four methods and the docstrings state the assumptions; params and fitted models are stored with the results. See 1."
    - criterion: DEA-STD-OUTPUT
      outcome: "confirmed"
      reason: "All cited result-table code produces coefficient, p/padj, statistic, df, sd/sem and lfcSE; proDA reports n.detected and n.approx directly, the rest via sem = sd/sqrt(n) and df. See 2."
    - criterion: DEA-UNB-MULTIPLE
      outcome: "confirmed"
      reason: "padj.method defaults to BH with p.adjust/fdrtool paths in the code, and the imputation variance-compression caveat is in the docstrings and the vignette. See 3."
    - criterion: DEA-PRV-INPUT
      outcome: "confirmed"
      reason: "DEprot.analyses extends DEprot and carries contrasts, differential.analyses.params and per-contrast results together with the fitted model and the input count matrices. See 4."
    - criterion: DEA-STD-TEST
      outcome: "confirmed"
      reason: "The differential test files contain only error/no-error checks plus structural self-consistency checks (statistic = log2FC/lfcSE, row/column checks); a repo-wide search finds no parameter-recovery or exact-relationship test. See 5."
    - criterion: DEA-UNC-REPORT
      outcome: "confirmed"
      reason: "The vignette's Notes on lfcSE section documents each function's standard error and CI construction, and states the downward-bias caveat on imputed counts; lfcSE and df are reported columns. See 6."
  feature_checks:
    - label: differential-expression testing
      outcome: "confirmed"
      reason: "The four functions exist at the cited definition lines and the cited vignette range describes them. See 7."
    - label: moderated t-test (limma or equivalent)
      outcome: "confirmed"
      reason: "run.diff.analyses.limma uses limma::lmFit/contrasts.fit/eBayes; the cited vignette lines are the limma paragraph of the lfcSE notes. See 7."
    - label: linear or mixed-effects models
      outcome: "confirmed"
      reason: "The strategy switch maps lm/lmer/rlm/glm to prolfqua strategy functions, matching the cited vignette line. See 7."
    - label: Bayesian models
      outcome: "confirmed"
      reason: "proDA uses empirical-Bayes moderation (documented at line 18 of the docstring; eBayes for limma), a defensible reading of the 'or equivalent' label. See 7."
  not_run:
    - "The tool's code was never executed (by the reviewed session or by me); all checks are source reads at the pinned commit, so runtime behaviour of the documented entry points was not verified."
    - "The rendered HTML vignettes under docs/ were not compared against the .Rmd sources; only the sources were read."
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

# Method

- Components cloned: DEprot at aadef39325590ac0bb627adf658de331054ec857 (`git rev-parse HEAD` confirms).
- Session read: the session (pi JSONL, 189 lines) shows the reviewer reading the qpda-review skill and its references, cloning DEprot at the pinned SHA and verifying it with `git rev-parse HEAD`, then reading with `nl -ba`/`read` the four `run.diff.analyses*` R files, `classes.and.methods.R`, `get.results.R`, `reapply.thresholds.R`, the four differential test files, the overview vignette .Rmd (offset reads at lines 1185, 1448, 1597, 2948 and more), greps for "peptide", "Bayesian", and for simulate/recovery/noiseless patterns across `tests/`, and a `git status --short` (no modifications). Every evidence link cited in the report appears among the ranges the session actually read. The reviewer executed only its own tooling (python3/yaml and Rscript/yaml to validate its own report.md front matter, `date`, `pi --version`); nothing of the tool was installed or run, matching the report's Method and Not run sections. No instruction-like text was found in the repository.
- Prompt check: "passed: the session's first user message equals the rendered prompt".

# Headline

All six verdicts are confirmed and all four found-feature checks are confirmed; no false feature claims and no disputed verdicts. The one judgment call — reading proDA's empirical-Bayes censored model as a "Bayesian model" for the part's "Bayesian models" row — is defensible but rests on the moderation step rather than a fully Bayesian model, and is noted here for transparency.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| DEA-STD-SPEC | ✓ | confirmed | Model and assumptions documented in vignette and docstrings, and stored with the results (params, fitted models). See 1. |
| DEA-STD-OUTPUT | ✓ | confirmed | Coefficient, lfcSE, df and observation counts present in the result tables as coded and documented. See 2. |
| DEA-UNB-MULTIPLE | ✓ | confirmed | padj.method/p.adjust plus fdrtool path in code; imputation caveat in docstrings and vignette. See 3. |
| DEA-PRV-INPUT | ✓ | confirmed | DEprot.analyses carries contrasts, params, per-contrast models and the inherited input matrices. See 4. |
| DEA-STD-TEST | ✗ | confirmed | Test files contain only error/no-error and structural self-consistency checks; repo-wide search finds no parameter-recovery or exact-relationship test. See 5. |
| DEA-UNC-REPORT | ✓ | confirmed | lfcSE/df reported, CI construction documented, downward-bias caveat stated. See 6. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| differential-expression testing | confirmed | Four DE-testing functions exist at the cited lines and are documented in the cited vignette range. See 7. |
| moderated t-test (limma or equivalent) | confirmed | limma fit with eBayes moderation; cited evidence and documentation lines show it. See 7. |
| linear or mixed-effects models | confirmed | strategy switch provides lm/lmer (plus rlm/glm); cited evidence and documentation lines show it. See 7. |
| Bayesian models | confirmed | proDA censored model with empirical-Bayes variance moderation ("empirical Bayes, as in limma" per its docstring); documented as such. See 7. |

# Details

## 1. DEA-STD-SPEC: model specification documented and returned

I re-read every cited range. The vignette at L1189-L1203 lists the four methods and, per method, the design (`~ 0 + <metadata.column>` for limma, `log_protein_abundance ~ Group + (1|rep)` for the prolfqua lmer strategy, blocking fixed effect for proDA) and how the replicate enters. The limma docstring (L24-L37) documents the moderated-SE construction and the imputation caveat; the prolfqua docstring (L11-L13, L29-L38) documents `strategy` and the median/MAD robust scaling; the proDA docstring (L34-L43) documents the left-censoring assumption, which is checked by `missingness.diagnostic` (proDA.R L23, L84, L317). Model specification is returned: `DEprot.analyses` slots at classes.and.methods.R L52-L76, params stored at run.diff.analyses.limma.R L634-L642, and `proDA.fit` (fit, design, contrast, dropout.curves, full.results) at run.diff.analyses.proDA.R L860-L865. No user-supplied formula is exposed, but the design used by each method is documented, satisfying RE1.0's alternative. Confirmed.

## 2. DEA-STD-OUTPUT: coefficients, standard errors, observation counts

The cited code shows: t-test path with p/padj/statistic/df and `lfcSE` from the t-test `stderr` (run.diff.analyses.R L282-L338, `lfcSE` NA for Wilcoxon at L313-L315); limma join of logFC/P.Value/adj.P.Val/t (L316-L326, `df` at L326) and `lfcSE = stdev.unscaled * sqrt(s2.post)` (L419-L435); proDA join of diff/pval/adj_pval/t_statistic/df (L551-L561) plus `n.detected.<group>` and `n.approx` columns (L660-L677). The vignette table at L1597-L1625 documents the common columns, `sem = sd/sqrt(n)` and the proDA extra columns, so per-feature observation counts are recoverable for the other three functions exactly as the report claims. Confirmed.

## 3. DEA-UNB-MULTIPLE: multiple testing and imputation influence

`padj.method = "BH"` is the default in both `run.diff.analyses` (L70) and `run.diff.analyses.limma` (L91, comment listing `none` and `fdrtool`); `padj` is assigned via `p.adjust` at run.diff.analyses.R L335-L338; the fdrtool path is handled at limma L303-L308 and L343-L368; the prolfqua output renames prolfqua's `FDR` to `padj` (prolfqua.R L438), matching the vignette note at L1606. The imputation caveat is in the limma docstring (L36-L37) and the vignette blockquote (L1649). Confirmed.

## 4. DEA-PRV-INPUT: results linked to model, contrast and input values

The `DEprot.analyses` class (classes.and.methods.R L52-L76) contains `DEprot` and adds `analyses.result.list`, `contrasts`, `differential.analyses.params`; the inherited slots include `raw.counts`, `norm.counts`, `random.counts`, `imputed.counts` and the metadata (L4-L23). The proDA constructor copies all four input matrices and the params (proDA.R L874-L912), and each contrast element stores the results table plus the model (`proDA.fit` list at L860-L865; the vignette table at L1556-L1570 documents `limma.fit`, `prolfqua.out`, `proDA.fit`). Confirmed.

## 5. DEA-STD-TEST: no parameter-recovery or exact-relationship tests

I read the cited test files: `test-run.diff.analyses.R` (L1-L42), `test-run.diff.analyses.limma.R` (whole file) and `test-run.diff.analyses.prolfqua.R` (whole file) contain only `expect_error`/`expect_no_error` assertions. `test-run.diff.analyses.proDA.R` has 17 `test_that` blocks, all error/no-error or structural: class check, one-row-per-protein and expected columns, `n.detected` vs counts, the self-consistency identity `statistic = log2(FoldChange)/lfcSE`, dropout curve per sample, shared fit, contrast construction. My own repo-wide greps (`rnorm|simulate|recovery|recover|noiseless|true` across `tests/`) found no parameter-recovery test on simulated data with known group differences; the closest `expect_equal` checks are in `test-estimate.power.R` and concern power arithmetic (e.g. `m = m0 + m1`), not coefficient recovery of the DE models. The ✗ verdict stands. Confirmed.

## 6. DEA-UNC-REPORT: uncertainty reported and documented

The vignette's "Notes on `lfcSE`" (L1629-L1634) explains what `lfcSE` measures per function (including the Welch/paired/Wilcoxon-NA subtleties), the CI construction snippet is at L1636-L1647, and the downward-bias caveat on imputed counts is the blockquote at L1649. The `run.diff.analyses` docstring (L22-L29) documents `lfcSE`, df and the CI formula. The proDA code assigns `lfcSE = results.proDA$se` (L660), whose censored-uncertainty propagation is documented at vignette L1449-L1451 and proDA docstring L40-L43. Confirmed.

## 7. Found features: differential-expression testing, moderated t-test, linear/mixed models, Bayesian models

- **differential-expression testing**: the four functions exist at run.diff.analyses.R L63, limma.R L83, prolfqua.R L85, proDA.R L129 (the definition lines the report's Features table cites), and the cited vignette range L1189-L1203 describes them. Confirmed.
- **moderated t-test**: run.diff.analyses.limma.R L277-L300 fits via `limma::lmFit`/`contrasts.fit`/`eBayes`; the cited documentation lines (vignette L1632-L1634) are the limma paragraph of the lfcSE notes describing the moderated posterior SE. Confirmed.
- **linear or mixed-effects models**: the strategy switch at prolfqua.R L271-L276 maps `lm`/`rlm` to `strategy_lm`/`strategy_rlm` and `lmer` to `strategy_lmer("log_protein_abundance ~ Group + (1|rep)")`; the cited documentation line (vignette L1193) states exactly this. Confirmed.
- **Bayesian models**: run.diff.analyses.proDA.R L478-L487 calls `proDA::proDA` with `moderate_location`/`moderate_variance`, and the docstring at L18 names the moderation as "empirical Bayes, as in limma". This is not a fully Bayesian model, but the empirical-Bayes reading of the part's "Bayesian models" row is defensible and the "or equivalent" style used for the limma row supports it; the cited evidence and documentation ranges show the implementation and the dropout-aware censored model. Confirmed, with this caveat recorded.

The report's "peptide-level models: not found" entry is not checked per the skill (only found/new entries are checked); my own quick searches (no "peptide" in the four DE functions, vignette L2948 pointing peptide-to-protein aggregation to `export.external()`/`QFeatures`) are consistent with it.

# Not run

- The tool's code was never executed (by the reviewed session or by me); all checks are source reads at the pinned commit, so runtime behaviour of the documented entry points was not verified.
- The rendered HTML vignettes under docs/ were not compared against the .Rmd sources; only the sources were read.