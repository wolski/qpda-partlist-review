---
title: "alphapepttools — IO: adversary review"
author: "Wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: alphapepttools
  part: io
  reviewed_report:
    harness: "Codex version unavailable"
    model: "GPT-6"
  harness: "pi 1.8.0"
  model: "Qwen/Qwen4-35B-A3B-FP8"
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: "IO-STD-INPUT"
      outcome: "confirmed"
      reason: "All cited checks and gaps are present at the pinned commits: reader diagnostics, missing-column ValueErrors, silent keep-first dedup and unconverted Spectronaut intensities. See 1."
    - criterion: "IO-STD-OUTPUT"
      outcome: "confirmed"
      reason: "Documented and tested AnnData/MuData contracts check out; no test in either repository asserts the .aq_reformat.tsv schema, and the mzTab path builds its DataFrame from unconverted text. See 2."
    - criterion: "IO-PRV-SOURCE"
      outcome: "confirmed"
      reason: "No io entry point records search engine version or input file paths in the returned objects; no uns provenance exists in the alphapepttools source. See 3."
  feature_checks:
    - label: "reads DIA-NN output"
      outcome: "confirmed"
      reason: "DiannPGReader and DiannReader are registered for both readers and listed in the alphapepttools docstring. See 4."
    - label: "reads MaxQuant output"
      outcome: "confirmed"
      reason: "MaxQuant PG reader registered at the cited line and a MaxQuant example appears in the cited docstring range. See 4."
    - label: "reads FragPipe output"
      outcome: "confirmed"
      reason: "FragPipePGReader is registered and configured in pg_reader.yaml; the cited alphabase docstring describes it, though alphapepttools' own format list omits FragPipe. See 4."
    - label: "reads Spectronaut output"
      outcome: "confirmed"
      reason: "SpectronautPGReader and SpectronautReportReader ('spectronaut_report') are registered; the cited docstring shows a Spectronaut example. See 4."
    - label: "reads AlphaDIA output"
      outcome: "confirmed"
      reason: "alphadia is registered in both pg and psm reader providers and the cited docstring shows AlphaDIA examples. See 4."
    - label: "reads a generic long or wide table"
      outcome: "false claim"
      reason: "Only the long half exists: AnnDataFactory requires a long-form DataFrame and no wide-table entry point exists in alphapepttools io. See 5."
    - label: "writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)"
      outcome: "confirmed"
      reason: "create_anndata builds an AnnData with X, obs and var as cited; the report is explicit that the containers are in-memory. See 4."
    - label: "reads AlphaPept output"
      outcome: "confirmed"
      reason: "AlphaPeptPGReader and AlphaPeptReader are registered and AlphaPept is listed in the cited docstring. See 4."
    - label: "reads directLFQ output"
      outcome: "confirmed"
      reason: "DirectLFQReader is registered at the cited lines with a matching docstring. See 4."
    - label: "reads mzTab protein abundances"
      outcome: "confirmed"
      reason: "MZTabPGReader extracts PRT/PRH lines into a DataFrame and is registered at the cited line. See 4."
    - label: "links quantification containers across feature levels"
      outcome: "confirmed"
      reason: "mulink_from_anndatas exists with the cited merge/adjacency code and docstring; it is not covered by any existing part-list row. See 4."
    - label: "writes standardized wide peptide or ion quantification tables"
      outcome: "confirmed"
      reason: "The AlphaBase reformat path writes wide .aq_reformat.tsv files as claimed; note it is not exposed through alphapepttools' io namespace. See 4."
  not_run:
    - "Runtime behaviour was not exercised: for example whether read_pg_table on an mzTab file actually fails or coerces the unconverted text intensities, and whether the .aq_reformat.tsv round-trips, were assessed from source only."
    - "Reachability of the alphabase quant_reader_manager path from an alphapepttools installation was checked only by grepping the alphapepttools source for references; no import test was run."
    - "The reviewed report's claim that the Codex build version and model variant were not exposed could not be fully assessed: the session metadata does contain cli_version 0.174.0, so the report understates what was available, but this does not affect any verdict."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: alphapepttools
> Part: io
> Components, each to be cloned at the given version:
> - alphapepttools: https://github.com/MannLabs/alphapepttools at v0.5.1
> - alphabase: https://github.com/MannLabs/alphabase at v1.8.1
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: alphapepttools at `a72c02b051954b2bc63b8b3abf89d58c2fad7445`, alphabase at `96719ee832370292b37d10b652af78deb300ffe9` (both match the report's pinned commits)
- Session read: the Codex session shows the reviewer cloned both repositories at the pinned tags, read the part list and standards, and then inspected with `rg`/`nl`/`sed` (read-only): `io/__init__.py`, `io/pg_reader.py`, `io/psm_reader.py`, `io/anndata_factory.py`, `io/mulink_reader.py`, alphabase `pg_reader/*` (diann, maxquant, fragpipe, spectronaut, alphadia, alphapept, directlfq, mztab, base), `psm_reader/psm_reader.py`, `psm_reader/dia_psm_reader.py`, `quant_reader_manager.py`, `wideformat_reader.py`, `longformat_reader.py`, the const yaml files, and the alphapepttools/alphabase test files cited in the report. No installation, test execution, or tool runtime command appears in the session; the only execution was a Ruby YAML/link self-check of the report. Spot-checks of the session output confirmed the cited evidence ranges were displayed (e.g. `alphapept_pg_reader.py:135 def _pre_process`).
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

All three verdicts (IO-STD-INPUT, IO-STD-OUTPUT, IO-PRV-SOURCE, all ✗) are confirmed against the pinned commits, and the session shows every cited evidence range was opened with read-only commands. Of the twelve feature checks, eleven are confirmed; one is a false claim: "reads a generic long or wide table" is implemented for long DataFrames only, with no wide-table entry point anywhere in alphapepttools io. No injected instructions or reviewer-directed text was found in either repository, and nothing was installed or executed.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| IO-STD-INPUT | ✗ | confirmed | All cited diagnostics and gaps exist as described at the pinned commits. See 1. |
| IO-STD-OUTPUT | ✗ | confirmed | In-memory output contracts are documented and tested; the peptide TSV path has no schema test in either repository and the mzTab path skips numeric conversion. See 2. |
| IO-PRV-SOURCE | ✗ | confirmed | No io entry point records source software, version, or input file paths in the returned objects. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| reads DIA-NN output | confirmed | Both readers registered, docstring lists DIANN. See 4. |
| reads MaxQuant output | confirmed | PG reader registered at cited line, example in cited docstring range. See 4. |
| reads FragPipe output | confirmed | Reader registered and yaml-configured; alphabase docstring describes it. See 4. |
| reads Spectronaut output | confirmed | "spectronaut" (pg) and "spectronaut_report" (psm) both registered. See 4. |
| reads AlphaDIA output | confirmed | Registered in both providers, examples in cited docstring. See 4. |
| reads a generic long or wide table | false claim | Long-form only; no wide entry point exists. See 5. |
| writes an analysis-ready container (e.g. SummarizedExperiment, AnnData) | confirmed | AnnData construction with X/obs/var as cited; in-memory scope stated by the report. See 4. |
| reads AlphaPept output | confirmed | PG and PSM readers registered, listed in docstring. See 4. |
| reads directLFQ output | confirmed | Reader registered at cited lines. See 4. |
| reads mzTab protein abundances | confirmed | PRT/PRH extraction and registration as cited. See 4. |
| links quantification containers across feature levels | confirmed | mulink_from_anndatas exists with cited code; no duplicate part-list row. See 4. |
| writes standardized wide peptide or ion quantification tables | confirmed | AlphaBase reformat writes wide TSVs; alphabase-only, not exposed by alphapepttools. See 4. |

# Details

## 1. IO-STD-INPUT: input checks and identifier uniqueness

Every cited range was opened and matches the report. The pg provider raises a `KeyError` listing available readers for an unknown key ([pg_reader.py L292-L301](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/pg_reader.py#L292-L301)) and warns when the measurement regex matches no columns ([L216-L217](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/pg_reader.py#L216-L217)). The PSM `load` branches on list input and concatenates without an empty-list or element-type check ([psm_reader.py L209-L219](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/psm_reader/psm_reader.py#L209-L219)). The factory raises `ValueError` only for unresolved column settings ([anndata_factory.py L177-L186](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L177-L186)), pivots with `aggfunc="first"` silently ([L189-L196](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L189-L196)), and dedups metadata with `keep="first"` and no diagnostic ([L93-L95](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L93-L95)). The Spectronaut reader replaces filtered markers and casts to float without a diagnostic ([spectronaut_reader.py L99-L105](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/spectronaut_reader.py#L99-L105)). The pg AnnData construction checks first-level index uniqueness and uses column names directly as the obs index without a uniqueness check ([pg_reader.py L115-L129](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L115-L129)). The ✗ verdict is consistent with G2.0, G2.1, G2.9 and EA2.1 as cited in the part list.

## 2. IO-STD-OUTPUT: output contracts and tests

The cited contracts and tests exist as described: the pg return contract ([pg_reader.py L56-L66](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L56-L66)), the PSM return contract ([psm_reader.py L76-L86](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/psm_reader.py#L76-L86)), factory output assertions including the missing-intensity case ([test_anndata_factory.py L157-L185](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/io/test_anndata_factory.py#L157-L185)), pg reference comparisons ([test_pg_reader.py L40-L62](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/integration/test_pg_reader.py#L40-L62)), the FragPipe reference comparison ([test_pg_readers.py L205-L214](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/tests/integration/test_pg_readers.py#L205-L214)), and the MuData assertions ([test_mulink_reader.py L90-L117](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/io/test_mulink_reader.py#L90-L117)). The reformat path builds the `.aq_reformat.tsv` name and dispatches by format ([quant_reader_manager.py L48-L72](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/quantification/quant_reader/quant_reader_manager.py#L48-L72)) with the wide writer ending in `to_csv` ([wideformat_reader.py L13-L27](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/quantification/quant_reader/wideformat_reader.py#L13-L27)). My own grep over `src/alphabase/tests` for `reformat`, `quant_reader_manager` or `import_data` found no matches, supporting the report's "no test located" claim. The mzTab DataFrame is built from split text lines with no numeric conversion ([mztab_pg_reader.py L84-L113](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/mztab_pg_reader.py#L84-L113)), and the shared `import_file` does not convert types, supporting the EA4.0 gap. The ✗ verdict is confirmed.

## 3. IO-PRV-SOURCE: source software, version, input files

`read_pg_table` uses `search_engine` and `path` for dispatch and returns only `X`, `var`, `obs` ([pg_reader.py L107-L129](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L107-L129)); `AnnDataFactory.from_files` consumes the file paths and keeps only the processed DataFrame ([anndata_factory.py L284-L291](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L284-L291)). A grep for `uns[` across the alphapepttools source finds writes only in `tl/` (embeddings), never in `io/`. No engine version or input file list is attached anywhere on the documented import path. The ✗ verdict is confirmed.

## 4. Feature rows and new features: readers, containers, linking

All cited implementations exist at the pinned commits. Registrations verified: `diann` ([diann_pg_reader.py L12](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/diann_pg_reader.py#L12)), `maxquant` ([maxquant_pg_reader.py L130](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/maxquant_pg_reader.py#L130)), `fragpipe` ([fragpipe_pg_reader.py L47](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/fragpipe_pg_reader.py#L47)), `spectronaut` / `spectronaut_report` ([spectronaut_reader.py L108](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/spectronaut_reader.py#L108), [dia_psm_reader.py L143](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/psm_reader/dia_psm_reader.py#L143)), `alphadia`, `alphapept` ([alphapept_pg_reader.py L294](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/alphapept_pg_reader.py#L294)), `directlfq` ([directlfq_pg_reader.py L12](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/directlfq_pg_reader.py#L12)), `mztab` ([mztab_pg_reader.py L116](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/mztab_pg_reader.py#L116)). The documentation links describe the cited code (alphapepttools docstrings for diann/maxquant/spectronaut/alphadia/alphapept; alphabase docstrings for fragpipe/directlfq/mztab). `mulink_from_anndatas` ([mulink_reader.py L96-L253](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/mulink_reader.py#L96-L253)) links feature levels via a sparse adjacency matrix and matches no existing part-list row. The quant-reader feature writes wide standardized TSVs (both the long and wide reformatters produce wide output); it lives only in alphabase — a grep of the alphapepttools source for `quant_reader_manager`, `import_data` or `aq_reformat` finds nothing — but the report attributes the implementation to AlphaBase explicitly, so the label is accurate and neutral. None of the new-feature labels duplicates an existing part-list row.

## 5. reads a generic long or wide table: wide half missing

The cited implementation, `AnnDataFactory(psm_df=...).create_anndata(...)`, accepts only a long-form DataFrame: it requires `sample_id_column`, `feature_id_column` and `intensity_column` as columns of one table and pivots them ([anndata_factory.py L171-L207](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L171-L207)), and the class docstring describes the input as "a longtable" ([L29-L30](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L29-L30)). The report's own implementation text concedes this ("for a long DataFrame"). A search of the alphapepttools source and docs finds no wide-table import entry point in `io/` (the only "wide" hits are plotting concerns in `pl/plots.py`), and the exported io API is only `AnnDataFactory`, `list_available_reader`, `mulink_from_anndatas`, `read_pg_table`, `read_psm_table` ([io/__init__.py](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/__init__.py)). The part-list row scope is "Imports a user-supplied long or wide quantification table through a documented entry point"; since wide tables cannot be imported, the found-status overstates the feature and the check is a false claim for the "or wide" half.

# Not run

- Runtime behaviour was not exercised: for example whether `read_pg_table` on an mzTab file actually fails or coerces the unconverted text intensities, and whether the `.aq_reformat.tsv` round-trips, were assessed from source only.
- Reachability of the alphabase quant_reader_manager path from an alphapepttools installation was checked only by grepping the alphapepttools source for references; no import test was run.
- The reviewed report's claim that the Codex build version and model variant were not exposed could not be fully assessed: the session metadata does contain `cli_version: 0.174.0`, so the report understates what was available to it, but this does not affect any verdict or feature claim.