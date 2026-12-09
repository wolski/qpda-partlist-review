---
title: "alphapeptstats — Transparency: AI-assisted part review"
author: "Codex (AI-assisted, Codex / GPT-6)"
date: 2026-12-08
qpda:
  schema: 1
  kind: review
  tool: alphapeptstats
  part: transparency
  components:
    - name: alphapeptstats
      repository: https://github.com/MannLabs/alphapeptstats
      version: cfcaf9092a3b45b701d24519ac5be031032f5b06
      commit: cfcaf9092a3b45b701d24519ac5be031032f5b06
  harness: Codex
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: "TRN-PRV-VALUE"
      verdict: "✗"
      reason: "Filtering and imputation update the intensity matrix and aggregate metadata without recording the history of individual cells. See 1."
    - criterion: "TRN-PRV-STEP"
      verdict: "✗"
      reason: "The dataset and some exports carry a preprocessing summary, with gaps in step order and parameters such as removed sample IDs and the batch column. See 2."
    - criterion: "TRN-STD-REPRO"
      verdict: "✗"
      reason: "The checkout provides analysis notebooks, but the spike-in benchmark lacks a complete source recipe for its benchmark-specific inputs and preprocessing comparison at this revision. See 3."
  features:
    - label: "per-value filtering and imputation provenance"
      status: "not found"
    - label: "automated per-step visual QC"
      status: "unclear"
      implementation: "Data Overview"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/pages_/03_Data%20Overview.py#L29-L51"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/api_reference/gui.rst#L19-L27"
      note: "The GUI draws QC plots for the raw and current matrices when the page opens. It does not produce plots for each intermediate preprocessing step."
    - label: "analysis report (HTML or PDF)"
      status: "not found"
  new_features:
    - label: "raw and current intensity distribution plots"
      implementation: "Data Overview; DataSet.plot_sampledistribution()"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/pages_/03_Data%20Overview.py#L29-L51"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/plotting.py#L83-L93"
    - label: "preprocessing status summary"
      implementation: "Preprocessing → Current preprocessing status; DataSet.preprocessing_info"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/pages_/04_Preprocessing.py#L62-L66"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/nbs/liu_2019.ipynb#L176-L177"
    - label: "analysis parameter CSV export"
      implementation: "Download analysis info as .csv"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis_helper.py#L217-L234"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis_helper.py#L210-L216"
    - label: "preprocessing workflow diagram"
      implementation: "Preprocessing → workflow diagram"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/pages_/04_Preprocessing.py#L33-L38"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/preprocessing_helper.py#L126-L136"
  defects:
    - summary: "The Ramus ROC notebook passes compare_preprocessing_modes=True to DataSet.plot_volcano, whose pinned signature omits the argument."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L371-L385"
    - summary: "The preprocessing docstring gives True as the default for log2_transform, while the signature sets False."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L364-L374"
    - summary: "The imputation guide describes a random forest, but the randomforest option uses HistGradientBoostingRegressor inside IterativeImputer."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L216-L223"
    - summary: "The repository contains agent-directed development instructions in CLAUDE.md. They were treated as review material."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/CLAUDE.md#L1-L29"
  not_run:
    - "Installation, builds, tests, GUI and notebooks were not run under the skill’s static-review rules. No exports or reproduced figures were generated."
    - "The external publication and its supplementary materials, historical package revisions, and external benchmark inputs were not retrieved. The review could not verify the full article-to-code mapping or whether external material supplies the benchmark inputs."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: alphapeptstats
> Part: transparency
> Components, each to be cloned at the given version:
> - alphapeptstats: https://github.com/MannLabs/alphapeptstats at cfcaf9092a3b45b701d24519ac5be031032f5b06
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin (commit unknown).

# Method

- Components cloned: alphapeptstats at `cfcaf9092a3b45b701d24519ac5be031032f5b06`.
- Commands run, verbatim, with their exit status
  - `cat .agents/skills/qpda-review/SKILL.md; ls -a` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -n -A 100 'id: transparency' .agents/skills/qpda-review/references/partlist.yaml` (exit 0)
  - `git init -q src/alphapeptstats` (exit 0)
  - `git -C src/alphapeptstats fetch -q --depth 1 https://github.com/MannLabs/alphapeptstats cfcaf9092a3b45b701d24519ac5be031032f5b06` (exit 0)
  - `git -C src/alphapeptstats checkout -q --detach FETCH_HEAD` (exit 0)
  - `git -C src/alphapeptstats rev-parse HEAD` (exit 0)
  - `rg --files src/alphapeptstats` (exit 0)
  - `rg -n 'G1\.5' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `head -30 harness.log` (exit 0)
  - `nl -ba src/alphapeptstats/docs/data_preprocessing.md` (exit 0)
  - `rg -n -i 'reproduc|ramus|liu|citation|paper|benchmark' src/alphapeptstats/README.md src/alphapeptstats/docs src/alphapeptstats/nbs -g '!*.html' -o` (exit 0)
  - `rg -n -i 'write_html|\.pdf|report|processing_info|histogram|provenance' src/alphapeptstats/alphastats src/alphapeptstats/tests -g '*.py'` (exit 0)
  - `sed -n '140,154p' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `nl -ba src/alphapeptstats/CLAUDE.md` (exit 0)
  - `rg -n '^|$' src/alphapeptstats/CITATION.cff` (exit 0)
  - `rg -n -C 8 'Citation|Notebook|publication|biorxiv' src/alphapeptstats/README.md` (exit 0)
  - `rg -n -C 3 'download_button|preprocessing|\.zip|\.pdf|\.html' 'src/alphapeptstats/alphastats/gui/pages_/07_Results.py' src/alphapeptstats/alphastats/gui/utils/analysis_helper.py` (exit 0)
  - `rg -n -C 4 'plot|before|after|def ' 'src/alphapeptstats/alphastats/gui/pages_/04_Preprocessing.py' 'src/alphapeptstats/alphastats/gui/pages_/03_Data Overview.py'` (exit 0)
  - `rg -n -C 3 'def |preprocessing_info.update|return self.mat' src/alphapeptstats/alphastats/dataset/preprocessing.py` (exit 0)
  - `rg -n -C 3 'preprocessing_info|histograms' src/alphapeptstats/tests/test_dataset.py` (exit 0)
  - `rg -n -i -M 240 'reproduc|doi.org|figure|load_dataset|Loader\(|preprocess\(|plot_|read_csv\(' src/alphapeptstats/nbs/liu_2019.ipynb src/alphapeptstats/nbs/ramus_2016.ipynb` (exit 0)
  - `rg -n -i 'btad461|krismer|supplementary|spike.in|benchmark|reproduc' src/alphapeptstats -g '*.md' -g '*.rst' -g '*.bib'` (exit 0)
  - `nl -ba src/alphapeptstats/alphastats/gui/utils/overview_helper.py` (exit 0)
  - `nl -ba src/alphapeptstats/alphastats/gui/utils/ui_helper.py` (exit 0)
  - `rg -n -C 4 'Download|csv|save|assert' src/alphapeptstats/tests/gui/test_04_preprocessing.py src/alphapeptstats/tests/gui/test_result.py src/alphapeptstats/tests/gui/test_analysis_helper.py` (exit 0)
  - `rg -n -C 4 'def batch_correction|def preprocess|def plot_samplehistograms|def plot_sampledistribution|batch_corrected' src/alphapeptstats/alphastats/dataset/dataset.py` (exit 0)
  - `rg -n -C 3 'write|download|zip|parameters|preprocessing' 'src/alphapeptstats/alphastats/gui/pages_/07_Results.py' src/alphapeptstats/alphastats/gui/utils/result.py` (exit 0)
  - `rg -n -M 350 '"source"|PXD|https?|roc_curve|auc\(|for .*method|to_csv' src/alphapeptstats/nbs/ramus_2016.ipynb src/alphapeptstats/nbs/liu_2019.ipynb` (exit 0)
  - `nl -ba src/alphapeptstats/alphastats/dataset/preprocessing.py` (exit 0)
  - `nl -ba src/alphapeptstats/alphastats/gui/utils/analysis_helper.py` (exit 0)
  - `nl -ba src/alphapeptstats/docs/api_reference/dataset.rst` (exit 0)
  - `rg -n -i -M 250 'report|download|intensity distribution|qc|quality control' src/alphapeptstats/docs src/alphapeptstats/README.md -g '!*.html'` (exit 0)
  - `git -C src/alphapeptstats status --porcelain` (exit 0)
  - `rg -n -C 4 'proteinGroups|metadata|compare_preprocess|roc_auc|results =|MannLabs|Fig. ROC' src/alphapeptstats/nbs/ramus_2016.ipynb -M 550` (exit 0)
  - `rg -n -C 4 'compare_preprocessing_modes|def plot_volcano' src/alphapeptstats/alphastats/dataset/dataset.py src/alphapeptstats/alphastats/dataset/preprocessing.py` (exit 0)
  - `nl -ba src/alphapeptstats/docs/api_reference/gui.rst` (exit 0)
  - `rg -n -C 4 'savefig|pdf report|save_report|write_html|nbconvert' src/alphapeptstats/alphastats/gui src/alphapeptstats/docs -g '!*.html'` (exit 0)
  - `rg --files src/alphapeptstats -g '*ramus*' -g '*metadata.csv' -g '*Supplementary*'` (exit 0)
  - `rg -n -C 3 '_show_button_download_analysis_and_preprocessing_info|ResultComponent' src/alphapeptstats/alphastats/gui/utils/analysis_helper.py -m 9` (exit 0)
  - `rg -n -C 4 'plot_sampledistribution|use_raw' src/alphapeptstats/alphastats/dataset/plotting.py -m 8` (exit 0)
  - `rg -n -M 300 'preprocess|metadata|plot_volcano|plot_intensity' src/alphapeptstats/nbs/liu_2019.ipynb` (exit 0)
  - `nl -ba 'src/alphapeptstats/README.md'` (exit 0)
  - `nl -ba 'src/alphapeptstats/nbs/ramus_2016.ipynb'` (exit 0)
  - `nl -ba 'src/alphapeptstats/nbs/liu_2019.ipynb'` (exit 0)
  - `nl -ba 'src/alphapeptstats/alphastats/dataset/dataset.py'` (exit 0)
  - `nl -ba 'src/alphapeptstats/alphastats/dataset/plotting.py'` (exit 0)
  - `nl -ba 'src/alphapeptstats/alphastats/gui/pages_/03_Data Overview.py'` (exit 0)
  - `nl -ba 'src/alphapeptstats/alphastats/gui/pages_/04_Preprocessing.py'` (exit 0)
  - `nl -ba 'src/alphapeptstats/alphastats/gui/utils/preprocessing_helper.py'` (exit 0)
  - `nl -ba 'src/alphapeptstats/tests/test_dataset.py'` (exit 0)
  - `rg -n -C 4 'def draw_workflow|def run_preprocessing|WORKFLOW|selected_nodes|plot' src/alphapeptstats/alphastats/gui/utils/preprocessing_helper.py` (exit 0)
  - `rg -n -i -M 250 'preprocessing.info|normalization|imputation' src/alphapeptstats/docs/workflow_mq.html -m 10` (exit 0)
  - `rg -n 'G1.5|TRN-' .agents/skills/qpda-review/references/criteria.md` (exit 0)
  - `nl -ba 'src/alphapeptstats/alphastats/gui/pages_/04_Preprocessing.py'` (exit 0)
  - `nl -ba src/alphapeptstats/alphastats/gui/utils/preprocessing_helper.py` (exit 0)
  - `nl -ba 'src/alphapeptstats/alphastats/gui/pages_/07_Results.py'` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

AlphaPeptStats displays a preprocessing summary and raw and current intensity distributions, and it exports analysis parameters for supported result types. The reviewed design falls short on individual value histories, complete step records, and a complete source recipe for the spike-in benchmark at this commit.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TRN-PRV-VALUE | ✗ | Filtering and imputation update the intensity matrix and aggregate metadata without recording the history of individual cells. See 1. |
| TRN-PRV-STEP | ✗ | The dataset and some exports carry a preprocessing summary, with gaps in step order and parameters such as removed sample IDs and the batch column. See 2. |
| TRN-STD-REPRO | ✗ | The checkout provides analysis notebooks, but the spike-in benchmark lacks a complete source recipe for its benchmark-specific inputs and preprocessing comparison at this revision. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| per-value filtering and imputation provenance | not found |  |
| automated per-step visual QC | unclear | [Data Overview](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/pages_/03_Data%20Overview.py#L29-L51), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/api_reference/gui.rst#L19-L27). The GUI draws QC plots for the raw and current matrices when the page opens. It does not produce plots for each intermediate preprocessing step. |
| analysis report (HTML or PDF) | not found |  |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| raw and current intensity distribution plots | [Data Overview; DataSet.plot_sampledistribution()](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/pages_/03_Data%20Overview.py#L29-L51), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/plotting.py#L83-L93) |
| preprocessing status summary | [Preprocessing → Current preprocessing status; DataSet.preprocessing_info](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/pages_/04_Preprocessing.py#L62-L66), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/nbs/liu_2019.ipynb#L176-L177) |
| analysis parameter CSV export | [Download analysis info as .csv](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis_helper.py#L217-L234), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis_helper.py#L210-L216) |
| preprocessing workflow diagram | [Preprocessing → workflow diagram](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/pages_/04_Preprocessing.py#L33-L38), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/preprocessing_helper.py#L126-L136) |

# Details

## 1. TRN-PRV-VALUE: Individual value history

The completeness filter selects columns and stores a cutoff and a removal count. Contaminant filtering drops protein groups and records the number removed and a flag. Imputation drops all-missing features, writes the transformed values back as a DataFrame, and records the imputation method. These paths leave the output without a cell-level status or a retained record of the cells that were removed or filled. The GUI analysis matrix download serializes the current matrix.

- [Completeness and contaminant filtering](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L119-L177)
- [Imputation input, replacement matrix and summary field](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L187-L235)
- [Analysis matrix export](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/overview_helper.py#L24-L36)
- [Contaminant filter test checks shape and status](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L109-L122)

## 2. TRN-PRV-STEP: Processing steps and parameters

`DataSet.preprocess()` keeps a dictionary beside the processed matrix and metadata. It records normalization and imputation method names, the completeness cutoff, and selected counts and flags. The GUI displays this summary. The analysis-info CSV helper adds preprocessing fields for plot methods and adds analysis parameters alone for other methods it handles. The Results page shows the saved analysis parameters and offers per-result downloads. PDF downloads are individual figures.

The dictionary describes the current preprocessing state. Its fields are updated in place and do not preserve an ordered history across calls. Sample removal changes the matrix and metadata without recording the requested IDs, while batch correction replaces the matrix without recording which metadata column it used. The tests assert aggregate fields such as the count of dropped features and the zero-replacement flag.

- [Dataset stores preprocessing outputs](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L170-L193)
- [Initial summary and sample removal](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L64-L93)
- [Pipeline updates and return values](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L425-L478)
- [Normalization method field](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L287-L297)
- [GUI preprocessing summary](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/pages_/04_Preprocessing.py#L62-L66)
- [Analysis info CSV](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis_helper.py#L210-L234)
- [Individual PDF and SVG figures](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis_helper.py#L169-L199)
- [Results page](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/pages_/07_Results.py#L30-L57)
- [Batch correction wrapper](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L211-L213)
- [Tests for dropped features and zero replacement](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L1053-L1075)

## 3. TRN-STD-REPRO: Publication performance analysis code

G1.5 calls for the code behind performance claims. The README identifies the AlphaPeptStats article. The Liu notebook includes code to load the bundled MaxQuant inputs and preprocess the data. The Ramus notebook supplies the spike-in comparison and ROC/AUC calculations. It reads a local `ProteinGroups.txt`, study-specific spreadsheet and `metadata.csv`. The repository does not supply a Ramus metadata file alongside the notebook or code in that notebook to assemble the required sample metadata. Its preprocessing comparison also calls a historical API whose comparison branch is inactive at this pin. The notebook therefore provides the main analysis steps but an incomplete source recipe at the reviewed revision.

- [AlphaPeptStats article citation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/README.md#L178-L182)
- [Liu input code](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/nbs/liu_2019.ipynb#L83-L98)
- [Liu preprocessing code](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/nbs/liu_2019.ipynb#L137-L146)
- [Ramus dataset and spike-in reference input](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/nbs/ramus_2016.ipynb#L44-L62)
- [Ramus intensity matrix and sample metadata inputs](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/nbs/ramus_2016.ipynb#L81-L92)
- [Ramus comparison call](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/nbs/ramus_2016.ipynb#L5627-L5641)
- [Ramus ROC and AUC code](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/nbs/ramus_2016.ipynb#L5660-L5704)
- [Pinned volcano plotting signature and inactive comparison branch](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L371-L413)

# Defects noticed

- The Ramus ROC notebook passes compare_preprocessing_modes=True to DataSet.plot_volcano, whose pinned signature omits the argument. [Evidence](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L371-L385) [Notebook call](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/nbs/ramus_2016.ipynb#L5627-L5641)
- The preprocessing docstring gives True as the default for log2_transform, while the signature sets False. [Evidence](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L364-L374) [Documented default](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L410-L417)
- The imputation guide describes a random forest, but the randomforest option uses HistGradientBoostingRegressor inside IterativeImputer. [Evidence](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L216-L223) [Imputation guide](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L49-L57)
- The repository contains agent-directed development instructions in CLAUDE.md. They were treated as review material. [Evidence](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/CLAUDE.md#L1-L29)

# Not run

- Installation, builds, tests, GUI and notebooks were not run under the skill’s static-review rules. No exports or reproduced figures were generated.
- The external publication and its supplementary materials, historical package revisions, and external benchmark inputs were not retrieved. The review could not verify the full article-to-code mapping or whether external material supplies the benchmark inputs.
