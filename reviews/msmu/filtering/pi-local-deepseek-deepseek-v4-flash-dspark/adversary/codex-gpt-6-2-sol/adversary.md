---
title: "msmu — Filtering: adversary review"
author: "Wolski (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: msmu
  part: filtering
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: Codex version unavailable
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: "FLT-STD-DOC"
      outcome: "confirmed"
      reason: "The guide documents the comparison rules and the summarization guide defines identification q-values. See 1."
    - criterion: "FLT-UNB-LABELS"
      outcome: "confirmed"
      reason: "Group-specific missingness can drive selection, and the downstream test documentation does not account for prior selection. See 2."
    - criterion: "FLT-PRV-RECORD"
      outcome: "confirmed"
      reason: "The filtered result and its log retain the rule but do not archive the discarded data. See 3."
    - criterion: "FLT-STD-TEST"
      outcome: "confirmed"
      reason: "Tests assert known masks and retained features, all-missing feature removal, and zero-sample rejection in the missingness workflow. See 4."
  feature_checks:
    - label: "filter by q-value or score"
      outcome: "confirmed"
      reason: "The guide demonstrates both threshold types and the public filter applies their masks. See 5."
    - label: "filter by number of peptides per protein"
      outcome: "false claim"
      reason: "The stated direct workflow is blocked on the documented protein output with decoys, and count_psm counts matches rather than peptides. See 6."
    - label: "filter by detection count across all samples"
      outcome: "confirmed"
      reason: "Overall missing counts and ratios express equivalent detection cutoffs for a fixed sample set. See 7."
    - label: "filter by detection count per group"
      outcome: "confirmed"
      reason: "Group-specific missing ratios are written to filterable feature metadata and express within-group detection cutoffs. See 8."
  not_run:
    - "Live msmu behavior and test results were not checked because the review is source-only. No tool code, tests, examples, or builds were run by the adversary."
    - "Generated API pages were not built. The checked-in guides and docstrings supplied the API evidence."
    - "The Codex harness version and exact model ID were unavailable in the supplied metadata."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: msmu
> Part: filtering
> Components, each to be cloned at the given version:
> - msmu: https://github.com/bertis-informatics/msmu at v0.4.5
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: msmu at `fafd424cfe6f96e45f34524878d6983b5c4d4d82` (tag `v0.4.5`).
- Session read: The pi log records the following file reads, shell calls, and report edits in order. Paths retain the session's redactions. The report groups its numbered reads and calls them verbatim, although the session includes a directory prefix and several calls pipe numbered output through `sed`. Broader inspection used direct read calls as well. The Python call only attempted to parse the report and failed because PyYAML was unavailable. The final repository status returned no changes.
  - Read `<repository>/skills/qpda-review/SKILL.md`.
  - Shell `ls -la <repository>/skills/qpda-review/references/`.
  - Read `<repository>/skills/qpda-review/references/partlist.md`.
  - Read `<repository>/skills/qpda-review/references/report-template.md`.
  - Shell `ls -la <repository>/skills/qpda-review/references/standards/`.
  - Read `<repository>/skills/qpda-review/references/standards/general.md`.
  - Shell `cd <run-dir> && git clone --depth 1 --branch v0.4.5 https://github.com/bertis-informatics/msmu src/msmu 2>&1`.
  - Shell `cd <run-dir> && git -C src/msmu rev-parse HEAD && git -C src/msmu log -1 --format='%H %ci %s'`.
  - Shell `cd <run-dir> && ls -la src/msmu`.
  - Read `<run-dir>/src/msmu/README.md`.
  - Shell `cd <run-dir> && find src/msmu/msmu -type f | sort`.
  - Read `<run-dir>/src/msmu/msmu/_preprocessing/_filter.py`.
  - Read `<run-dir>/src/msmu/msmu/_preprocessing/__init__.py`.
  - Shell `cd <run-dir> && find src/msmu/docs -type f | sort`.
  - Read `<run-dir>/src/msmu/docs/how-it-works/filter.md`.
  - Shell `cd <run-dir> && find src/msmu/tests -type f | sort`.
  - Read `<run-dir>/src/msmu/tests/test_preprocessing_filter.py`.
  - Read `<run-dir>/src/msmu/msmu/_preprocessing/_missingness.py`.
  - Shell `cd <run-dir> && ls -la src/msmu/docs/reference/pp/ 2>/dev/null; echo "---"; find src/msmu/docs/reference -type f 2>/dev/null | head -50`.
  - Shell `cd <run-dir> && grep -n "pp\|import\|from" src/msmu/msmu/msmu.py | head -60`.
  - Shell `cd <run-dir> && wc -l src/msmu/msmu/msmu.py && head -80 src/msmu/msmu/msmu.py`.
  - Read `<run-dir>/src/msmu/msmu/__init__.py`.
  - Shell `cd <run-dir> && grep -rn "n_peptide\|num_pep\|n_protein\|peptide_count\|n_precursor\|n_preseq\|number of peptide\|peptides per" src/msmu/msmu/ | head -40`.
  - Shell `cd <run-dir> && grep -rn "n_peptide\|num_pep\|n_protein\|n_obs\|n_var\|n_peptides\|num_peptides\|n_precursors" src/msmu/msmu/_preprocessing/_summarisation.py | head -40`.
  - Read `<run-dir>/src/msmu/msmu/_preprocessing/_infer_protein.py`.
  - Shell `cd <run-dir> && grep -n "n_peptide\|n_peptides\|n_features\|n_protein\|num_pep\|count\|peptide_count\|n_unique\|n_obs\|n_var" src/msmu/msmu/_preprocessing/_summarisation.py | head -40`.
  - Read `<run-dir>/src/msmu/msmu/_preprocessing/_summarisation.py` (offset 540, limit 130).
  - Read `<run-dir>/src/msmu/docs/how-it-works/summarization.md`.
  - Shell `cd <run-dir> && grep -rn "count_stripped_peptide\|count_psm\|count_peptide\|peptide count\|peptides per protein\|n_peptides\|min peptide" src/msmu/docs/ | head -40`.
  - Shell `cd <run-dir> && grep -rn "add_filter\|apply_filter\|calculate_missingness\|missing_ratio\|q_value" src/msmu/docs/tutorials/*.ipynb | head -50`.
  - Shell `cd <run-dir> && grep -rn "missing_ratio\|calculate_missingness\|n_missing" src/msmu/docs/tutorials/*.ipynb | head -30`.
  - Shell `cd <run-dir> && grep -rn "doi\|http\|reference\|Storey\|Benjamini\|target-decoy\|Target-decoy\|FDR" src/msmu/docs/how-it-works/filter.md src/msmu/docs/how-it-works/summarization.md | head -40`.
  - Shell `cd <run-dir> && grep -rni "independent filter\|consequence\|detection in at least\|group-aware\|within-group\|per-group\|group filter\|bias" src/msmu/docs/ | head -30`.
  - Shell `cd <run-dir> && grep -rni "independent filter\|consequence\|detection in at least\|group-aware\|within-group\|per-group\|bias\|accounts for" src/msmu/docs/*.md src/msmu/docs/how-it-works/*.md 2>/dev/null | head -30`.
  - Read `<run-dir>/src/msmu/msmu/_core/_provenance.py`.
  - Shell `cd <run-dir> && grep -rni "empty\|all.nan\|all_nan\|all missing\|zero\|no obs\|no observation\|0 sample\|empty input\|n_obs == 0\|all.*nan\|shape == (0" src/msmu/tests/test_preprocessing_filter.py src/msmu/tests/test_preprocessing_missingness.py | head -40`.
  - Read `<run-dir>/src/msmu/tests/test_preprocessing_missingness.py`.
  - Shell `cd <run-dir> && grep -rni "empty\|0, 0\|zero\|n_obs == 0\|no feature\|no obs\|shape == (0\|all.*na\|all_missing\|all.nan\|empty input\|0 feature" src/msmu/tests/test_preprocessing_filter.py | head -30`.
  - Shell `cd <run-dir> && grep -n "filter_mdata\|def filter_mdata\|@pytest.fixture" src/msmu/tests/conftest.py | head -30`.
  - Read `<run-dir>/src/msmu/tests/conftest.py` (offset 107, limit 60).
  - Shell `cd <run-dir> && grep -rln "apply_filter\|add_filter" src/msmu/tests/ | sort`.
  - Shell `cd <run-dir> && grep -n "apply_filter\|add_filter\|empty\|zero\|all.*na\|all_missing\|n_obs" src/msmu/tests/test_replay.py | head -40`.
  - Read `<run-dir>/src/msmu/tests/test_replay.py` (offset 465, limit 60).
  - Shell `cd <run-dir> && grep -rni "empty\|np.empty\|0, 0\|shape (0\|shape==(0\|no observations\|no features\|all.*nan\|all_na" src/msmu/tests/test_preprocessing_filter.py src/msmu/tests/test_preprocessing_missingness.py src/msmu/tests/test_replay.py | head -40`.
  - Shell `cd <run-dir> && nl -ba src/msmu/msmu/_preprocessing/_filter.py | sed -n '1,80p'`.
  - Shell `cd <run-dir> && nl -ba src/msmu/msmu/_preprocessing/_filter.py | sed -n '80,200p'`.
  - Shell `cd <run-dir> && nl -ba src/msmu/msmu/_preprocessing/_filter.py | sed -n '200,280p'`.
  - Shell `cd <run-dir> && nl -ba src/msmu/msmu/_preprocessing/_filter.py | sed -n '280,340p'`.
  - Shell `cd <run-dir> && nl -ba src/msmu/msmu/_preprocessing/_missingness.py | sed -n '1,120p'`.
  - Shell `cd <run-dir> && nl -ba src/msmu/msmu/_preprocessing/_summarisation.py | sed -n '600,650p'`.
  - Shell `cd <run-dir> && nl -ba src/msmu/docs/how-it-works/filter.md`.
  - Shell `cd <run-dir> && grep -n "def test_" src/msmu/tests/test_preprocessing_filter.py`.
  - Shell `cd <run-dir> && grep -n "def test_" src/msmu/tests/test_preprocessing_missingness.py`.
  - Shell `cd <run-dir> && grep -rn "count_psm\|count_stripped_peptide\|count_peptide" src/msmu/docs/how-it-works/*.md src/msmu/docs/*.md 2>/dev/null | head -20`.
  - Shell `cd <run-dir> && grep -rn "count_psm\|count_stripped\|count_peptide\|\.var\|var column\|count" src/msmu/docs/how-it-works/summarization.md | head -20`.
  - Shell `env | grep -i "PI_\|MODEL\|HARNESS" | head -20`.
  - Shell `cd <run-dir> && pi --version 2>/dev/null || echo "pi version not available"`.
  - Shell `date +%Y-%m-%d`.
  - Shell `cd <run-dir> && sed -n '855,862p' src/msmu/docs/tutorials/dda-lfq.ipynb`.
  - Shell `cd <run-dir> && nl -ba src/msmu/tests/test_preprocessing_filter.py | sed -n '314,336p'`.
  - Shell `cd <run-dir> && nl -ba src/msmu/tests/test_preprocessing_missingness.py | sed -n '76,125p'`.
  - Write `<run-dir>/report.md`.
  - Shell `cd <run-dir> && python3 -c "import yaml,sys; d=yaml.safe_load(open('report.md').read().split('---')[1]); print('YAML OK'); print(d['qpda']['part'], d['qpda']['tool']); print('verdicts:', len(d['qpda']['verdicts'])); print('features:', len(d['qpda']['features'])); print('new_features:', d['qpda']['new_features']); print('defects:', d['qpda']['defects'])"`.
  - Shell `cd <run-dir> && grep -n "https://github.com/bertis-informatics/msmu/blob/" report.md | grep -v "fafd424cfe6f96e45f34524878d6983b5c4d4d82" | head`.
  - Shell `cd <run-dir> && grep -n "label:" report.md`.
  - Shell `cd <run-dir> && grep -n "verdict:" report.md`.
  - Shell `cd <run-dir> && grep -n "FLT-STD-DOC\|FLT-UNB-LABELS\|FLT-PRV-RECORD\|FLT-STD-TEST" report.md`.
  - Edit `<run-dir>/report.md`.
  - Read `<run-dir>/report.md`.
  - Shell `cd <run-dir> && wc -l src/msmu/msmu/_core/_provenance.py`.
  - Shell `cd <run-dir> && ls -la report.md && grep -c "blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82" report.md`.
  - Shell `cd <run-dir> && git -C src/msmu status --porcelain`.
- Prompt check: passed, quoted from `input/prompt_check.txt`: “passed: the session's first user message equals the rendered prompt”

# Headline

Four verdicts confirmed and zero disputed. Three feature claims confirmed and one is a false claim as stated. The session records no msmu installation or execution, and the inspected repository evidence contained no instructions addressed to reviewers or AI agents.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| FLT-STD-DOC | ✓ | confirmed | The guide documents the comparison rules and the summarization guide defines identification q-values. See 1. |
| FLT-UNB-LABELS | ✗ | confirmed | Group-specific missingness can drive selection, and the downstream test documentation does not account for prior selection. See 2. |
| FLT-PRV-RECORD | ✗ | confirmed | The filtered result and its log retain the rule but do not archive the discarded data. See 3. |
| FLT-STD-TEST | ✓ | confirmed | Tests assert known masks and retained features, all-missing feature removal, and zero-sample rejection in the missingness workflow. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| filter by q-value or score | confirmed | The guide demonstrates both threshold types and the public filter applies their masks. See 5. |
| filter by number of peptides per protein | false claim | The stated direct workflow is blocked on the documented protein output with decoys, and count_psm counts matches rather than peptides. See 6. |
| filter by detection count across all samples | confirmed | Overall missing counts and ratios express equivalent detection cutoffs for a fixed sample set. See 7. |
| filter by detection count per group | confirmed | Group-specific missing ratios are written to filterable feature metadata and express within-group detection cutoffs. See 8. |

# Details

## 1. FLT-STD-DOC: Documented rules

The filtering guide documents the source tables, comparison operators, naming, missing-value behavior, and application of masks. The summarization guide defines identification q-values, and the missingness docstring defines the overall and group-specific ratios. The comparison filter thresholds existing fields, so the criterion's published-method clause does not require a separate reference for thresholding. The summarization guide supplies published primary references for its own methods.

- [Filtering guide](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L1-L98)
- [Decoys and contaminants](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L118-L134)
- [Identification q-values](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L53-L73)
- [Missingness definitions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_missingness.py#L41-L62)
- [Summarization references](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L253-L265)

## 2. FLT-UNB-LABELS: Selection by experimental group

The documented group column produces one missingness ratio per level for filtering. The guide's example sets `group_obs` but thresholds the overall ratio. Its prose and the docstring support thresholding an individual group. The guide also demonstrates a sample-level condition filter. Differential-expression documentation describes group-wise eligibility, label permutation, and multiple-testing correction on the supplied data. It gives no treatment of prior group-based feature selection, and the test entry point passes the prepared data to the selected engine without carrying the earlier filter into the test.

- [Group-derived filter columns](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L100-L116)
- [Sample condition filter](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L61-L69)
- [Writing group ratios](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_missingness.py#L83-L107)
- [DE eligibility and correction](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L26-L72)
- [DE test dispatch](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L411-L445)

## 3. FLT-PRV-RECORD: Recoverability after filtering

The named condition and masks are recorded before application. Application copies the subset and trims the decoy table and decoy mask when used. The parameter serializer represents a MuData argument by a reference without its values. Replay can reconstruct a supported file-backed workflow from its source inputs, and a caller can retain the pre-filter object. Neither mechanism records each removed row and its removal rule in the filtered result.

- [Stored masks and conditions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L101-L145)
- [Subsetting](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L294-L316)
- [Parameter serialization](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L310-L353)
- [File-backed replay](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L262-L283)

## 4. FLT-STD-TEST: Known answers and edge cases

The tests assert exact operator masks, retained feature and decoy IDs, and rejection of missing source values. The missingness fixture contains a feature missing in every sample, and the end-to-end assertion checks that it is dropped. The zero-sample test asserts an error from calculate_missingness, the first step in the documented workflow. The cited zero-sample case specifically exercises that entry point.

- [Mask and retained IDs](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_filter.py#L13-L41)
- [Missing values](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_filter.py#L314-L334)
- [All-missing fixture](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_missingness.py#L16-L30)
- [Known missingness and filter results](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_missingness.py#L53-L81)
- [Zero observations](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_missingness.py#L119-L124)

## 5. filter by q-value or score: Thresholding existing confidence fields

The guide shows a score threshold in a keyed feature matrix and a PSM q-value threshold in feature metadata. The filter reads the selected column, builds and stores a mask, and the application step subsets the modality. A variable-metadata filter also requires the source column on decoys when present.

- [Score example](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L24-L32)
- [Q-value example](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L50-L59)
- [Application example](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L72-L98)
- [Column selection and mask](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L67-L145)
- [Applying the mask](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L294-L316)

## 6. filter by number of peptides per protein: Protein-count workflow requires an extra step

The report's documentation link describes generic sources and operators. The supplementary tutorial shows both counts in protein .var and a decoy table in .uns. The aggregator writes distinct stripped-peptide counts to target metadata and sums count_psm as peptide-spectrum matches. Its decoy aggregation produces PEP, and q-value estimation can add q_value. The public protein rollup attaches that decoy table, so the report's direct add_filter call rejects either count column on that output. Filtering by count_stripped_peptide is possible on protein data without decoys, or after supplying the required decoy column under the guide's documented rule. This finding concerns the workflow as claimed.

- [Cited generic documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L12-L22)
- [Tutorial protein output](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/dda-lfq.ipynb#L857-L860)
- [Target counts and decoy fields](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L602-L626)
- [Protein modality construction](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L281-L332)
- [Required decoy column](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L86-L98)
- [Documented annotation step](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L137-L146)

## 7. filter by detection count across all samples: Overall detection threshold

The implementation subtracts observed counts from the sample total, writes the count and ratio into .var, and adds matching decoy columns when present. The guide runs the complete ratio-threshold workflow. A maximum number missing corresponds to a minimum number observed at fixed sample count.

- [Count calculation and annotation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_missingness.py#L74-L115)
- [Documented filtering workflow](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L100-L116)

## 8. filter by detection count per group: Within-group detection threshold

The cited code computes a missing fraction for each observed group and the following lines write those columns to .var. A threshold on that column implements a within-group detection threshold using the generic feature filter. The guide names the per-group columns, while its runnable example uses the pooled column. The source docstring explicitly describes filtering within one group.

- [Group ratios and annotation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_missingness.py#L83-L107)
- [Within-group filtering in the docstring](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_missingness.py#L41-L47)
- [Missingness guide](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L100-L116)
- [Generic feature filtering](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L67-L119)

# Not run

- Live msmu behavior and test results were not checked because the review is source-only. No tool code, tests, examples, or builds were run by the adversary.
- Generated API pages were not built. The checked-in guides and docstrings supplied the API evidence.
- The Codex harness version and exact model ID were unavailable in the supplied metadata.
