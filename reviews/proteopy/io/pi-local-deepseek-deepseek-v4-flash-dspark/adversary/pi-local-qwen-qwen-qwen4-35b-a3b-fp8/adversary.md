---
title: "proteopy — IO: adversary review"
author: "Wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteopy
  part: io
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: IO-STD-INPUT
      outcome: "confirmed"
      reason: "All four cited evidence links show what the report claims, and no diagnostic accompanies the silent column renaming or type coercion in read.long. See 1."
    - criterion: IO-STD-OUTPUT
      outcome: "confirmed"
      reason: "tests/read/ contains only an empty __init__.py and a repository-wide search finds no test of read.diann/read.long, so EA6.0 is unmet; G4.0 does not apply as the read part writes no local files. See 2."
    - criterion: IO-PRV-SOURCE
      outcome: "confirmed"
      reason: "All three AnnData constructions build the object without an uns block and no .uns or provenance metadata exists anywhere in the read module. See 3."
  feature_checks:
    - label: reads DIA-NN output
      outcome: "confirmed"
      reason: "pr.read.diann(diann_output_path, aggr_level, version, **kwargs) exists and dispatches to version-specific handlers; the API doc lists proteopy.read.diann. See 4."
    - label: writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)
      outcome: "confirmed"
      reason: "Both read entry points build an AnnData with X, obs and var, and the README documents the AnnData ecosystem positioning. See 5."
  not_run:
    - "Could not execute the tool, its tests or scripts (prohibited); all checks are source-only at the pinned commit."
    - "The 'unclear' entries (MaxQuant, generic long/wide table) are not checked per the skill's rule that only 'found' and new-feature entries are checked."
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

# Method

- Components cloned: proteopy at 75b031b20837be74f75e3f2be47acb2148a52be7 (tag v0.1.1)
- Session read: the session shows the reviewer read the qpda-review skill and its part list and standards, cloned the repository, read `proteopy/read/__init__.py`, `read/diann.py`, `read/long.py`, `proteopy/__init__.py`, `pp/quantification.py`, `utils/pandas.py`, `utils/anndata.py`, `utils/parsers.py`, `README.md`, `docs/sphinx/source/api/read.rst`, `AGENTS.md` (two ranges), `HISTORY.md` (two ranges), `docs/sphinx/source/api/index.rst`, dataset and tutorial files, and ran `find`/`rg` searches for MaxQuant/FragPipe/Spectronaut/AlphaDIA mentions, write/export calls, `.uns` provenance, and read-function references in `tests/`; every range the report cites was opened with `nl -ba`/`sed -n`. The reviewer installed and executed nothing; no instructions to reviewers or AI agents were found in the repository.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

All three verdict checks are confirmed and both found features are confirmed; there are no false claims. The report's evidence links all show the claimed code at the pinned commit, its session opened every cited link, and it ran no tool code. The only minor imprecision found is in Defect 2: the v1.0.0 handler's second assert (peptide-to-protein mapping) carries no message, so "the rest of the handler raises ValueError" is not literally true of that line — this is a wording nuance in the defects list, not a defect in the report's verdicts.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| IO-STD-INPUT | ✗ | confirmed | All four cited links check out; column renaming and float coercion in read.long happen silently, so G2.9 is unmet. See 1. |
| IO-STD-OUTPUT | ✗ | confirmed | No tests exist for the read functions (EA6.0 unmet); G4.0 correctly judged not applicable. See 2. |
| IO-PRV-SOURCE | ✗ | confirmed | No `.uns` or provenance metadata is recorded by any read path. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| reads DIA-NN output | confirmed | `pr.read.diann` exists at the cited lines and is the documented DIA-NN entry point. See 4. |
| writes an analysis-ready container (e.g. SummarizedExperiment, AnnData) | confirmed | Both readers return an AnnData with `.X`, `.obs`, `.var` as claimed. See 5. |

# Details

## 1. IO-STD-INPUT: validation links and the silent-standardisation gap

I opened all four cited ranges. `long.py#L38-L101` shows `_validate_intensities_df` rejecting empty tables, missing columns, null IDs, non-numeric `intensity`, and duplicate `(sample, feature)` rows with `ValueError` messages naming offending rows (L96-99). `long.py#L208-L222` shows the duplicate-annotation `warnings.warn` keeping the first occurrence. `diann.py#L381-L393` shows the obs/var uniqueness warnings. `utils/anndata.py#L130-L160` shows `check_proteodata`'s duplicate-index raise/warn. The G2.9 gap is real: `long.py` renames columns via `rename_map` (L65-69) and coerces with `astype(float)` (L479, L594) with no diagnostic, and G2.9 in the standards explicitly names "standardisation of variable names" and information-losing type conversion. The verdict is supported.

- [read.long validation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L38-L101)
- [read.long silent column renaming](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L65-L69)
- [read.long silent float coercion](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L474-L482)
- [check_proteodata](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/utils/anndata.py#L130-L152)

## 2. IO-STD-OUTPUT: no tests for return values; G4.0 correctly not applied

`find src/proteopy/tests` shows `tests/read/` contains only `__init__.py` (0 lines, confirmed by `wc -l`), and a repository-wide `rg` over `tests/` for `read.diann|read.long|.diann(|.long(|proteopy.read` returns nothing. The only read-related tests concern `utils` helpers, not the read entry points, so EA6.0 is unmet and the report's ✗ stands. The docstring citation `diann.py#L674-L679` shows the documented `Returns` structure, and `long.py#L368-L392` shows `_finalize_adata` returning the validated AnnData. G4.0 (file-suffix generation for outputs written to local files) is correctly judged not applicable: the read entry points write no local files — the `to_csv` calls the report mentions are indeed in the download module (`proteopy/download/*.py`), outside this part. The session opened every cited link.

- [diann documented Returns](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L674-L679)
- [read.long _finalize_adata](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L368-L392)

## 3. IO-PRV-SOURCE: no provenance recorded

All three cited constructions build the AnnData without an `uns` block: `diann.py#L373-L377` (v1.0.0), `diann.py#L589` (v1.9.1), `long.py#L376-L380`. My own `rg` for `.uns[` and `uns=` across `proteopy/read/` finds nothing, and the `version` argument of `diann()` is used only for handler dispatch (L722-724) and never stored; the input path is not retained. The criterion is genuinely unmet.

- [v1.0.0 AnnData construction](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L373-L377)
- [v1.9.1 AnnData construction](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L588-L590)
- [read.long AnnData construction](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L368-L380)

## 4. Feature "reads DIA-NN output": confirmed

`diann()` is defined at `diann.py#L613-L729` exactly as cited, with the signature `diann(diann_output_path, aggr_level, version="1.0.0", **kwargs)`, a docstring describing TSV/parquet reports, and dispatch through `_resolve_version_handler` to the v1.0.0/v1.9.1 handlers; `proteopy/read/__init__.py` exports it. The documentation link `read.rst#L10-L22` lists DIA-NN as a supported format and `proteopy.read.diann` under Functions. One nuance: the docstring's claim that `.obs` contains `sample_id` is inaccurate for the v1.0.0 handler (which builds `run_id`, L326-328) — the report already flags this as a defect, and it does not undermine the feature's existence.

- [diann entry point](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L613-L729)
- [read.rst supported formats](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/read.rst#L10-L22)

## 5. Feature "writes an analysis-ready container": confirmed

`diann.py#L373-L377` shows `ad.AnnData(X=X, var=var, obs=obs)` and `long.py#L376-L380` shows the same in `_finalize_adata`, with `X` built from numeric intensities and `obs`/`var` carrying sample and feature metadata (e.g. `var["peptide_id"]`, `var["protein_id"]` at diann.py L581-582). The documentation link `README.md#L19-L23` describes bringing quantitative proteomics into the AnnData ecosystem and storing data and metadata in a single portable object; the docstrings and `read.rst` also document the AnnData return. The label says "writes" but in a Python library returning the container is the documented mechanism, and the report's implementation field states this explicitly, so the feature is confirmed.

- [diann AnnData with obs/var](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L373-L377)
- [README AnnData positioning](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L19-L23)

# Not run

- Could not execute the tool, its tests or scripts (prohibited); all checks are source-only at the pinned commit 75b031b20837be74f75e3f2be47acb2148a52be7.
- The report's "unclear" entries (MaxQuant reader, generic long/wide table) are not checked, per the skill's rule that only `"found"` and new-feature entries are checked; for MaxQuant I only noted that `rg` finds MaxQuant mentions in README/index.rst claims and in `docs/sphinx/source/api/manual/maxquant.rst`, which documents the MaxQuant contaminant database, not a reader.
- Did not re-run the reviewer's YAML parse of the report front matter; the YAML was re-parsed during this adversary review's self-check instead.