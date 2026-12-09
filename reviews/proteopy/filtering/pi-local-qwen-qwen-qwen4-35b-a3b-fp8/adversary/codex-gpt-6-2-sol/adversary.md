---
title: "proteopy — Filtering: adversary review"
author: "Codex user (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-10-16
qpda:
  schema: 1
  kind: adversary
  tool: proteopy
  part: filtering
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: Codex version unavailable
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: FLT-STD-DOC
      outcome: "confirmed"
      reason: "The documented entry points describe their selection rules and apply direct criteria to existing data. See 1."
    - criterion: FLT-UNB-LABELS
      outcome: "confirmed"
      reason: "Group-dependent selection is documented, with no corresponding treatment of its effect on downstream tests. See 2."
    - criterion: FLT-PRV-RECORD
      outcome: "confirmed"
      reason: "The filters return or retain a subset and provide no per-item record with the removal rule. See 3."
    - criterion: FLT-STD-TEST
      outcome: "disputed"
      reason: "Existing singleton-group tests assert removal of an all-NaN observation and an all-NaN variable. See 4."
  feature_checks:
    - label: "filter by q-value or score"
      outcome: "confirmed"
      reason: "Both version handlers apply the documented Q-value thresholds. See 5."
    - label: "filter by number of peptides per protein"
      outcome: "confirmed"
      reason: "The public filter counts peptide-level entries per protein and applies inclusive bounds. See 6."
    - label: "filter by detection count across all samples"
      outcome: "confirmed"
      reason: "The ungrouped variable filter uses the full sample axis for detection count or completeness. See 7."
    - label: "filter by detection count per group"
      outcome: "confirmed"
      reason: "The grouped variable filter uses the maximum within-group count or completeness. See 8."
    - label: "zero-variance variable removal"
      outcome: "confirmed"
      reason: "The public filter drops variables at or below the variance tolerance and handles all-NaN variables. See 9."
    - label: "contaminant removal"
      outcome: "confirmed"
      reason: "The public filter removes features with identifiers found in an external contaminant list. See 10."
    - label: "sample filtering by metadata category count"
      outcome: "confirmed"
      reason: "The filter keeps observations whose metadata category frequencies meet the bounds. See 11."
    - label: "decoy and non-proteotypic precursor removal at read time"
      outcome: "false claim"
      reason: "Explicit decoy removal is limited to the v1.9.1 handler, and the cited public documentation omits it. See 12."
  not_run:
    - "Proteopy runtime behavior, test results and tutorial execution were not checked under the skill’s source-only rule."
    - "Actual CI execution was not checked. The pinned workflow was inspected statically."
    - "The Codex harness version was unavailable in the supplied metadata."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteopy
> Part: filtering
> Components, each to be cloned at the given version:
> - proteopy: https://github.com/UKHD-NP/proteopy at v0.1.1
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: proteopy at `75b031b20837be74f75e3f2be47acb2148a52be7` (tag `v0.1.1`).
- Session read: The pi log shows the reviewer opened the review skill, part list, report template and general standards. In the clone the reviewer opened `proteopy/pp/filtering.py`, `proteopy/pp/__init__.py`, `proteopy/read/diann.py`, `tests/pp/test_filtering.py`, `docs/sphinx/source/api/pp.rst`, `docs/sphinx/source/api/read.rst`, `docs/sphinx/source/api/manual/maxquant.rst`, `README.md`, `HISTORY.md`, a section of `docs/tutorials/proteodata_basics.ipynb` and `AGENTS.md`. Searches also examined the tutorial notebooks, `pyproject.toml`, the workflow directory and source and test inventories. Recorded commands include `git clone`, `git rev-parse`, `git status --porcelain`, `ls`, `find`, `grep`, `nl`, `sed`, `head`, `sort`, `uniq`, `wc`, an environment query for pi, `pi --version` and a Python command on the report front matter. The Python command found the front matter and reported that PyYAML was unavailable. The reviewer wrote and edited the report outside the clone. The final status command showed no changed files.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

Three verdicts are confirmed and one is disputed because the pinned tests already cover all-missing data. Seven features are confirmed and one is a false claim because explicit decoy removal is version-specific. The session records no proteopy installation or execution, and the clone contains development instructions addressed in part to LLM-based assistants that were treated as source material. [Repository guidelines](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/AGENTS.md#L1-L5)

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| FLT-STD-DOC | ✓ | confirmed | The documented entry points describe their selection rules and apply direct criteria to existing data. See 1. |
| FLT-UNB-LABELS | ✗ | confirmed | Group-dependent selection is documented, with no corresponding treatment of its effect on downstream tests. See 2. |
| FLT-PRV-RECORD | ✗ | confirmed | The filters return or retain a subset and provide no per-item record with the removal rule. See 3. |
| FLT-STD-TEST | ✗ | disputed | Existing singleton-group tests assert removal of an all-NaN observation and an all-NaN variable. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| filter by q-value or score | confirmed | Both version handlers apply the documented Q-value thresholds. See 5. |
| filter by number of peptides per protein | confirmed | The public filter counts peptide-level entries per protein and applies inclusive bounds. See 6. |
| filter by detection count across all samples | confirmed | The ungrouped variable filter uses the full sample axis for detection count or completeness. See 7. |
| filter by detection count per group | confirmed | The grouped variable filter uses the maximum within-group count or completeness. See 8. |
| zero-variance variable removal | confirmed | The public filter drops variables at or below the variance tolerance and handles all-NaN variables. See 9. |
| contaminant removal | confirmed | The public filter removes features with identifiers found in an external contaminant list. See 10. |
| sample filtering by metadata category count | confirmed | The filter keeps observations whose metadata category frequencies meet the bounds. See 11. |
| decoy and non-proteotypic precursor removal at read time | false claim | Explicit decoy removal is limited to the v1.9.1 handler, and the cited public documentation omits it. See 12. |

# Details

## 1. FLT-STD-DOC: Documented selection rules

The reviewer opened every file cited for this verdict. The API lists eight public preprocessing filters. The four axis wrappers supply their own introductory text and inherit the applicable threshold documentation through `partial_with_docsig`. The other preprocessing filters state their rules in their docstrings. DIA-NN applies cutoffs to Q-values already in the input. Under FLT-STD-DOC and its G1.0 and G1.3 references, the direct selection rules do not require a primary method citation. The reported `inplace` default mismatch concerns how the result is returned and does not alter the documented contaminant selection rule.

- [Filtering API](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/pp.rst#L10-L23)
- [Filter parameters and grouping](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L22-L66)
- [Public wrappers](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L166-L218)
- [Generated docstring handling](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/utils/functools.py#L328-L352)
- [Reader thresholds](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L639-L662)

## 2. FLT-UNB-LABELS: Group-dependent selection

The reviewer opened the filter and test files cited for this verdict. The detection filter computes maxima across groups, and the variance filter drops variables that fail the tolerance or are all missing in any group. The grouped count and fraction maxima can come from different groups when both thresholds are set. The documentation describes how groups affect selection. The downstream differential-abundance path adjusts the resulting p-values without using any information about group-dependent filtering.

- [Grouped detection and threshold combination](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L90-L147)
- [Grouped variance filter](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L553-L575)
- [Grouped test assertions](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L376-L428)
- [Downstream p-value adjustment](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L964-L978)

## 3. FLT-PRV-RECORD: Removal records and recovery

The reviewer opened both cited source files. The preprocessing filters subset data after computing a mask and report aggregate counts. The reader returns data assembled from retained rows. The filtering paths provide no per-item audit record pairing removed entries with the relevant rule. Out-of-place mode can leave the caller's original object available, while the filtered result still lacks the required record and recovery data.

- [Axis filter outputs](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L142-L163)
- [Peptide-count filter outputs](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L286-L306)
- [Category-count filter outputs](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L356-L379)
- [Variance filter outputs](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L577-L602)
- [Contaminant filter outputs](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L683-L708)
- [Reader output contract](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L674-L679)

## 4. FLT-STD-TEST: Existing all-missing test cases

The reviewer read the full test file. The singleton-group observation fixture makes `obs0` entirely NaN. The test invokes the filter with fraction and count cutoffs and checks that only `obs1` and `obs2` remain, in both in-place and returned-result modes. The variable fixture likewise gives `protein_0` an all-NaN column and its test checks that it is dropped. This is registered G5.8c coverage alongside the G5.4 expected-result checks. The test inventory still supports the concern about missing zero-length coverage under G5.8a and gaps for several other filters. The zero-variance docstring also contains expected results for all-NaN variables, and the checked-in workflow invokes pytest only on `tests/` with no doctest flag.

- [All-NaN observation fixture](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L33-L54)
- [Observation assertions](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L323-L374)
- [All-NaN variable fixture](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L130-L148)
- [Variable assertions](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L593-L645)
- [Zero-variance examples](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L485-L532)
- [CI test command](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/.github/workflows/format-code_perform-tests_on_push-pr.yaml#L113-L115)

## 5. filter by q-value or score: DIA-NN thresholds

The exported reader dispatches by version and forwards the keyword arguments. Both implementations filter precursor, protein and global precursor Q-values. The v1.0.0 handler's truthiness check for zero is the defect already reported. The feature exists at the pinned version.

- [Reader export](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/__init__.py#L1-L4)
- [v1.0.0 thresholds](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L238-L250)
- [v1.9.1 thresholds](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L497-L508)
- [Documented arguments](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L643-L662)
- [Public dispatch](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L721-L729)

## 6. filter by number of peptides per protein: Protein support counts

At peptide level the function counts entries by protein identifier, applies `min_count` and `max_count`, and keeps the entries mapped to surviving proteins. The docstring and API entry identify the rule.

- [Peptide-count filter documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L228-L248)
- [Protein counts and selection](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L274-L284)
- [API entry](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/pp.rst#L20)

## 7. filter by detection count across all samples: Ungrouped detection

With `group_by` omitted, `filter_var` counts detections over the sample axis. The API also offers the fraction-based `filter_var_completeness`, shown in the README. The sample-side wrappers apply the same logic along the other axis and measure detections across variables. The completeness wrappers document the fraction parameter.

- [Ungrouped calculation and threshold mask](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L131-L147)
- [Wrapper axes and defaults](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L166-L218)
- [Count and fraction documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L37-L44)
- [README example](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L137-L138)

## 8. filter by detection count per group: Grouped detection

The `filter_var` wrapper uses sample metadata to group observations and compares the maximum within-group detection count with the threshold. `filter_samples` uses the analogous calculation with variable metadata. The cited documentation specifies which metadata table supplies the groups.

- [Grouping documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L45-L48)
- [Group counts and maxima](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L90-L130)
- [Wrapper axes](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L166-L204)

## 9. zero-variance variable removal: Variance-based selection

The neutral label describes an exported rule that uses a variance tolerance globally or within groups. Its criterion is variance, so both detection-count rows leave this feature distinct.

- [Variance rule documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L437-L467)
- [Variance masks](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L545-L575)
- [API entry](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/pp.rst#L22)

## 10. contaminant removal: Contaminant identifier matching

The neutral label describes removal by identifier membership in a contaminant list. The MaxQuant manual shows the public call and its custom FASTA header parser. The existing filtering rows cover other selection rules.

- [Contaminant ID input](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L619-L629)
- [Identifier matching and subsetting](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L669-L708)
- [MaxQuant example](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/manual/maxquant.rst#L93-L111)

## 11. sample filtering by metadata category count: Observation category frequencies

The neutral label describes selection by the frequency of category values in `adata.obs`. The parameter documentation and code both specify that table. These counts are of category membership, which is distinct from counting observed intensities within groups.

- [Documented parameter and bounds](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L316-L337)
- [Category count and mask](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L356-L379)
- [API entry](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/pp.rst#L21)

## 12. decoy and non-proteotypic precursor removal at read time: Version-specific decoy removal

The neutral label names a distinct rule from the existing q-value row. The report nevertheless attributes decoy removal to both handlers. The v1.0.0 handler requires `Proteotypic == 1` and a single protein ID, with no separate decoy predicate. The v1.9.1 handler checks `Decoy == 0` and then checks for a single protein mapping. The cited public `Raises` entry mentions proteotypicity and Q-values only. The v1.9.1 handler docstring supplies the explicit scope for decoys.

- [v1.0.0 proteotypicity and mapping filter](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L228-L233)
- [v1.9.1 handler documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L410-L415)
- [v1.9.1 decoy and mapping predicates](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L481-L489)
- [Cited public documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L689-L690)

# Not run

- Proteopy runtime behavior, test results and tutorial execution were not checked under the skill’s source-only rule.
- Actual CI execution was not checked. The pinned workflow was inspected statically.
- The Codex harness version was unavailable in the supplied metadata.
