---
title: "proteopy — Missing values: adversary review"
author: "qpda-adversary-review operator (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteopy
  part: missing_values
  reviewed_report:
    harness: pi 1.8.0
    model: claude-opus-5
  harness: Codex version unavailable
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: MIS-STD-CHECKS
      outcome: "disputed"
      reason: "The CV citation omits its minimum-sample check, and the entry point rejects infinities before the cited cleaning block. See 1."
    - criterion: MIS-STD-OPTIONS
      outcome: "confirmed"
      reason: "The documented aggregation skip mode gives no missing-data warning. See 2."
    - criterion: MIS-UNB-LABELS
      outcome: "confirmed"
      reason: "The statistical tests use the intensity matrix without adjusting for group-aware imputation. See 3."
    - criterion: MIS-PRV-MARK
      outcome: "confirmed"
      reason: "Both documented output paths store a matrix-shaped boolean imputation mask. See 4."
    - criterion: MIS-STD-TEST
      outcome: "confirmed"
      reason: "The suite has constant-fill tests but no correctness or missing-group edge-case tests for the downshift imputer. See 5."
  feature_checks:
    - label: "matrix imputation"
      outcome: "confirmed"
      reason: "The public function fills missing matrix entries and the README shows the workflow. See 6."
    - label: "left-censored imputation (e.g. down-shifted normal, minimum)"
      outcome: "confirmed"
      reason: "The sampler draws from a Gaussian shifted toward lower intensities as the tutorial describes. See 7."
    - label: "group-aware imputation"
      outcome: "duplicate"
      reason: "A batch column can drive the within-batch behavior already covered by hierarchical or within-batch imputation. See 8."
    - label: "constant imputation"
      outcome: "false claim"
      reason: "The cited differential-abundance call never passes the requested number as NumPy’s NaN replacement. See 9."
  not_run:
    - "Runtime behavior, tests, and tutorial outputs were not verified because the skill permits source inspection only."
    - "Generated Sphinx API pages were not built or inspected. The committed API index and docstrings were used."
    - "The Codex harness version was unavailable in the supplied environment metadata."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: proteopy
> Part: missing_values
> Components, each to be cloned at the given version:
> - proteopy: https://github.com/UKHD-NP/proteopy at v0.1.1
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: proteopy at `75b031b20837be74f75e3f2be47acb2148a52be7` (tag `v0.1.1`).
- Session read:
  - The reviewer opened the review skill, report template, part list and general standards. The session records the clone, revision and log checks, tree listings, source searches and a final clean repository status.
  - The reviewer read `proteopy/pp/imputation.py`, `proteopy/pp/__init__.py`, `proteopy/pp/quantification.py`, `proteopy/tl/stat_tests.py`, `proteopy/utils/anndata.py`, `proteopy/utils/array.py`, `README.md`, `HISTORY.md`, the Sphinx preprocessing API index, the cited histogram excerpts and the quantification test header. Search output exposed relevant lines in `pp/stats.py` and `pp/filtering.py`, and the reviewer scanned the test tree for imputation and constant-fill references.
  - A Python snippet parsed the Karayel notebook as JSON and printed imputation-related source cells. The reviewer also checked the pi version and date, wrote and edited the report, and validated its YAML with Ruby after failed parser attempts. The session shows no ProteoPy installation, import or execution.
  - The report's command list is a summary. Several commands it calls verbatim were bundled or used different arguments in the session, and the stated search for the literal `imputation_mask` in both `tl/` and `utils/` appears only as separate searches with different patterns or scopes. The report declares `claude-opus-5`, as retained in the header above, while the session records `Qwen/Qwen4-35B-A3B-FP8` in both model metadata and assistant messages.
- Prompt check: `passed: the session's first user message equals the rendered prompt`

# Headline

Four verdicts are confirmed and one is disputed. The feature checks identify one false claim and one duplicate. The repository contains instructions addressed to AI assistants in `AGENTS.md`, which were treated as repository data.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| MIS-STD-CHECKS | ✓ | disputed | The CV citation omits its minimum-sample check, and the entry point rejects infinities before the cited cleaning block. See 1. |
| MIS-STD-OPTIONS | ✗ | confirmed | The documented aggregation skip mode gives no missing-data warning. See 2. |
| MIS-UNB-LABELS | ✗ | confirmed | The statistical tests use the intensity matrix without adjusting for group-aware imputation. See 3. |
| MIS-PRV-MARK | ✓ | confirmed | Both documented output paths store a matrix-shaped boolean imputation mask. See 4. |
| MIS-STD-TEST | ✗ | confirmed | The suite has constant-fill tests but no correctness or missing-group edge-case tests for the downshift imputer. See 5. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| matrix imputation | confirmed | The public function fills missing matrix entries and the README shows the workflow. See 6. |
| left-censored imputation (e.g. down-shifted normal, minimum) | confirmed | The sampler draws from a Gaussian shifted toward lower intensities as the tutorial describes. See 7. |
| group-aware imputation | duplicate | A batch column can drive the within-batch behavior already covered by hierarchical or within-batch imputation. See 8. |
| constant imputation | false claim | The cited differential-abundance call never passes the requested number as NumPy’s NaN replacement. See 9. |

# Details

## 1. MIS-STD-CHECKS: Missingness checks and citation limits

G2.13, G2.15 and G2.16 cover preprocessing checks, explicit missingness handling and undefined values. The cited imputation lines establish NaN detection and finite-reference checks. The public entry point first calls `check_proteodata`, which rejects infinite values in `.X` before the cleaning block can convert them. The cited CV range contains the NaN-aware reductions and counts, while the `min_samples` assignments are at lines 152 and 173. The reviewer's grep actually surfaced those assignments. The cited t-test, ANOVA and quantification ranges support their respective NaN-handling claims.

- [Imputation entry and validation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L301-L339)
- [Infinity validation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/utils/anndata.py#L212-L241)
- [CV reductions](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/stats.py#L41-L63)
- [CV thresholds](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/stats.py#L145-L174)

## 2. MIS-STD-OPTIONS: Silent aggregation

G2.14a–c distinguish error, ignore with a default warning or message, and imputation. The differential-abundance executors provide the documented NaN rejection, and the public downshift method provides imputation. The cited quantification branch implements silent skipping for the built-in reductions. Completeness filtering is a separate operation, and the normalization warning concerns undefined factors for affected samples. The negative verdict follows from the documented handling choices even with the differential-abundance `fill_na` implementation issue described in check 9.

- [Aggregation options and branch](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L284-L353)
- [NaN rejection](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L226-L238)
- [Downshift design](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L184-L200)
- [Normalization diagnostics](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L174-L198)

## 3. MIS-UNB-LABELS: Group labels and downstream tests

The imputer pools samples sharing the selected observation label and falls back to global statistics when a group's reference is insufficient or degenerate. Differential abundance reads the selected intensities and group labels, and its t-test and ANOVA paths consume the resulting arrays. The mask lookup in the cited plotting code supports a visual overlay. Searches of the testing and utility paths found no adjustment based on the stored imputation metadata.

- [Group-specific reference](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L135-L156)
- [Differential-abundance inputs](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L826-L840)
- [Plotting mask lookup](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/intensities.py#L1074-L1084)

## 4. MIS-PRV-MARK: Matrix provenance

The docstring specifies a boolean layer that marks positions imputed in `.X`. Both output branches call the metadata writer with the mask used for sampling. The imputer documents the fixed key `imputation_mask_X`, and the plotting convention resolves to that same key for `.X`. The plotting API also accepts an explicit mask for another layer.

- [Mask writer](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L159-L181)
- [Documented return fields](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L250-L262)
- [Output branches](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L369-L385)
- [Plotting convention](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/intensities.py#L940-L947)

## 5. MIS-STD-TEST: Imputer test coverage

G5.4 calls for expected results on fixed data and G5.8c covers all-missing edge conditions. The reviewer opened the cited quantification test header and searched the test tree for the imputer, its method name and mask. The header alone establishes imports, and the tree search supports the absence of downshift assertions. The suite does assert constant replacement before aggregation, including a nonzero value. The tutorial and docstring contain usage examples rather than fixed-value or edge-case assertions for the downshift method.

- [Cited test header](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_quantification.py#L1-L20)
- [Constant-fill assertions](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_quantification.py#L444-L475)
- [Imputation examples](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L282-L300)

## 6. matrix imputation: Public matrix imputer

The package exports `impute_downshift` under `pr.pp`. The cited range builds the missingness mask, dispatches sampling and constructs the output matrix. The subsequent branches write that matrix to `.X`, and the README calls the exported function in preprocessing.

- [Public export](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/__init__.py#L12-L14)
- [Matrix implementation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L305-L355)
- [README workflow](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L140-L142)

## 7. left-censored imputation (e.g. down-shifted normal, minimum): Downshifted Gaussian

The cited helper writes draws at masked positions with center `median - downshift * sd` and scale derived from `width * sd`. The cited tutorial section describes the below-detection assumption and calls the method. A downshifted normal qualifies under the feature row.

- [Sampler](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L93-L133)
- [Tutorial](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L793-L814)

## 8. group-aware imputation: Grouping and batch scope

The label is neutral and the cited code and docstring establish pooling by any specified observation column. A batch column gives within-batch estimation where the batch has a usable reference. The existing “hierarchical or within-batch imputation” row covers this behavior. The global fallback means the restriction is conditional.

- [Group pooling and fallback](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L135-L156)
- [Group option documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L201-L212)

## 9. constant imputation: Constant fill by entry point

The label is neutral. The differential-abundance docstring promises the requested replacement, but the second positional argument to `np.nan_to_num` is `copy`. The value used to replace NaNs is therefore NumPy's default zero, regardless of the requested constant. Quantification separately implements and tests caller-selected constant filling before aggregation. That operation fits the existing “matrix imputation” row's scope, and it cannot substantiate the report's differential-abundance claim.

- [Documented parameter](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L714-L716)
- [Cited NumPy call](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L834-L840)
- [Quantification replacement](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L328-L333)
- [Nonzero constant test](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_quantification.py#L461-L475)

# Not run

- Runtime behavior, tests, and tutorial outputs were not verified because the skill permits source inspection only.
- Generated Sphinx API pages were not built or inspected. The committed API index and docstrings were used.
- The Codex harness version was unavailable in the supplied environment metadata.
