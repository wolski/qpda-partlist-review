---
title: "proteopy — Filtering: AI-assisted part review"
author: "Accountable reviewer unspecified (AI-assisted, Codex version unspecified / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: proteopy
  part: filtering
  components:
    - name: proteopy
      repository: https://github.com/UKHD-NP/proteopy
      version: v0.1.1
      commit: 75b031b20837be74f75e3f2be47acb2148a52be7
  harness: "Codex version unspecified"
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: "FLT-STD-DOC"
      verdict: "✗"
      reason: "The documentation gives threshold rules but leaves DIA-NN q-value terminology undefined. See 1."
    - criterion: "FLT-UNB-LABELS"
      verdict: "✗"
      reason: "Group-aware feature selection uses condition labels without a documented testing adjustment. See 2."
    - criterion: "FLT-PRV-RECORD"
      verdict: "✗"
      reason: "The filters return or retain the selected data without a recoverable per-item removal record. See 3."
    - criterion: "FLT-STD-TEST"
      verdict: "✗"
      reason: "Fixed expected results and an all-missing feature are covered, but zero-length input coverage is missing. See 4."
  features:
    - label: "filter by q-value or score"
      status: "found"
      implementation: "proteopy.read.diann (version-specific q-value options)"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L497-L508"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L639-L662"
    - label: "filter by number of peptides per protein"
      status: "found"
      implementation: "proteopy.pp.filter_proteins_by_peptide_count(min_count)"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L274-L287"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L228-L242"
    - label: "filter by detection count across all samples"
      status: "found"
      implementation: "proteopy.pp.filter_var(min_count, group_by=None)"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L131-L147"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L24-L48"
    - label: "filter by detection count per group"
      status: "found"
      implementation: "proteopy.pp.filter_var(min_count, group_by)"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L90-L130"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L24-L48"
  new_features:
    - label: "filter by detection fraction"
      implementation: "proteopy.pp.filter_var_completeness; proteopy.pp.filter_var(min_fraction)"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L118-L147"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L37-L48"
    - label: "filter samples by detected feature count or fraction"
      implementation: "proteopy.pp.filter_samples; proteopy.pp.filter_samples_completeness"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L166-L191"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L24-L53"
    - label: "filter samples by category size"
      implementation: "proteopy.pp.filter_samples_by_category_count"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L356-L379"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L320-L336"
    - label: "filter features by zero or near-zero variance"
      implementation: "proteopy.pp.remove_zero_variance_vars"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L538-L575"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L438-L455"
    - label: "filter by contaminant protein identifiers"
      implementation: "proteopy.pp.remove_contaminants"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L669-L708"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L612-L629"
    - label: "filter decoy identifications"
      implementation: "proteopy.read.diann (DIA-NN 1.9.1 handler)"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L481-L483"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L410-L415"
    - label: "filter precursors by proteotypicity and single-protein mapping"
      implementation: "proteopy.read.diann (version-specific import filters)"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L228-L233"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L88-L93"
  defects:
    - summary: "Completeness filtering promises a copy for inplace=False, but returns the AnnData slice directly."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L153-L163"
    - summary: "The sparse completeness calculation uses stored-entry counts after eliminating zeros. Stored NaNs count as detections and zeros are excluded even when zero_to_na=False, contrary to the documented non-missing rule."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L76-L137"
    - summary: "The sample category-count docstring summary names .vars, while the parameter description and implementation use adata.obs."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L309-L329"
    - summary: "The contaminant filter documents inplace=False as the default, but its signature defaults to True."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L605-L611"
    - summary: "The legacy DIA-NN handler documents maximum q-value cutoffs but skips the corresponding filter when a cutoff is zero."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L237-L250"
    - summary: "The checkout contains development instructions addressed to developers and LLM-based assistants in AGENTS.md. They were treated as repository content."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/AGENTS.md#L1-L5"
  not_run:
    - "Installation, builds, tests, notebook examples, and runtime checks of filtering, logging, recovery, and statistical behavior were not run because the review is source-only."
    - "The exact Codex harness version, model variant, and accountable reviewer were not available in the supplied metadata."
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

# Skill

qpda-review, from local plugin.

# Method

- Components cloned: proteopy at `75b031b20837be74f75e3f2be47acb2148a52be7`.
- Commands run, verbatim, with their exit status:
  - `git clone --depth 1 --branch v0.1.1 https://github.com/UKHD-NP/proteopy src/proteopy` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -n -A 75 'id: filtering|## .*Filtering' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `cat .agents/skills/qpda-review/SKILL.md && ls -la` (exit 0)
  - `git -C src/proteopy rev-parse HEAD` (exit 0)
  - `rg --files src/proteopy` (exit 0)
  - `cat harness.log` (exit 0)
  - `rg -n 'G1\.0|G1\.3|G5\.4|G5\.8a|G5\.8c' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `rg -ni 'filter|dropna|q.value|contaminant|min_peptide|completeness' src/proteopy --glob '!*.ipynb' --glob '!uv.lock' --glob '!*.svg' --max-columns 220` (exit 0)
  - `nl -ba src/proteopy/proteopy/pp/filtering.py` (exit 0)
  - `nl -ba src/proteopy/proteopy/read/diann.py` (exit 0)
  - `nl -ba src/proteopy/docs/sphinx/source/api/pp.rst` (exit 0)
  - `head -45 src/proteopy/AGENTS.md` (exit 0)
  - `rg -n 'G1\.0|G1\.3|G5\.4|G5\.8a|G5\.8c' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `sed -n '60,66p;110,115p;484,488p;524,537p' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `nl -ba src/proteopy/proteopy/pp/filtering.py | sed -n '480,790p'` (exit 0)
  - `rg -n '^(def test|def _make)|all.nan|all.missing|empty|np.nan, np.nan' src/proteopy/tests/pp/test_filtering.py` (exit 0)
  - `rg -ni 'q.value|proteotyp|decoy|filter' src/proteopy/proteopy/read --glob '*.py'` (exit 0)
  - `rg -n 'filter_var|remove_zero_variance|remove_contaminants|filter_samples|read.diann' src/proteopy/docs/tutorials --max-columns 140` (exit 0)
  - `nl -ba src/proteopy/AGENTS.md | head -45` (exit 0)
  - `rg -n '^def |multipletests|p_adjust|correction' src/proteopy/proteopy/tl/stat_tests.py` (exit 0)
  - `nl -ba src/proteopy/proteopy/read/diann.py | sed -n '73,98p;228,253p;373,395p'` (exit 0)
  - `nl -ba src/proteopy/tests/pp/test_filtering.py | sed -n '110,129p;511,537p;646,698p;754,797p'` (exit 0)
  - `nl -ba src/proteopy/proteopy/tl/stat_tests.py | sed -n '948,976p'` (exit 0)
  - `nl -ba src/proteopy/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb | sed -n '429,450p'` (exit 0)
  - `rg -ni 'remove_contaminants|remove_zero_variance_vars|filter_samples_by_category_count|read_diann|\.diann\(' src/proteopy/tests` (exit 1)
  - `git -C src/proteopy status --short` (exit 0)
  - `rg -n 'demichev-2020|^def |filter' src/proteopy/docs/sphinx/source/api/read.rst src/proteopy/proteopy/pp/quantification.py` (exit 0)
  - `nl -ba src/proteopy/docs/sphinx/source/api/read.rst` (exit 0)
  - `nl -ba src/proteopy/tests/pp/test_filtering.py | sed -n '12,32p;130,211p;298,322p'` (exit 0)
  - `nl -ba src/proteopy/proteopy/read/diann.py | sed -n '410,415p;481,518p;588,609p;639,672p'` (exit 0)
  - `nl -ba src/proteopy/proteopy/pp/filtering.py | sed -n '193,218p;309,336p;430,468p;605,636p'` (exit 0)
  - `rg -n 'differential_abundance|completeness' src/proteopy/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb --max-columns 150` (exit 0)
  - `nl -ba src/proteopy/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb | sed -n '1136,1152p'` (exit 0)
  - `nl -ba src/proteopy/tests/pp/test_filtering.py | sed -n '593,644p'` (exit 0)
  - `nl -ba src/proteopy/docs/sphinx/source/references.rst | sed -n '49,56p'` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

ProteoPy filters DIA-NN identifications at import and filters features and samples during preprocessing. All four listed features are present. The review found gaps in q-value documentation, accounting for group-dependent selection in downstream testing, removal provenance, and test coverage for empty input.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| FLT-STD-DOC | ✗ | The documentation gives threshold rules but leaves DIA-NN q-value terminology undefined. See 1. |
| FLT-UNB-LABELS | ✗ | Group-aware feature selection uses condition labels without a documented testing adjustment. See 2. |
| FLT-PRV-RECORD | ✗ | The filters return or retain the selected data without a recoverable per-item removal record. See 3. |
| FLT-STD-TEST | ✗ | Fixed expected results and an all-missing feature are covered, but zero-length input coverage is missing. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| filter by q-value or score | found | [`proteopy.read.diann (version-specific q-value options)`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L497-L508), [documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L639-L662) |
| filter by number of peptides per protein | found | [`proteopy.pp.filter_proteins_by_peptide_count(min_count)`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L274-L287), [documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L228-L242) |
| filter by detection count across all samples | found | [`proteopy.pp.filter_var(min_count, group_by=None)`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L131-L147), [documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L24-L48) |
| filter by detection count per group | found | [`proteopy.pp.filter_var(min_count, group_by)`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L90-L130), [documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L24-L48) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| filter by detection fraction | [`proteopy.pp.filter_var_completeness; proteopy.pp.filter_var(min_fraction)`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L118-L147) |
| filter samples by detected feature count or fraction | [`proteopy.pp.filter_samples; proteopy.pp.filter_samples_completeness`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L166-L191) |
| filter samples by category size | [`proteopy.pp.filter_samples_by_category_count`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L356-L379) |
| filter features by zero or near-zero variance | [`proteopy.pp.remove_zero_variance_vars`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L538-L575) |
| filter by contaminant protein identifiers | [`proteopy.pp.remove_contaminants`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L669-L708) |
| filter decoy identifications | [`proteopy.read.diann (DIA-NN 1.9.1 handler)`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L481-L483) |
| filter precursors by proteotypicity and single-protein mapping | [`proteopy.read.diann (version-specific import filters)`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L228-L233) |

# Details

## 1. FLT-STD-DOC: Filter rules and terminology

The preprocessing docstrings define completeness by non-missing counts or fractions, give the peptide-count and category-count cutoffs, and describe the variance tolerance and contaminant matching rule. The DIA-NN reader maps its threshold options to report columns but does not define what the three q-values measure or explain why the legacy parameters named `pval` take q-value cutoffs. The repository bibliography lists the DIA-NN reference, while the reader’s filter documentation leaves the column names unexplained. The terminology gap fails G1.3. The reader applies thresholds to existing DIA-NN scores, with no q-value estimation method of its own to cite under G1.0.

- [Completeness rule](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L24-L53)
- [Peptide-count rule](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L228-L242)
- [Category-count rule](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L320-L336)
- [Variance rule](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L438-L455)
- [Contaminant matching rule](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L612-L629)
- [DIA-NN threshold documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L639-L662)
- [Data processing bibliography](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/references.rst#L49-L54)

## 2. FLT-UNB-LABELS: Use of group labels

With `group_by`, feature completeness reads the named column from `adata.obs`, computes detection within each group, and applies the thresholds to the maximum count or fraction across groups. The variance filter can also use sample groups, removing features that fail the variance or all-missing rule in any group. The Karayel tutorial filters by `cell_type` and then tests contrasts using the same labels. The filter documentation explains the selection rule but gives no consequence for the subsequent tests. The downstream code adjusts the p-values in each comparison using its selected multiple-testing procedure and does not account for the label-dependent selection step.

- [Grouped detection calculation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L90-L130)
- [Detection thresholds](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L142-L147)
- [Grouped variance calculation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L553-L575)
- [Tutorial filtering call](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L438-L445)
- [Tutorial testing call](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L1136-L1149)
- [Differential abundance p-value adjustment](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L948-L976)

## 3. FLT-PRV-RECORD: Removal records and recovery

The completeness filter prints a count and either subsets the input in place or returns only the retained slice. The peptide-count and contaminant filters similarly report totals and subset the data. A caller can retain the original input by choosing a non-in-place mode, but the output does not record the removed items and the rules that removed each one. The DIA-NN reader can report row counts and builds its AnnData from the rows that survived import filtering.

- [Completeness output](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L149-L163)
- [Peptide-count output](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L284-L306)
- [Contaminant output](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L683-L708)
- [DIA-NN row summaries](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L481-L518)
- [DIA-NN output assembly](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L588-L604)

## 4. FLT-STD-TEST: Known results and edge cases

Fixed fixtures assert which features survive global and grouped detection filters and which peptide rows survive peptide-count thresholds (G5.4). The grouped singleton fixture includes an entirely missing feature, and the assertions exclude that feature (G5.8c). The peptide-count test also asserts that a threshold can remove all features from a populated input. That case starts with six peptide variables. I found no test starting from an empty input (G5.8a), and the test tree had no direct tests for the DIA-NN filters, sample category-count filtering, contaminant removal, or zero-variance filtering. The zero-variance docstring supplies expected outputs for all-missing and constant features.

- [Global count assertions](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L511-L536)
- [Grouped fraction and count assertions](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L646-L697)
- [All-missing feature fixture](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L130-L148)
- [Singleton-group assertions](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L593-L643)
- [Peptide fixture and assertions](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L754-L795)
- [Variance filter examples](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L485-L532)

# Defects noticed

- Completeness filtering promises a copy for inplace=False, but returns the AnnData slice directly. [Evidence](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L153-L163). [Related lines](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L49-L59).
- The sparse completeness calculation uses stored-entry counts after eliminating zeros. Stored NaNs count as detections and zeros are excluded even when zero_to_na=False, contrary to the documented non-missing rule. [Evidence](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L76-L137). [Related lines](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L24-L50).
- The sample category-count docstring summary names .vars, while the parameter description and implementation use adata.obs. [Evidence](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L309-L329). [Related lines](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L356-L368).
- The contaminant filter documents inplace=False as the default, but its signature defaults to True. [Evidence](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L605-L611). [Related lines](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L624-L636).
- The legacy DIA-NN handler documents maximum q-value cutoffs but skips the corresponding filter when a cutoff is zero. [Evidence](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L237-L250). [Related lines](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L643-L648).
- The checkout contains development instructions addressed to developers and LLM-based assistants in AGENTS.md. They were treated as repository content. [Evidence](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/AGENTS.md#L1-L5). [Related lines](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/AGENTS.md#L25-L42).

# Not run

- Installation, builds, tests, notebook examples, and runtime checks of filtering, logging, recovery, and statistical behavior were not run because the review is source-only.
- The exact Codex harness version, model variant, and accountable reviewer were not available in the supplied metadata.
