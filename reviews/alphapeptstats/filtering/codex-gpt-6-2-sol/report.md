---
title: "alphapeptstats — Filtering: AI-assisted part review"
author: "Accountable reviewer unspecified (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-08
qpda:
  schema: 1
  kind: review
  tool: alphapeptstats
  part: filtering
  components:
    - name: alphapeptstats
      repository: https://github.com/MannLabs/alphapeptstats
      version: cfcaf9092a3b45b701d24519ac5be031032f5b06
      commit: cfcaf9092a3b45b701d24519ac5be031032f5b06
  harness: "Codex (version unavailable)"
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: "FLT-STD-DOC"
      verdict: "✗"
      reason: "Core preprocessing rules are described, but analysis-time complete-case filtering lacks a user-facing rule description. See 1."
    - criterion: "FLT-UNB-LABELS"
      verdict: "✗"
      reason: "Preprocessing is label-blind, but the newer t-test pools only the requested groups before applying its all-missing filter without documenting or accounting for the resulting contrast-specific feature set. See 2."
    - criterion: "FLT-PRV-RECORD"
      verdict: "✗"
      reason: "Reset can rebuild the loaded dataset, but filtering records aggregate counts and settings without an item-level removal history. See 3."
    - criterion: "FLT-STD-TEST"
      verdict: "✗"
      reason: "Fixed-result and all-missing cases are exercised, but the tests do not establish filter behavior on zero-length input. See 4."
  features:
    - label: "filter by q-value or score"
      status: "unclear"
      implementation: "SpectronautLoader (documented filter_qvalue and qvalue_cutoff)"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L16-L60"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L25-L36"
      note: "The docstring describes an EG.Qvalue cutoff, but the constructor does not accept the options or select EG.Qvalue by default. No score threshold was found in the loader path."
    - label: "filter by number of peptides per protein"
      status: "not found"
    - label: "filter by detection count across all samples"
      status: "found"
      implementation: "DataSet.preprocess(data_completeness=..., drop_unmeasured_features=...); Preprocessing GUI completeness and unmeasured-feature controls"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L425-L469"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/preprocessing_helper.py#L210-L239"
    - label: "filter by detection count per group"
      status: "not found"
  new_features:
    - label: "filter by contaminant and exclusion flags"
      implementation: "DataSet.preprocess(remove_contaminations=True); MaxQuantLoader(filter_columns=...)"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L148-L183"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L16-L22"
    - label: "exclude named samples"
      implementation: "DataSet.preprocess(remove_samples=...)"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L90-L93"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L67-L69"
    - label: "retain only samples listed in metadata"
      implementation: "DataSet.preprocess(subset=True)"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L95-L103"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L63-L65"
    - label: "remove MaxQuant identifier overflow rows"
      implementation: "MaxQuantLoader(...)"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/maxquant_loader.py#L51-L61"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/maxquant_loader.py#L25-L27"
    - label: "deduplicate Spectronaut quantification rows"
      implementation: "SpectronautLoader(...)"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L109-L126"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L109-L118"
  defects:
    - summary: "Spectronaut documents q-value filtering arguments absent from the constructor and no matching cutoff in the import path."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L16-L60"
    - summary: "The GUI describes an inclusive completeness cutoff, whereas the filter requires missing counts strictly below the allowed limit."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L119-L137"
    - summary: "MaxQuant documents an ID containing a letter and a numeric-ID intensity fallback, whereas its conditional rule requires an uppercase letter at the beginning of the ID."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/maxquant_loader.py#L25-L61"
    - summary: "The in-repository CLAUDE.md contains instructions addressed to an AI coding agent. They were treated as repository data."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/CLAUDE.md#L3-L3"
  not_run:
    - "Runtime behavior, GUI interactions, and test outcomes were not checked. The skill requires static review without installation or execution of the tool, tests, or examples."
    - "The accountable reviewer’s name, the exact Codex version, and the deployed model identifier were unavailable. The header uses the known harness name and model family."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: alphapeptstats
> Part: filtering
> Components, each to be cloned at the given version:
> - alphapeptstats: https://github.com/MannLabs/alphapeptstats at cfcaf9092a3b45b701d24519ac5be031032f5b06
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin.

# Method

- Components cloned: alphapeptstats at `cfcaf9092a3b45b701d24519ac5be031032f5b06`.
- Commands run, with exit statuses. Commands marked `src/alphapeptstats` ran with that working directory.
  - `cat .agents/skills/qpda-review/SKILL.md; ls -a` — exit 0.
  - `git init -q src/alphapeptstats` — exit 0.
  - `cat .agents/skills/qpda-review/references/report-template.md` — exit 0.
  - `rg -n -A 40 'id: filtering' .agents/skills/qpda-review/references/partlist.yaml` — exit 0.
  - `git -C src/alphapeptstats fetch -q --depth 1 https://github.com/MannLabs/alphapeptstats cfcaf9092a3b45b701d24519ac5be031032f5b06` — exit 0.
  - `rg -n 'G1\.0|G1\.3|G5\.4|G5\.8[ac]' .agents/skills/qpda-review/references/standards/general.md` — exit 0.
  - `head -30 harness.log` — exit 0.
  - `sed -n '60,68p;110,119p;484,487p;523,534p' .agents/skills/qpda-review/references/standards/general.md` — exit 0.
  - `git -C src/alphapeptstats checkout -q --detach FETCH_HEAD` — exit 0.
  - `rg --files` (in `src/alphapeptstats`) — exit 0.
  - `git rev-parse HEAD` (in `src/alphapeptstats`) — exit 0.
  - `rg -in 'q.value|peptide.count|unique peptides|data_completeness|remove_contaminants|remove_samples|filter_protein|filter.*missing|completeness' --glob '!*.ipynb' --glob '!*.csv' --glob '!*.tsv' --glob '!*.txt'` (in `src/alphapeptstats`) — exit 0.
  - `nl -ba docs/data_preprocessing.md` (in `src/alphapeptstats`) — exit 0.
  - `nl -ba alphastats/dataset/preprocessing.py` (in `src/alphapeptstats`) — exit 0.
  - `rg -n 'filter|preprocess|reset' tests/test_dataset.py tests/gui/test_04_preprocessing.py docs/import_data.md CLAUDE.md` (in `src/alphapeptstats`) — exit 0.
  - `rg -in 'filter|cutoff|dropna|drop\(' alphastats/loader alphastats/statistics alphastats/tl alphastats/cli.py tests/test_loaders.py` (in `src/alphapeptstats`) — exit 0.
  - `nl -ba alphastats/loader/spectronaut_loader.py` (in `src/alphapeptstats`) — exit 0.
  - `sed -n '1,100p' CLAUDE.md` (in `src/alphapeptstats`) — exit 0.
  - `rg -in 'eg.qvalue|confidence_column|peptides|valid.values|drop_unmeasured|group.*missing|missing.*group|min_valid' alphastats docs tests --glob '!*.html'` (in `src/alphapeptstats`) — exit 0.
  - `nl -ba alphastats/loader/maxquant_loader.py` (in `src/alphapeptstats`) — exit 0.
  - `rg -n -A 32 'def reset_preprocessing|def preprocess\(' alphastats/dataset/dataset.py` (in `src/alphapeptstats`) — exit 0.
  - `rg -n -A 8 'def test_preprocess_filter|def test_reset_preprocessing|def test_preprocess_remove_samples|def test_data_completeness|def test_preprocess_subset|def test_preprocess_drop_unmeasured_features|def test_preprocess_replace_zero|class TestSpectro' tests/test_dataset.py tests/test_loaders.py` (in `src/alphapeptstats`) — exit 0.
  - `rg -n -i 'filter|completeness|drop|preprocess' README.md docs/api_reference/dataset.rst docs/import_data.md alphastats/cli.py` (in `src/alphapeptstats`) — exit 0.
  - `rg -n -A 19 -B 10 'mat_len =|percent_impute.*valid|drop_unmeasured_features =|data_completeness = ' alphastats/tl/differential_expression_analysis.py alphastats/multicova/multicova.py alphastats/gui/utils/preprocessing_helper.py` (in `src/alphapeptstats`) — exit 0.
  - `rg -n -A 28 'def _get_init_dataset|def _create_matrix' alphastats/dataset/dataset.py` (in `src/alphapeptstats`) — exit 0.
  - `rg -n -i 'dropna|drop_duplicates|valid_vals|isna\(\).*sum|isfinite\(' alphastats --glob '*.py'` (in `src/alphapeptstats`) — exit 0.
  - `rg -n 'Claude Code' CLAUDE.md` (in `src/alphapeptstats`) — exit 0.
  - `rg -n -A 7 -B 5 'group1_samples \+ group2_samples|mat_transpose = |impute_missing_values\(' alphastats/tl alphastats/statistics alphastats/multicova` (in `src/alphapeptstats`) — exit 0.
  - `rg -n -i 'empty|all.nan|all.missing|overflow|deduplic|only nan|no.*measure' tests/test_dataset.py tests/test_loaders.py tests/tl tests/gui/test_04_preprocessing.py` (in `src/alphapeptstats`) — exit 0.
  - `git status --short` (in `src/alphapeptstats`) — exit 0.
  - `rg -n -A 10 'def test_check_loader_error_empty_df' tests/test_dataset.py` (in `src/alphapeptstats`) — exit 0.
  - `rg -n -A 33 -B 5 'only NaN values' tests/tl/test_differential_expression_analysis.py` (in `src/alphapeptstats`) — exit 0.
  - `rg -n -A 25 -B 4 'def .*regress|quant_data = quant_data.dropna' alphastats/multicova/multicova.py` (in `src/alphapeptstats`) — exit 0.
  - `rg -n -i 'overflow|qvalue_cutoff|filter_qvalue|data_completeness|number of peptides' nbs --max-columns 250` (in `src/alphapeptstats`) — exit 0.
  - `sed -n '20,62{=;p;};285,317{=;p;}' tests/tl/test_differential_expression_analysis.py` (in `src/alphapeptstats`) — exit 0.
  - `rg -n -A 17 -B 4 'full_regression_analysis\(' alphastats/statistics/multicova_analysis.py` (in `src/alphapeptstats`) — exit 0.
  - `rg -n -A 10 -B 5 'filter_qvalue|def test.*read|class TestMaxQuantLoader' tests/test_loaders.py` (in `src/alphapeptstats`) — exit 0.
  - `rg -n 'data_completeness' nbs/ramus_2016.ipynb --max-columns 650` (in `src/alphapeptstats`) — exit 1.
  - `rg -n -A 13 'def _add_contamination_column' alphastats/loader/base_loader.py` (in `src/alphapeptstats`) — exit 0.
  - `rg -n -A 12 -B 5 'only NaN|NaN|missing' docs/api_reference/statistics.rst` (in `src/alphapeptstats`) — exit 1.
  - `rg -n -A 28 'valid_data_input_two_groups =|def _run_statistical_test\(' tests/tl/test_differential_expression_analysis.py alphastats/tl/differential_expression_analysis.py` (in `src/alphapeptstats`) — exit 0.
  - `rg -n -A 24 'def _format|self.transposed =|def multicova' alphastats/statistics/multicova_analysis.py alphastats/dataset/dataset.py` (in `src/alphapeptstats`) — exit 0.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

AlphaPeptStats filters protein groups by completeness and exclusion flags, and filters samples by explicit IDs or membership in the metadata. The review found gaps in analysis-time filter documentation, reporting of contrast-dependent filtering, item-level provenance, and empty-input test coverage.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| FLT-STD-DOC | ✗ | Core preprocessing rules are described, but analysis-time complete-case filtering lacks a user-facing rule description. See 1. |
| FLT-UNB-LABELS | ✗ | Preprocessing is label-blind, but the newer t-test pools only the requested groups before applying its all-missing filter without documenting or accounting for the resulting contrast-specific feature set. See 2. |
| FLT-PRV-RECORD | ✗ | Reset can rebuild the loaded dataset, but filtering records aggregate counts and settings without an item-level removal history. See 3. |
| FLT-STD-TEST | ✗ | Fixed-result and all-missing cases are exercised, but the tests do not establish filter behavior on zero-length input. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| filter by q-value or score | unclear | The docstring describes an EG.Qvalue cutoff, but the constructor does not accept the options or select EG.Qvalue by default. No score threshold was found in the loader path. [Constructor](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L16-L60), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L25-L36) |
| filter by number of peptides per protein | not found |  |
| filter by detection count across all samples | found | [DataSet.preprocess(data_completeness=..., drop_unmeasured_features=...); Preprocessing GUI completeness and unmeasured-feature controls](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L425-L469), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/preprocessing_helper.py#L210-L239) |
| filter by detection count per group | not found |  |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| filter by contaminant and exclusion flags | [DataSet.preprocess(remove_contaminations=True); MaxQuantLoader(filter_columns=...)](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L148-L183), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L16-L22) |
| exclude named samples | [DataSet.preprocess(remove_samples=...)](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L90-L93), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L67-L69) |
| retain only samples listed in metadata | [DataSet.preprocess(subset=True)](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L95-L103), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L63-L65) |
| remove MaxQuant identifier overflow rows | [MaxQuantLoader(...)](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/maxquant_loader.py#L51-L61), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/maxquant_loader.py#L25-L27) |
| deduplicate Spectronaut quantification rows | [SpectronautLoader(...)](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L109-L126), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L109-L118) |

# Details

## 1. FLT-STD-DOC: Filter rules and references

The preprocessing guide explains filtering by contaminant flags and cites Frankenfield et al. for the contaminant library. It specifies the sample ID and metadata membership rules. The GUI explains the pooled detection fraction and the all-nonfinite rule. The MaxQuant and Spectronaut loader docstrings describe overflow removal and deduplication.

The MultiCova regression path drops any protein row containing missing data in its input before fitting. The public wrapper points to the statistics documentation, and the regression helper applies the rule directly in code. The rule is missing from the user-facing description. Under G1.0 and G1.3, the contaminant library has a cited source and several simple rules are defined, but the coverage is incomplete.

- [Preprocessing guide and contaminant reference](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L16-L22)
- [Sample selection documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L63-L69)
- [Completeness and unmeasured-feature controls](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/preprocessing_helper.py#L210-L239)
- [MultiCova entry point](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L265-L276)
- [MultiCova complete-case removal](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/multicova/multicova.py#L641-L662)

## 2. FLT-UNB-LABELS: Use of group labels

The preprocessing path uses matrix-wide missingness or finiteness, contaminant flags, sample names, and metadata sample IDs. It has no condition-label argument and the pooled completeness rule uses the current matrix's sample count as its denominator. The scan found no configurable detection threshold applied separately within each group.

The newer t-test path takes two group sample lists and subsets the matrix to their union before removing all-NaN protein rows. Relabeling samples within a fixed union leaves this filter unchanged, while choosing a different contrast can change which proteins enter the test. The warning gives a count of excluded proteins. The method description gives no consequence for inference from defining the tested set this way, and the multiple-testing adjustment uses the retained p-values without a separate adjustment for filtering.

- [Sample selection and pooled completeness implementation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L90-L145)
- [Preprocessing order and finite-value rule](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L425-L469)
- [T-test arguments](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/tl/differential_expression_analysis.py#L406-L434)
- [Contrast selection and all-missing removal](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/tl/differential_expression_analysis.py#L437-L469)
- [Adjustment of retained p-values](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/tl/differential_expression_analysis.py#L473-L487)

## 3. FLT-PRV-RECORD: Removal records and recovery

Preprocessing stores aggregate counts, flags, and settings such as the completeness cutoff and contaminant columns. Contaminant IDs and the completeness keep list are local variables. Sample removal updates both the matrix and metadata, and metadata subsetting records a sample count. The returned state contains no item-by-rule history.

Reset reconstructs the dataset from the loader-derived input and clears preprocessing state. That supports recovery of the dataset before preprocessing. Loader-side exclusions occur before this recovery point, such as the MaxQuant filter that overwrites the loader's input table.

- [Sample removal, completeness state, and contaminant state](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L90-L183)
- [Unmeasured-feature count and returned state](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L461-L478)
- [Reset and construction from loaded data](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L120-L135)
- [Reset entry point](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L200-L209)
- [MaxQuant loader exclusion](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/maxquant_loader.py#L51-L61)

## 4. FLT-STD-TEST: Known results and edge cases

Under G5.4, the tests assert expected matrix dimensions after contaminant removal, explicit sample removal, metadata subsetting, and a 0.7 completeness cutoff. For G5.8c, the synthetic unmeasured-feature tests assert the number of features removed and the effect of first converting zeroes to NaNs. The t-test fixture also contains an all-NaN feature and checks the warning and the retained result.

For G5.8a, the empty data-frame test exercises loader validation. The filter tests reviewed do not assert the filtering behavior of an empty sample or feature matrix. The no-contaminant-columns case checks logging on an existing dataset.

- [Contaminant result and no-filter-columns test](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L98-L130)
- [Sample removal test](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L246-L249)
- [Completeness test](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L415-L419)
- [Metadata subsetting test](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L490-L492)
- [Unmeasured features and zero handling](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L1051-L1074)
- [All-NaN t-test fixture](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/tl/test_differential_expression_analysis.py#L150-L160)
- [T-test warning and fixed result](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/tl/test_differential_expression_analysis.py#L294-L317)
- [Empty input at loader validation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L52-L56)

# Defects noticed

- Spectronaut documents q-value filtering arguments absent from the constructor and no matching cutoff in the import path. [Source](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L16-L60)
- The GUI describes an inclusive completeness cutoff, whereas the filter requires missing counts strictly below the allowed limit. [Source](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L119-L137) [GUI threshold wording](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/preprocessing_helper.py#L215-L221)
- MaxQuant documents an ID containing a letter and a numeric-ID intensity fallback, whereas its conditional rule requires an uppercase letter at the beginning of the ID. [Source](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/maxquant_loader.py#L25-L61)
- The in-repository CLAUDE.md contains instructions addressed to an AI coding agent. They were treated as repository data. [Source](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/CLAUDE.md#L3-L3)

# Not run

- Runtime behavior, GUI interactions, and test outcomes were not checked. The skill requires static review without installation or execution of the tool, tests, or examples.
- The accountable reviewer’s name, the exact Codex version, and the deployed model identifier were unavailable. The header uses the known harness name and model family.
