---
title: "proteopy — IO: adversary review"
author: "Accountable person unspecified (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteopy
  part: io
  reviewed_report:
    harness: "Codex (version unspecified)"
    model: "GPT-6"
  harness: "pi 1.8.0"
  model: "Qwen/Qwen4-35B-A3B-FP8"
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: "IO-STD-INPUT"
      outcome: "confirmed"
      reason: "The DIA-NN handlers use Q-value thresholds in comparisons and truthiness tests without scalar-length or numeric-type assertions, and the long reader coerces intensities to float without a diagnostic. See 1."
    - criterion: "IO-STD-OUTPUT"
      outcome: "confirmed"
      reason: "The readers document their AnnData return type, but tests/read contains only __init__.py and no test file references proteopy.read, so return structure is untested. See 2."
    - criterion: "IO-PRV-SOURCE"
      outcome: "confirmed"
      reason: "No reader writes software, version or input-path provenance into obs, var or uns; the version argument only selects the handler and the path is not retained. See 3."
  feature_checks:
    - label: "reads DIA-NN output"
      outcome: "confirmed"
      reason: "proteopy.read.diann() exists at the pinned commit, parses DIA-NN TSV and parquet reports into AnnData, and its docstring documents the behaviour. See 4."
    - label: "reads a generic long or wide table"
      outcome: "confirmed"
      reason: "proteopy.read.long() imports user-supplied long tables via a documented entry point; only the long side of the row scope is covered, a gap the report itself states. See 5."
    - label: "writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)"
      outcome: "confirmed"
      reason: "Both readers build and return an in-memory AnnData with sample and feature metadata, matching the row scope of a container usable downstream. See 6."
  not_run:
    - "Runtime behaviour (importing, executing readers, running the test suite) was not checked; the adversary review is source-only and did not install proteopy or its dependencies."
    - "The 'reads MaxQuant output' feature entry with status 'unclear' and the 'not found' entries (FragPipe, Spectronaut, AlphaDIA) were not checked, per the skill's rule that only 'found' and new-feature entries are verified."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: proteopy
> Part: io
> Components, each to be cloned at the given version:
> - proteopy: https://github.com/UKHD-NP/proteopy at v0.1.1
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: proteopy at `75b031b20837be74f75e3f2be47acb2148a52be7` (tag v0.1.1)
- Session read: the session is a Codex (v0.174.0) run whose commands match the report's Method list one-for-one: clone at v0.1.1, `git rev-parse HEAD`, full `nl -ba` reads of `proteopy/read/diann.py`, `proteopy/read/long.py`, `AGENTS.md`, `docs/sphinx/source/api/read.rst`, `proteopy/ann/base_anndata.py`, targeted reads of `proteopy/utils/pandas.py`, `tests/utils/test_anndata.py` and the CI workflow, `rg` sweeps for reader tests and format keywords across `tests`, `.github`, `README.md` and `docs`, `git ls-files tests .github`, and `git status --short`. No installation or execution of the tool or its tests appears in the session.
- Prompt check: passed — "passed: the session's first user message equals the rendered prompt"

# Headline

All three verdicts of the report are confirmed against the code at the pinned commit, and all three checked features are confirmed; no false feature claims were found. The evidence links open at the cited ranges, and the session shows the reviewer opened every file it cites. The AGENTS.md instruction text in the repository was treated as content and not followed, matching the report's note.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| IO-STD-INPUT | ✗ | confirmed | Threshold arguments are used without length/type assertions (G2.0, G2.1) and long-table intensities are cast to float without a diagnostic (G2.9). See 1. |
| IO-STD-OUTPUT | ✗ | confirmed | Return types are documented but no test in the tracked suite exercises the readers (EA6.0); tests/read holds only `__init__.py`. See 2. |
| IO-PRV-SOURCE | ✗ | confirmed | No software, version or input-path provenance is stored with the imported data. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| reads DIA-NN output | confirmed | `proteopy.read.diann()` at diann.py L613–L729 dispatches by version to TSV/parquet handlers returning AnnData; the docstring at L619–L672 documents it. See 4. |
| reads a generic long or wide table | confirmed | `proteopy.read.long()` reads user-supplied long tables through a documented entry point; only the long side of the scope is implemented, as the report states. See 5. |
| writes an analysis-ready container (e.g. SummarizedExperiment, AnnData) | confirmed | Both readers return in-memory AnnData with obs and var metadata, satisfying the row scope. See 6. |

# Details

## 1. IO-STD-INPUT: missing length/type checks on thresholds and coercion diagnostic

I opened every cited range. The long reader validates thoroughly at `long.py` L38–L101 (empty table, missing columns, null IDs, non-numeric intensity, duplicate sample–feature keys, each with a message), and the legacy DIA-NN handler checks `aggr_level`, `run_parser` callability and required columns at `diann.py` L94–L151, with duplicate-axis-name warnings at L381–L395. However, the legacy handler's Q-value thresholds enter only truthiness tests and comparisons (`if precursor_pval_max: data_sub[data_sub['Q.Value'] <= precursor_pval_max]`, L238–L250), and the parquet handler does the same with `if max_precursor_q is not None: data[data["Q.Value"] <= max_precursor_q]` (L498–L508); neither asserts scalar length or numeric type (G2.0, G2.1). The long reader's `intensity_matrix.astype(float)` (L479, L594) coerces to floating point with no diagnostic about potential precision loss (G2.9). The criterion requires inputs checked for length and type with diagnostics; the ✗ is supported.

- [Legacy threshold comparisons](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L237-L253)
- [Parquet threshold comparisons](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L497-L513)
- [Long-table validation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L38-L101)
- [Peptide-mode float coercion](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L474-L486)

## 2. IO-STD-OUTPUT: documented but untested return structure

The documentation exists: `diann.py` L674–L679 specifies `ad.AnnData` of shape `(n_samples, n_peptides)` with `sample_id`, `peptide_id`, `protein_id`; `long.py` L721–L725 documents the AnnData return and L800–L814 shows a 2 × 2 example. For the test side, `git ls-files tests` at the pinned commit shows `tests/read/__init__.py` and nothing else under `tests/read/`, and a repository-wide search for `diann`, `pr.read` or `proteopy.read` in `tests`, `.github` and `pyproject.toml` finds no test usage; the CI step runs `pytest -v -s tests/` (workflow L113–L115) over a suite that never calls the readers. The validator test the report cites (`tests/utils/test_anndata.py` L371–L397) constructs its AnnData by hand and asserts `check_proteodata`, not the readers. The ✗ is supported.

- [DIA-NN return documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L674-L679)
- [Long reader documented example](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L800-L814)
- [CI pytest command](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/.github/workflows/format-code_perform-tests_on_push-pr.yaml#L113-L115)

## 3. IO-PRV-SOURCE: no source provenance recorded

`diann()` resolves the `version` argument only to select the handler (`_resolve_version_handler`, L51–L75, dispatch L607–L610, L722–L729) and does not record it. The legacy handler builds `obs = pd.DataFrame({'run_id': X.index})` (L326–L329), the parquet handler `obs["sample_id"] = obs.index` (L553–L555); neither writes to `uns`, and a search for `uns` or provenance fields across both reader modules finds none. The long reader loads its inputs with `load_dataframe` and passes the frames to `_finalize_adata`, which builds AnnData from matrix, obs and var only (L368–L392). Neither the input path nor the source software is retained with the returned object, so the ✗ is supported.

- [Version dispatch](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L722-L729)
- [Legacy output construction](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L325-L395)
- [Long reader AnnData construction](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L368-L392)

## 4. reads DIA-NN output: entry point exists as labelled

`proteopy/read/__init__.py` exports `diann`, the function is defined at `diann.py` L613 with the cited evidence range L607–L729 covering the dispatch table and function, and the documentation range L618–L672 is the parameter docstring describing report parsing, filtering, aggregation and AnnData return. The session shows `diann.py` was read in full, so the cited evidence was opened. Confirmed.

- [proteopy.read.diann()](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L607-L729)

## 5. reads a generic long or wide table: long side confirmed, wide side absent

`proteopy.read.long()` at `long.py` L646 onward is a documented entry point that loads a user-supplied long table (`load_dataframe`, L852–L865) and dispatches to peptide or protein builders (L867–L891), matching the evidence range. The row scope mentions wide tables too; no wide-format reader exists in the read module, and the report's implementation field already narrows the claim to "proteopy.read.long() for long tables". The evidence, documentation link (docstring L657–L707) and the narrowed claim are consistent, so the feature is confirmed with the gap noted.

- [proteopy.read.long() docstring](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L657-L707)
- [Loading and dispatch](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L852-L891)

## 6. writes an analysis-ready container: in-memory AnnData returned

`_finalize_adata` in `long.py` L368–L392 builds `ad.AnnData` from the intensity matrix with obs and var and validates it with `check_proteodata`; the DIA-NN handlers likewise return AnnData (L373–L377, L589). The documentation link `docs/sphinx/source/api/read.rst` L7–L22 describes import into AnnData objects. The result is an in-memory rather than on-disk container, which the report states, and the row scope ("a container usable for downstream analysis") is met. Confirmed.

- [_finalize_adata](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L368-L392)
- [read API documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/read.rst#L7-L22)

# Not run

- Runtime behaviour of the tool (imports, reader execution, test suite) was not checked; this adversary review is source-only and did not install proteopy or any dependency.
- The feature entries with status "unclear" ("reads MaxQuant output") and "not found" (FragPipe, Spectronaut, AlphaDIA) were not checked, per the skill's rule that only "found" and new-feature entries are verified; the report's `new_features` list is empty, so no new-feature check was due.
- The report's defects list was not re-investigated, per the skill's scope; the reviewer's AGENTS.md note was consistent with what the session shows (the file was read, nothing from it was executed).