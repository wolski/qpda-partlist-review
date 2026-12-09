---
title: "alphapeptstats — Summarisation: AI-assisted part review"
author: "not recorded (AI-assisted, claude-code (version not recorded) / claude-opus-5-5)"
date: 2026-12-08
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
  harness: claude-code (version not recorded)
  model: claude-opus-5-5
  skill: qpda-review
  verdicts:
    - criterion: SUM-STD-DOC
      verdict: "not claimed"
      reason: "alphapeptstats offers no summarisation method; all loaders take protein-level tables summarised upstream. See 1."
    - criterion: SUM-UNB-LABELS
      verdict: "not claimed"
      reason: "No summarisation step exists in which group labels could enter. See 2."
    - criterion: SUM-PRV-LINK
      verdict: "not claimed"
      reason: "Protein values are imported as produced by upstream software; the tool builds no protein value from peptides. See 3."
    - criterion: SUM-STD-TEST
      verdict: "not claimed"
      reason: "No summarisation method to test; loader tests cover only import of protein tables. See 4."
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
      implementation: "SpectronautLoader(intensity_column='F.PeakArea', index_column='PEP.StrippedSequence'); same options in the GUI Spectronaut import"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L86-L126"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L88-L97"
      note: "The documentation offers 'analysis on a peptide level' by using peptide sequences as the feature index. Peptides then become independent features. No model links peptides to their protein, and protein-level inference is not made from peptides, so this only partly matches the row."
  new_features: []
  defects:
    - summary: "The documented peptide-level Spectronaut import has no handling for several fragment-level F.PeakArea rows per stripped sequence and sample. _deduplicate_data drops only rows identical in index, intensity and sample before pivot. No test covers this documented option."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L100-L126"
  not_run:
    - "Nothing was executed (per skill rules), so the behaviour of the peptide-level Spectronaut import on real fragment-level reports was not observed."
    - "The published paper (doi:10.1093/bioinformatics/btad461) and the external upstream-software documentation were not read; only repository content was assessed."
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

qpda-review, from local plugin at unknown commit.

# Method

- Components cloned: alphapeptstats at cfcaf9092a3b45b701d24519ac5be031032f5b06
- Commands run (all exit status 0 unless noted):
  - `git init -q src/alphapeptstats && git -C src/alphapeptstats fetch -q --depth 1 https://github.com/MannLabs/alphapeptstats cfcaf9092a3b45b701d24519ac5be031032f5b06 && git -C src/alphapeptstats checkout -q --detach FETCH_HEAD && git -C src/alphapeptstats rev-parse HEAD`
  - `grep -rniEl "maxlfq|median.?polish|summari[sz]|roll.?up|aggregat|precursor|peptide|directlfq" src/alphapeptstats`. An earlier variant with `--include=*.py` failed under zsh globbing (exit 1, "no matches found").
  - `grep -rniE "maxlfq|median.?polish|summari[sz]|roll.?up|aggregat|precursor|peptide|directlfq|pivot|groupby|sum\(" src/alphapeptstats/alphastats/loader src/alphapeptstats/docs/import_data.md src/alphapeptstats/alphastats/gui/utils/options.py src/alphapeptstats/alphastats/dataset/id_holder.py src/alphapeptstats/README.md`
  - `grep -rnE "groupby|\.agg\(|F\.PeakArea|PEP\.StrippedSequence|median_polish|top3|maxlfq|directlfq" src/alphapeptstats/alphastats src/alphapeptstats/tests src/alphapeptstats/README.md src/alphapeptstats/docs`
  - `grep -rnE "Spectronaut|peptide|PeakArea" src/alphapeptstats/tests src/alphapeptstats/README.md`
  - `grep -niE "protein|input|loader|peptide" src/alphapeptstats/README.md` (exit 1, no matches); `grep -niE "maxquant|spectronaut|DIA-NN|format" src/alphapeptstats/README.md`
  - `grep -rniE "protein" src/alphapeptstats/docs/Introduction.md src/alphapeptstats/docs/data_preprocessing.md`
  - `grep -rnE "duplicat|drop_duplicates|\.mean\(axis|\.sum\(axis" src/alphapeptstats/alphastats/dataset`
  - `grep -rnE "def _check_if_indexcolumn_is_unique" -A 12 src/alphapeptstats/alphastats/loader/base_loader.py`
  - `nl -ba` on `alphastats/loader/spectronaut_loader.py`, `alphastats/loader/alphapept_loader.py`, `alphastats/gui/utils/options.py`, `docs/import_data.md`, `tests/test_loaders.py`, `CLAUDE.md`
  - `ls` of the repository root, `docs/`, `alphastats/`, `alphastats/loader/`; `wc -l README.md`
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

alphapeptstats is a downstream statistics package. It imports protein-group tables that upstream search engines have already summarised: MaxQuant proteinGroups.txt, DIA-NN pg_matrix, FragPipe combined_protein.tsv (MaxLFQ intensity), AlphaPept protein table, Spectronaut PG.Quantity and mzTab protein abundance. It does not implement a peptide-to-protein roll-up, so all four criteria are "not claimed". The only peptide-related option is a documented Spectronaut import that uses peptide sequences as features with no summarisation and no protein-level model. It is recorded as "unclear" for the peptide-level row.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| SUM-STD-DOC | not claimed | No summarisation method; loaders take protein-level tables summarised upstream. See 1. |
| SUM-UNB-LABELS | not claimed | No summarisation step exists in which group labels could enter. See 2. |
| SUM-PRV-LINK | not claimed | Protein values come from upstream software; none are built from peptides by the tool. See 3. |
| SUM-STD-TEST | not claimed | No summarisation method to test; loader tests cover protein-table import only. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| sum or top-N | not found | |
| median polish or Tukey's median polish | not found | |
| MaxLFQ | not found | |
| robust linear model per protein | not found | |
| peptide-level model without summarisation | unclear | [SpectronautLoader with `F.PeakArea` / `PEP.StrippedSequence`](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L86-L126), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L88-L97). Peptides become independent features; there is no peptide-to-protein model, so this only partly matches the row. |

Notes on the four "not found" rows:

- MaxLFQ appears only as the name of an upstream FragPipe column that is imported, `[sample] MaxLFQ Intensity`. alphapeptstats does not compute it ([options.py L33-L38](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/options.py#L33-L38)).
- Searches for groupby, agg, median polish, top-N and directlfq in `alphastats/` found no summarisation code.

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| none | |

# Details

## 1. SUM-STD-DOC: no summarisation method offered

The data-import documentation lists one loader per upstream tool, and each loader reads an already-aggregated protein table. MaxQuant uses "the `proteinGroups.txt` file, containing the aggregated protein intensities". DIA-NN uses `pg_matrix.tsv`, FragPipe `combined_proteins.tsv`, and Spectronaut `PG.Quantity` by default. The GUI import options name the same protein-level files and columns. The AlphaPept loader reads `results_proteins.csv` or the `protein_table` of the HDF file. No loader or DataSet code aggregates rows into proteins. The only uniqueness handling is a warning when the index column has duplicates. Because there is no summarisation method, nothing needs a primary reference or a statement of assumptions.

- [docs/import_data.md: upstream protein-level inputs](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L50-L97)
- [options.py: GUI import file and column options](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/options.py#L9-L57)
- [alphapept_loader.py: reads protein table](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/alphapept_loader.py#L22-L56)
- [base_loader.py: duplicate index only warned about, not aggregated](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/base_loader.py#L63-L72)

## 2. SUM-UNB-LABELS: no summarisation step

Group labels come in with the metadata when the DataSet is created ([import_data.md L111-L132](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L111-L132)). The loaders that run before this take no metadata argument. In the peptide-level Spectronaut path, the reshape uses only the index, gene, sample and intensity columns. The tool has no summarisation, so the criterion does not apply.

- [spectronaut_loader.py: constructor and reshape, no metadata](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L16-L107)

## 3. SUM-PRV-LINK: protein values not built by the tool

Protein values are imported unchanged from the upstream protein table. In the peptide-level Spectronaut option, each row is a peptide sequence, optionally with the protein's gene name. No protein value is derived from those peptides, so there is no peptide-to-protein link to keep.

- [spectronaut_loader.py: pivot keeps index and gene columns only](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L86-L107)

## 4. SUM-STD-TEST: nothing to test

The loader tests check data type, column presence, the duplicate-index warning, the contamination column and the table dimensions for protein-level test files. The Spectronaut tests use the default `PG.Quantity` / `PG.ProteinGroups`. There is no summarisation method to test against known results or edge cases.

- [tests/test_loaders.py: base loader tests](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_loaders.py#L20-L67)
- [tests/test_loaders.py: Spectronaut tests with default protein columns](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_loaders.py#L188-L213)

# Defects noticed

- The documented peptide-level Spectronaut import has a gap ([docs L88-L97](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L88-L97)). It uses `F.PeakArea`, a fragment-level value, indexed by `PEP.StrippedSequence`. `_deduplicate_data` drops only rows identical in index, intensity and sample. The long-to-wide `pivot` that follows has no step to combine several differing fragment or precursor rows per sequence and sample ([spectronaut_loader.py L100-L126](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L100-L126)). No test exercises this documented option. Not executed, so the actual runtime behaviour was not observed.
- The Spectronaut loader docstring documents `filter_qvalue` and `qvalue_cutoff` arguments that the constructor signature does not accept ([spectronaut_loader.py L16-L36](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L16-L36)).
- The repository has a `CLAUDE.md` addressed to AI coding agents. It gives development guidance only (build, test, architecture) and no reviewer-directed instructions. It was read as material and not followed.

# Not run

- Nothing was executed (per skill rules), so the behaviour of the peptide-level Spectronaut import on real fragment-level reports was not observed.
- The published paper (doi:10.1093/bioinformatics/btad461) and the external upstream-software documentation were not read; only repository content was assessed.
