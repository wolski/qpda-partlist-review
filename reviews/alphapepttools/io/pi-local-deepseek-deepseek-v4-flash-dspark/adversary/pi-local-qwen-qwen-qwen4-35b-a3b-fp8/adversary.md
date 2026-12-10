---
title: "alphapepttools — IO: adversary review"
author: "wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: alphapepttools
  part: io
  reviewed_report:
    harness: pi 1.8.0
    model: claude
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: IO-STD-INPUT
      outcome: "confirmed"
      reason: "No length/type assertions on the read entry points; non-unique feature indices are silently flattened (pg_reader) or aggregated with aggfunc='first' without a diagnostic. See 1."
    - criterion: IO-STD-OUTPUT
      outcome: "confirmed"
      reason: "The AnnData return structure (X, obs, var) is documented in the docstrings and the tests assert dimensions, names and values; the io module performs no local-file writing. See 2."
    - criterion: IO-PRV-SOURCE
      outcome: "confirmed"
      reason: "The AnnData objects are constructed from X/var/obs only; no .uns or other field records the source software, version or input paths, so 'not claimed' is accurate. See 3."
  feature_checks:
    - label: reads DIA-NN output
      outcome: "confirmed"
      reason: "'diann' is registered for both pg and psm readers and listed in the docstrings' supported formats. See 4."
    - label: reads MaxQuant output
      outcome: "confirmed"
      reason: "'maxquant' is registered for both pg and psm readers and listed in the docstrings' supported formats. See 4."
    - label: reads FragPipe output
      outcome: "confirmed"
      reason: "'fragpipe' is registered as a pg reader and 'msfragger_psm_tsv' (MSFragger, FragPipe's search engine) as a psm reader, both with column configuration. See 4."
    - label: reads Spectronaut output
      outcome: "confirmed"
      reason: "'spectronaut' is registered for both pg and psm readers and listed in the docstrings' supported formats. See 4."
    - label: reads AlphaDIA output
      outcome: "confirmed"
      reason: "'alphadia' is registered for both pg and psm readers and listed in the docstrings' supported formats. See 4."
    - label: reads a generic long or wide table
      outcome: "confirmed"
      reason: "AnnDataFactory(psm_df=<long DataFrame>).create_anndata exists, is exported from alphapepttools.io and documented; note that only the long form is reachable — no wide-table entry point exists in alphapepttools. See 5."
    - label: writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)
      outcome: "confirmed"
      reason: "Both read functions return an ad.AnnData with X, obs and var populated; the part-list row's 'writes' scope (to a container, not to disk) is met. See 6."
    - label: reads AlphaPept output
      outcome: "confirmed"
      reason: "'alphapept' is registered as both a pg and a psm reader at the pinned commit and AlphaPept is listed in both docstrings; the label is neutral and no existing IO part-list row covers it. See 7."
    - label: reads MZTab output
      outcome: "confirmed"
      reason: "'mztab' is registered as a pg reader with column mapping in pg_reader.yaml; pg-only as the report states; label neutral, no duplicate row. See 7."
    - label: reads DirectLFQ output
      outcome: "confirmed"
      reason: "'directlfq' is registered as a pg reader with column mapping in pg_reader.yaml; pg-only as the report states; label neutral, no duplicate row. See 7."
  not_run:
    - "The test suite was not executed (skill ground rule: never run the tool's code), so it was verified only that the cited tests exist and assert the claimed properties, not that they pass."
    - "The pinned commits were verified only by cloning the tags v0.5.1 / v1.8.1 and reading rev-parse HEAD; remote commit history was not cross-checked beyond the tags."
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

- Components cloned: alphapepttools at a72c02b051954b2bc63b8b3abf89d58c2fad7445 (tag v0.5.1), alphabase at 96719ee832370292b37d10b652af78deb300ffe9 (tag v1.8.1); both HEADs match the commits pinned in the report.
- Session read: the session shows the reviewer cloned both components, then read (via `read` or `nl -ba`) alphapepttools `io/__init__.py`, `io/psm_reader.py`, `io/pg_reader.py`, `io/utils.py`, `io/anndata_factory.py`, `io/reader_columns.py`, `io/mulink_reader.py`, README.md, docs/api.md, tutorial_00_data_sources.ipynb, all `tests/io/*` and two integration tests; alphabase `pg_reader/*` (init, base, diann, alphadia, maxquant, fragpipe, spectronaut, alphapept), `psm_reader/*` (init, base, dia, alphadia, maxquant, msfragger, alphapept, utils), `constants/const_files/pg_reader.yaml` and `psm_reader.yaml`, quant long/wide format readers, alphabase docs (fragpipe rst, tutorial), and alphabase integration tests; plus read-only greps for registrations, `.uns`, warnings/raises and write calls. No tool code was executed.
- Prompt check: "passed: the session's first user message equals the rendered prompt" (input/prompt_check.txt).

# Headline

All three verdict checks are confirmed and all ten feature checks (seven found, three new) are confirmed; there are no false claims. Two caveats that do not change any outcome: the report's defect list wrongly names AlphaPept as omitted from the docstrings — the very evidence it cites lists AlphaPept at `pg_reader.py` L28 and `psm_reader.py` L39 — and the "generic long or wide table" feature is backed only by the long form (no wide-table entry point exists in alphapepttools). The review session executed no tool code, and the cloned repositories contain no instructions addressed to reviewers.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| IO-STD-INPUT | ✗ | confirmed | No length/type assertions in the read path; uniqueness is not affirmed — non-unique pg indices are silently flattened and the psm pivot aggregates with `aggfunc="first"` without diagnostics. See 1. |
| IO-STD-OUTPUT | ✓ | confirmed | Return structure documented in docstrings; tests assert names, dimensions and values; no local-file writing in `io/`. See 2. |
| IO-PRV-SOURCE | not claimed | confirmed | AnnData is built from X/var/obs only; no provenance (software, version, paths) is recorded. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| reads DIA-NN output | confirmed | `diann` registered in pg and psm providers; listed in docstrings. See 4. |
| reads MaxQuant output | confirmed | `maxquant` registered in pg and psm providers; listed in docstrings. See 4. |
| reads FragPipe output | confirmed | `fragpipe` pg reader and `msfragger_psm_tsv` psm reader registered with yaml config. See 4. |
| reads Spectronaut output | confirmed | `spectronaut` registered in pg and psm providers; listed in docstrings. See 4. |
| reads AlphaDIA output | confirmed | `alphadia` registered in pg and psm providers; listed in docstrings. See 4. |
| reads a generic long or wide table | confirmed | `AnnDataFactory(psm_df=...)` exists, is exported and documented for long tables; wide is not reachable in alphapepttools (noted, not disqualifying for the disjunctive row). See 5. |
| writes an analysis-ready container | confirmed | Both readers return `ad.AnnData` with X/obs/var. See 6. |
| reads AlphaPept output (new) | confirmed | `alphapept` registered in both providers; listed in docstrings; neutral label, no duplicate row. See 7. |
| reads MZTab output (new) | confirmed | `mztab` pg reader registered with yaml config; neutral label, no duplicate row. See 7. |
| reads DirectLFQ output (new) | confirmed | `directlfq` pg reader registered with yaml config; neutral label, no duplicate row. See 7. |

# Details

## 1. IO-STD-INPUT: no assertions, silent uniqueness loss

Checked the documented entry points `read_pg_table`, `read_psm_table` and `AnnDataFactory` at v0.5.1, plus a grep of all `raise`/`warnings.warn`/`assert` in `src/alphapepttools/io/`. The only raises concern missing required columns (`anndata_factory.py` L178-186) and mulink adjacency problems; there are no runtime length or type assertions on `path`/`file_paths` or the other arguments (types exist only as annotations). Uniqueness of feature/sample identifiers is not affirmed with a diagnostic: `pg_reader.py` L116-126 silently converts a non-unique index to columns with an integer index (no warning), and `anndata_factory.py` L189-196 pivots with `aggfunc="first"`, silently collapsing duplicate feature ids (the `read_psm_table` docstring L29-34 documents the "first" aggregation but the code emits no warning). This matches the report's ✗ verdict and its reason; the session shows the reviewer ran the greps that found this and read the cited code.

- [read_pg_table body](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L107-L129)
- [create_anndata pivot with aggfunc="first"](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L177-L203)

## 2. IO-STD-OUTPUT: documented and tested return structure

The `Returns` sections of `read_pg_table` (L56-66), `read_psm_table` (L76-86) and `AnnDataFactory.create_anndata` (L132-169) document X/obs/var. The tests assert the claimed properties: `tests/io/test_anndata_factory.py` compares `obs`, `var` and `to_df()` against reference AnnData objects (L157-159, L260-262, L288-290), asserts shapes and names (L182-185, L208-211, L231) and X values including NaN handling (L185, L211-215); `tests/io/test_pg_reader.py` asserts `var_names`, `obs_names` and var columns (L81-83, L98-100). A grep of `io/` shows no file-writing calls, so G4.0 (file-name suffixes) is indeed inapplicable, as the report states. Verdict ✓ confirmed.

- [test_create_anndata_with_missing_intensity_values](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/io/test_anndata_factory.py#L162-L185)
- [read_psm_table Returns docstring](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/psm_reader.py#L76-L86)

## 3. IO-PRV-SOURCE: no provenance recorded

`read_pg_table` builds `ad.AnnData(X=..., var=..., obs=...)` (pg_reader.py L129) and `AnnDataFactory.create_anndata` builds it at anndata_factory.py L199-203; neither sets `.uns`, `.raw` or any provenance field, and a grep of `io/` for `uns`/`engine_version`/provenance terms finds none. The alphabase readers return plain DataFrames without attaching source metadata. The report's "not claimed" verdict is accurate; the session shows the reviewer ran the corresponding grep.

- [AnnData construction in read_pg_table](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L128-L129)

## 4. Found read features (DIA-NN, MaxQuant, FragPipe, Spectronaut, AlphaDIA)

Every cited evidence range was opened at the pinned commits and shows the claimed code: `diann_pg_reader.py` L6-12 (class + `register_reader("diann")`), `dia_psm_reader.py` L40-59 and L136-143 (`DiannReader` + registration), `maxquant_pg_reader.py` L11-130 (class through `register_reader("maxquant")` at L130), `maxquant_reader.py` L195-265 (`MaxQuantReader`; registration at L270 lies just outside the cited range but was visible in the session's grep), `fragpipe_pg_reader.py` L8-47 (class + registration, docstring documents `protein.tsv` and razor default), `msfragger_reader.py` L577-581 (`msfragger_psm_tsv` registration — MSFragger is FragPipe's search engine, so this is FragPipe PSM output), `spectronaut_reader.py` L12-108, `alphadia_pg_reader.py` L6-12, `alphadia_reader.py` L10-34. The documentation links (`psm_reader.py` L36-44, `pg_reader.py` L25-31, `pg_reader.yaml` L92-107) list these formats. All five features confirmed.

- [pg_reader.yaml fragpipe config](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/constants/const_files/pg_reader.yaml#L92-L107)
- [msfragger reader registrations](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/psm_reader/msfragger_reader.py#L577-L581)

## 5. reads a generic long or wide table: long only

`AnnDataFactory` is exported from `alphapepttools.io.__init__` and its `__init__` docstring (L21-56) and `create_anndata` (L105-207) document a user-supplied long DataFrame (sample_id, feature_id, intensity) with runnable examples; the cited evidence ranges match. Caveat: the label inherits the part-list row's "long or wide", but only the long form is reachable — alphabase's `quant_reader` long/wide format readers are not exported or referenced anywhere in alphapepttools' source or docs (the tutorial mentions only appear in stale notebook outputs from an older `alphaquant` package). Since the part-list row is disjunctive ("long or wide") and the report's implementation field itself claims only the long table, this is confirmed with the gap noted rather than a false claim.

- [AnnDataFactory long-table docstring](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L21-L56)

## 6. writes an analysis-ready container

`read_pg_table` returns `ad.AnnData(X=df.to_numpy().T, var=var_df, obs=...)` (pg_reader.py L128-129) and `read_psm_table` returns the factory's AnnData (psm_reader.py L132-144); the factory populates X with the pivoted intensities and obs/var with sample/feature indices (anndata_factory.py L198-207). The cited documentation links (psm_reader.py L76-86, pg_reader.py L56-66) describe exactly this structure. The row's scope ("writes ... to a container usable for downstream analysis") is met by returning the container. Confirmed.

- [AnnData construction in create_anndata](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L198-L207)

## 7. New features: AlphaPept, MZTab, DirectLFQ

All three labels are neutral and none matches an existing IO part-list row (grep of the part list for "alphapept", "mztab", "directlfq" finds no feature row). AlphaPept: `alphapept` is registered as pg reader (`alphapept_pg_reader.py` L294; the report's cited range L7-L300 slightly overruns the 294-line file but covers the class at L15 and the registration) and psm reader (`alphapept_reader.py` L101-103; the cited range L76-84 shows the AlphaPept-specific load/preprocess code within the same class); both alphapepttools docstrings list AlphaPept (pg_reader.py L28, psm_reader.py L39), so the documentation links describe it. MZTab: `mztab_pg_reader.py` L116 registers the pg reader and `pg_reader.yaml` L110-120 provides its mapping; the cited L116 is exactly the registration line (seen in the session's grep output). DirectLFQ: `directlfq_pg_reader.py` L12 registers the pg reader with yaml config at L123-127. All three confirmed.

- [alphapept pg reader registration](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/alphapept_pg_reader.py#L294)
- [mztab reader registration](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/mztab_pg_reader.py#L116)

Note on the report's Defects list (outside the YAML schema, not subject to a check): its claim that AlphaPept is omitted from the docstrings is contradicted by its own cited evidence — AlphaPept appears at `pg_reader.py` L28 and `psm_reader.py` L39. MZTab and DirectLFQ are pg-only readers, so their absence from the psm docstring is not an omission; pFind, Sage and OpenSWATH (psm registrations) are indeed absent from the psm docstring, so the defect is partly right but misstates the AlphaPept case.

# Not run

- The test suite was not executed (skill ground rule: never run the tool's code), so it was verified only that the cited tests exist and assert the claimed properties, not that they pass.
- The pinned commits were verified only by cloning the tags v0.5.1 / v1.8.1 and reading rev-parse HEAD; remote commit history was not cross-checked beyond the tags.