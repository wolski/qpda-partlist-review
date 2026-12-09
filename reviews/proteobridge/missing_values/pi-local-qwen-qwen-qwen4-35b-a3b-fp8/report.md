---
title: "proteobridge — Missing values: AI-assisted part review"
author: "QPDA review run (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: proteobridge
  part: missing_values
  components:
    - name: apb2
      repository: https://github.com/anndata-omics-bridge/apb2
      version: 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17
      commit: 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17
    - name: apb-fasta
      repository: https://github.com/anndata-omics-bridge/apb-fasta
      version: 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca
      commit: 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca
    - name: apb-catalog
      repository: https://github.com/anndata-omics-bridge/apb-catalog
      version: 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
      commit: 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: MIS-STD-CHECKS
      verdict: "✓"
      reason: "The conversion entry points detect missing and undefined values before and during layer building and never assume their absence. See 1."
    - criterion: MIS-STD-OPTIONS
      verdict: "✗"
      reason: "Missing-value handling is fixed by the rule documents and absence rules; no user choice among error, ignore or impute exists, and imputation is not offered. See 2."
    - criterion: MIS-UNB-LABELS
      verdict: "not claimed"
      reason: "The tool never imputes, so no imputation uses or avoids group labels. See 3."
    - criterion: MIS-PRV-MARK
      verdict: "not claimed"
      reason: "The tool produces no imputed values to mark; it preserves observed/missing state only. See 4."
    - criterion: MIS-STD-TEST
      verdict: "not claimed"
      reason: "There is no imputation to test against known values or edge cases. See 5."
  features:
    - label: matrix imputation
      status: "not found"
    - label: left-censored imputation (e.g. down-shifted normal, minimum)
      status: "not found"
    - label: kNN or random-forest imputation
      status: "not found"
    - label: missingness-mechanism-specific imputation, chosen per value or per protein
      status: "not found"
    - label: hierarchical or within-batch imputation
      status: "not found"
    - label: model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout)
      status: "not found"
  new_features: []
  defects: []
  not_run:
    - "No code, test, script or example of the tool was installed or executed; all evidence is source-traced (read-only review per the skill's ground rules)."
    - "Runtime behaviour of the parser against real vendor files was not verified; only the source, rule documents, tests and documentation at the pinned commits were read."
    - "G2.15 (never passing missing data to base routines with na.rm = FALSE defaults) was checked on the documented parse, aggregation and summarisation paths, not as an exhaustive audit of every numeric call in the codebase."
    - "The rendered online documentation (anndata-omics-bridge.github.io) was not checked; only documentation files inside the repositories at the pinned commits count as evidence."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteobridge
> Part: missing_values
> Components, each to be cloned at the given version:
> - apb2: https://github.com/anndata-omics-bridge/apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17
> - apb-fasta: https://github.com/anndata-omics-bridge/apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca
> - apb-catalog: https://github.com/anndata-omics-bridge/apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin (path: `<repository>/skills/qpda-review`); commit unknown.

# Method

- Components cloned: apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17, apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca, apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
- Commands run, verbatim, with their exit status (all exit 0 unless noted):
  - `git init -q src/apb2 && git -C src/apb2 fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb2 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17 && git -C src/apb2 checkout -q --detach FETCH_HEAD && git -C src/apb2 rev-parse HEAD`
  - `git init -q src/apb-fasta && git -C src/apb-fasta fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-fasta 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca && git -C src/apb-fasta checkout -q --detach FETCH_HEAD && git -C src/apb-fasta rev-parse HEAD`
  - `git init -q src/apb-catalog && git -C src/apb-catalog fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-catalog 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc && git -C src/apb-catalog checkout -q --detach FETCH_HEAD && git -C src/apb-catalog rev-parse HEAD`
  - `rg -l -i "imput" src/` (matches only Spectronaut parser-rule/test files carrying the vendor column `EG.IsImputed`)
  - `rg -n -i "impute|imputation|fillna|dropout|mnar|censor|left.?censor" src/apb2/src src/apb2/docs src/apb2/README.md src/apb2/CHANGES.md src/apb2/documentation src/apb-fasta src/apb-catalog/src src/apb-catalog/docs` (no imputation code or documentation found)
  - `rg -l -i "missing" src/` and targeted `rg`/`grep -n` reads of `src/apb2/docs/rule-coverage.md`, `src/apb2/docs/result_io.md`, `src/apb2/docs/metadata_specification.md`, `src/apb2/CHANGES.md`, `src/apb2/src/apb2/parserV2/parse_quant/numeric_text.py`, `src/apb2/src/apb2/cli/app.py`, `src/apb2/src/apb2/parserV2/vendor_parse_rules/documents/spectronaut/rules.json`, `src/apb2/src/apb2/parserV2/vendor_parse_rules/documents/diann/v2/rules.json`, `src/apb2/tests/parserV2/test_rule_package.py`, `src/apb2/tests/parserV2/test_physical_input.py`
  - `rg -in "imput" src/apb-catalog` and `rg -in "imput" src/apb-fasta` (no matches; exit 1)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

proteobridge (the APB suite: apb2 converts vendor outputs to AnnData/MuData, apb-fasta verifies and annotates against FASTA, apb-catalog resolves field meanings) offers **no imputation and no model-based handling of missing values**; its role with respect to unobserved values is detection and faithful preservation (vendor missing tokens, `<=0` abundance thresholds, NaN/±infinity counted and excluded from summaries). All six feature rows of the part are therefore not found. The tool does meet the standard on checking for missing and undefined values (MIS-STD-CHECKS ✓), but offers users no choice of how missing values are handled (MIS-STD-OPTIONS ✗); the three imputation-specific criteria are not claimed because the tool never imputes.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| MIS-STD-CHECKS | ✓ | Missing and undefined values are checked before and during layer building, and never assumed absent. See 1. |
| MIS-STD-OPTIONS | ✗ | Handling is fixed by rule documents and one absence rule; no error/ignore/impute choice is exposed to users. See 2. |
| MIS-UNB-LABELS | not claimed | The tool never imputes. See 3. |
| MIS-PRV-MARK | not claimed | The tool produces no imputed values to mark. See 4. |
| MIS-STD-TEST | not claimed | There is no imputation to test. See 5. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| matrix imputation | not found | |
| left-censored imputation (e.g. down-shifted normal, minimum) | not found | |
| kNN or random-forest imputation | not found | |
| missingness-mechanism-specific imputation, chosen per value or per protein | not found | |
| hierarchical or within-batch imputation | not found | |
| model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| none | |

# Details

## 1. MIS-STD-CHECKS: missing and undefined values are checked, never assumed absent

The documented entry point is apb2's `convert` command (CLI) and its rule documents. Missingness is detected before and during layer building: rules declare `missing_values` (exact numbers and at most one `<=` threshold) and `missing_tokens` (vendor text such as `-` or `NA`) for numeric and factor layers. Every packaged abundance layer treats `<=0` as missing, and a package test enforces this across all packaged rule documents. The parser has one absence rule for every source — null, a float `NaN`, or whitespace-only text is a missing cell — and `absent()` counts `NaN` as the float spelling of null so it never poisons an aggregate. Downstream, the result representation counts NaN, positive and negative infinity separately and excludes them from statistics; metadata producers convert NaN and ±infinity to `null` and the validator rejects nonfinite numbers. Tests cover the abundance `<=0` rule, the threshold grammar, and blank/NaN cells becoming missing. This meets the criterion statement and G2.13 and G2.15 on the paths examined; for G2.16, undefined values are handled deterministically (counted, excluded, rejected) rather than through user-selectable options, which is noted under criterion 2.

- [rule-coverage.md — missing_values and missing_tokens declarations](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/rule-coverage.md#L38-L40)
- [test_rule_package.py — every abundance layer treats zero and negative values as missing](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_rule_package.py#L342-L353)
- [test_rule_package.py — missing_values threshold grammar tests](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_rule_package.py#L363-L383)
- [numeric_text.py — absent() counts NaN as null](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/numeric_text.py#L53-L62)
- [CHANGES.md — one absence rule for every source](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/CHANGES.md#L138-L141)
- [test_physical_input.py — blank text and NaN held as missing, empty rows dropped](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_physical_input.py#L658-L671)
- [result_io.md — NaN, +inf and −inf counted separately and excluded from summaries](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L50-L50)
- [metadata_specification.md — producers convert NaN and ±infinity to null; validator rejects nonfinite numbers](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/metadata_specification.md#L41-L41)

## 2. MIS-STD-OPTIONS: no user choice over how missing values are handled

The tool handles missing values, but the handling is not a user choice. The `convert` command's documented options (`--params`, `--software`, `--rule-config`, `--format`, `--output`, `--strict`, `--timings-output`) contain no missing-value policy; `--strict` concerns effectively empty layers, not per-value missingness. What is applied instead is fixed by maintainer-authored rule documents (`missing_tokens`, `missing_values`, `<=0` abundance thresholds) and the single absence rule that turns null, `NaN` and blank text into missing cells and drops rows with no value in any read column. Missing cells are then preserved as null in the output layers; there is no option to error on missing data, no option to ignore with a warning, and no imputation option (G2.14a–G2.14c are not offered as choices). The criterion is therefore not met, even though the fixed behaviour is documented and tested (see criterion 1).

- [cli/app.py — convert command and its option set](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/cli/app.py#L45-L67)
- [rule-coverage.md — missing_values and missing_tokens are rule declarations, not user options](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/rule-coverage.md#L38-L40)
- [CHANGES.md — the fixed absence rule](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/CHANGES.md#L138-L138)

## 3. MIS-UNB-LABELS: no imputation, so no group-aware imputation

The part concerns imputation, and the tool never imputes: searches for `imput*`, `fillna`, `dropout`, `MNAR` and censoring across all three components' source, documentation and tests found no imputation code or documentation. The only imputation-related artefact is that apb2's Spectronaut rule passes the vendor column `EG.IsImputed` through as a layer named `EG_IsImputed`; this records Spectronaut's own imputation flag and is not an imputation performed by the tool, and it uses no group labels. The criterion is not claimed.

- [spectronaut/rules.json — EG_IsImputed passed through as a layer; FG_Quantity declares missing_values "<=0"](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/spectronaut/rules.json#L73-L102)

## 4. MIS-PRV-MARK: no imputed values are produced, so none are marked

The tool does not fill any missing entry, so its outputs contain no values it created to stand in for observations; observed/missing state is preserved (null cells in the layers). No per-value observed-versus-imputed marking is offered by the tool itself. The `EG_IsImputed` pass-through (criterion 3) is vendor-reported metadata on Spectronaut inputs, not a marking APB applies to its own output, so the criterion is not claimed.

- [result_io.md — missing matrix cells use NaN; no imputed-value marking exists in the representation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L50-L50)
- [spectronaut/rules.json — EG_IsImputed is a pass-through of the vendor column](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/spectronaut/rules.json#L102-L102)

## 5. MIS-STD-TEST: no imputation to test

The criterion concerns testing imputation against known values and edge cases such as all-missing rows or groups. Since the tool offers no imputation, there is nothing of this kind to test, and the criterion is not claimed. (Tests for missing-value *detection* do exist and are cited under criterion 1, but they do not concern imputation.) Searches across all three components' tests found no imputation test.

- [test_rule_package.py — detection tests, not imputation tests](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_rule_package.py#L342-L353)

# Defects noticed

- none

# Not run

- No code, test, script or example of the tool was installed or executed; all evidence is source-traced (read-only review per the skill's ground rules).
- Runtime behaviour of the parser against real vendor files was not verified; only the source, rule documents, tests and documentation at the pinned commits were read.
- G2.15 (never passing missing data to base routines with `na.rm = FALSE`-type defaults) was checked on the documented parse, aggregation and summarisation paths, not as an exhaustive audit of every numeric call in the codebase.
- The rendered online documentation (anndata-omics-bridge.github.io) was not checked; only documentation files inside the repositories at the pinned commits count as evidence.
- apb-fasta and apb-catalog were searched for imputation and abundance-missingness handling and offer none relevant to this part (their "missing" concepts concern FASTA matches and catalog metadata fields, not quantification values); no deeper review of those components was undertaken because the part is not offered by them.