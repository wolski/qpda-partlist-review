---
title: "alphapeptstats — Summarisation: AI-assisted part review"
author: "Codex (AI-assisted, Codex CLI version unavailable / GPT-6)"
date: 2026-12-08
qpda:
  schema: 1
  kind: review
  tool: alphapeptstats
  part: summarisation
  components:
    - name: "alphapeptstats"
      repository: "https://github.com/MannLabs/alphapeptstats"
      version: "cfcaf9092a3b45b701d24519ac5be031032f5b06"
      commit: "cfcaf9092a3b45b701d24519ac5be031032f5b06"
  harness: "Codex CLI (version unavailable)"
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: "SUM-STD-DOC"
      verdict: "not claimed"
      reason: "Method references and assumptions"
    - criterion: "SUM-UNB-LABELS"
      verdict: "not claimed"
      reason: "Use of group labels"
    - criterion: "SUM-PRV-LINK"
      verdict: "not claimed"
      reason: "Protein-value provenance"
    - criterion: "SUM-STD-TEST"
      verdict: "not claimed"
      reason: "Known results and edge cases"
  features:
    - label: "sum or top-N"
      status: "not found"
    - label: "median polish or Tukey's median polish"
      status: "not found"
    - label: "MaxLFQ"
      status: "not found"
    - label: "robust linear model per protein"
      status: "not found"
    - label: "peptide-level model without summarisation"
      status: "unclear"
      implementation: "SpectronautLoader with PEP.StrippedSequence and F.PeakArea, then DataSet.diff_expression_analysis"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L149-L195"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L83-L97"
      note: "The documented input preserves peptide identifiers and the generic t-test works per matrix feature. No dedicated peptide model for protein-level inference was found."
  new_features: []
  defects:
    - summary: "The Spectronaut loader docstring describes q-value filtering options that are absent from the constructor signature."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L16-L36"
    - summary: "CLAUDE.md contains repository-local instructions addressed to a coding agent. They were treated as source material and were not followed."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/CLAUDE.md#L1-L35"
  not_run:
    - "Runtime behavior and test outcomes were not checked because qpda-review requires source inspection only. No package, dependencies, scripts, notebooks, or tests were installed or executed."
    - "The upstream algorithms and contributor provenance for imported protein values were outside the pinned component and were not checked."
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

qpda-review, from local plugin.

# Method

- Components cloned: alphapeptstats at `cfcaf9092a3b45b701d24519ac5be031032f5b06`.
- Commands run, verbatim, with their exit status:

  - `cat .agents/skills/qpda-review/SKILL.md; ls -a` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -A 42 'id: summarisation' .agents/skills/qpda-review/references/partlist.yaml` (exit 0)
  - `git init -q src/alphapeptstats` (exit 0)
  - `head -35 harness.log` (exit 0)
  - `rg -n 'G1\.0|G1\.3|G5\.4|G5\.8[ac]' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `git -C src/alphapeptstats fetch -q --depth 1 https://github.com/MannLabs/alphapeptstats cfcaf9092a3b45b701d24519ac5be031032f5b06` (exit 0)
  - `git -C src/alphapeptstats checkout -q --detach FETCH_HEAD` (exit 0)
  - `sed -n '60,66p;110,117p;484,502p;522,536p' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `git -C src/alphapeptstats rev-parse HEAD` (exit 0)
  - `git -C src/alphapeptstats ls-files` (exit 0)
  - `rg -in 'summaris|summariz|roll.?up|maxlfq|median polish|top.?n|peptide.level|precursor.level|fragpipe|directlfq' src/alphapeptstats -g '*.py' -g '*.rst' -g '*.md' -g '*.toml'` (exit 0)
  - `nl -ba src/alphapeptstats/docs/import_data.md` (exit 0)
  - `rg -n 'def |pivot|groupby|aggfunc' src/alphapeptstats/alphastats/dataset/dataset.py src/alphapeptstats/alphastats/loader src/alphapeptstats/alphastats/dataset/harmonizer.py` (exit 0)
  - `nl -ba src/alphapeptstats/alphastats/loader/spectronaut_loader.py` (exit 0)
  - `nl -ba src/alphapeptstats/CLAUDE.md` (exit 0)
  - `rg -in 'peptide|precursor|aggregate|roll.?up|maxlfq|median.polish' src/alphapeptstats/alphastats src/alphapeptstats/tests src/alphapeptstats/docs -g '!*.html' -g '!*.txt'` (exit 0)
  - `rg -A 20 -in 'summarisation' .agents/skills/qpda-review/references/features.md` (exit 0)
  - `nl -ba src/alphapeptstats/alphastats/dataset/utils.py` (exit 0)
  - `nl -ba src/alphapeptstats/alphastats/loader/fragpipe_loader.py` (exit 0)
  - `nl -ba src/alphapeptstats/alphastats/dataset/statistics.py` (exit 0)
  - `rg -n 'Spectronaut|FragPipe|test_create_matrix|test_.*mat|test_.*expression' src/alphapeptstats/tests/test_loaders.py src/alphapeptstats/tests/test_dataset.py` (exit 0)
  - `nl -ba src/alphapeptstats/docs/data_preprocessing.md` (exit 0)
  - `nl -ba src/alphapeptstats/alphastats/cli.py` (exit 0)
  - `rg -n -C 7 'def .*mat|\.T|duplicat|def preprocess' src/alphapeptstats/alphastats/dataset/factory.py src/alphapeptstats/alphastats/dataset/preprocessing.py` (exit 0)
  - `sed -n -e '20,50p' -e '174,215p' src/alphapeptstats/tests/test_loaders.py` (exit 0)
  - `rg -n -A 19 'def test_create_matrix|class TestFragPipeDataSet|class TestSpectronautDataSet' src/alphapeptstats/tests/test_dataset.py` (exit 0)
  - `rg -n -C 4 'def .*test|\.items\(|\.columns|method ==' src/alphapeptstats/alphastats/statistics/differential_expression_analysis.py` (exit 0)
  - `rg -n -i 'roll.?up|summari[sz]ation|median.polish|maxlfq|pep\.strippedsequence' src/alphapeptstats/nbs src/alphapeptstats/docs/workflow_mq.html -o` (exit 0)
  - `rg -n 'def |st\.(selectbox|checkbox)|preprocess\(' 'src/alphapeptstats/alphastats/gui/pages_/04_Preprocessing.py' src/alphapeptstats/alphastats/gui/utils/preprocessing_helper.py` (exit 0)
  - `rg -n -i 'rollup' src/alphapeptstats/nbs/ramus_2016.ipynb` (exit 0)
  - `rg -n -A 25 'def create_matrix_from_rawinput' src/alphapeptstats/alphastats/dataset/factory.py` (exit 0)
  - `rg -n -A 53 'def _generic_ttest' src/alphapeptstats/alphastats/statistics/differential_expression_analysis.py` (exit 0)
  - `rg -n -A 30 'def _get_init_dataset|def diff_expression_analysis' src/alphapeptstats/alphastats/dataset/dataset.py` (exit 0)
  - `rg -n -A 30 'def preprocess' src/alphapeptstats/alphastats/dataset/preprocessing.py` (exit 0)
  - `rg -n 'version|model' .agents -g '*.toml' -g '*.json'` (exit 1)
  - `rg -n -A 23 'def __init__' src/alphapeptstats/alphastats/loader/base_loader.py` (exit 0)
  - `rg -n -A 12 'def _load_evidence' src/alphapeptstats/alphastats/loader/maxquant_loader.py` (exit 0)
  - `rg -n -i 'top[ _-]?[0-9n]|median[ _-]?polish|rlm\(|robust linear|groupby\(|\.agg\(' src/alphapeptstats/alphastats src/alphapeptstats/tests -g '*.py'` (exit 1)
  - `rg -n -A 16 'def get_harmonized_rawinput' src/alphapeptstats/alphastats/dataset/harmonizer.py` (exit 0)
  - `git -C src/alphapeptstats status --short` (exit 0)

- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

AlphaPeptStats imports protein and protein-group intensities, including MaxLFQ values already present in FragPipe files. The Spectronaut loader also accepts a peptide identifier for downstream analysis. The four criteria are marked “not claimed” because the pinned component offers no peptide-to-protein summarisation step.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| SUM-STD-DOC | not claimed | Method references and assumptions |
| SUM-UNB-LABELS | not claimed | Use of group labels |
| SUM-PRV-LINK | not claimed | Protein-value provenance |
| SUM-STD-TEST | not claimed | Known results and edge cases |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| sum or top-N | not found |  |
| median polish or Tukey's median polish | not found |  |
| MaxLFQ | not found |  |
| robust linear model per protein | not found |  |
| peptide-level model without summarisation | unclear | [Spectronaut peptide input](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L83-L97), [matrix construction](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/factory.py#L28-L51), and [per-feature t-test](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L149-L195). The documented input preserves peptide identifiers and the generic t-test works per matrix feature. No dedicated peptide model for protein-level inference was found. |

New features (no row yet):

none

# Details

## 1. SUM-STD-DOC: No in-tool roll-up method is documented or implemented. See 1.

The import guide starts from upstream protein intensities, explicitly describing the MaxQuant input as already aggregated. The preprocessing guide lists the available operations. The FragPipe constructor passes its MaxLFQ column pattern and protein identifier to the base loader, which reads an existing table. The documentation standards therefore have no in-tool roll-up method to assess.

- [Import guide](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L23-L28)
- [MaxQuant and DIA-NN inputs](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L50-L71)
- [Preprocessing scope](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L3-L14)
- [FragPipe constructor](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/fragpipe_loader.py#L10-L31)
- [Base loader reads the input table](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/base_loader.py#L15-L38)

## 2. SUM-UNB-LABELS: There is no in-tool roll-up whose use of group labels can be judged. See 2.

Spectronaut deduplicates on the configured identifier and intensity columns, adding the sample identifier for long input. Its pivot uses sample names and the selected feature identifier. The dataset factory selects and transposes intensity columns, and dataset initialization creates metadata after making the matrix. Experimental groups enter the per-feature differential expression test through metadata, at the testing step.

- [Spectronaut pivot and deduplication](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L86-L126)
- [Matrix construction](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/factory.py#L28-L51)
- [Dataset initialization](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L120-L135)
- [Group selection in the t-test](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L149-L182)

## 3. SUM-PRV-LINK: The workflow imports protein values and does not produce roll-up values with contributors to trace. See 3.

The output of matrix creation is a samples-by-features matrix built from the selected input intensities. The MaxQuant loader can store an evidence table separately and checks for matching sample names. The matrix construction consumes the intensity table and does not generate a per-protein-value list of contributing peptides or precursors.

- [Pre-aggregated MaxQuant input](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L50-L54)
- [Optional evidence reader](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/maxquant_loader.py#L69-L80)
- [Matrix construction and return values](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/factory.py#L28-L51)

## 4. SUM-STD-TEST: The tests cover import and matrix properties. There is no in-tool roll-up to test. See 4.

The FragPipe and Spectronaut dataset fixtures load existing quantification tables. The shared matrix test asserts shape and numeric dtypes. The Spectronaut loader tests exercise inputs including a decimal-format fixture. These tests concern reading and assembling the input matrix. There is no roll-up implementation to assess for fixed expected outputs, single-peptide input, or all-missing peptide values.

- [FragPipe and Spectronaut fixtures](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L925-L957)
- [Shared matrix assertions](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L76-L83)
- [Spectronaut loader tests](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_loaders.py#L188-L213)

# Defects noticed

- The Spectronaut loader docstring describes q-value filtering options that are absent from the constructor signature. [Source](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L16-L36)
- CLAUDE.md contains repository-local instructions addressed to a coding agent. They were treated as source material and were not followed. [Source](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/CLAUDE.md#L1-L35)

# Not run

- Runtime behavior and test outcomes were not checked because qpda-review requires source inspection only. No package, dependencies, scripts, notebooks, or tests were installed or executed.
- The upstream algorithms and contributor provenance for imported protein values were outside the pinned component and were not checked.
