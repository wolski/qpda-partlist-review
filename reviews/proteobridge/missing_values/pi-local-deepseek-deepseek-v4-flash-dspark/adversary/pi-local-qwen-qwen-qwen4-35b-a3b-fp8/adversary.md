---
title: "proteobridge — Missing values: adversary review"
author: "wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteobridge
  part: missing_values
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: MIS-STD-CHECKS
      outcome: "confirmed"
      reason: "Every cited range shows the claimed missing/undefined-value checks on the documented conversion path. See 1."
    - criterion: MIS-STD-OPTIONS
      outcome: "confirmed"
      reason: "No error/ignore-with-warning/impute choice for missing cells exists anywhere in CLI, rules or docs; --strict only governs effectively empty layers. See 2."
    - criterion: MIS-UNB-LABELS
      outcome: "confirmed"
      reason: "An independent search of all three repositories found no imputation code, so no imputation step can use group labels. See 3."
    - criterion: MIS-PRV-MARK
      outcome: "confirmed"
      reason: "No imputation exists, so there are no imputed values to mark; observed-vs-missing preservation is documented. See 4."
    - criterion: MIS-STD-TEST
      outcome: "confirmed"
      reason: "No imputation is implemented, hence no imputation test can exist; the cited tests concern detection/preservation, not imputation. See 5."
  feature_checks: []
  not_run:
    - "Nothing of the tool was installed or executed; no tests, scripts, examples or builds were run, so test behaviour was verified from assertions only, as the report itself states."
    - "apb-fasta and apb-catalog were searched for missing-value/imputation logic (none found) but their handling of quantification missing cells was not traced, matching the report's own not_run; both repos are conversion-adjacent and carry no quantification-matrix manipulation."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: proteobridge
> Part: missing_values
> Components, each to be cloned at the given version:
> - apb2: https://github.com/anndata-omics-bridge/apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17
> - apb-fasta: https://github.com/anndata-omics-bridge/apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca
> - apb-catalog: https://github.com/anndata-omics-bridge/apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned:
  - apb2 at `5d66eaa34d14fdcaf41c24f6d0b52debf821dd17`
  - apb-fasta at `2581d05ed7ca405c5a1bdfb0ea76614c36b63fca`
  - apb-catalog at `3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc`
  (each verified with `git rev-parse HEAD`)
- Session read: the session (pi, DeepSeek-V4-Flash-DSpark) shows the reviewer read the qpda-review skill files, cloned the three components at the pinned SHAs, then ran only read-only inspection: `find`, repo-wide `grep -rniE` for imputation/missing/KNN/left-censoring/hurdle/dropout terms across all three repos, and `read`/`nl -ba`/`sed -n` over apb2's `numeric_text.py`, `value_parsing.py`, `layer_validation.py`, `operations.py`, `io/layer_representation.py`, docs (`rule-based.md`, `conversion.md`, `result_io.md`, `cli.md`), README, and tests (`test_parser.py`, `test_layer_blocks.py`, `io/test_writers.py`). Every evidence link in the report was opened with line numbers by the reviewer. No tool installation or execution appears in the session; nothing was installed or run. No prompt-injection-like text was found in the repositories.
- Prompt check: "passed: the session's first user message equals the rendered prompt" (quoted from input/prompt_check.txt)

# Headline

All 5 verdict checks are confirmed; 0 disputed. The report found no features and no new features, so there were no feature claims to check; my own independent searches confirm no imputation logic exists in any of the three repositories at the pinned commits. The report's verdicts, evidence links and Not run entries all withstand adversarial re-verification.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| MIS-STD-CHECKS | ✓ | confirmed | Every cited range shows the claimed missing/undefined-value checks on the documented conversion path. See 1. |
| MIS-STD-OPTIONS | ✗ | confirmed | No error/ignore-with-warning/impute choice for missing cells exists anywhere in CLI, rules or docs; `--strict` only governs effectively empty layers. See 2. |
| MIS-UNB-LABELS | not claimed | confirmed | An independent search of all three repositories found no imputation code, so no imputation step can use group labels. See 3. |
| MIS-PRV-MARK | not claimed | confirmed | No imputation exists, so there are no imputed values to mark; observed-vs-missing preservation is documented. See 4. |
| MIS-STD-TEST | not claimed | confirmed | No imputation is implemented, hence no imputation test can exist; the cited tests concern detection/preservation, not imputation. See 5. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| (none) | — | The report lists all six feature rows as `not found` and no new features, so there is nothing in scope for feature checks; independent searches confirm no imputation logic exists to contradict the `not found` statuses. |

# Details

## 1. MIS-STD-CHECKS: cited checks exist at the pinned commit and are on the documented path

I opened every cited range in the local clone at the pinned commit. `absent()` counts NaN as the float spelling of null with the quoted rationale ([numeric_text.py L53-L62](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/numeric_text.py#L53-L62)). `PlainNumericLayerParser` and `_missing_text`/`_declared_missing`/`_masked` mask declared sentinels and tokens to None ([value_parsing.py L34-L66](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/value_parsing.py#L34-L66), [L205-L228](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/value_parsing.py#L205-L228)); `_validate_numeric_type` raises on fractional/infinite integer-layer values and then `fill_nan(None)` ([L231-L260](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/value_parsing.py#L231-L260)). `_occupancy` counts cells "neither null nor NaN" ([layer_validation.py L67-L71](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/layer_validation.py#L67-L71)); `_column_statistics` counts nan/+inf/-inf separately and computes moments over finite values only ([layer_representation.py L222-L230](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/layer_representation.py#L222-L230)). The docs state the design ([rule-based.md L358-L373](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/rule-based.md#L358-L373)) and the tests assert the behaviour ([test_parser.py L1055-L1072](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_parser.py#L1055-L1072), [test_writers.py L353-L365](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/io/test_writers.py#L353-L365), [L566-L573](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/io/test_writers.py#L566-L573)). All cited ranges match the report's claims; the session shows the reviewer opened every one of them. The ✓ stands.

## 2. MIS-STD-OPTIONS: no user choice for missing-cell handling exists

The criterion asks whether users can choose error, ignore-with-warning, or impute for missing values. The full `apb2 convert` option list ([cli.md L24-L31](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/cli.md#L24-L31)) contains no such option; `--strict` is documented as governing "effectively empty" whole layers, not individual missing cells ([conversion.md L114-L129](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/conversion.md#L114-L129)). I searched independently for any handling knob (`missing_values`/`missing_tokens` only *declare* what counts as missing; no rule-doc field selects error/ignore/impute behaviour for cells), and for imputation terms across all three repos — no hits. The design is to preserve missing cells ([result_io.md L99-L114](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L99-L114)), and the tool explicitly "only converts" ([README.md L69](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L69)). Nothing the reviewer missed; the ✗ stands.

## 3. MIS-UNB-LABELS: no imputation exists, so labels cannot enter one

I re-ran the search myself: `grep -rniE "imput|knn|random.?forest|left.?cens|hurdle|dropout"` over apb-fasta and apb-catalog, and `imput` over apb2's src/docs/tests, all returned no hits (the only `dropna`/`fillna` occurrences are incidental, in a vendor-parameter parser and a docs code snippet, not imputation). apb2's dependency list contains no imputation library. With no imputation step, the criterion is genuinely `not claimed`. The report cited no file link for this verdict, and none was needed; the session shows the repo-wide searches were run. Confirmed.

## 4. MIS-PRV-MARK: nothing is imputed, so nothing needs an observed/imputed mark

Same basis as 3: no imputation anywhere in the three repositories, so the criterion's subject does not exist in this tool. The report's supporting links ([result_io.md L99-L114](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L99-L114) on null-vs-NaN preservation; [layer_representation.py L222-L230](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/layer_representation.py#L222-L230) on separate nan/±inf counts) show the output distinguishes observed from missing, which matches the report. The report correctly did not upgrade this to a ✓ based on observed-vs-missing marking, since the criterion is specifically about imputed values. Confirmed.

## 5. MIS-STD-TEST: no imputation test can exist because imputation does not exist

With no imputation implemented (verified independently, see 3), there is no imputation to test. The report's cited tests do cover missing-value detection and preservation, and the ranges check out: all-null column dictionary encoding ([test_writers.py L961-L999](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/io/test_writers.py#L961-L999)), unreadable token becoming missing and reported ([L353-L365](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/io/test_writers.py#L353-L365)), NaN-text/blank-cell handling ([test_parser.py L1055-L1072](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_parser.py#L1055-L1072)). `not claimed` is the right outcome. Confirmed.

# Not run

- Nothing of the tool was installed or executed; no tests, scripts, examples or builds were run, so test behaviour was verified from assertions only, as the report itself states.
- apb-fasta and apb-catalog were searched for missing-value/imputation logic (none found) but their handling of quantification missing cells was not traced, matching the report's own not_run; both repos carry no quantification-matrix manipulation.