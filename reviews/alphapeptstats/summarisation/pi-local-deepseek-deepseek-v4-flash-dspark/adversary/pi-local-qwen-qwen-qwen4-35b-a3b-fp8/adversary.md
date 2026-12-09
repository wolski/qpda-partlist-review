---
title: "alphapeptstats — Summarisation: adversary review"
author: "Wolfgang (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: alphapeptstats
  part: summarisation
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: SUM-STD-DOC
      outcome: "confirmed"
      reason: "No summarisation method exists in the code or the docs to be documented. See 1."
    - criterion: SUM-UNB-LABELS
      outcome: "confirmed"
      reason: "The matrix build uses only intensity and index columns; there is no aggregation step. See 2."
    - criterion: SUM-PRV-LINK
      outcome: "confirmed"
      reason: "No protein value is produced by rolling up, so no provenance link is recorded; the report does miss the MaxQuant evidence.txt option, which does not change the verdict. See 3."
    - criterion: SUM-STD-TEST
      outcome: "confirmed"
      reason: "Neither the code nor the test suite contains a summarisation method or a test of one. See 4."
  feature_checks: []
  not_run:
    - "The tool was not installed and no code of it was executed (same restriction as the reviewed report); runtime behaviour of the peptide-level Spectronaut path and of the MaxQuant evidence.txt path was judged from source only."
    - "No feature entries were checked: the report marks all five summarisation feature rows 'not found' or 'unclear' and proposes no new feature, and per the skill those statuses are not checked."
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

- Components cloned: alphapeptstats at cfcaf9092a3b45b701d24519ac5be031032f5b06
- Session read: 62 tool calls in the reviewed session — the qpda-review skill files (SKILL.md, partlist.yaml, criteria.md, features.md, report-template.md, standards/general.md), the clone command, `ls`, `find alphastats -type f`, `find tests -type f`, six `rg` searches for summarisation terms over `alphastats`, `tests`, `docs`, `nbs`, `README.md`, and reads/`nl -ba` of README.md, docs/import_data.md, docs/data_preprocessing.md, docs/Introduction.md, docs/functions.rst, alphastats/dataset/{preprocessing,factory,dataset,id_holder}.py, alphastats/statistics/differential_expression_analysis.py, alphastats/tl/differential_expression_analysis.py, all seven loaders, `pi --version`, report.md YAML validation with ruby. Nothing of the tool was installed or executed.
- Prompt check: passed — "passed: the session's first user message equals the rendered prompt"

# Headline

All four verdicts are confirmed: alphapeptstats performs no summarisation at the pinned commit, so every Summarisation criterion is "not claimed", and my independent searches for `groupby`, `.agg(`, `aggregate`, `maxlfq`, `median polish`, `roll-up`, `top-N`, `summaris/summariz` over the package, tests and docs found only the consumed input-column name "MaxLFQ Intensity" and a median *imputation* method (a different part). No false feature claims: the report marks all five feature rows "not found" or "unclear" and proposes no new feature, so there is nothing in `feature_checks` to verify. Two things the report does understate: it never mentions the MaxQuant `evidence_file`/`evidence_df` precursor-level option documented in docs/go_analysis.md, and two cited line ranges stop a few lines short of the statements they support.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| SUM-STD-DOC | not claimed | confirmed | No summarisation method exists in code or docs. See 1. |
| SUM-UNB-LABELS | not claimed | confirmed | Matrix construction takes only the intensity and index columns. See 2. |
| SUM-PRV-LINK | not claimed | confirmed | No roll-up produces a protein value; the missed evidence.txt path is annotation, not provenance. See 3. |
| SUM-STD-TEST | not claimed | confirmed | No summarisation method and no test of one. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| — | — | No entry to check: all five rows are "not found" or "unclear" and `new_features` is empty. See 5. |

# Details

## 1. SUM-STD-DOC: no summarisation method to document

I searched the whole package, the tests and the docs for `groupby|\.agg\(|aggregate|maxlfq|median.?polish|roll.?up|summaris|summariz|top_?n` and got exactly two hits in `alphastats/`: `intensity_column: str = "[sample] MaxLFQ Intensity"` in `fragpipe_loader.py:18` and the same string as a GUI dropdown option in `gui/utils/options.py:35` — both consume a column produced by FragPipe, neither computes anything. The only doc hit is `docs/import_data.md:51`, which the report quotes correctly: MaxQuant's `proteinGroups.txt` is "containing the aggregated protein intensities", i.e. the aggregation is upstream. `DataSetFactory.create_matrix_from_rawinput` at [alphastats/dataset/factory.py#L28-L51](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/factory.py#L28-L51) shows exactly what the report says: set the index, filter the intensity columns, transpose, replace ±inf, return the same frame twice. No method, hence nothing to document with a primary reference. Confirmed.

- [alphastats/dataset/factory.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/factory.py#L28-L51)
- [docs/import_data.md](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L51-L51)

## 2. SUM-UNB-LABELS: no aggregation step for group labels to enter

Same evidence as 1, re-read against this criterion. `create_matrix_from_rawinput` (factory.py L28-L51) takes `rawinput`, `intensity_column`, `metadata_path_or_df` and a harmonizer; the metadata path is handled by `create_metadata` at L59-L69, which is separate from the matrix and only used for sample matching. The Spectronaut long-to-wide reshape at [alphastats/loader/spectronaut_loader.py#L100-L107](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L100-L107) pivots on `[index_column(, gene_names_column)]` × `sample.intensity` — no condition/group column is ever an aggregation key. There is no place where a group label could bias a roll-up, so "not claimed" is the right verdict rather than a ✓ or ✗. Confirmed.

- [alphastats/dataset/factory.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/factory.py#L28-L69)
- [alphastats/loader/spectronaut_loader.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L86-L107)

## 3. SUM-PRV-LINK: no roll-up provenance, but the report misses the evidence.txt option

The report's two anchors are sound in substance. `SpectronautLoader._deduplicate_data` at [alphastats/loader/spectronaut_loader.py#L109-L126](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L109-L126) does `drop_duplicates(subset=[index_column, intensity columns, sample_column])` with a docstring saying dedup is needed because peptide columns duplicate the protein-group rows — peptide rows are dropped, not aggregated. `IdHolder._create_id_dicts` at [alphastats/dataset/id_holder.py#L41-L54](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/id_holder.py#L41-L54) says features are "usually protein groups" and "Could be peptides in the future", as claimed. Two imprecisions: the cited range #L109-L121 stops four lines above the `drop_duplicates` call (line 125), and the #L100-L107 range in detail 2 contains the `pivot` but no `drop_duplicates`; the substance holds when the functions are read in full, so this is an anchoring slip rather than a wrong claim. What the reviewer missed: `MaxQuantLoader` accepts `evidence_file` and stores `self.evidence_df` (maxquant_loader.py L21, L66-L80), a precursor-level table with `Proteins`, `Experiment` and `Raw file` columns, and `docs/go_analysis.md` documents it for PTM extraction in GO analysis. That is annotation of proteins from precursor data, not a link kept by a roll-up, and `alphastats/dataset/dataset.py:91` still carries the wiring as a commented-out `# TODO unused`, so the verdict "not claimed" stands — but the report's blanket statement that "the only bookkeeping is the feature-to-protein/gene mapping" is incomplete.

- [alphastats/loader/spectronaut_loader.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L109-L126)
- [alphastats/loader/maxquant_loader.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/maxquant_loader.py#L66-L80)
- [alphastats/dataset/id_holder.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/id_holder.py#L41-L54)

## 4. SUM-STD-TEST: no method, no test

`tests/test_loaders.py` L20-L40 holds `test_dataformat`, `test_check_if_columns_are_present_error/no_error` — format and column checks, as claimed — and `tests/test_dataset.py` L27-L60 holds `test_check_loader_*` validation cases, also as claimed. I re-ran the report's search over both files (`summar|aggregat|maxlfq|roll.?up|top.?[0-9]|median.?polish|precursor|peptide`) and it returns no match (exit 1), so the report's "returned no hits" is accurate. The test tree contains no summarisation module to test. Confirmed.

- [tests/test_loaders.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_loaders.py#L20-L40)
- [tests/test_dataset.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L27-L60)

## 5. Feature rows: nothing to verify, and no fabrication in the report's method section

The report's `qpda.features` has four rows at "not found" and one at "unclear" (the peptide-level Spectronaut path, with the loader and the docs/import_data.md:88 line I both confirmed exist and read), and `new_features` is empty. Per the skill, "not found" and "unclear" entries are not checked, so `feature_checks` is empty and there are no false feature claims to report. On the report's honesty: its Method section presents its `rg` invocations as verbatim, but the session's actual searches differ in pattern and scope (e.g. `rg -n -i "summar|aggregat|precursor|maxlfq|median polish|roll.?up|top[ -]?n|protein.*level" alphastats README.md docs --glob '!*.png' | head -100`, and a repo-wide variant that excludes `*.md` and `*.txt`); the conclusions are unaffected — my own searches reach the same result — but the "verbatim" claim is not literal.

- [docs/import_data.md](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L88-L96)
- [alphastats/loader/spectronaut_loader.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L16-L35)

# Not run

- The tool was not installed and none of its code, tests or examples were executed; all checks here are read-only inspection of the clone at cfcaf9092a3b45b701d24519ac5be031032f5b06, so runtime behaviour of the peptide-level Spectronaut path and of the MaxQuant `evidence_file` path could not be exercised.
- No feature checks were performed: the report has no `"found"` feature row and no new features, and "not found"/"unclear" rows are out of scope for the adversary review.
- The reviewed session's `pi --version` output (1.8.0) was taken on trust from the session log rather than reproduced from the original environment; my own harness is pi 1.8.0.