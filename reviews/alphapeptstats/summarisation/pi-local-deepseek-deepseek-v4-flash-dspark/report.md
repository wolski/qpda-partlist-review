---
title: "alphapeptstats — Summarisation: AI-assisted part review"
author: "Reviewer (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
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
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: SUM-STD-DOC
      verdict: "not claimed"
      reason: "No summarisation method is documented or implemented. See 1."
    - criterion: SUM-UNB-LABELS
      verdict: "not claimed"
      reason: "There is no summarisation step, so no group labels can enter one. See 2."
    - criterion: SUM-PRV-LINK
      verdict: "not claimed"
      reason: "No protein values are produced by rolling up, so no precursor/peptide link is recorded. See 3."
    - criterion: SUM-STD-TEST
      verdict: "not claimed"
      reason: "No summarisation methods exist to be tested. See 4."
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
      implementation: "SpectronautLoader with intensity_column='F.PeakArea', index_column='PEP.StrippedSequence'"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L18-L35"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L88-L88"
      note: "Documentation allows a peptide-level analysis for Spectronaut and the loader/DEA treat matrix columns as features, but there is no peptide-level statistical model (peptides are tested as independent features in the same t-test/Wald framework) and no test covers it; the IdHolder docstring notes peptide features as a future possibility."
  new_features: []
  defects: []
  not_run:
    - "Nothing of the tool was installed or executed; tests were read, not run. The peptide-level Spectronaut analysis path was not exercised because the tool's code is not run in this review."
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

qpda-review, from https://github.com/wolski/qpda-partlist-review at 2c63b1af1b4dad75cfd023c2ca8f2d67ddba5f95.

# Method

- Components cloned: alphapeptstats at cfcaf9092a3b45b701d24519ac5be031032f5b06.
- Commands run, verbatim, with their exit status:
  - `git init -q src/alphapeptstats && git -C src/alphapeptstats fetch -q --depth 1 https://github.com/MannLabs/alphapeptstats cfcaf9092a3b45b701d24519ac5be031032f5b06 && git -C src/alphapeptstats checkout -q --detach FETCH_HEAD && git -C src/alphapeptstats rev-parse HEAD` → exit 0, `cfcaf9092a3b45b701d24519ac5be031032f5b06`
  - `find alphastats -type f | sort`, `find tests -type f | sort` → exit 0
  - `rg -n -i "summar|aggregat|maxlfq|median polish|roll.?up|top.?[0-9]|topn|precursor|peptide" . --glob '!*.png' --glob '!*.ipynb' --glob '!*.txt'` → exit 0 (no summarisation hits outside input-column names and a protein-annotation comment)
  - `nl -ba <file>` for every file cited → exit 0
  - `pi --version` → exit 0, `1.8.0`
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

AlphaPeptStats performs no summarisation: it operates on protein-level quantification already aggregated by the upstream software (MaxQuant `proteinGroups.txt`, DIA-NN `report_final.pg_matrix.tsv`, FragPipe `combined_protein.tsv`, AlphaPept `results_proteins.csv`, Spectronaut `PG.Quantity`, mzTab `protein_table`). There is no step that rolls precursor or peptide values up to proteins, so every criterion of the Summarisation part is "not claimed" and the summarisation-method feature rows are "not found"; the only trace of peptide-level analysis is a documented Spectronaut option that is not a first-class peptide-level model.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| SUM-STD-DOC | not claimed | No summarisation method is documented or implemented. See 1. |
| SUM-UNB-LABELS | not claimed | There is no summarisation step, so no group labels can enter one. See 2. |
| SUM-PRV-LINK | not claimed | No protein values are produced by rolling up, so no precursor/peptide link is recorded. See 3. |
| SUM-STD-TEST | not claimed | No summarisation methods exist to be tested. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| sum or top-N | not found | |
| median polish or Tukey's median polish | not found | |
| MaxLFQ | not found | |
| robust linear model per protein | not found | |
| peptide-level model without summarisation | unclear | [SpectronautLoader with intensity_column='F.PeakArea', index_column='PEP.StrippedSequence'](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L18-L35), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L88-L88) |

New features (no row yet):

None.

# Details

## 1. SUM-STD-DOC: no summarisation method is documented or implemented

The Summarisation part covers rolling precursor or peptide values up to proteins. AlphaPeptStats does not implement this: the analysis matrix is built directly from the loader's rawinput, whose index column holds the feature (by default protein groups) and whose value columns hold per-sample intensities. No aggregation across precursors/peptides into a protein value occurs anywhere in the dataset or preprocessing code.

- [docs/import_data.md](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L51-L51): for MaxQuant "the `proteinGroups.txt` file, containing the aggregated protein intensities is sufficient" — the tool relies on upstream aggregation.
- [dataset/factory.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/factory.py#L28-L51): `create_matrix_from_rawinput` selects intensity columns and transposes them; features are whatever the index column holds (protein groups by default). No summarisation.
- [dataset/dataset.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L65-L66): `DataSet.mat` is described as a "matrix with ProteinIDs/ProteinGroups as columns and samples as rows".
- [loader/spectronaut_loader.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L109-L121): when lower-level (peptide) columns are present, the loader only `drop_duplicates` on the protein-group index, it does not aggregate peptide intensities up.
- A repository-wide search for `summar|aggregat|maxlfq|median polish|roll.?up|top.?[0-9]|topn|precursor|peptide` found no summarisation routine; the only hits are the input intensity-column name "MaxLFQ Intensity" (consumed, not computed) and an annotation comment about reversed-decoy peptides.

Because no summarisation method exists, the criterion that each method be documented with a primary reference and its assumptions is not claimed.

## 2. SUM-UNB-LABELS: no summarisation step exists, so no group labels can enter one

The unbiasedness criterion asks whether group labels (condition, group, contrast factor) enter the summarisation step. Since AlphaPeptStats has no step that rolls precursor/peptide values up to proteins, there is no place where group labels could be used for aggregation, and none is documented. The criterion is not claimed.

- [dataset/factory.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/factory.py#L28-L51): matrix construction uses only the intensity column and the index column; no metadata/group column is passed in.
- [loader/spectronaut_loader.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L100-L107): the only reshaping (`pivot`/`drop_duplicates`) keys on the index column and sample column, not on a group label.

## 3. SUM-PRV-LINK: no protein values are produced by rolling up, so no precursor/peptide link is recorded

The provenance criterion asks that each protein value keep a link to the precursors or peptides that produced it. Because AlphaPeptStats never produces a protein value by summarising precursors/peptides, there is no such link to record. The only bookkeeping is the feature-to-protein/gene mapping used for annotation and plotting, not a summarisation provenance link. The criterion is not claimed.

- [dataset/id_holder.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/id_holder.py#L41-L54): maps gene/protein identifiers to features; features are "usually protein groups" and the docstring notes they "could be peptides in the future", indicating peptide features are not a current first-class concept.
- [loader/spectronaut_loader.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L109-L121): peptide-level rows are discarded (deduplicated) rather than aggregated, so no peptide-to-protein link is retained for the protein value.

## 4. SUM-STD-TEST: no summarisation methods exist to be tested

The testing criterion asks that summarisation methods be tested against known results and edge cases (single peptide, all missing). There are no summarisation methods in the tool, and the test suite contains no tests of such a method. The criterion is not claimed.

- [tests/test_loaders.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_loaders.py#L20-L40): the loader tests cover data format and column-presence checks, not summarisation; a search of the file for `summar|aggregat|maxlfq|roll.?up|top.?[0-9]|median.?polish|precursor|peptide` returned no hits.
- [tests/test_dataset.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L27-L60): the DataSet tests cover loader validation, preprocessing and plotting, not summarisation; the same search returned no hits.
- [docs/import_data.md](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L51-L51): the documented workflow takes already-aggregated protein intensities, so no summarisation is exercised.

# Defects noticed

None.

# Not run

- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced from the cloned repository at commit cfcaf9092a3b45b701d24519ac5be031032f5b06.
- The peptide-level Spectronaut analysis path (index_column='PEP.StrippedSequence', intensity_column='F.PeakArea') was not executed; its runtime behaviour is inferred only from the loader code and the generic differential-expression framework, which is why that feature row is "unclear" rather than "found".
