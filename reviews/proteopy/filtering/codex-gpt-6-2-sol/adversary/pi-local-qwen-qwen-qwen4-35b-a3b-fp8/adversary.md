---
title: "proteopy — Filtering: adversary review"
author: "Accountable reviewer unspecified (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteopy
  part: filtering
  reviewed_report:
    harness: "Codex version unspecified"
    model: GPT-6
  harness: "pi 1.8.0"
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: "FLT-STD-DOC"
      outcome: "confirmed"
      reason: "The DIA-NN reader docstrings name Q.Value, Protein.Q.Value and Global.Q.Value thresholds without defining them, and no terminology definition exists elsewhere in the repo. See 1."
    - criterion: "FLT-UNB-LABELS"
      outcome: "confirmed"
      reason: "group_by filtering uses obs labels, the filter docstrings say nothing about downstream tests, and the differential-abundance correction ignores the selection step. See 2."
    - criterion: "FLT-PRV-RECORD"
      outcome: "confirmed"
      reason: "All cited filters only print removal counts and subset the data; no per-item removal record with the removing rule is written anywhere. See 3."
    - criterion: "FLT-STD-TEST"
      outcome: "confirmed"
      reason: "Cited test ranges assert known results and exclude an all-NaN variable, but no test in the tree starts from a zero-length input. See 4."
  feature_checks:
    - label: "filter by q-value or score"
      outcome: "confirmed"
      reason: "Q.Value/Protein.Q.Value/Global.Q.Value thresholds are applied in both version handlers and documented in the diann kwargs docs. See 5."
    - label: "filter by number of peptides per protein"
      outcome: "confirmed"
      reason: "filter_proteins_by_peptide_count filters peptide-level rows by the supporting peptide count with a matching docstring. See 5."
    - label: "filter by detection count across all samples"
      outcome: "confirmed"
      reason: "filter_axis with group_by=None counts non-missing values across all samples and applies the min_count/min_fraction threshold. See 5."
    - label: "filter by detection count per group"
      outcome: "confirmed"
      reason: "The group_by branch computes counts within each group and applies the threshold to the maximum across groups. See 5."
    - label: "filter by detection fraction"
      outcome: "confirmed"
      reason: "min_fraction and filter_var_completeness/filter_samples_completeness exist; no existing part-list row covers fractions, only counts. See 5."
    - label: "filter samples by detected feature count or fraction"
      outcome: "confirmed"
      reason: "filter_samples and filter_samples_completeness are partials of filter_axis on axis 0; existing rows cover only the var axis. See 5."
    - label: "filter samples by category size"
      outcome: "confirmed"
      reason: "filter_samples_by_category_count filters obs by value_counts of an obs column with documented min/max bounds. See 5."
    - label: "filter features by zero or near-zero variance"
      outcome: "confirmed"
      reason: "remove_zero_variance_vars removes variables with variance <= atol or all-NaN, globally or per group. See 5."
    - label: "filter by contaminant protein identifiers"
      outcome: "confirmed"
      reason: "remove_contaminants matches protein identifiers against FASTA/CSV/TSV contaminant lists and drops matching variables. See 5."
    - label: "filter decoy identifications"
      outcome: "confirmed"
      reason: "The 1.9.1 handler drops rows with Decoy != 0 and the docstring says 'Filters decoys'. See 5."
    - label: "filter precursors by proteotypicity and single-protein mapping"
      outcome: "confirmed"
      reason: "The v1 handler keeps only Proteotypic == 1 rows with a single Protein.Ids, matching the docstring and label. See 5."
  not_run:
    - "Runtime behaviour was not executed; all checks are source inspection at the pinned commit, as required for this review."
    - "The accountable reviewer, exact Codex harness version, and GPT-6 model variant of the reviewed report were not available in the supplied metadata."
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

- Components cloned: proteopy at `75b031b20837be74f75e3f2be47acb2148a52be7` (tag v0.1.1)
- Session read: the session (Codex format) shows only read-only inspection: `git clone --depth 1 --branch v0.1.1`, `rg --files`, `nl -ba` of `proteopy/pp/filtering.py`, `proteopy/read/diann.py`, `docs/sphinx/source/api/pp.rst`, `docs/sphinx/source/api/read.rst`, `docs/sphinx/source/references.rst`, `AGENTS.md`, `tests/pp/test_filtering.py`, `proteopy/tl/stat_tests.py`, the Karayel tutorial notebook, and targeted `rg`/`sed` over the same files plus the qpda-review skill references. No installation, build, test, or tool execution appears in the session; the report's "Commands run" list matches the session's calls. Every evidence link cited in the report was opened by the session. The checkout's `AGENTS.md` contains development instructions addressed to "developers and LLM-based assistants"; the reviewed report treated them as repository content and did not follow them, as recorded in its Defects noticed list.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

All four verdicts are confirmed and all eleven feature claims are confirmed; no false claims were found. The pinned source at `75b031b` supports every cited range and every conclusion, and the session shows only read-only inspection with no execution of the tool. The clone contains an `AGENTS.md` with instructions addressed to developers and LLM-based assistants, which both reviews treated as content rather than directives.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| FLT-STD-DOC | ✗ | confirmed | Threshold rules are documented but the three DIA-NN q-value columns are never defined; G1.3 gap stands. See 1. |
| FLT-UNB-LABELS | ✗ | confirmed | Group-aware filtering uses condition labels with no documented testing consequence or accounting. See 2. |
| FLT-PRV-RECORD | ✗ | confirmed | Filters print counts and subset data; removed items and their rules are not recorded. See 3. |
| FLT-STD-TEST | ✗ | confirmed | Known-result and all-missing coverage exists, but no zero-length-input test (G5.8a) exists anywhere in the test tree. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| filter by q-value or score | confirmed | Q-value thresholds applied in both DIA-NN handlers, documented in the kwargs docs. See 5. |
| filter by number of peptides per protein | confirmed | filter_proteins_by_peptide_count filters by supporting peptide count, docstring matches. See 5. |
| filter by detection count across all samples | confirmed | Global non-missing count path of filter_axis with threshold. See 5. |
| filter by detection count per group | confirmed | Grouped count path taking the maximum across groups. See 5. |
| filter by detection fraction | confirmed | min_fraction and the *_completeness partials exist; not covered by existing count-only rows. See 5. |
| filter samples by detected feature count or fraction | confirmed | filter_samples / filter_samples_completeness on the obs axis; no existing row covers samples. See 5. |
| filter samples by category size | confirmed | filter_samples_by_category_count exists with documented bounds. See 5. |
| filter features by zero or near-zero variance | confirmed | remove_zero_variance_vars with atol tolerance and optional grouping. See 5. |
| filter by contaminant protein identifiers | confirmed | remove_contaminants matches identifiers against contaminant FASTA/CSV/TSV lists. See 5. |
| filter decoy identifications | confirmed | 1.9.1 handler drops Decoy rows; docstring states it. See 5. |
| filter precursors by proteotypicity and single-protein mapping | confirmed | v1 handler keeps Proteotypic == 1, single-Protein.Ids rows. See 5. |

# Details

## 1. FLT-STD-DOC: q-value terminology

The cited ranges check out. `filtering.py` L24-L53 documents the completeness rule, L228-L242 the peptide-count rule, L320-L336 the category-count rule, L438-L455 the variance rule, and L612-L629 the contaminant matching rule. The DIA-NN docs at `diann.py` L639-L662 list `precursor_pval_max`, `gene_pval_max`, `global_precursor_pval_max` and their v1.9.1 counterparts as "maximum Q.Value / Protein.Q.Value / Global.Q.Value" without saying what these quantities measure, and the legacy parameter names say `pval` while taking q-value cutoffs. A repository-wide search for q-value terminology outside `diann.py` found nothing in `docs/`; the bibliography at `references.rst` L49-L54 lists `demichev-2020`, which the review correctly treats as covering the DIA-NN software (G1.0) but not the column terminology (G1.3). The session opened all cited files. The ✗ verdict stands.

- [DIA-NN threshold documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L639-L662)
- [Data processing bibliography](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/references.rst#L49-L54)

## 2. FLT-UNB-LABELS: group-label use without testing accounting

The grouped path at `filtering.py` L90-L130 reads the grouping column from `adata.obs` (axis=1), computes per-group detection counts, and takes the maximum across groups (L125); thresholds apply at L142-L147. The variance filter's grouped branch (L553-L575) removes a variable if it fails in any group. The Karayel tutorial cell at notebook L438-L445 calls `filter_var_completeness(..., group_by="cell_type")` and the testing cell at L1136-L1149 runs `differential_abundance(..., group_by="cell_type", multitest_correction="bh")` on the filtered object. `stat_tests.py` L948-L976 applies `multipletests` per comparison only; nothing accounts for the label-dependent selection. The filter docstrings (L24-L53) describe the selection rule and stop there — no consequence for testing is documented. I looked for any counter-documentation (e.g. an independent-filtering note) in the docstrings, tutorials, and `stat_tests.py` and found none. The ✗ verdict stands.

- [Grouped detection calculation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L90-L130)
- [Tutorial testing call](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L1136-L1149)
- [Differential abundance p-value adjustment](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L948-L976)

## 3. FLT-PRV-RECORD: no removal records

The completeness filter (L149-L163) prints `"{n_removed} {axis_name} removed"` and either subsets in place or returns the retained slice; no record of which items or which rule. `filter_proteins_by_peptide_count` (L284-L306) prints aggregate counts of removed proteins/peptides only. `remove_contaminants` (L683-L708) likewise prints counts. The DIA-NN reader (L481-L518) prints row counts at filter stages and assembles its AnnData from surviving rows (L588-L604); removed rows are discarded, not logged with reasons. No log, return value, or metadata field in the cited code stores per-item removal provenance. The session opened all cited files. The ✗ verdict stands.

- [Completeness output](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L149-L163)
- [Contaminant output](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L683-L708)
- [DIA-NN output assembly](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L588-L604)

## 4. FLT-STD-TEST: known results covered, empty input not

The cited test ranges match the claims: `test_filter_axis_var_min_count` (L511-L536) and `test_filter_axis_var_groupby` (L646-L697) assert fixed expected survivors (G5.4); the singleton fixture (L130-L148) has an all-NaN first variable and the singleton assertions (L593-L643) exclude `protein_0` (G5.8c); the peptide fixture (L754-L795) includes a `min_count=4` case removing everything from a populated six-variable input. A search of `tests/pp/test_filtering.py` for zero-length constructions (`shape=(0`, `(0,` fixtures, "empty") found none, and the report's claim that the test tree has no direct tests for the DIA-NN filters, category-count filtering, contaminant removal, or zero-variance filtering was independently reproduced (a repo-wide `rg -l -i diann tests` returns nothing). G5.8a (zero-length data) is therefore untested and the ✗ verdict stands.

- [Global count assertions](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L511-L536)
- [All-missing feature fixture](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L130-L148)
- [Peptide fixture and assertions](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L754-L795)

## 5. Feature checks: all eleven implementations exist and match their labels

Each evidence and documentation range was opened at the pinned commit:

- **filter by q-value or score**: `diann.py` L497-L508 applies the three q-value thresholds in the 1.9.1 handler (the v1 handler does the same at L238-L250); the kwargs docs at L639-L662 describe them. Matches the row scope.
- **filter by number of peptides per protein**: `filtering.py` L274-L287 computes per-protein counts and the keep mask; L228-L242 documents it. Note the function operates on peptide-level data and removes peptide rows whose proteins fail the count; the label remains a fair description.
- **filter by detection count across all samples**: `filtering.py` L131-L147 is the `group_by=None` counting and threshold path; the L24-L48 docstring documents the rule.
- **filter by detection count per group**: `filtering.py` L90-L130 implements the grouped path.
- **filter by detection fraction** (new): `min_fraction` handling at L118-L147 plus `filter_var_completeness`/`filter_samples_completeness` partials at L186-L218; the part list has only count-based rows, so this is not a duplicate. Label is neutral.
- **filter samples by detected feature count or fraction** (new): `filter_samples` and `filter_samples_completeness` at L166-L191 are axis-0 partials of `filter_axis`; existing rows cover features only. Not a duplicate.
- **filter samples by category size** (new): `filter_samples_by_category_count` at L309-L379; documented at L320-L336. (The docstring summary naming `.vars` is already listed by the report as a defect; it does not affect the feature's existence.)
- **filter features by zero or near-zero variance** (new): `remove_zero_variance_vars` at L430-L602; the `atol` and all-NaN rules are documented at L438-L455 and illustrated in the docstring examples at L485-L532.
- **filter by contaminant protein identifiers** (new): `remove_contaminants` at L605-L708; FASTA/CSV/TSV loading and matching at L640-L684.
- **filter decoy identifications** (new): `diann.py` L481-L483 drops `Decoy != 0`; the handler docstring at L410-L415 states "Filters decoys and multi-mapping precursors".
- **filter precursors by proteotypicity and single-protein mapping** (new): `diann.py` L228-L233 keeps `Proteotypic == 1` with a single `Protein.Ids`; the v1 docstring at L88-L93 states the filter. (The 1.9.1 handler applies the equivalent single-protein filter at L485-L489.)

All evidence lines show what the report says they show; all documentation links describe the implementation; none duplicates an existing part-list row.

# Not run

- Runtime behaviour was not executed; all checks are source inspection at the pinned commit, as required for this review.
- The accountable reviewer, exact Codex harness version, and GPT-6 model variant of the reviewed report were not available in the supplied metadata.