---
title: "proteopy — IO: AI-assisted part review"
author: "QPDA review operator (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: proteopy
  part: io
  components:
    - name: proteopy
      repository: https://github.com/UKHD-NP/proteopy
      version: v0.1.1
      commit: 75b031b20837be74f75e3f2be47acb2148a52be7
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: IO-STD-INPUT
      verdict: "✓"
      reason: "Both readers validate argument values, required columns, ID nullness, intensity dtype and identifier uniqueness, with diagnostic messages. See 1."
    - criterion: IO-STD-OUTPUT
      verdict: "✗"
      reason: "Return types and structure are documented in docstrings, but the readers have no tests at all (tests/read holds only __init__.py), so EA6.0 is not met. See 2."
    - criterion: IO-PRV-SOURCE
      verdict: "✗"
      reason: "The DIA-NN version argument selects a parser but is not stored, and neither reader records the input file path or source software with the returned AnnData. See 3."
  features:
    - label: "reads DIA-NN output"
      status: "found"
      implementation: "proteopy.read.diann (pr.read.diann), dispatching to a TSV handler for DIA-NN v1.0.0 and a parquet handler for v1.9.1"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L613-L618, https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L78-L147, https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L398-L433"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L619-L693, https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/read.rst#L10-L13"
    - label: "reads MaxQuant output"
      status: "not found"
    - label: "reads FragPipe output"
      status: "not found"
    - label: "reads Spectronaut output"
      status: "not found"
    - label: "reads AlphaDIA output"
      status: "not found"
    - label: "reads a generic long or wide table"
      status: "unclear"
      implementation: "proteopy.read.long (pr.read.long) for long-format tables"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L644-L656"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L657-L700, https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/read.rst#L10-L13"
      note: "The row covers long or wide tables. pr.read.long fully offers the long half (path or DataFrame input, column_map, annotations); no reader or option for wide-format quantification tables exists anywhere in the package, so the row only partly matches."
    - label: "writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)"
      status: "found"
      implementation: "pr.read.diann and pr.read.long return ad.AnnData objects holding intensities in .X and sample/feature metadata in .obs/.var"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L588-L604, https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L368-L392"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L674-L679, https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb"
  new_features: []
  defects:
    - summary: "README advertises 'Flexible data import from DIA-NN, MaxQuant, and generic tabular formats', but no MaxQuant reader exists; the API docs list only DIA-NN and long-format import and proteopy/read contains only diann.py and long.py."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L54-L54, https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/read.rst#L10-L13"
    - summary: "The shared diann() docstring states .obs contains 'sample_id', but the v1.0.0 handler builds obs with a 'run_id' column instead and never runs check_proteodata; only the v1.9.1 handler sets sample_id."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L674-L679, https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L325-L329"
  not_run:
    - "The tool and its test suite were never executed (skill rule); test behaviour is judged from reading tests/ only."
    - "Whether the sphinx tutorials execute as documented was not checked; tutorial notebooks were read as documentation, not run."
    - "The bundled example datasets under data/ were inspected only by file listing, not content-validated."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteopy
> Part: io
> Components, each to be cloned at the given version:
> - proteopy: https://github.com/UKHD-NP/proteopy at v0.1.1
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin (skills/qpda-review of the qpda-partlist-review project).

# Method

- Components cloned: proteopy at 75b031b20837be74f75e3f2be47acb2148a52be7 (tag v0.1.1)
- Commands run, verbatim, with their exit status:
  - `git clone --depth 1 --branch v0.1.1 https://github.com/UKHD-NP/proteopy src/proteopy` — exit 0
  - `git -C src/proteopy rev-parse HEAD` — exit 0, printed `75b031b20837be74f75e3f2be47acb2148a52be7`
  - `ls`, `find`, `grep -rn`, `nl -ba`, `sed -n`, `wc -l` on the cloned tree and on the skill's references — all exit 0
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

ProteoPy v0.1.1 offers data import through two documented entry points: `pr.read.diann` (DIA-NN TSV and parquet reports, version-dispatched) and `pr.read.long` (generic long-format peptide/protein tables), both returning validated AnnData containers. Input validation is thorough and diagnostic for both readers, but the readers have no tests at all, so the documented output structure is untested, and neither reader records the source software, its version or the input file with the imported data. No readers exist for MaxQuant, FragPipe, Spectronaut or AlphaDIA output, despite a README line claiming MaxQuant import.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| IO-STD-INPUT | ✓ | Both readers check argument values, required columns, ID nullness, intensity dtype and identifier uniqueness, with diagnostic messages. See 1. |
| IO-STD-OUTPUT | ✗ | Return types/structure are documented in docstrings, but no test exercises either reader (tests/read contains only `__init__.py`), so EA6.0 fails. See 2. |
| IO-PRV-SOURCE | ✗ | The `version` argument only selects a parser; no source software, version or input file is stored in the returned AnnData. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| reads DIA-NN output | found | [`pr.read.diann`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L613-L618), [documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L619-L693) |
| reads MaxQuant output | not found | |
| reads FragPipe output | not found | |
| reads Spectronaut output | not found | |
| reads AlphaDIA output | not found | |
| reads a generic long or wide table | unclear | [`pr.read.long`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L644-L656) covers long-format tables (path or DataFrame, `column_map`, annotations); no wide-format reader exists, so the row only partly matches. |
| writes an analysis-ready container (e.g. SummarizedExperiment, AnnData) | found | [`pr.read.diann` / `pr.read.long` return `ad.AnnData`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L588-L604), [documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L674-L679) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| none | |

# Details

## 1. IO-STD-INPUT: input length, type and uniqueness checks

`pr.read.long` validates its inputs thoroughly with diagnostic messages: `level` is required and restricted to `{"peptide", "protein"}` (long.py L815–L827), `fill_na`/`zero_to_na` are mutually exclusive (L829–L832), and unsupported `column_map` keys are rejected (L834–L850). `_validate_intensities_df` (long.py L38–L101) rejects an empty intensities frame (length check, G2.0), lists missing required columns, rejects missing values in every ID column, raises a `TypeError` when `intensity` is not numeric (type check, G2.1), and raises on duplicate `(sample_id, peptide_id)` (or `(sample_id, protein_id)`) entries with the first five offending combinations shown. The finished object is passed through `check_proteodata` in `_finalize_adata` (long.py L368–L392), which enforces 2-D shape, obs/var synchronisation and — via `_check_uniqueness` (utils/anndata.py L122–L152) — uniqueness of sample and feature identifiers, and rejects infinite values in `.X` (G2.16, EA2.1).

The DIA-NN reader validates similarly: the v1.0.0 handler checks `aggr_level` against a fixed option list, requires `run_parser` to be callable, and raises listing every missing required column before reading (diann.py L96–L147); duplicate obs/var names are made unique with explicit warnings (diann.py L381–L393). The v1.9.1 handler checks `run_parser` callability, resolves `aggr_level` by regex with a diagnostic error listing valid patterns (diann.py L33–L49), rejects protein-level aggregation and conflicting `fill_na`/`zero_to_na` (L416–L433), and validates the final object with `check_proteodata` (L603). Column presence for the parquet path is left to `pandas.read_parquet`. Overall the design checks lengths, types and identifier uniqueness with diagnostic messages, meeting G2.0, G2.1, G2.9 and EA2.1 for this part's entry points.

- [pr.read.long argument validation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L815-L850)
- [_validate_intensities_df](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L38-L101)
- [_finalize_adata → check_proteodata](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L368-L392)
- [_check_uniqueness](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/utils/anndata.py#L122-L152)
- [DIA-NN v1.0.0 required-column check](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L112-L147)
- [DIA-NN v1.9.1 validation and final check](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L416-L433)

## 2. IO-STD-OUTPUT: documented but untested output structure

The return structure is documented: the `diann()` docstring's Returns section specifies an `ad.AnnData` of shape `(n_samples, n_peptides)` with `sample_id` in `.obs` and `peptide_id`/`protein_id` in `.var` (diann.py L674–L679), and `long()`'s docstring documents the returned AnnData with examples showing its `obs`/`var` columns (long.py L657–L814). The API page `read.rst` lists both functions. However, EA6.0 requires that return values be tested (classes/types, dimensions, column names), and the repository contains no tests for the readers: `tests/read/` holds only an empty `__init__.py`, and the only reader-adjacent test file, `tests/utils/test_anndata.py`, tests the `is_proteodata`/`check_proteodata` validators on hand-built AnnData objects, not the output of `pr.read.diann` or `pr.read.long`. G4.0 (file suffixes for written outputs) does not apply because the readers do not write files; writing to disk is left to AnnData's own `write` methods. The documentation half of the criterion is met, the testing half is not, so the criterion fails.

- [diann() Returns docstring](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L674-L679)
- [tests/read holds only this empty __init__.py](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/read/__init__.py)
- [Validator tests, not reader tests](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/utils/test_anndata.py#L1-L52)

## 3. IO-PRV-SOURCE: source software, version and input files are not recorded

The tool performs IO but records no provenance with the imported data. `pr.read.diann` takes a `version` argument, but it is used solely to select the parsing handler via `_resolve_version_handler` (diann.py L613–L618, L722–L729); neither handler writes the version, the file path or any other source information into the returned object — the v1.9.1 handler builds `obs` with only `sample_id` and `var` with identifier columns (diann.py L548–L583), and the v1.0.0 handler likewise stores no provenance. `pr.read.long` accepts a path or a DataFrame and records nothing about the input; its `_finalize_adata` (long.py L368–L392) builds the AnnData from the intensity matrix, obs and var without any `uns` or attribute capturing the source. A search for `uns[` assignments in the package finds provenance storage only in the preprocessing modules (imputation, normalization), not in `read/`. The criterion is therefore not met.

- [diann() signature and version dispatch](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L613-L618)
- [Version used only for handler selection](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L722-L729)
- [v1.9.1 AnnData construction without provenance](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L548-L604)
- [_finalize_adata without provenance](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L368-L392)

# Defects noticed

- The README's Key Features claim "**Flexible data import** from DIA-NN, MaxQuant, and generic tabular formats" (README.md L54), but no MaxQuant reader exists: `proteopy/read/__init__.py` exports only `long` and `diann`, and the API documentation lists only "DIA-NN: Native report format" and "Long format" as supported formats (read.rst L10–L13). The MaxQuant pages in `docs/sphinx/source/api/manual/` concern the contaminant FASTA database, not import of MaxQuant quantification output.
- The shared `diann()` docstring documents that `.obs` contains `sample_id` (diann.py L674–L679), but the v1.0.0 handler builds `obs` with a `run_id` column (diann.py L325–L329) and does not call `check_proteodata`, so v1.0.0 output does not satisfy the documented contract; only the v1.9.1 handler sets `sample_id` (diann.py L554).

# Not run

- The tool and its test suite were never executed (skill rule); test behaviour is judged from reading `tests/` only.
- Whether the sphinx tutorial notebooks execute as documented was not checked; they were read as documentation, not run.
- The bundled example data under `data/` and `tests/data/` were inspected only by file listing, not content-validated.