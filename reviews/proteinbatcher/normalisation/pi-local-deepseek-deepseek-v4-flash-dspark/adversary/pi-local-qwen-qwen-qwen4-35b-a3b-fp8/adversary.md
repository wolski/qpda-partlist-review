---
title: "proteinbatcher — normalisation: adversary review"
author: "QPDA adversary reviewer (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteinbatcher
  part: normalisation
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: NRM-STD-DOC
      outcome: "confirmed"
      reason: "No normalisation method exists in code or docs, so nothing can be claimed. See 1."
    - criterion: NRM-UNB-LABELS
      outcome: "confirmed"
      reason: "The pipeline has no normalisation stage; group-aware preprocessing is only filter/impute. See 1."
    - criterion: NRM-PRV-RAW
      outcome: "confirmed"
      reason: "No normalised matrix is produced; the only before/after tables document imputation. See 1."
    - criterion: NRM-STD-TEST
      outcome: "confirmed"
      reason: "No normalisation code and no normalisation test in tests/testthat. See 1."
  feature_checks: []
  not_run:
    - "None of the report's features carry status \"found\" and new_features is empty, so step 5 of the skill had nothing to check; feature_checks is empty accordingly."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteinbatcher
> Part: normalisation
> Components, each to be cloned at the given version:
> - ProteinBatcher: https://github.com/bioc/ProteinBatcher at ffbf19397bf870f036fd6920889c236a320c6e35
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: ProteinBatcher at `ffbf19397bf870f036fd6920889c236a320c6e35` (verified with `git rev-parse HEAD`).
- Session read: the session (87 lines, pi format) shows the reviewer read the qpda-review skill files, cloned the repo at the pinned commit, and then read or grepped: NAMESPACE, R/Step6_Wrapper_Workflow.R, R/Step1_Filter_Imputation.R, R/Wrapper_Imputation_helpers.R, R/test_limma_helpers.R (via repo-wide greps), vignettes/Vignette.Rmd, README.md, DESCRIPTION, NEWS.md, man/impute_se.Rd, inst/extdata header line, tests/testthat listing, plus several repo-wide grep/find searches for normalisation terms. No package code, test, example or vignette was installed or executed; the session contains no install or test-run command.
- Prompt check: passed, from input/prompt_check.txt: "passed: the session's first user message equals the rendered prompt".

# Headline

All four "not claimed" verdicts are confirmed: at the pinned commit ProteinBatcher contains no normalisation function, no normalisation step in `run_proteomics_pipeline()`, no normalisation mention in README, vignette, man pages or tests, and the only "normalize" hits in R/ are formula-string and column-name normalisation helpers unrelated to intensity normalisation. No false feature claims were found because the report claims no features. The session shows every cited evidence file was actually opened, and I found no text in the repository instructing reviewers or agents.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| NRM-STD-DOC | not claimed | confirmed | No normalisation method is exported, coded or documented, so the report's "nothing to document" verdict holds. See 1. |
| NRM-UNB-LABELS | not claimed | confirmed | The pipeline runs filter → impute → limma with no normalisation stage; group labels only enter filter/impute. See 1. |
| NRM-PRV-RAW | not claimed | confirmed | No normalised matrix exists; the before/after CSVs written by `.pp_write_before_after()` document imputation only. See 1. |
| NRM-STD-TEST | not claimed | confirmed | The test suite contains no normalisation test file, and the repo-wide searches for normalisation terms hit only unrelated code. See 1. |

# Feature checks

No feature checks: the report's five feature rows all carry status "not found" and `new_features` is empty, and the report's search claims for them are subsumed by the confirmed NRM-STD-DOC verdict (see Not run).

| Feature | Outcome | Reason |
| --- | --- | --- |
| *(none)* | | |

# Details

## 1. All criteria: normalisation is absent from code and documentation

I independently verified the absence claim at the pinned commit rather than relying on the report's searches.

- **Exported API.** `NAMESPACE` lines 3–9 export exactly `.pp_organize_effects`, `filter_se_missing`, `impute_se`, `plot_deregulogram`, `plot_volcano_customized`, `run_proteomics_pipeline`, `test_limma_customized`. No normalisation function is exported, matching the report's cited range.
- **Pipeline.** `run_proteomics_pipeline()` in `R/Step6_Wrapper_Workflow.R` (cited range L283–L350) runs import (L287) → `filter_se_missing` (L292) → `impute_se` (L298) → `.pp_write_before_after` (L300) → `test_limma_customized` (L305) → `.pp_organize_effects` (L318) → optional plots. There is no normalisation call anywhere in the range, supporting NRM-UNB-LABELS and NRM-PRV-RAW.
- **Documentation.** The vignette (cited L21–L27) describes the workflow as "filtering → imputation → differential abundance testing → effect organization → visualization"; the README (cited L24–L31) lists import → missingness filtering → imputation → limma testing → output organization → plots. A repo-wide grep of `vignettes/`, `man/`, `README.md` and `NEWS.md` for `normalis|normaliz` returns no files. This supports NRM-STD-DOC.
- **Code-wide search.** The only R-code hits for normalisation terms are `.tl_normalize_formula_for_model_matrix()` in `R/test_limma_helpers.R` (formula-string normalisation) and a column-name trimming comment at `R/Wrapper_Imputation_helpers.R:178` (the line the report cites). The only `median`/`scale` hits are the imputation SD fallback (`Step1_Filter_Imputation.R:191`, "avoid on log scale") and `stats::median` usage in the LDV computation (`Wrapper_Imputation_helpers.R:78`). A `grep -rniE "quantile|vsn|z-score|zscore|robust sc"` over the whole tree hits only a gene named VSNL1 in an example data file. So no median/mean centring, quantile, variance-stabilising or robust-scaling implementation exists — the report's "not found" status for all five feature rows is consistent with the code.
- **Tests.** `tests/testthat/` contains 14 test files, none for normalisation; the cited `test-impute_se.R` L1–L10 shows imputation input validation, as claimed. The session shows the reviewer grepped `tests/` for normalisation terms with no result. This supports NRM-STD-TEST.
- **Session integrity.** Every evidence file cited in the report appears among the session's read/bash calls; none was cited without being opened. The session shows no installation or execution of the package, matching the report's Not run list. No text in the repository attempted to instruct reviewers or agents.

Links verified at the pinned commit:

- [Exported API (no normalisation function)](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/NAMESPACE#L3-L9)
- [Pipeline steps in `run_proteomics_pipeline()`](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L283-L350)
- [Vignette: workflow sequence, no normalisation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L21-L27)
- [README: core features, no normalisation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/README.md#L24-L31)
- [Per-condition filtering loop (group-aware preprocessing)](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L130-L142)
- [Imputation before/after written, not normalisation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L253-L268)
- [Column-name normalisation comment (only normalisation-term hit in helper)](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L178-L180)
- [Imputation test file (no normalisation test)](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-impute_se.R#L1-L10)

# Not run

- The report contains no feature entries with status "found" and no `new_features` entries, so per the skill's step 5 there were no feature checks to perform; `feature_checks` is empty. The report's "not found" statuses were instead corroborated by my own code-wide searches under verdict check 1.
- The standard codes cited by the report (G1.0, G1.3, G5.4, G5.5) were not re-read in `references/standards/`, since all four verdicts are absence claims that do not hinge on the exact wording of those standards.