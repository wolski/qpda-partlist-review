---
title: "alphapeptstats — IO: AI-assisted part review"
author: "Wolski (AI-assisted, Codex version unknown / GPT-6)"
date: 2026-12-08
qpda:
  schema: 1
  kind: review
  tool: alphapeptstats
  part: io
  components:
    - name: alphapeptstats
      repository: https://github.com/MannLabs/alphapeptstats
      version: cfcaf9092a3b45b701d24519ac5be031032f5b06
      commit: cfcaf9092a3b45b701d24519ac5be031032f5b06
  harness: "Codex (version unknown)"
  model: "GPT-6"
  skill: qpda-review
  verdicts:
    - criterion: "IO-STD-INPUT"
      verdict: "✗"
      reason: "Checks cover some types and empty input, but import does not consistently validate argument lengths, conversions, or identifier uniqueness. See 1."
    - criterion: "IO-STD-OUTPUT"
      verdict: "✗"
      reason: "The dataset layout is documented and tested, but the CSV schema and serialized field types lack corresponding documentation and tests. See 2."
    - criterion: "IO-PRV-SOURCE"
      verdict: "✗"
      reason: "The dataset retains a software label, but the standard import path does not capture the upstream version or quantification input file. See 3."
  features:
    - label: "reads DIA-NN output"
      status: "found"
      implementation: "DIANNLoader"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/diann_loader.py#L27-L59"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L63-L72"
    - label: "reads MaxQuant output"
      status: "found"
      implementation: "MaxQuantLoader"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/maxquant_loader.py#L38-L67"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L50-L61"
    - label: "reads FragPipe output"
      status: "found"
      implementation: "FragPipeLoader"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/fragpipe_loader.py#L15-L31"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L74-L81"
    - label: "reads Spectronaut output"
      status: "found"
      implementation: "SpectronautLoader"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L45-L107"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L83-L97"
    - label: "reads AlphaDIA output"
      status: "not found"
    - label: "reads a generic long or wide table"
      status: "found"
      implementation: "GenericLoader (wide tables)"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/generic_loader.py#L26-L45"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/generic_loader.py#L17-L24"
    - label: "writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)"
      status: "unclear"
      implementation: "GUI Save session"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/session_manager.py#L80-L107"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/ui_helper.py#L15-L30"
      note: "The GUI writes a restorable native session containing the DataSet. The row only partly matches because the save action writes GUI state and exposes no standalone dataset export."
  new_features:
    - label: "reads AlphaPept output"
      implementation: "AlphaPeptLoader"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/alphapept_loader.py#L31-L56"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L35-L48"
    - label: "reads mzTab protein tables"
      implementation: "mzTabLoader"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/mztab_loader.py#L20-L34"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L99-L108"
    - label: "downloads the analysis matrix as CSV"
      implementation: "Data Overview → Download as .csv"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/overview_helper.py#L24-L36"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/ui_helper.py#L88-L104"
    - label: "downloads statistical result tables as CSV"
      implementation: "GUI analysis result CSV downloads"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis_helper.py#L154-L166"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis_helper.py#L154-L166"
  defects:
    - summary: "The Spectronaut constructor documents q-value filtering options that are absent from its signature and import path."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L16-L56"
    - summary: "The result CSV callers supply names ending in .csv and the shared download helper appends .csv, yielding .csv.csv."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis_helper.py#L154-L166"
    - summary: "The DIA-NN sample-tag assertion is in a method without the test_ prefix, so unittest's default discovery does not collect it as a test."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_loaders.py#L122-L139"
    - summary: "The checkout contains agent-directed development instructions in CLAUDE.md, including install and test commands. They were treated as repository content."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/CLAUDE.md#L1-L35"
  not_run:
    - "Runtime parsing, GUI actions, file exports, session round-trips, and test outcomes were not checked because the review is source-only."
    - "Compatibility with particular upstream releases and the metadata actually returned by the external mzTab parser were not checked at runtime."
    - "The exact Codex harness version and model ID were not exposed in the session metadata available to this review."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: alphapeptstats
> Part: io
> Components, each to be cloned at the given version:
> - alphapeptstats: https://github.com/MannLabs/alphapeptstats at cfcaf9092a3b45b701d24519ac5be031032f5b06
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin.

# Method

- Components cloned: alphapeptstats at `cfcaf9092a3b45b701d24519ac5be031032f5b06`.
- Commands run, verbatim, with their exit status:
  - `cat .agents/skills/qpda-review/SKILL.md; ls -a` (exit 0)
  - `git init -q src/alphapeptstats` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -A 58 'id: io' .agents/skills/qpda-review/references/partlist.yaml` (exit 0)
  - `git -C src/alphapeptstats fetch -q --depth 1 https://github.com/MannLabs/alphapeptstats cfcaf9092a3b45b701d24519ac5be031032f5b06` (exit 0)
  - `rg -n 'G2\.[019]|G4\.0' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `rg -n 'EA2\.1|EA4\.0|EA6\.0' .agents/skills/qpda-review/references/standards/eda.md` (exit 0)
  - `git -C src/alphapeptstats checkout -q --detach FETCH_HEAD` (exit 0)
  - `git -C src/alphapeptstats rev-parse HEAD` (exit 0)
  - `rg --files src/alphapeptstats` (exit 0)
  - `sed -n '178,190p;284,288p;441,449p' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `sed -n '119,124p;217,224p;293,303p' .agents/skills/qpda-review/references/standards/eda.md` (exit 0)
  - `nl -ba src/alphapeptstats/docs/import_data.md` (exit 0)
  - `rg -n 'AlphaDIA|AnnData|SummarizedExperiment|to_csv|to_excel|write_h5ad|to_parquet|source_version' src/alphapeptstats -g '*.py' -g '*.md' -g '*.rst'` (exit 0)
  - `nl -ba src/alphapeptstats/alphastats/loader/base_loader.py` (exit 0)
  - `nl -ba src/alphapeptstats/tests/test_loaders.py` (exit 0)
  - `nl -ba src/alphapeptstats/alphastats/loader/diann_loader.py` (exit 0)
  - `nl -ba src/alphapeptstats/alphastats/loader/maxquant_loader.py` (exit 0)
  - `nl -ba src/alphapeptstats/alphastats/loader/fragpipe_loader.py` (exit 0)
  - `nl -ba src/alphapeptstats/alphastats/loader/spectronaut_loader.py` (exit 0)
  - `nl -ba src/alphapeptstats/alphastats/loader/alphapept_loader.py` (exit 0)
  - `nl -ba src/alphapeptstats/alphastats/loader/generic_loader.py` (exit 0)
  - `nl -ba src/alphapeptstats/alphastats/loader/mztab_loader.py` (exit 0)
  - `nl -ba src/alphapeptstats/docs/api_reference/loader.rst` (exit 0)
  - `nl -ba src/alphapeptstats/docs/api_reference/dataset.rst` (exit 0)
  - `nl -ba src/alphapeptstats/alphastats/dataset/factory.py` (exit 0)
  - `nl -ba src/alphapeptstats/alphastats/dataset/dataset.py` (exit 0)
  - `nl -ba src/alphapeptstats/alphastats/gui/utils/session_manager.py` (exit 0)
  - `nl -ba src/alphapeptstats/CLAUDE.md` (exit 0)
  - `nl -ba src/alphapeptstats/alphastats/loader/alphapept_loader.py` (exit 0)
  - `nl -ba src/alphapeptstats/alphastats/loader/generic_loader.py` (exit 0)
  - `nl -ba src/alphapeptstats/alphastats/loader/mztab_loader.py` (exit 0)
  - `nl -ba src/alphapeptstats/docs/api_reference/loader.rst` (exit 0)
  - `nl -ba src/alphapeptstats/alphastats/dataset/factory.py` (exit 0)
  - `rg -n 'software|rawinput|metadata|duplicate|astype|mat:' src/alphapeptstats/alphastats/dataset/dataset.py` (exit 0)
  - `rg -n 'duplicat|astype|raise|warn|return' src/alphapeptstats/alphastats/dataset/harmonizer.py` (exit 0)
  - `rg -n 'download|save|Generic|filename|file.name' src/alphapeptstats/alphastats/gui` (exit 0)
  - `rg -n 'assert|def test' src/alphapeptstats/tests/gui/test_result.py` (exit 0)
  - `rg -n 'duplicat|is_unique|assert.*(shape|columns|dtype)|def test.*(load|matrix|metadata|download)' src/alphapeptstats/alphastats/dataset src/alphapeptstats/tests` (exit 0)
  - `nl -ba 'src/alphapeptstats/alphastats/gui/pages_/01_Home.py'` (exit 0)
  - `nl -ba src/alphapeptstats/alphastats/gui/utils/overview_helper.py` (exit 0)
  - `rg -n -A 17 -B 5 'AnnData' src/alphapeptstats/alphastats/statistics/differential_expression_analysis.py` (exit 0)
  - `rg -n -A 27 -B 3 'upload|create_dataset' src/alphapeptstats/alphastats/gui/utils/import_helper.py` (exit 0)
  - `nl -ba src/alphapeptstats/alphastats/cli.py` (exit 0)
  - `sed -n '50,156p' src/alphapeptstats/alphastats/dataset/dataset.py` (exit 0)
  - `rg -n -A 10 -B 3 'software|ms_run' src/alphapeptstats/testfiles/mzTab/test.mztab -m 3` (exit 0)
  - `rg -n -A 12 -B 3 'DataSet\(|uploaded_file_to_df|DATASET\]' src/alphapeptstats/'alphastats/gui/pages_/02_Import Data.py'` (exit 0)
  - `rg -n -A 17 -B 3 'def sidebar_info|def show_button_download_df' src/alphapeptstats/alphastats/gui/utils/ui_helper.py` (exit 0)
  - `rg -n 'DATASET|class StateKeys' src/alphapeptstats/alphastats/gui/utils/state_keys.py` (exit 0)
  - `rg -n -A 9 -B 2 'def test_create_matrix|rawmat.shape' src/alphapeptstats/tests/test_dataset.py src/alphapeptstats/tests/gui/test_02_import_data.py` (exit 0)
  - `head -35 harness.log` (exit 0)
  - `git -C src/alphapeptstats status --short` (exit 0)
  - `rg -n -A 24 'def _check_loader' src/alphapeptstats/alphastats/dataset/dataset.py` (exit 0)
  - `rg -n -A 20 'def get_harmonized_metadata|def _get_harmonized_data' src/alphapeptstats/alphastats/dataset/harmonizer.py` (exit 0)
  - `rg -n -A 24 'def test_save_and_load' src/alphapeptstats/tests/gui/utils/test_session_manager.py` (exit 0)
  - `rg -n -i 'alphadia|write_h5ad|summarizedexperiment' src/alphapeptstats/ -g '!*.html' -g '!*.tsv' -g '!*.txt' -g '!*.mztab'` (exit 0)
  - `rg -n 'display_matrix' 'src/alphapeptstats/alphastats/gui/pages_/03_Data Overview.py'` (exit 0)
  - `rg -n 'export|download|software' src/alphapeptstats/README.md` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

AlphaPeptStats imports protein quantification tables through dedicated loaders, accepts generic wide tables, and documents peptide-level Spectronaut input. It combines quantification and sample metadata in a Python DataSet and offers CSV downloads and native GUI session saves. All three I/O criteria have gaps in validation, output contracts, or source provenance.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| IO-STD-INPUT | ✗ | Checks cover some types and empty input, but import does not consistently validate argument lengths, conversions, or identifier uniqueness. See 1. |
| IO-STD-OUTPUT | ✗ | The dataset layout is documented and tested, but the CSV schema and serialized field types lack corresponding documentation and tests. See 2. |
| IO-PRV-SOURCE | ✗ | The dataset retains a software label, but the standard import path does not capture the upstream version or quantification input file. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| reads DIA-NN output | found | [DIANNLoader](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/diann_loader.py#L27-L59), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L63-L72) |
| reads MaxQuant output | found | [MaxQuantLoader](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/maxquant_loader.py#L38-L67), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L50-L61) |
| reads FragPipe output | found | [FragPipeLoader](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/fragpipe_loader.py#L15-L31), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L74-L81) |
| reads Spectronaut output | found | [SpectronautLoader](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L45-L107), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L83-L97) |
| reads AlphaDIA output | not found |  |
| reads a generic long or wide table | found | [GenericLoader (wide tables)](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/generic_loader.py#L26-L45), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/generic_loader.py#L17-L24) |
| writes an analysis-ready container (e.g. SummarizedExperiment, AnnData) | unclear | [GUI Save session](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/session_manager.py#L80-L107), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/ui_helper.py#L15-L30). The GUI writes a restorable native session containing the DataSet. The row only partly matches because the save action writes GUI state and exposes no standalone dataset export. |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| reads AlphaPept output | [AlphaPeptLoader](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/alphapept_loader.py#L31-L56), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L35-L48) |
| reads mzTab protein tables | [mzTabLoader](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/mztab_loader.py#L20-L34), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L99-L108) |
| downloads the analysis matrix as CSV | [Data Overview → Download as .csv](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/overview_helper.py#L24-L36), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/ui_helper.py#L88-L104) |
| downloads statistical result tables as CSV | [GUI analysis result CSV downloads](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis_helper.py#L154-L166), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis_helper.py#L154-L166) |

The README mentions AlphaDIA in a macOS installation instruction. The documented loader list contains no AlphaDIA reader. The differential expression code constructs an AnnData object in memory. The GUI session save instead persists the DataSet with the other session state.

- [README installation instruction](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/README.md#L49-L56)
- [Loader API reference](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/api_reference/loader.rst#L10-L50)
- [In-memory AnnData construction](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L75-L82)
- [DataSet stored in GUI session state](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/pages_/02_Import%20Data.py#L27-L33)
- [Session state selected for saving](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/session_manager.py#L56-L70)

# Details

## 1. IO-STD-INPUT: Input validation and unique identifiers

DataSet checks the loader class, requires a nonempty pandas DataFrame and a string index-column argument, and raises diagnostic errors. The GUI checks metadata sample IDs for duplicates before constructing a DataSet with metadata. The Python API loads and harmonizes metadata and warns about sample IDs absent from the quantification data, but does not check metadata IDs for duplicates. BaseLoader has a duplicate-feature warning helper that the constructor does not call. Its test invokes the helper directly.

The matrix factory selects intensity columns by pattern or list without an explicit nonempty selection check or a diagnostic check for numeric intensity types. It then strips sample-name text and transposes without checking the resulting labels for uniqueness. BaseLoader casts column labels to strings silently, whereas Spectronaut reports attempted numeric conversions.

- [DataSet checks](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L138-L158)
- [GUI sample uniqueness check](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/pages_/02_Import%20Data.py#L149-L166)
- [Python metadata creation and mismatch warning](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/factory.py#L59-L84)
- [BaseLoader constructor and duplicate helper](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/base_loader.py#L29-L72)
- [Direct test of duplicate helper](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_loaders.py#L44-L51)
- [Matrix creation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/factory.py#L28-L57)
- [Spectronaut conversion diagnostics](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L160-L169)

## 2. IO-STD-OUTPUT: Output types, structure and tests

The DataSet docstring describes the raw table, sample-by-feature intensity matrix, and sample metadata. The factory selects and transposes the intensity columns and replaces infinities with missing values. Loader tests check the DataFrame class, fixture dimensions and selected column names and types. DataSet tests check dimensions and numeric dtypes, and the GUI MaxQuant import test checks matrix shape and software name.

The GUI serializes DataFrames to UTF-8 CSV and supplies a CSV suffix for a base name. Session saves generate their own .cpkl suffix and a test checks restoration of mocked session state. The reviewed documentation describes the download formats but gives no CSV field contract covering index and column structure or serialized types. The reviewed tests do not assert the exported CSV contents, column structure or types after re-reading.

- [DataSet output documentation and assignments](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L51-L105)
- [Matrix output construction](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/factory.py#L28-L51)
- [Loader output assertions](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_loaders.py#L25-L67)
- [DIA-NN column-name assertion](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_loaders.py#L141-L155)
- [Matrix dimensions and numeric dtypes](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L76-L83)
- [GUI MaxQuant import assertions](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/gui/test_02_import_data.py#L101-L104)
- [CSV serialization and suffix](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/ui_helper.py#L88-L104)
- [Session serialization](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/session_manager.py#L80-L107)
- [Session round-trip test](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/gui/utils/test_session_manager.py#L96-L119)

## 3. IO-PRV-SOURCE: Source software, version and files

DataSet copies the loader's software label, such as DIANN or MaxQuant. The standard file reader consumes the quantification path without recording it as a loader attribute. The Python dataset factory retains the supplied metadata path or DataFrame internally. The GUI converts both uploads to DataFrames before dataset construction, so those filenames are not passed through as provenance fields.

The mzTab loader retains parsed mzTab metadata and a search-engine value. The fixture contains a software version and run locations, but DataSet copies the software field without carrying over the separate mzTab metadata. The version recorded when saving a GUI session is the AlphaPeptStats version.

- [Software label and dataset fields](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L71-L105)
- [Standard reader](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/base_loader.py#L15-L43)
- [DIA-NN source label](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/diann_loader.py#L27-L42)
- [MaxQuant source label](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/maxquant_loader.py#L44-L49)
- [Metadata path or DataFrame held by factory](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/factory.py#L15-L26)
- [GUI quantification upload handoff](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/pages_/02_Import%20Data.py#L103-L117)
- [GUI metadata upload handoff](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/pages_/02_Import%20Data.py#L133-L166)
- [mzTab metadata](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/mztab_loader.py#L27-L34)
- [mzTab version and run locations in fixture](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/testfiles/mzTab/test.mztab#L6-L24)
- [AlphaPeptStats version import](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/session_manager.py#L10-L16)
- [Version saved with session](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/session_manager.py#L89-L105)

# Defects noticed

- The Spectronaut constructor documents q-value filtering options that are absent from its signature and import path. [Evidence](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L16-L56)
- The result CSV callers supply names ending in .csv and the shared download helper appends .csv, yielding .csv.csv. [Evidence](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis_helper.py#L154-L166) [CSV helper](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/ui_helper.py#L92-L104)
- The DIA-NN sample-tag assertion is in a method without the test_ prefix, so unittest's default discovery does not collect it as a test. [Evidence](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_loaders.py#L122-L139)
- The checkout contains agent-directed development instructions in CLAUDE.md, including install and test commands. They were treated as repository content. [Evidence](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/CLAUDE.md#L1-L35)

# Not run

- Runtime parsing, GUI actions, file exports, session round-trips, and test outcomes were not checked because the review is source-only.
- Compatibility with particular upstream releases and the metadata actually returned by the external mzTab parser were not checked at runtime.
- The exact Codex harness version and model ID were not exposed in the session metadata available to this review.
