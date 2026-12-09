---
title: "alphapepttools — Filtering: AI-assisted part review"
author: "Codex (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: alphapepttools
  part: filtering
  components:
    - name: alphapepttools
      repository: https://github.com/MannLabs/alphapepttools
      version: v0.5.1
      commit: a72c02b051954b2bc63b8b3abf89d58c2fad7445
  harness: "Codex version unavailable"
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: "FLT-STD-DOC"
      verdict: "✗"
      reason: "The preprocessing rules are documented, but the DIA-NN import omits its q-value cutoff and comparison rule. See 1."
    - criterion: "FLT-UNB-LABELS"
      verdict: "✗"
      reason: "Group-wise completeness can select features using contrast labels, without a documented testing consequence or an adjustment for that selection. See 2."
    - criterion: "FLT-PRV-RECORD"
      verdict: "✗"
      reason: "Completeness flags and singleton logs provide some provenance, but filtered outputs lack a recoverable record of each removal and its rule. See 3."
    - criterion: "FLT-STD-TEST"
      verdict: "✗"
      reason: "Tests assert known selections, but lack explicit zero-length input and globally all-missing feature cases. See 4."
  features:
    - label: "filter by q-value or score"
      status: "unclear"
      implementation: "io.read_psm_table(search_engine=\"diann\"); AnnDataFactory.from_files(reader_type=\"diann\")"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L278-L289"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/psm_reader.py#L67-L75"
      note: "The factory enables first- and second-search FDR filters and identifies q-value fields in a source comment. The comparison and cutoff are delegated to AlphaBase and were not verified in the pinned component."
    - label: "filter by number of peptides per protein"
      status: "found"
      implementation: "pp.filter_by_metadata(axis=1) on a supplied peptide_count column, using an inclusive lower bound"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L315-L328"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L386-L402"
    - label: "filter by detection count across all samples"
      status: "found"
      implementation: "pp.filter_data_completeness(max_missing_count=…, action=\"drop\") with group_column omitted"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1193-L1198"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1078-L1089"
    - label: "filter by detection count per group"
      status: "found"
      implementation: "pp.filter_data_completeness(max_missing_count=…, group_column=…, groups=…, keep_strategy=…, action=\"drop\")"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1198-L1219"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1082-L1104"
  new_features:
    - label: "filter samples or features by metadata"
      implementation: "pp.filter_by_metadata"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L434-L447"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L374-L406"
    - label: "remove samples from singleton batches"
      implementation: "pp.drop_singleton_batches"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L101-L118"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L64-L79"
  defects:
    - summary: "The filtering demo and basic workflow present manual slicing as equivalent to tuple filtering, but their manual interval excludes the lower bound and includes the upper bound, reversing the API endpoints."
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/supplementary/supplementary_01_filtering_demo.ipynb#L73-L109"
    - summary: "The metadata filter docstring example prints an expected shape of (5, 5) while listing only four matching cells."
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L417-L431"
    - summary: "The completeness docstring lists KeyError for an unknown requested group, while the implementation raises ValueError."
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1198-L1202"
    - summary: "The basic workflow includes a saved group-wise filtering log for a call shown with no group column."
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_01_basic_workflow.ipynb#L863-L898"
  not_run:
    - "Tool execution, builds, tests, and notebooks were not run under the source-only review rules."
    - "The delegated AlphaBase DIA-NN q-value cutoff, exact comparison, and row-level behavior were not verified because AlphaBase is outside the pinned component."
    - "The harness version and exact model variant were not available in the review context."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: alphapepttools
> Part: filtering
> Components, each to be cloned at the given version:
> - alphapepttools: https://github.com/MannLabs/alphapepttools at v0.5.1
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin.

# Method

- Components cloned: alphapepttools at a72c02b051954b2bc63b8b3abf89d58c2fad7445.
- Commands run, verbatim, with their exit status
  - `cat .agents/skills/qpda-review/SKILL.md && ls -a` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -n -i 'filtering' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `git clone --depth 1 --branch v0.5.1 https://github.com/MannLabs/alphapepttools src/alphapepttools` (exit 0)
  - `git -C src/alphapepttools rev-parse HEAD` (exit 0)
  - `sed -n '33,65p' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `rg --files src/alphapepttools` (exit 0)
  - `cat harness.log` (exit 0)
  - `rg -n 'G1\.0|G1\.3|G5\.4|G5\.8' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `rg -n -i 'def .*filter|q.?value|contaminant|min_peptides|decoy|dropna\(' src/alphapepttools/src` (exit 0)
  - `rg -n -i 'filter' src/alphapepttools/tests/pp/test_data.py src/alphapepttools/docs/api.md src/alphapepttools/README.md` (exit 0)
  - `rg -n '".*(filter|group|threshold).*"' src/alphapepttools/docs/notebooks/supplementary/supplementary_01_filtering_demo.ipynb -m 45` (exit 0)
  - `sed -n '60,68p;110,117p;484,505p;526,535p' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `nl -ba src/alphapepttools/src/alphapepttools/pp/data.py | sed -n '215,329p;367,513p;921,1245p'` (exit 0)
  - `nl -ba src/alphapepttools/src/alphapepttools/io/anndata_factory.py | sed -n '95,290p'` (exit 0)
  - `rg -n -i 'q.value|q value|peptide count|num_peptides|n_peptides|completeness|filter_dict' src/alphapepttools/tests/io src/alphapepttools/src/alphapepttools/io` (exit 0)
  - `rg -n -i --max-columns 240 'filter_first_search|filter_second_search|fdr|peptide.count|n_peptides|min.peptides|all.missing|all.nan|zero.length' src/alphapepttools/docs src/alphapepttools/tests src/alphapepttools/src` (exit 0)
  - `nl -ba src/alphapepttools/src/alphapepttools/pp/data.py | sed -n '1034,1067p'` (exit 0)
  - `nl -ba src/alphapepttools/tests/pp/test_data.py | sed -n '660,748p;908,995p;1118,1153p;1219,1250p;1295,1340p'` (exit 0)
  - `nl -ba src/alphapepttools/src/alphapepttools/io/psm_reader.py | head -110` (exit 0)
  - `rg -n -i --max-columns 250 'filter_by_metadata|filter_data_completeness|peptide_count.*[<>=]|q.value.*[<>=]' src/alphapepttools/docs/notebooks` (exit 0)
  - `nl -ba src/alphapepttools/src/alphapepttools/tl/diff_exp/ebayes.py | sed -n '642,669p;740,802p'` (exit 0)
  - `nl -ba src/alphapepttools/tests/io/test_anndata_factory.py | sed -n '275,310p'` (exit 0)
  - `nl -ba src/alphapepttools/src/alphapepttools/io/psm_reader.py | sed -n '110,146p'` (exit 0)
  - `rg -n 'alphabase' src/alphapepttools/src/alphapepttools/io/anndata_factory.py src/alphapepttools/pyproject.toml` (exit 0)
  - `git -C src/alphapepttools status --short` (exit 0)
  - `nl -ba src/alphapepttools/docs/notebooks/tutorials/tutorial_00_data_sources.ipynb | sed -n '1445,1458p;1528,1558p'` (exit 0)
  - `nl -ba src/alphapepttools/docs/notebooks/tutorials/tutorial_01_basic_workflow.ipynb | sed -n '835,902p'` (exit 0)
  - `nl -ba src/alphapepttools/src/alphapepttools/pp/__init__.py | head -75` (exit 0)
  - `rg -n --max-columns 200 'filter|peptide_count' src/alphapepttools/src/alphapepttools/io/pg_reader.py src/alphapepttools/docs/references.md src/alphapepttools/docs/index.md` (exit 1)
  - `rg -n 'drop_singleton_batches|detect_special_values' src/alphapepttools/src src/alphapepttools/docs/api.md src/alphapepttools/tests/pp` (exit 0)
  - `nl -ba src/alphapepttools/src/alphapepttools/pp/batch_correction.py | sed -n '1,110p'` (exit 0)
  - `nl -ba src/alphapepttools/docs/notebooks/supplementary/supplementary_01_filtering_demo.ipynb | sed -n '65,112p'` (exit 0)
  - `nl -ba src/alphapepttools/src/alphapepttools/pp/batch_correction.py | sed -n '101,122p;210,221p'` (exit 0)
  - `nl -ba src/alphapepttools/tests/pp/test_batch_correction.py | sed -n '35,56p'` (exit 0)
  - `rg -n 'keep_strategy|max_missing' src/alphapepttools/CHANGELOG.md` (exit 1)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

alphapepttools filters features by global or group-wise completeness, applies metadata rules to samples or features, and can remove samples from singleton batches. All four criteria have gaps in documentation, handling of condition-based selection, removal records, or edge-case tests.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| FLT-STD-DOC | ✗ | The preprocessing rules are documented, but the DIA-NN import omits its q-value cutoff and comparison rule. See 1. |
| FLT-UNB-LABELS | ✗ | Group-wise completeness can select features using contrast labels, without a documented testing consequence or an adjustment for that selection. See 2. |
| FLT-PRV-RECORD | ✗ | Completeness flags and singleton logs provide some provenance, but filtered outputs lack a recoverable record of each removal and its rule. See 3. |
| FLT-STD-TEST | ✗ | Tests assert known selections, but lack explicit zero-length input and globally all-missing feature cases. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| filter by q-value or score | unclear | [io.read_psm_table(search_engine="diann"); AnnDataFactory.from_files(reader_type="diann")](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L278-L289), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/psm_reader.py#L67-L75). The factory enables first- and second-search FDR filters and identifies q-value fields in a source comment. The comparison and cutoff are delegated to AlphaBase and were not verified in the pinned component. [DIA-NN defaults](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L209-L220) |
| filter by number of peptides per protein | found | [pp.filter_by_metadata(axis=1) on a supplied peptide_count column, using an inclusive lower bound](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L315-L328), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L386-L402). Uses existing protein metadata. [Reader tutorial showing peptide_count](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_00_data_sources.ipynb#L1447-L1458) and [feature-axis slicing](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L434-L447). |
| filter by detection count across all samples | found | [pp.filter_data_completeness(max_missing_count=…, action="drop") with group_column omitted](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1193-L1198), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1078-L1089). For a fixed sample count, a maximum missing count is equivalent to a minimum detection count. [NaN count calculation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1038-L1045). |
| filter by detection count per group | found | [pp.filter_data_completeness(max_missing_count=…, group_column=…, groups=…, keep_strategy=…, action="drop")](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1198-L1219), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1082-L1104) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| filter samples or features by metadata | [pp.filter_by_metadata](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L434-L447) |
| remove samples from singleton batches | [pp.drop_singleton_batches](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L101-L118) |

# Details

## 1. FLT-STD-DOC: Filter rules and references

The completeness docstring specifies the maximum missing count or fraction and how to combine group results. The metadata docstring specifies the matching operators, interval endpoints, axes and keep/drop actions. The singleton-batch docstring specifies the one-sample rule, and the ComBat entry point explains why the rule is needed. These preprocessing operations are direct selection rules.

For DIA-NN import, the public reader docstring describes forwarding reader arguments. The factory comment names the q-value fields and enables both search passes, but the checkout gives users no default cutoff, exact comparison rule or primary reference for this import filter.

- [Completeness rule](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1065-L1106)
- [Metadata rules](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L374-L406)
- [Singleton rule](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L64-L79)
- [ComBat precondition](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L211-L219)
- [Reader options](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/psm_reader.py#L67-L75)
- [DIA-NN defaults](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L209-L220)

## 2. FLT-UNB-LABELS: Use of experimental labels

The global path thresholds missingness across all samples. The group-wise path reads the user-specified column in `adata.obs`, compares each selected group with the threshold, and keeps features passing in any or all groups. Examples use experimental conditions directly. Metadata filters can also select samples by a user-chosen metadata column. The singleton-batch filter counts batch membership for the documented ComBat precondition.

The eBayes documentation leaves pre-fit selection to the caller and describes a separate reporting gate after fitting. The upstream completeness documentation explains which features survive, but does not explain the consequences for inference when the same labels define the contrast, or provide a selection-aware testing procedure.

- [Completeness call signature](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1048-L1058)
- [Condition-based examples](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1163-L1178)
- [Global and group-wise masks](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1193-L1215)
- [Metadata selection](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L434-L447)
- [Singleton batch rationale](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L211-L219)
- [eBayes guidance on pre-fit filtering](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L647-L659)

## 3. FLT-PRV-RECORD: Removal records

Completeness flag mode preserves the data and stores a per-feature Boolean. Drop mode returns a sliced copy and logs the aggregate count and threshold. It does not store the removed identifiers, values or full group rule in the returned object. Metadata filtering returns a slice without recording the filter expression or removed identifiers. Singleton-batch filtering logs removed sample IDs and batch levels, while recovery of their measurements still depends on retaining the input.

- [Completeness outputs and logging](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1217-L1228)
- [Metadata output](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L434-L447)
- [Singleton batch log and output](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L101-L118)

## 4. FLT-STD-TEST: Expected results and edge cases

Metadata tests check expected retained identifiers, including empty output and individual missing entries. Completeness tests assert expected feature and sample identities at fixed thresholds and under grouped filtering. Some features are all missing within one batch, but each fixture feature has a detection somewhere in the full dataset. The reviewed preprocessing tests have no explicit zero-length input case. A fixed singleton-batch test checks the remaining batch labels, and a mocked DIA-NN factory test verifies the FDR options passed to the reader without checking which report rows they remove.

- [Metadata cases and assertions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_data.py#L672-L746)
- [Completeness fixture and global thresholds](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_data.py#L908-L994)
- [Group-wise any cases](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_data.py#L1118-L1140)
- [Completeness assertions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_data.py#L1219-L1249)
- [Singleton test](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_batch_correction.py#L41-L49)
- [Mocked reader assertion](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/io/test_anndata_factory.py#L275-L292)

# Defects noticed

- The filtering demo and basic workflow present manual slicing as equivalent to tuple filtering, but their manual interval excludes the lower bound and includes the upper bound, reversing the API endpoints. [Evidence](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/supplementary/supplementary_01_filtering_demo.ipynb#L73-L109) [Documented interval](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L386-L393)
- The metadata filter docstring example prints an expected shape of (5, 5) while listing only four matching cells. [Evidence](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L417-L431)
- The completeness docstring lists KeyError for an unknown requested group, while the implementation raises ValueError. [Evidence](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1198-L1202) [Documented exception](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1116-L1125)
- The basic workflow includes a saved group-wise filtering log for a call shown with no group column. [Evidence](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_01_basic_workflow.ipynb#L863-L898)

# Not run

- Tool execution, builds, tests, and notebooks were not run under the source-only review rules.
- The delegated AlphaBase DIA-NN q-value cutoff, exact comparison, and row-level behavior were not verified because AlphaBase is outside the pinned component.
- The harness version and exact model variant were not available in the review context.
