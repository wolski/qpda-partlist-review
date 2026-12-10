---
title: "proteobridge — Missing values: AI-assisted part review"
author: "wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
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
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: MIS-STD-CHECKS
      verdict: "✓"
      reason: "The layer parsers and layer validator check for missing and undefined values and never assume their absence. See 1."
    - criterion: MIS-STD-OPTIONS
      verdict: "✗"
      reason: "Users cannot choose error, ignore-with-warning or impute for missing cells; the only knob (--strict) governs effectively empty layers, and no imputation is offered. See 2."
    - criterion: MIS-UNB-LABELS
      verdict: "not claimed"
      reason: "The tool never imputes, so group labels never enter an imputation step. See 3."
    - criterion: MIS-PRV-MARK
      verdict: "not claimed"
      reason: "The tool never imputes, so no value needs marking as observed versus imputed. See 4."
    - criterion: MIS-STD-TEST
      verdict: "not claimed"
      reason: "Imputation is not implemented, so no imputation test exists; missing-value detection is tested but not imputation. See 5."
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
    - "Nothing of the tool was installed or executed; no tests, scripts or examples were run. All evidence is source-traced."
    - "The apb-fasta and apb-catalog components were read for missing-value/imputation logic and confirmed to carry none; their handling of quantification missing cells was not traced beyond that, because they do not manipulate the quantification matrix (they verify peptides/annotate proteins and look up fields by meaning)."
    - "The tests were read, not run, so behaviour is asserted from assertions only, not from observed execution."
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

qpda-review, from the local plugin at `<repository>/skills/qpda-review` (no repository URL or commit was supplied).

# Method

- Components cloned (each from its full commit SHA via `git fetch --depth 1` + `git checkout --detach FETCH_HEAD`):
  - apb2 at `5d66eaa34d14fdcaf41c24f6d0b52debf821dd17`
  - apb-fasta at `2581d05ed7ca405c5a1bdfb0ea76614c36b63fca`
  - apb-catalog at `3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc`
- Commands run, verbatim (all exit status 0):
  - `git init -q src/apb2 && git -C src/apb2 fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb2 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17 && git -C src/apb2 checkout -q --detach FETCH_HEAD && git -C src/apb2 rev-parse HEAD`
  - `git init -q src/apb-fasta && git -C src/apb-fasta fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-fasta 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca && git -C src/apb-fasta checkout -q --detach FETCH_HEAD && git -C src/apb-fasta rev-parse HEAD`
  - `git init -q src/apb-catalog && git -C src/apb-catalog fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-catalog 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc && git -C src/apb-catalog checkout -q --detach FETCH_HEAD && git -C src/apb-catalog rev-parse HEAD`
  - Read-only inspection: `find`, `grep -rniE`, `nl -ba`, `sed -n`.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

APB2 (the converter at the core of proteobridge) handles missing values only by detecting declared sentinels/tokens and by preserving missing cells as NaN/null in the output matrix; it performs no imputation and no model-based missingness handling. Consequently all six imputation feature rows are `not found`, the criterion that checks for missing/undefined values is met, the criterion that asks for user-chosen handling (error/ignore/impute) is not met, and the three imputation-specific criteria are `not claimed`. The two companion components, apb-fasta and apb-catalog, carry no imputation logic.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| MIS-STD-CHECKS | ✓ | The layer parsers and layer validator check for missing and undefined values and never assume their absence. See 1. |
| MIS-STD-OPTIONS | ✗ | Users cannot choose error, ignore-with-warning or impute for missing cells; the only knob (`--strict`) governs effectively empty layers, and no imputation is offered. See 2. |
| MIS-UNB-LABELS | not claimed | The tool never imputes, so group labels never enter an imputation step. See 3. |
| MIS-PRV-MARK | not claimed | The tool never imputes, so no value needs marking as observed versus imputed. See 4. |
| MIS-STD-TEST | not claimed | Imputation is not implemented, so no imputation test exists; missing-value detection is tested but not imputation. See 5. |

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
| (none) | |

# Details

## 1. MIS-STD-CHECKS: Functions check for missing and undefined values and never assume their absence

I read the value-parsing and layer-validation code paths that run during every conversion, together with the documentation of the rule fields that configure them. The tool treats null, NaN, declared numeric sentinels (`missing_values`, `missing_at_or_below`) and vendor missing tokens (`missing_tokens`) as missing, and it never assumes a cell is populated.

- [numeric_text.py `absent()`](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/numeric_text.py#L53-L62) counts `NaN` as the float spelling of null and explains that "summing it would poison the whole cell rather than reporting one absent contribution".
- [value_parsing.py `PlainNumericLayerParser`](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/value_parsing.py#L34-L66) and [`_missing_text` / `_declared_missing` / `_masked`](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/value_parsing.py#L205-L228) mask declared missing sentinels and tokens to `None` before a value is used.
- [value_parsing.py `_validate_numeric_type`](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/value_parsing.py#L231-L260) checks `is_nan()` and `is_finite()` and raises on fractional or infinite values in integer layers, then `fill_nan(None)`.
- [layer_validation.py `_occupancy`](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/layer_validation.py#L67-L71) computes occupancy over values that are "neither null nor NaN".
- [layer_representation.py `_column_statistics`](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/layer_representation.py#L222-L230) counts `nan`, positive infinity and negative infinity separately and computes moments only over finite values, so undefined values are handled rather than assumed absent.
- The rule documentation states the design: [rule-based.md](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/rule-based.md#L358-L373) ("Null and NaN are valid missing cells", `missing_values` and `missing_tokens` semantics).
- Tests exercise it: [test_parser.py](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_parser.py#L1055-L1072) (`test_nan_text_stays_nan_and_a_blank_cell_stays_null`), [test_writers.py](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/io/test_writers.py#L353-L365) (an unreadable token becomes missing and is reported), and [test_writers.py](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/io/test_writers.py#L566-L573) (an empty primary layer beside a populated sibling is an error).

This meets G2.13 (checks for missing data in pre-processing), G2.15 (never assumes non-missingness; undefined values are not fed to aggregation routines), and G2.16 (undefined values `NaN`/`Inf`/`-Inf` are handled and reported).

## 2. MIS-STD-OPTIONS: Users can choose how missing values are handled (error, ignore with a warning, or impute)

The tool offers no user-facing choice for how individual missing cells are handled: every missing cell is preserved as a missing matrix entry (NaN/null), and there is no error, ignore-with-warning, or impute option for them. The only related switch, `--strict`, governs "effectively empty" layers (a layer under 0.1% filled while another is at least half filled) — default leaves the layer out with a finding, `--strict` makes it an error — and this concerns whole layers, not missing cells.

- [conversion.md "Uninformative columns and layers"](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/conversion.md#L114-L129) documents the empty/effectively-empty layer policy and `--strict`, and states "Strictness changes validation policy only."
- [cli.md `apb2 convert` options](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/cli.md#L24-L31) list `--strict` as the only handling-related option; there is no option for error/ignore/impute on missing values.
- [result_io.md "Fidelity"](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L99-L114) shows that configured missing sentinels "become missing matrix entries", i.e. the tool's design is to preserve, not to let the user choose.
- The tool explicitly does not analyse: [README.md](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L69) ("It only converts, so normalization, aggregation and statistics stay with the packages above"), so no imputation is part of it.

What is met: the tool does provide error and leave-out-with-finding behaviour for effectively empty layers. What is not met: there is no choice for individual missing cells and no imputation option, so the G2.14/G2.14a/G2.14b/G2.14c requirement of error / ignore-with-warning / impute is only partially covered. No partial verdict is allowed, so the criterion is ✗.

## 3. MIS-UNB-LABELS: Imputation does not use group labels

The tool never imputes, so no group/condition label can enter an imputation step. A repository-wide search for `imput` (and for imputation libraries such as sklearn/KNN/random-forest) across apb2, apb-fasta and apb-catalog returned no hits. The criterion concerns a capability the tool does not offer within this part, so it is `not claimed`.

## 4. MIS-PRV-MARK: Each value in the output is marked as observed or imputed

Because the tool never imputes, there are no imputed values to mark. The output does distinguish observed from missing cells (observed values are stored as numbers, missing cells as NaN/null, and the sidecar counts nulls and NaNs), but the criterion is specifically about marking values as observed versus imputed; since nothing is imputed, it is `not claimed`.

- [result_io.md](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L99-L114) documents that Parquet/DuckDB preserve "null versus NaN" and h5ad/h5mu turn "configured missing sentinels" into "missing matrix entries".
- [layer_representation.py](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/layer_representation.py#L222-L230) counts `nan`/`+inf`/`-inf` separately.

## 5. MIS-STD-TEST: Imputation is tested against known values and edge cases

Imputation is not implemented, so there is no imputation test. The tool does test missing-value *detection and preservation* against edge cases (all-null columns, NaN preservation, unreadable-token handling, empty layers), which is a different concern from imputation correctness. Because the criterion concerns imputation, it is `not claimed`.

- [test_writers.py `test_only_repeated_axis_strings_are_dictionary_encoded`](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/io/test_writers.py#L961-L999) covers an all-null column.
- [test_writers.py](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/io/test_writers.py#L353-L365) covers an unreadable token becoming missing and reported.
- [test_parser.py](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_parser.py#L1055-L1072) covers NaN text staying NaN and a blank cell staying null.

# Defects noticed

- none

# Not run

- Nothing of the tool was installed or executed; no tests, scripts, examples or builds were run. All evidence is source-traced.
- The apb-fasta and apb-catalog components were searched for missing-value/imputation logic and confirmed to carry none; their handling of quantification missing cells was not traced beyond that, because they do not manipulate the quantification matrix (apb-fasta verifies peptides/annotates proteins; apb-catalog looks up fields by meaning). They are therefore not cited as evidence for any criterion.
- The tests were read, not run, so behaviour is asserted from assertions only, not from observed execution.
