---
title: "alphapeptstats — Summarisation: adversary review"
author: "not recorded (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: alphapeptstats
  part: summarisation
  reviewed_report:
    harness: claude-code (version not recorded)
    model: claude-opus-5-5
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: SUM-STD-DOC
      outcome: "confirmed"
      reason: "Docs list one loader per upstream tool and every loader reads an already-aggregated protein table; no summarisation method exists. See 1."
    - criterion: SUM-UNB-LABELS
      outcome: "confirmed"
      reason: "No summarisation step exists anywhere in the package, and the loaders take no metadata argument. See 2."
    - criterion: SUM-PRV-LINK
      outcome: "confirmed"
      reason: "No code builds a protein value from peptides; protein tables and MaxLFQ columns are imported unchanged. See 3."
    - criterion: SUM-STD-TEST
      outcome: "confirmed"
      reason: "Loader tests cover protein-table import only; no test uses F.PeakArea/PEP.StrippedSequence or any roll-up. See 4."
  feature_checks:
    - label: peptide-level model without summarisation
      outcome: "not checked"
      reason: "Status in the report is 'unclear', and not-found and unclear entries are not checked. See 5."
  not_run:
    - "The 'peptide-level model without summarisation' row (status 'unclear') was not formally checked; the skill checks only 'found' features and new features. Its cited lines were still opened and are consistent with the report's description (see 5)."
    - "Nothing was executed: the tool, its dependencies and its tests were not installed or run, so the runtime behaviour of the loaders was not observed."
    - "The published paper (doi:10.1093/bioinformatics/btad461), the upstream-software documentation and the GUI were not exercised; only repository content was read."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: alphapeptstats
> Part: summarisation
> Components, each to be cloned at the given version:
> - alphapeptstats: https://github.com/MannLabs/alphapeptstats at cfcaf9092a3b45b701d24519ac5be031032f5b06
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: alphapeptstats at cfcaf9092a3b45b701d24519ac5be031032f5b06 (`git init` + `fetch --depth 1` + `checkout --detach FETCH_HEAD`; `rev-parse HEAD` returned that SHA)
- Session read: Claude Code JSONL, 163 lines. Tool calls the reviewer made, in order: clone; `grep -n "summarisation" -A 80` of the review skill's `partlist.yaml`; `cat` of the report template; three `grep -rniE` searches over the clone (the first two failed under zsh globbing on `--include=*.py`); `nl -ba` of `alphastats/loader/spectronaut_loader.py`, `docs/import_data.md`, `alphastats/gui/utils/options.py`, `alphastats/loader/alphapept_loader.py`, `tests/test_loaders.py`, `CLAUDE.md`; `grep -rnE` over `alphastats/`, `tests/`, `README.md`, `docs/`; `grep -rnE "Spectronaut|peptide|PeakArea"` over tests and README; `grep -rniE "protein"` over `docs/Introduction.md` and `docs/data_preprocessing.md`; `grep -rniE "protein|maxquant|spectronaut|DIA-NN|format"` over `README.md` (the first returned nothing); `wc -l README.md`; `grep -rnE "def _check_if_indexcolumn_is_unique" -A 12` over `alphastats/loader/base_loader.py`; `ls` of the repository root and of `docs/`, `alphastats/`, `alphastats/loader/`; `grep -rnE "duplicat|drop_duplicates|\.mean\(axis|\.sum\(axis"` over `alphastats/dataset`; write of `report.md`; a final `python3` YAML check that the harness refused with "This command requires approval". Nothing installed, nothing executed from the tool's own code.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

All four verdicts are confirmed: the package has no summarisation method, and every cited evidence range says what the report says it says at the pinned commit. No feature row was formally checkable, because the report records four features as "not found" and one as "unclear", and it proposes no new feature; there are therefore no false feature claims. Two things the reviewer missed do not change any verdict but soften two supporting statements: `MaxQuantLoader` accepts an `evidence_file` (peptide-level evidence linked to protein groups), and the duplicate-index uniqueness check it leaned on is dead code that no loader calls.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| SUM-STD-DOC | not claimed | confirmed | Docs list one loader per upstream tool, each reading an already-aggregated protein table; no summarisation method to document. See 1. |
| SUM-UNB-LABELS | not claimed | confirmed | No summarisation step exists in the package, and no loader takes metadata. See 2. |
| SUM-PRV-LINK | not claimed | confirmed | No code aggregates peptide or precursor values into a protein value. See 3. |
| SUM-STD-TEST | not claimed | confirmed | The loader tests exercise protein-table import only. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| peptide-level model without summarisation | not checked | Status is "unclear" in the report; the skill checks only "found" features and new features. See 5. |

# Details

## 1. SUM-STD-DOC: no summarisation method to document

I re-read the cited ranges. `docs/import_data.md` L50-L61 documents MaxQuant through `proteinGroups.txt`, "containing the aggregated protein intensities"; L63-L72 uses `report_final.pg_matrix.tsv`; L74-L81 FragPipe `combined_proteins.tsv`; L83-L97 Spectronaut with `PG.ProteinGroups`/`PG.Quantity` as default; L99-L108 mzTab protein abundance. `alphastats/gui/utils/options.py` L9-L57 names the same protein-level files and columns per software. `alphastats/loader/alphapept_loader.py` L14-L56 reads `results_proteins.csv` or the `protein_table` key of the HDF file. A search over `alphastats/` for `groupby`, `.agg(`, `pivot`, `melt`, `collapse`, `aggregate` finds only the Spectronaut long-to-wide reshape (L100) and an ANOVA pivot; `alphastats/dataset/harmonizer.py`, `dataset.py` and `generic_loader.py` contain no `drop_duplicates`, `groupby`, `.agg(`, `sum(` or `mean(`. The reviewer opened all four cited files, so no verdict here rests on unread evidence.

One supporting statement is imprecise, though the verdict does not depend on it: the report says "The only uniqueness handling is a warning when the index column has duplicates". The cited `base_loader.py` L63-L72 does contain exactly that warning, but it is preceded by `# TODO unused` at L62 and `grep -rn "_check_if_indexcolumn_is_unique"` over the repository finds only its definition and the test that calls it directly — no loader calls it. So in the shipped code path there is no uniqueness handling at all. This is a nuance in the detail text, not in the verdict.

- [docs/import_data.md: upstream protein-level inputs](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L50-L108)
- [options.py: GUI import file and column options](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/options.py#L9-L57)
- [alphapept_loader.py: reads the protein table](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/alphapept_loader.py#L14-L56)
- [base_loader.py: duplicate-index warning, marked TODO unused and never called](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/base_loader.py#L62-L72)

## 2. SUM-UNB-LABELS: no summarisation step

The criterion needs a summarisation step in which group labels could enter. There is none: `SpectronautLoader.__init__` (L16-L36) takes only file, intensity, index, sample and gene-name columns plus `sep`; `_reshape_long_to_wide` (L86-L107) builds its index from the index column and optionally the gene column and pivots on `tmp_sample`; nothing else in the package aggregates values across rows. Group labels arrive later, with the metadata, when the `DataSet` is created (`docs/import_data.md` L111-L132). Confirmed.

- [spectronaut_loader.py: constructor and reshape, no metadata argument](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L16-L107)
- [docs/import_data.md: metadata is supplied with the DataSet, after import](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L111-L132)

## 3. SUM-PRV-LINK: no protein value is built from peptides

I searched for what the reviewer missed and found one thing worth recording, which does not change the verdict: `MaxQuantLoader.__init__` accepts `evidence_file` (L21, L66-L67) and `_load_evidence` (L69-L80) reads a MaxQuant `evidence.txt` into `evidence_df`, which `Enrichment._get_ptm_proteins` in `alphastats/dataset/pathway.py` L88-L119 uses to map modified peptides to protein groups. That is a peptide-to-protein identifier link used for PTM enrichment; it produces no protein intensity, and `alphastats/dataset/dataset.py` L91 has the `evidence_df` wiring commented out as `TODO unused`. So the criterion's subject — a protein value that must keep the link to the peptides that produced it — is still not offered by the tool, and "not claimed" stands. The report's own reasoning is unchanged and its cited lines (L86-L107: pivot keeps only index and gene columns) say what it claims.

- [maxquant_loader.py: optional evidence.txt loaded for PTM enrichment, no intensities aggregated](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/maxquant_loader.py#L21-L80)
- [pathway.py: modified peptides mapped to protein groups for enrichment](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/pathway.py#L88-L119)
- [spectronaut_loader.py: pivot keeps index and gene columns only](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L86-L107)

## 4. SUM-STD-TEST: nothing to test

`tests/test_loaders.py` L20-L67 is the shared base test class: data type, missing-column error, the duplicate-index warning (called directly on a deep copy), the contamination column, and the frame dimensions. L188-L221 is the Spectronaut class: the default `PG.Quantity`/`PG.ProteinGroups` file, a non-European-comma file and a `PG.Genes` set to `0`. No test passes `intensity_column="F.PeakArea"` or `index_column="PEP.StrippedSequence"`, and no test anywhere asserts a roll-up against known results or an edge case such as a single peptide or an all-missing row. Both cited ranges match. Confirmed.

- [tests/test_loaders.py: base loader tests](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_loaders.py#L20-L67)
- [tests/test_loaders.py: Spectronaut tests with default protein columns](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_loaders.py#L188-L221)

## 5. peptide-level model without summarisation: report status "unclear", not formally checked

The report records this row as "unclear", so it is not a `found` feature and the skill does not require a check of it. For the record, the lines it cites do exist and do say what the report says: `docs/import_data.md` L88-L97 documents "an analysis on a peptide level" by using `F.PeakArea` with `PEP.StrippedSequence`, and `spectronaut_loader.py` L86-L126 reshapes long data to wide on the index and gene columns with no aggregation. I record no outcome for it beyond "not checked" and raise no claim about whether the row is matched.

- [docs/import_data.md: documented peptide-level Spectronaut import](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L88-L97)
- [spectronaut_loader.py: reshape and deduplication, no aggregation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L86-L126)

# Not run

- The "peptide-level model without summarisation" row was not formally checked because its status in the report is "unclear"; only "found" features and new features are checked. Its cited lines were opened and are consistent with the report's description (see 5).
- Nothing was executed: the tool, its dependencies and its test suite were not installed or run, so the runtime behaviour of any loader, including the peptide-level Spectronaut path, was not observed.
- The published paper (doi:10.1093/bioinformatics/btad461), the external upstream-software documentation and the running GUI were not consulted; only repository content at the pinned commit was read.
- The report's defects were not re-adjudicated: this review checks verdicts and feature claims, not the defect list.