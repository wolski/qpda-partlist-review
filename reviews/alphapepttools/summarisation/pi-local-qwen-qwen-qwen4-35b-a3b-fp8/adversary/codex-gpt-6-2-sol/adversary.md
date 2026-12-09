---
title: "alphapepttools — Summarisation: adversary review"
author: "qpda automation (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: alphapepttools
  part: summarisation
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: Codex version unavailable
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: SUM-STD-DOC
      outcome: "confirmed"
      reason: "The documented API reads intensities at the requested feature level and offers no standalone precursor-to-protein quantification method. See 1."
    - criterion: SUM-UNB-LABELS
      outcome: "confirmed"
      reason: "The import pivot uses sample and feature identifiers, with experimental metadata attached afterward. See 2."
    - criterion: SUM-PRV-LINK
      outcome: "confirmed"
      reason: "The readers load existing intensities and the cross-level mapping records feature relationships. See 3."
    - criterion: SUM-STD-TEST
      outcome: "disputed"
      reason: "The integration citation ends at fixture setup and misses the comparison it is cited for. See 4."
  feature_checks:
    - label: "first-value selection when collapsing PSM intensities to protein level"
      outcome: "false claim"
      reason: "The cited documentation describes metadata selection and does not document first-value selection for intensities. See 5."
  not_run:
    - "Runtime behavior was not checked. The skill permits only static inspection of the reviewed tool."
    - "AlphaBase and AlphaQuant internals were outside the pinned component. The local calls into them were inspected."
    - "Tutorial and study notebooks were searched by keyword and were not read cell by cell."
    - "The exact Codex harness version and model variant were unavailable."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: alphapepttools
> Part: summarisation
> Components, each to be cloned at the given version:
> - alphapepttools: https://github.com/MannLabs/alphapepttools at v0.5.1
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: alphapepttools at a72c02b051954b2bc63b8b3abf89d58c2fad7445 (v0.5.1).
- Session read: The pi trace shows the reviewer reading the review skill, part list, report template and general standards. Repository files opened included `README.md`, `docs/index.md`, the `pp`, `tl` and `io` export modules, `io/anndata_factory.py`, `io/psm_reader.py`, `io/pg_reader.py`, `tests/io/test_psm_reader.py` and lines 1–20 of `tests/integration/test_pg_reader.py`. The reviewer ran the clone and HEAD check, directory inspection with `ls` and `find`, searches with `grep`, file and range reads with `cat`, `head`, `wc`, `nl` and `sed`, an environment query and `pi --version`. The method section groups commands as though they were verbatim and assigns exit 0 across them. The trace includes a grep at unprefixed paths that returned three file-not-found messages inside a successful compound command. It also shows report creation and one edit, a failed Python YAML check and two Ruby YAML attempts, of which the second parsed the header before the final edit. Every file and range cited in the report was exposed in the trace.
- Prompt check: passed. “passed: the session's first user message equals the rendered prompt”

# Headline

Three verdicts are confirmed and one is disputed. The sole proposed feature is a false claim as cited because its documentation link describes metadata while the implementation selects intensities. The session shows no installation or execution of alphapepttools.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| SUM-STD-DOC | not claimed | confirmed | The documented API reads intensities at the requested feature level and offers no standalone precursor-to-protein quantification method. See 1. |
| SUM-UNB-LABELS | not claimed | confirmed | The import pivot uses sample and feature identifiers, with experimental metadata attached afterward. See 2. |
| SUM-PRV-LINK | not claimed | confirmed | The readers load existing intensities and the cross-level mapping records feature relationships. See 3. |
| SUM-STD-TEST | not claimed | disputed | The integration citation ends at fixture setup and misses the comparison it is cited for. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| first-value selection when collapsing PSM intensities to protein level | false claim | The cited documentation describes metadata selection and does not document first-value selection for intensities. See 5. |

# Details

## 1. SUM-STD-DOC: Documented quantification path

G1.0 and G1.3 concern primary references and defined terminology. The README and cited export modules support the report's scope. The protein-level configuration loads the corresponding intensity field. The AlphaQuant wrapper is a documented counterexample worth checking because it accepts a report and returns protein, proteoform and peptide results. The local wrapper delegates differential expression to the optional dependency and reads comparison results. Its documented interface does not expose a sample-by-protein abundance roll-up.

- [README scope](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/README.md#L24-L36)
- [Preprocessing exports](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/__init__.py#L1-L5)
- [Analysis exports](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/__init__.py#L1-L13)
- [IO exports](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/__init__.py#L1-L7)
- [Level-specific intensity fields](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/reader_columns.py#L19-L33)
- [AlphaQuant wrapper inputs and outputs](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L282-L326)

## 2. SUM-UNB-LABELS: Group labels in the import pivot

The normal reader passes through the level and column overrides. The factory indexes intensities by sample and feature, then adds optional observation metadata after constructing the matrix. The condition labels passed to AlphaQuant belong to its differential-expression comparison workflow.

- [PSM reader delegation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/psm_reader.py#L132-L144)
- [Intensity pivot and observation metadata](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L188-L207)
- [Condition labels in the differential-expression workflow](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L243-L272)

## 3. SUM-PRV-LINK: Cross-level mapping and value provenance

The protein-group reader imports a protein-group matrix and transposes it into AnnData. The PSM pivot selects from the specified intensity column. The reader's warning applies to finer-grained metadata in a single imported matrix. The report omits the documented MuLink path, which does preserve cross-level feature relationships from metadata. That path keeps the supplied matrices and records links between feature IDs. It supplies no provenance for an in-tool precursor-to-protein calculation.

- [Protein-group reader documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L17-L31)
- [Protein-group matrix import](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L107-L129)
- [Metadata warning](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/psm_reader.py#L29-L34)
- [PSM pivot](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L188-L203)
- [MuLink feature mapping](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/mulink_reader.py#L96-L127)

## 4. SUM-STD-TEST: Fixture citation and pivot tests

The PSM-reader citation shows mocked delegation. The integration citation at lines 9–20 shows paths and fixture filenames. The reviewer stopped at line 20 in the session, before the comparisons at lines 40–62. The pinned tests do compare imported protein-group matrices with stored references. The reviewer also missed factory tests for duplicate protein intensities and empty inputs. The duplicate test expects 100 for the first sample despite a second input of 200. These tests cover import behavior. The citation gap warrants a dispute under the skill even though the pinned test code supports the narrower conclusion that these are import tests. G5.4, G5.8a and G5.8c concern known results, zero-length inputs and all-missing inputs.

- [PSM-reader delegation test](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/io/test_psm_reader.py#L1-L34)
- [Cited integration fixture lines](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/integration/test_pg_reader.py#L9-L20)
- [Actual integration assertions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/integration/test_pg_reader.py#L40-L62)
- [Factory duplicate and empty-input tests](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/io/test_anndata_factory.py#L188-L231)

## 5. first-value selection when collapsing PSM intensities to protein level: Documentation mismatch

The reader delegates to the factory, which uses `aggfunc="first"` for the intensity column, skipping missing values. With the default protein level it uses the protein-level intensity field carried in the PSM table. The label is neutral and the behavior falls outside the five existing summarisation rows. The cited documentation describes the loss of finer-grained metadata and gives a peptide-sequence example. It never states the intensity-selection rule, so the proposed feature fails the documentation check despite the source and duplicate-protein test supporting the selection behavior.

- [Protein-level default](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/psm_reader.py#L10-L21)
- [Cited metadata documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/psm_reader.py#L29-L34)
- [Reader delegation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/psm_reader.py#L132-L144)
- [Intensity pivot](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L188-L203)
- [Duplicate protein test](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/io/test_anndata_factory.py#L188-L214)

# Not run

- Runtime behavior was not checked. The skill permits only static inspection of the reviewed tool.
- AlphaBase and AlphaQuant internals were outside the pinned component. The local calls into them were inspected.
- Tutorial and study notebooks were searched by keyword and were not read cell by cell.
- The exact Codex harness version and model variant were unavailable.
