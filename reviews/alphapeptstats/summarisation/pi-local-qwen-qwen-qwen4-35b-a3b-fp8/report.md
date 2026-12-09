---
title: "alphapeptstats — Summarisation: AI-assisted part review"
author: "qpda-review operator (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: alphapeptstats
  part: summarisation
  components:
    - name: alphapeptstats
      repository: https://github.com/MannLabs/alphapeptstats
      version: cfcaf9092a3b45b701d24519ac5be031032f5b06
      commit: cfcaf9092a3b45b701d24519ac5be031032f5b06
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: SUM-STD-DOC
      verdict: "not claimed"
      reason: "The tool implements no summarisation method; it ingests protein-group tables already aggregated by upstream software. See 1."
    - criterion: SUM-UNB-LABELS
      verdict: "not claimed"
      reason: "There is no summarisation step in which group labels could enter; labels enter only the downstream testing part. See 2."
    - criterion: SUM-PRV-LINK
      verdict: "not claimed"
      reason: "The tool does not produce protein values from peptides, so no summarisation link is created or kept. See 3."
    - criterion: SUM-STD-TEST
      verdict: "not claimed"
      reason: "No summarisation method exists to test; loader tests only cover protein-group-level files. See 4."
  features:
    - label: sum or top-N
      status: "not found"
    - label: median polish or Tukey's median polish
      status: "not found"
    - label: MaxLFQ
      status: "not found"
    - label: robust linear model per protein
      status: "not found"
    - label: peptide-level model without summarisation
      status: "unclear"
      implementation: "SpectronautLoader(file, intensity_column=\"F.PeakArea\", index_column=\"PEP.StrippedSequence\"); the GUI's Spectronaut import offers the same columns; downstream statistics are then applied to peptide rows without any summarisation step"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L16-L36 ; https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/options.py#L39-L44"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L83-L95"
      note: "The documentation states peptide-level columns \"can be used\" for Spectronaut and the loaders accept arbitrary intensity/index columns, but the tool offers no peptide-specific model: the statistics are per-feature t-tests, ANOVA and Wald tests applied to whatever matrix is loaded. The DataSet docstring describes the matrix as \"ProteinIDs/ProteinGroups as columns\", the IdHolder docstring says features are \"usually protein groups ... Could be peptides in the future\", and no test exercises peptide-level loading. The code only partly matches the row."
  new_features: []
  defects:
    - summary: "docs/import_data.md states peptide-level analysis is available for Spectronaut, while the IdHolder docstring describes peptide features as a future possibility (\"Could be peptides in the future\")"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/id_holder.py#L49-L55"
  not_run:
    - "Nothing was installed or executed (per the review skill); all evidence is source-traced."
    - "The GUI peptide-level import path was not traced end-to-end: only the GUI option list (options.py) and the loader code were read, not the full GUI import/preprocessing/test flow with a peptide index column."
    - "The contents of the archived test file testfiles/spectronaut/results.tsv.zip were not inspected, so it is not recorded whether the test data contain peptide-level columns."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: alphapeptstats
> Part: summarisation
> Components, each to be cloned at the given version:
> - alphapeptstats: https://github.com/MannLabs/alphapeptstats at cfcaf9092a3b45b701d24519ac5be031032f5b06
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin (<repository>/skills/qpda-review).

# Method

- Components cloned: alphapeptstats at cfcaf9092a3b45b701d24519ac5be031032f5b06
- Commands run, verbatim, with their exit status:
  - `git init -q src/alphapeptstats && git -C src/alphapeptstats fetch -q --depth 1 https://github.com/MannLabs/alphapeptstats cfcaf9092a3b45b701d24519ac5be031032f5b06 && git -C src/alphapeptstats checkout -q --detach FETCH_HEAD && git -C src/alphapeptstats rev-parse HEAD` — 0
  - `ls src/alphapeptstats && ls src/alphapeptstats/alphapeptstats` — 1 (second path does not exist; the package directory is `alphastats`)
  - `grep -rni "protein rollup\|rollup\|summaris\|summariz\|protein_summar\|protein sum" src/alphapeptstats --include="*.py" --include="*.rst" --include="*.md" --include="*.yaml" --include="*.yml" -l` — 1 (no matches)
  - `grep -rni "groupby\|group by" src/alphapeptstats --include="*.py" -l` — 0 (one file: alphastats/tl/differential_expression_analysis.py)
  - `grep -rni "peptide level\|peptide-level\|protein level\|protein-level" src/alphapeptstats -r --include="*.py" --include="*.md" --include="*.rst"` — 0 (one match: docs/import_data.md:88)
  - `grep -rni "rollup\|aggregate\|summar\|groupby\|topn\|top_n" src/alphapeptstats/alphastats/loader/fragpipe_loader.py src/alphapeptstats/alphastats/gui/utils/options.py` — 1 (no matches)
  - `ls src/alphapeptstats/alphastats/loader src/alphapeptstats/nbs` — 0
  - `grep -ni "group_by\|roll_up\|median_polish\|maxlfq" src/alphapeptstats/alphastats/loader/fragpipe_loader.py src/alphapeptstats/alphastats/gui/utils/options.py` — 0 (matches are only the default column name "[sample] MaxLFQ Intensity", i.e. reading an upstream column)
  - `grep -rn "aggregate\|groupby" src/alphapeptstats/alphastats --include="*.py"` — 1 (no matches)
  - `nl -ba src/alphapeptstats/docs/functions.rst` — 0
  - `nl -ba src/alphapeptstats/docs/data_preprocessing.md` — 0
  - `nl -ba src/alphapeptstats/alphastats/loader/mztab_loader.py` (head) — 0
  - `grep -rni "peptide" src/alphapeptstats/alphastats --include="*.py"` — 0
  - `nl -ba src/alphapeptstats/alphastats/loader/spectronaut_loader.py` — 0
  - `grep -rni "peptide" src/alphapeptstats/docs src/alphapeptstats/nbs src/alphapeptstats/README.md src/alphapeptstats/HISTORY.md` — 0
  - `nl -ba src/alphapeptstats/alphastats/loader/generic_loader.py` — 0
  - `nl -ba src/alphapeptstats/alphastats/statistics/differential_expression_analysis.py` (head) — 0
  - `nl -ba src/alphapeptstats/alphastats/statistics/multicova_analysis.py` (head) — 0
  - `grep -n "protein\|Protein" src/alphapeptstats/alphastats/dataset/dataset.py` — 0
  - `grep -rn "class \|def " src/alphapeptstats/alphastats/dataset/preprocessing.py` — 0
  - `nl -ba src/alphapeptstats/alphastats/dataset/dataset.py` lines 40–140 — 0
  - `grep -rni "summar\|rollup\|aggregat\|median polish\|maxlfq\|top n\|topn" src/alphapeptstats/tests src/alphapeptstats/docs src/alphapeptstats/nbs` — 0 (no summarisation-related matches)
  - `ls src/alphapeptstats/docs/api_reference && grep -rni "summar\|rollup\|aggregat" src/alphapeptstats/docs/api_reference` — 1 (no matches)
  - `grep -rn "class \|def " src/alphapeptstats/alphastats/dataset/factory.py` — 0
  - `nl -ba src/alphapeptstats/docs/Introduction.md` (head) — 0
  - `grep -rni "protein" src/alphapeptstats/docs/workflow_example.rst` — 1 (no matches)
  - `nl -ba src/alphapeptstats/docs/workflow_example.rst` — 0
  - `grep -rn "PEP\.\|F.PeakArea\|StrippedSequence" src/alphapeptstats/tests src/alphapeptstats/alphastats/gui` — 0 (matches only in alphastats/gui/utils/options.py:41-42)
  - `nl -ba src/alphapeptstats/alphastats/gui/utils/options.py` lines 1–80 — 0
  - `grep -n "spectronaut\|Spectronaut" src/alphapeptstats/tests/test_loaders.py` — 0
  - `nl -ba src/alphapeptstats/tests/test_loaders.py` lines 1–60 and 180–235 — 0
  - `grep -rn "def \|class " src/alphapeptstats/alphastats/statistics/anova.py src/alphapeptstats/alphastats/statistics/statistic_utils.py` — 0
  - `grep -rni "robust\|huber\|theil\|ransac" src/alphapeptstats/alphastats --include="*.py"` — 0 (only code comments about file-format detection)
  - `nl -ba src/alphapeptstats/docs/import_data.md` lines 40–56 and 55–95 — 0
  - `nl -ba src/alphapeptstats/alphastats/dataset/id_holder.py` lines 44–56 — 0
  - `nl -ba src/alphapeptstats/alphastats/dataset/dataset.py` lines 60–70 — 0
  - `env | grep -i "^PI_"` — 0
  - `nl -ba src/alphapeptstats/alphastats/loader/mztab_loader.py` lines 26–35 — 0
  - `grep -m1 '"version"' .../pi-coding-agent/package.json` — 0
  - `grep -rn "protein\|Protein" src/alphapeptstats/alphastats/gui/utils/import_helper.py` and `grep -c "" .../gui/utils/analysis.py` — 0
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

AlphaPeptStats does not roll precursor or peptide values up to proteins: every loader ingests a protein-group-level table that has already been aggregated by the upstream quantification software (MaxQuant `proteinGroups.txt`, DIA-NN `report_final.pg_matrix.tsv`, FragPipe `combined_protein.tsv`, Spectronaut `PG.*`, mzTab protein table), and the whole downstream analysis operates on that matrix. The only trace of the summarisation part is that peptide-level columns can be loaded for Spectronaut and analysed without summarisation, though no peptide-specific model is offered. Consequently all four criteria are "not claimed", four of five feature rows are "not found", and one row is "unclear".

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| SUM-STD-DOC | not claimed | No summarisation method is implemented or documented. See 1. |
| SUM-UNB-LABELS | not claimed | No summarisation step exists; group labels enter only downstream testing. See 2. |
| SUM-PRV-LINK | not claimed | No protein value is produced from peptides, so no link is created. See 3. |
| SUM-STD-TEST | not claimed | No summarisation method to test; loader tests cover protein-group files only. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| sum or top-N | not found | |
| median polish or Tukey's median polish | not found | |
| MaxLFQ | not found | |
| robust linear model per protein | not found | |
| peptide-level model without summarisation | unclear | [SpectronautLoader with peptide columns](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L16-L36), [GUI options](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/options.py#L39-L44), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L83-L95) — peptide-level data can be loaded and analysed without summarisation, but no peptide-level model exists; see the note in the YAML header. |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| none | |

# Details

## 1. SUM-STD-DOC: no summarisation method is documented

The part covers rolling precursor or peptide values up to proteins. I searched the documentation (`README.md`, `docs/Introduction.md`, `docs/import_data.md`, `docs/data_preprocessing.md`, `docs/functions.rst`, `docs/api_reference/`, `nbs/`) and the code (`alphastats/loader/`, `alphastats/dataset/`, `alphastats/statistics/`, `alphastats/multicova/`) for any summarisation method (sum/top-N, median polish, MaxLFQ, robust regression per protein) and found none. The documented design is the opposite: the tool imports tables that the upstream software has already aggregated to protein level. The documentation states that for MaxQuant "the `proteinGroups.txt` file, containing the aggregated protein intensities is sufficient", and the loaders point at DIA-NN's `report_final.pg_matrix.tsv`, FragPipe's `combined_protein.tsv`, Spectronaut's `PG.ProteinGroups`/`PG.Quantity` and mzTab's protein table. The `DataSet` docstring confirms that all computations are performed on a matrix with "ProteinIDs/ProteinGroups as columns". Since the tool offers no summarisation method, there is nothing to document with a primary reference and assumptions, and the criterion is "not claimed".

- [docs/import_data.md, MaxQuant section](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L50-L51)
- [docs/import_data.md, DIA-NN and FragPipe sections](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L63-L81)
- [alphastats/dataset/dataset.py, DataSet docstring](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L64-L67)
- [alphastats/gui/utils/options.py, GUI import options](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/options.py#L9-L56)

## 2. SUM-UNB-LABELS: no summarisation step in which labels could enter

The criterion asks whether summarisation uses group labels. There is no summarisation step in this tool: the imported matrix is protein-group-level and preprocessing (contamination removal, normalisation, imputation, sample removal — `alphastats/dataset/preprocessing.py`) and statistics operate on rows of that matrix. Group labels enter only in the downstream testing entry points (`DifferentialExpressionAnalysis(group1, group2, column)`, `anova`, `ancova`), which belong to the differential-expression part. Because the tool does not do this part, the criterion is "not claimed".

- [alphastats/dataset/dataset.py, DataSet docstring](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L64-L67)
- [alphastats/statistics/differential_expression_analysis.py, group labels enter the test constructor](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L16-L48)

## 3. SUM-PRV-LINK: no peptide-to-protein link is produced

The criterion asks whether each protein value keeps the link to the precursors or peptides that produced it. Since the tool never produces protein values from peptides, no such link can be created. The only identifier mapping in the tool is `IdHolder`, which maps protein groups (features) to proteins and genes parsed from the index column of the imported table — a mapping between protein-group identifiers, not between peptides and the protein values computed from them. Its docstring explicitly describes features as "usually protein groups" and says peptides "could be" features "in the future". The loaders keep whatever columns the upstream file has (e.g. MaxQuant's peptide-count columns) but the tool neither creates nor reasons about peptide-to-protein provenance. The criterion is "not claimed".

- [alphastats/dataset/id_holder.py, IdHolder docstring](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/id_holder.py#L49-L55)
- [alphastats/dataset/dataset.py, IdHolder initialised from the matrix columns and index](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L112-L118)

## 4. SUM-STD-TEST: no summarisation method to test

The criterion asks that summarisation methods be tested against known results and edge cases (single peptide, all missing). No summarisation method exists, so there is nothing of the kind to test. The test suite (`tests/test_loaders.py`, `tests/test_dataset.py`, ...) exercises the loaders on protein-group-level files; the Spectronaut loader tests load the default protein-group columns and do not cover peptide-level loading. The criterion is "not claimed".

- [tests/test_loaders.py, TestSpectronautLoader](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_loaders.py#L188-L220)
- [docs/import_data.md, Spectronaut defaults](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L83-L95)

# Defects noticed

- The documentation in `docs/import_data.md` states that peptide-level analysis is available for Spectronaut ("For an ananlysis on a peptide level the \"F.PeakArea\" and the peptide sequences (\"PEP.StrippedSequence\") can be used", [docs/import_data.md#L88](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L83-L95)), while the `IdHolder` docstring in code describes peptide features as a future possibility ("Could be peptides in the future", [alphastats/dataset/id_holder.py#L49-L55](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/id_holder.py#L49-L55)). This is a mild inconsistency between the documented design and the code documentation; it does not change any verdict.

# Not run

- Nothing was installed or executed (per the review skill); tests were read, not run.
- The GUI peptide-level import path was not traced end-to-end: only the GUI option list (`alphastats/gui/utils/options.py`) and the loader code were read, not the full GUI flow with a peptide index column through preprocessing and testing.
- The contents of `testfiles/spectronaut/results.tsv.zip` were not inspected, so it is not recorded whether the test data contain peptide-level columns.