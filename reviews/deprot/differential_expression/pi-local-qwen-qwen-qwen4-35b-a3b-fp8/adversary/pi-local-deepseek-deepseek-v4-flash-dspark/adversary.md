---
title: "deprot — Differential expression: adversary review"
author: "wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-08
qpda:
  schema: 1
  kind: adversary
  tool: deprot
  part: differential_expression
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: DEA-STD-SPEC
      outcome: "confirmed"
      reason: "Designs and assumptions are documented in the man pages and vignette, and the fitted model/design/contrast (limma.fit, prolfqua.out, proDA.fit) plus the contrasts and differential.analyses.params slots are returned in the DEprot.analyses object. See 1."
    - criterion: DEA-STD-OUTPUT
      outcome: "confirmed"
      reason: "Coefficients (log2.Fold), lfcSE, df and per-group sd/sem are in the results table; per-feature n is explicit for proDA (n.detected/n.approx) and implicit via sem = sd/sqrt(n) for the other three, exactly as the report states. See 2."
    - criterion: DEA-UNB-MULTIPLE
      outcome: "confirmed"
      reason: "Multiple testing is controlled (p.adjust, topTable, test_diff pval_adjust_method, prolfqua FDR) and the imputation-induced compression of sd/sem/lfcSE is documented in all @details and the vignette. The prolfqua-FDR vignette citation is a few lines off (the statement is at L1357, not L1345-L1349) but the claim is verifiable. See 3."
    - criterion: DEA-PRV-INPUT
      outcome: "confirmed"
      reason: "Each contrast links to its model, contrast definition and input counts: the object stores contrasts, differential.analyses.params, raw/norm/random/imputed counts and per-contrast limma.fit/prolfqua.out/proDA.fit; get.results attaches the contrast name. See 4."
    - criterion: DEA-STD-TEST
      outcome: "confirmed"
      reason: "The four differential functions are covered only by smoke tests and structural-consistency assertions; a repository-wide search found no exact-relationship or parameter-recovery test for the DE models. See 5."
    - criterion: DEA-UNC-REPORT
      outcome: "confirmed"
      reason: "All four functions return lfcSE and df, and the vignette documents a CI recipe (qt(1-alpha/2, df) * lfcSE), the Wilcoxon lfcSE=NA exception and the imputation caveat; calibration beyond documentation is unverifiable without running code, as the report notes. See 6."
  feature_checks:
    - label: differential-expression testing
      outcome: "confirmed"
      reason: "run.diff.analyses, run.diff.analyses.limma, run.diff.analyses.prolfqua and run.diff.analyses.proDA are exported (NAMESPACE L69-L72) and results are retrieved with get.results; evidence L266-L338 and vignette L1188-L1207 describe them. See 7."
    - label: moderated t-test (limma or equivalent)
      outcome: "confirmed"
      reason: "run.diff.analyses.limma does lmFit+contrasts.fit+eBayes and returns stdev.unscaled*sqrt(s2.post) as lfcSE (L296-L300; man page L64-L77); prolfqua moderate.variance=TRUE is a second moderated path. See 8."
    - label: linear or mixed-effects models
      outcome: "confirmed"
      reason: "run.diff.analyses.prolfqua strategy switch offers lm/glm/rlm/lmer, with lmer = log_protein_abundance ~ Group + (1|rep) (L272-L276; vignette L1361-L1373). See 9."
    - label: dropout-aware (left-censored) differential model
      outcome: "confirmed"
      reason: "run.diff.analyses.proDA fits proDA::proDA on a ~ 0 + column design and tests the contrast with proDA::test_diff (L421-L530), documented at vignette L1448-L1539; no existing DE row covers a censored model, so it is not a duplicate. See 10."
    - label: empirical-null FDR estimation (fdrtool local FDR)
      outcome: "confirmed"
      reason: "padj.method = 'fdrtool' runs fdrtool::fdrtool on the moderated statistics, replaces padj with q-values and adds lfdr (limma L341-L360; vignette L1316-L1340); no existing DE row covers a multiple-testing method, so it is not a duplicate. See 11."
    - label: power and sample-size analysis from differential results
      outcome: "confirmed"
      reason: "estimate.power computes FDR-controlled average power and required replicates from the fold changes and per-group sds (R/estimate.power.R L77-L78; vignette L2233-L2242); no existing DE row covers power analysis, so it is not a duplicate. See 12."
  not_run:
    - "No code was executed: I did not run the DEprot package or its tests (read-only inspection only, per the skill's ground rules), so the numerical correctness of the fits and the empirical calibration of the reported standard errors could not be verified."
    - "I did not inspect git history beyond the single pinned commit (shallow clone), nor the CI status, test coverage or issue history."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: deprot
> Part: differential_expression
> Components, each to be cloned at the given version:
> - DEprot: https://github.com/sebastian-gregoricchio/DEprot at aadef39325590ac0bb627adf658de331054ec857
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: DEprot at aadef39325590ac0bb627adf658de331054ec857 (`git init -q src/DEprot && git -C src/DEprot fetch -q --depth 1 <repo> <sha> && git -C src/DEprot checkout -q --detach FETCH_HEAD`; `rev-parse HEAD` = aadef39325590ac0bb627adf658de331054ec857).
- Session read (pi JSONL, 112 entries): the reviewer read `R/run.diff.analyses.R`, `R/run.diff.analyses.limma.R`, `R/run.diff.analyses.prolfqua.R`, `R/run.diff.analyses.proDA.R`, `R/get.results.R`, `R/classes.and.methods.R` (ranges), `R/SAINTq.R`, `R/estimate.power.R`, `R/export.analyses.R`, `tests/testthat/test-run.diff.analyses.R`, `test-run.diff.analyses.limma.R`, `test-run.diff.analyses.proDA.R`, `test-run.diff.analyses.prolfqua.R`, `vignettes/articles/DEprot.overview.vignette.Rmd` (ranges L1188-L1263, L1265-L1345, L1345-L1435, L1486-L1546, L1555-L1665), `man/run.diff.analyses.limma.Rd`, `man/run.diff.analyses.proDA.Rd`, `NAMESPACE`; it also ran `git`, `ls`, `find`, `wc`, `grep -n`, `nl -ba`, `sed -n`, `env`, `pi --version`, `ruby -ryaml`, `python3 -c`. It never installed or executed the tool. All cited evidence files were opened by the reviewer.
- Prompt check: `passed` (from input/prompt_check.txt: "passed: the session's first user message equals the rendered prompt").

# Headline

All six verdicts of the report are confirmed by the evidence at the pinned commit: the five ✓ verdicts (design/assumptions documented and returned; coefficients, standard errors and observation counts reported; multiple testing controlled and imputation influence documented; results linked to model/contrast/input; uncertainty reported and documented) and the one ✗ verdict (no exact-relationship or parameter-recovery test for the differential-expression models). All three found features and all three proposed new features are confirmed as real, and none of the new features duplicates an existing row of the part. The two minor blemishes are citation-precision issues, not substantive errors: the report cites vignette L1345-L1349 for the prolfqua-FDR statement, which actually sits at L1357, and the per-feature observation count is an explicit column only for proDA (implicit via sem = sd/sqrt(n) for the other three, which the report itself discloses). The report's single noticed defect (the vignette advertises `logistf` as a prolfqua strategy that the code rejects) is real. No false feature claims and no disputed verdicts.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| DEA-STD-SPEC | ✓ | confirmed | Designs (group design, GLS/lmer, censored model) and assumptions documented in man pages/vignette; fitted model/design/contrast stored per contrast in the returned object. See 1. |
| DEA-STD-OUTPUT | ✓ | confirmed | Coefficient, lfcSE, df, per-group sd/sem present; per-feature n explicit for proDA, implicit via sem elsewhere (disclosed by the report). See 2. |
| DEA-UNB-MULTIPLE | ✓ | confirmed | Multiple testing controlled in all four functions; imputation compresses sd/sem/lfcSE documented. Minor vignette citation offset for the prolfqua-FDR claim (L1357 not L1345-L1349). See 3. |
| DEA-PRV-INPUT | ✓ | confirmed | Contrasts, parameters, all counts matrices and per-contrast model elements are stored and traceable; get.results attaches the contrast name. See 4. |
| DEA-STD-TEST | ✗ | confirmed | Only smoke tests plus structural consistency assertions; no exact/simulated parameter-recovery test for the DE models anywhere in tests/. See 5. |
| DEA-UNC-REPORT | ✓ | confirmed | lfcSE and df returned by all four functions; CI recipe, Wilcoxon exception and imputation caveat documented; empirical calibration unverifiable without running, as stated. See 6. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| differential-expression testing | confirmed | Exported functions and get.results exist; evidence and documentation links match. See 7. |
| moderated t-test (limma or equivalent) | confirmed | limma moderated SE returned as lfcSE; prolfqua moderate.variance=TRUE second path. See 8. |
| linear or mixed-effects models | confirmed | prolfqua strategy lm/glm/rlm/lmer, lmer mixed-effects. See 9. |
| dropout-aware (left-censored) differential model | confirmed | proDA censored model with Wald test; not a duplicate of any DE row. See 10. |
| empirical-null FDR estimation (fdrtool local FDR) | confirmed | fdrtool empirical null, q-values into padj, lfdr added; not a duplicate. See 11. |
| power and sample-size analysis from differential results | confirmed | estimate.power from fold changes and per-group sds; not a duplicate. See 12. |

# Details

## 1. DEA-STD-SPEC: model specification and assumptions documented and returned

Confirmed. `run.diff.analyses.limma` builds a `~ 0 + <metadata.column>` design and, with `include.rep.model = TRUE`, a GLS fit weighted by `duplicateCorrelation` (R/run.diff.analyses.limma.R L277-L300); its man page documents the coefficient as the contrast coefficient, the equality to the group-mean difference only for an unweighted least-squares fit, and the imputation variance compression (man/run.diff.analyses.limma.Rd L64-L77). `run.diff.analyses.prolfqua` exposes `lm`/`glm`/`rlm`/`lmer` (R/run.diff.analyses.prolfqua.R L272-L276). `run.diff.analyses.proDA` documents and builds the censored design `~ 0 + <metadata.column>` plus an optional blocking replicate term, fitted with `proDA::proDA` and tested with a Wald test (R/run.diff.analyses.proDA.R L421-L435, L478-L530). The specification is returned: the `DEprot.analyses` class slots (analyses.result.list, contrasts, differential.analyses.params) and each contrast's `limma.fit`, `prolfqua.out` and `proDA.fit` (R/classes.and.methods.R L51-L76; R/run.diff.analyses.limma.R L594-L603; R/run.diff.analyses.prolfqua.R L672-L682; R/run.diff.analyses.proDA.R L856-L865). The RE1.0 formula interface is not user-facing, which the report discloses; formulas are documented per method.

- [limma design and GLS fit](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.limma.R#L277-L300)
- [DEprot.analyses class slots](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/classes.and.methods.R#L51-L76)
- [per-contrast limma.fit](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.limma.R#L594-L603)

## 2. DEA-STD-OUTPUT: coefficients, standard errors, and observations per feature

Confirmed, with the report's own caveat. The results table of `run.diff.analyses` carries the coefficient (`log2.Fold_group1.vs.group2`), `p.value`, `padj`, `statistic`, `df` (R/run.diff.analyses.R L266-L338) and per-group `sd`/`sem` plus `lfcSE` (R/run.diff.analyses.R L371-L391). limma, prolfqua and proDA likewise return `lfcSE` and `df` (limma R/run.diff.analyses.limma.R L326, L419-L435; prolfqua R/run.diff.analyses.prolfqua.R L439, L512; proDA R/run.diff.analyses.proDA.R L560, L653-L670). The vignette documents the column set, `statistic = log2(Fold)/lfcSE`, and the CI recipe (vignette L1636-L1647). On the number of observations per feature: only `run.diff.analyses.proDA` reports it explicitly (`n.detected.<group>`, `n.approx`; R/run.diff.analyses.proDA.R L672-L677), whereas the other three compute `n.samples.group1/2` internally and expose the count only through `sem.<group> = sd/sqrt(n)` (R/run.diff.analyses.R L381-L391; R/run.diff.analyses.limma.R L413-L417; R/run.diff.analyses.prolfqua.R L484-L488). The report states this exactly, so the verdict is not overstated.

- [run.diff.analyses results table and dispersion](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.R#L371-L391)
- [proDA n.detected / n.approx](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L653-L677)
- [vignette CI recipe](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L1636-L1647)

## 3. DEA-UNB-MULTIPLE: multiple testing controlled and documented; imputation influence documented

Confirmed. `run.diff.analyses` applies `stats::p.adjust` with `padj.method` (R/run.diff.analyses.R L336); limma uses `topTable(adjust=...)` (R/run.diff.analyses.limma.R L303-L308) and the fdrtool path; proDA passes `pval_adjust_method` to `proDA::test_diff` (R/run.diff.analyses.proDA.R L525-L530); prolfqua computes its own correction (named `FDR`, no `padj.method`), which the vignette states at L1357. The imputation-induced compression of `sd`/`sem`/`lfcSE` is documented in the `@details` of the functions (e.g. R/run.diff.analyses.limma.R L36-L37; R/run.diff.analyses.R L28-L29) and as the vignette caveat (L1649). One citation-precision note: the report cites vignette L1345-L1349 for the prolfqua-FDR statement, but that statement ("the correction is computed by prolfqua itself and cannot be changed… the column … is called FDR") is at L1357; the cited range shows the prolfqua introduction instead. The claim is true and verifiable, so the verdict stands.

- [limma p.adjust / topTable](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.limma.R#L303-L308)
- [imputation bias in @details](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.limma.R#L36-L37)
- [prolfqua FDR statement (L1357)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L1357)

## 4. DEA-PRV-INPUT: results linked to model, contrast and input values

Confirmed. Each differential call returns a `DEprot.analyses` object carrying `contrasts` (metadata column, groups, sample IDs, paired flag), `differential.analyses.params` (thresholds, `padj.method`, `counts.used`, test/strategy, proDA seed/missingness stats), and the raw/normalized/randomized/imputed counts matrices plus the pre-processing flags of the input `DEprot` object (R/run.diff.analyses.R L561-L591). Each contrast additionally stores the producing model (`limma.fit`, `prolfqua.out`, `proDA.fit`) (R/run.diff.analyses.limma.R L594-L603; R/run.diff.analyses.prolfqua.R L672-L682; R/run.diff.analyses.proDA.R L856-L865). `get.results()` attaches the contrast name to the returned table (R/get.results.R L138).

- [object construction with contrasts, params and counts](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.R#L561-L591)
- [get.results contrast name](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/get.results.R#L138)

## 5. DEA-STD-TEST: no exact-relationship or parameter-recovery tests

Confirmed. `test-run.diff.analyses.R` (L1-L42) and `test-run.diff.analyses.limma.R` (L1-L40) assert only wrong-input errors and no-error runs; `test-run.diff.analyses.prolfqua.R` (L1-L29) likewise; `test-run.diff.analyses.proDA.R` (L114-L178) checks the returned class, `n.detected` against the counts table, the identity `statistic = log2(Fold)/lfcSE`, dropout-curve presence, shared fits for shared metadata columns and the contrast vector. A repository-wide search shows the only test files containing `simulate`/`rnorm`/`set.seed` are `test-PCoA.R`, `test-missingness-diagnostic.R`, `test-compare.ranking.R`, `test-classes-methods-extra.R`, `test-timecourse.R` and `helper-DEprot.R`; none references `run.diff.analyses*`, and the files that do use the DE functions (`test-data.manipulation.R`, `test-estimate.power.R`, `test-filter.samples.*.R`, `test-protein.info.R`) only exercise precomputed objects or error paths, never parameter recovery. The ✗ verdict is correct.

- [run.diff.analyses smoke tests](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-run.diff.analyses.R#L1-L42)
- [proDA structural tests](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-run.diff.analyses.proDA.R#L114-L178)

## 6. DEA-UNC-REPORT: uncertainty beyond p-values, documented

Confirmed. All four functions return `lfcSE` and `df` (run.diff.analyses L298/L338; limma L326/L419-L435; prolfqua L439/L512; proDA L560/L660). The vignette "Notes on lfcSE" explains what each function's `lfcSE` measures, gives the CI recipe `log2(Fold) ± qt(1-alpha/2, df) * lfcSE` (L1636-L1647), notes the Wilcoxon `lfcSE = NA` exception, and states that imputed counts bias `sd`/`sem`/`lfcSE` downwards so intervals are "narrower than they should be" (L1649). The report does not claim empirical calibration was verified; it explicitly limits the verdict to the documented design, which is the correct scope given that no code was run.

- [vignette Notes on lfcSE and CI recipe](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L1629-L1651)
- [proDA lfcSE propagating censoring uncertainty](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L653-L660)

## 7. differential-expression testing

Confirmed. `run.diff.analyses`, `run.diff.analyses.limma`, `run.diff.analyses.proDA` and `run.diff.analyses.prolfqua` are exported (NAMESPACE L69-L72), and `get.results` is exported (NAMESPACE L41). The evidence range R/run.diff.analyses.R L266-L338 builds the per-contrast results (means, fold change, p-value, padj, statistic, df), and the vignette L1188-L1207 introduces all four methods. The label "differential-expression testing" is accurate.

- [NAMESPACE exports](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/NAMESPACE#L69-L72)
- [vignette DE introduction](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L1188-L1207)

## 8. moderated t-test (limma or equivalent)

Confirmed. `run.diff.analyses.limma` runs `lmFit`, `contrasts.fit`, `eBayes` (R/run.diff.analyses.limma.R L296-L300) and returns the moderated posterior SE `stdev.unscaled * sqrt(s2.post)` as `lfcSE` (man/run.diff.analyses.limma.Rd L64-L67). `run.diff.analyses.prolfqua` with `moderate.variance = TRUE` is a second moderated path (R/run.diff.analyses.prolfqua.R L23-L24, L493-L497). The label is accurate.

- [limma contrast fit / eBayes](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.limma.R#L296-L300)
- [man page moderated lfcSE](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/run.diff.analyses.limma.Rd#L64-L77)

## 9. linear or mixed-effects models

Confirmed. `run.diff.analyses.prolfqua` switches on `strategy` over `lm`/`glm`/`rlm`/`lmer`, with `lmer = prolfqua::strategy_lmer("log_protein_abundance ~ Group + (1|rep)")` (R/run.diff.analyses.prolfqua.R L272-L276). The vignette documents the strategies and the mixed-effects formula (vignette L1361-L1373). The label is accurate.

- [prolfqua strategy switch](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.prolfqua.R#L272-L276)
- [vignette strategy table](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L1361-L1373)

## 10. dropout-aware (left-censored) differential model

Confirmed, not a duplicate. `run.diff.analyses.proDA` builds the design `~ 0 + <metadata.column>` (plus optional blocking replicate term), fits `proDA::proDA`, and tests the contrast with a Wald test via `proDA::test_diff` (R/run.diff.analyses.proDA.R L421-L530). The vignette L1448-L1539 describes the censored model, per-sample dropout curves, the design and the reading of the results. The label is neutral and descriptive. None of the DE rows (`differential-expression testing`, `moderated t-test`, `linear or mixed-effects models`, `peptide-level models`, `Bayesian models`) covers a censored/dropout-aware model, so it is genuinely new.

- [proDA design, fit and Wald test](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L421-L530)
- [vignette proDA section](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L1448-L1539)

## 11. empirical-null FDR estimation (fdrtool local FDR)

Confirmed, not a duplicate. With `padj.method = "fdrtool"`, `run.diff.analyses.limma` runs `fdrtool::fdrtool` on the moderated statistics, puts the tail-area q-values into `padj` and appends an `lfdr` column, with a BH fallback below 200 features (R/run.diff.analyses.limma.R L341-L360; the same branch is described at vignette L1316-L1340, and `run.diff.analyses.proDA` passes `pval_adjust_method` through so the fdrtool path also applies there). No existing DE row describes a multiple-testing-adjustment method, so it is a new feature; the label is neutral.

- [fdrtool empirical-null block](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.limma.R#L341-L360)
- [vignette fdrtool rationale](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L1316-L1340)

## 12. power and sample-size analysis from differential results

Confirmed, not a duplicate. `estimate.power` is an exported function taking a `DEprot.analyses` object and computing FDR-controlled average power and required replicates from the log2 fold changes and per-group standard deviations already in the results table (R/estimate.power.R L77-L85; vignette L2233-L2242, including the Jung 2005 and Liu & Hwang 2007 basis). No existing DE row covers power/sample-size analysis, so it is a new feature; the label is neutral.

- [estimate.power definition](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/estimate.power.R#L77-L85)
- [vignette power section](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2233-L2242)

# Not run

- No code was executed: I did not run the DEprot package, its tests, or any simulation, so the numerical correctness of the limma/proDA/prolfqua fits and the empirical calibration of the reported standard errors and intervals could not be verified.
- I did not inspect git history beyond the single pinned commit (shallow clone), nor the repository's CI status, test coverage or issue history.
- The external packages DEprot delegates to (limma, proDA, prolfqua, fdrtool, stats) were not audited; only DEprot's own use of them was traced.
