---
title: "proteopy — IO: adversary review"
author: "Codex (AI-assisted, codex-cli 0.174.0 / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteopy
  part: io
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: codex-cli 0.174.0
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: IO-STD-INPUT
      outcome: "confirmed"
      reason: "Long-format import standardises input column names without a diagnostic. See 1."
    - criterion: IO-STD-OUTPUT
      outcome: "confirmed"
      reason: "Reader return structures are documented, but the configured test suite does not check them. See 2."
    - criterion: IO-PRV-SOURCE
      outcome: "confirmed"
      reason: "The readers return measurements and metadata without recording the required import provenance. See 3."
  feature_checks:
    - label: "reads DIA-NN output"
      outcome: "confirmed"
      reason: "The documented entry point dispatches to TSV and parquet report readers. See 4."
    - label: "writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)"
      outcome: "false claim"
      reason: "The cited range covers one DIA-NN constructor and does not show the two-reader implementation claimed by the report. See 5."
  not_run:
    - "Runtime parsing and returned values for real DIA-NN files, along with generic import of a MaxQuant-derived table, were not checked because the skill requires static inspection."
    - "Proteopy installation, tests, scripts, examples, and builds were not run under the static-only review procedure."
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

- Components cloned: proteopy at `75b031b20837be74f75e3f2be47acb2148a52be7` (v0.1.1).
- Session read: The reviewer opened the review skill, template, part list, and general and EDA standards. In the clone, the session shows reads of README, HISTORY, AGENTS, Sphinx API index, reader API and landing page, package and reader exports, both reader modules, the preprocessing exports and quantification module, the Karayel dataset loader and tutorial excerpt, the pandas, AnnData and parser utilities, and the reader and utility test initializers. Commands included `git clone`, `git rev-parse`, file listings with `find` and `ls`, searches with `rg` and `grep`, and reads with `cat`, `nl -ba`, `sed -n` and `wc`. The reviewer also queried harness metadata and checked the report with Python, Node and Ruby. The reader-test search exited 1 with no matches, and the Python YAML check exited 1 because PyYAML was missing. Ruby parsed the report. The report's blanket claim that inspection commands all exited 0 is inaccurate.
- Prompt check: “passed: the session's first user message equals the rendered prompt”

# Headline

Three verdicts were confirmed and none disputed. One of the two found features was flagged as a false claim because its citation does not support the reported two-reader implementation. The session shows no proteopy installation or execution and shows that the reviewer opened repository guidance addressed to LLM assistants in `AGENTS.md`. [Repository guidance](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/AGENTS.md#L1-L5)

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| IO-STD-INPUT | ✗ | confirmed | Long-format import standardises input column names without a diagnostic. See 1. |
| IO-STD-OUTPUT | ✗ | confirmed | Reader return structures are documented, but the configured test suite does not check them. See 2. |
| IO-PRV-SOURCE | ✗ | confirmed | The readers return measurements and metadata without recording the required import provenance. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| reads DIA-NN output | confirmed | The documented entry point dispatches to TSV and parquet report readers. See 4. |
| writes an analysis-ready container (e.g. SummarizedExperiment, AnnData) | false claim | The cited range covers one DIA-NN constructor and does not show the two-reader implementation claimed by the report. See 5. |

# Details

## 1. IO-STD-INPUT: Silent column standardisation

All four cited ranges appear in the session. The long reader rejects empty input, missing columns, nonnumeric intensity and duplicate sample–feature pairs. Its sample annotation path warns about duplicates, the older DIA-NN handler warns when it makes axis names unique, and the shared AnnData validator checks both axes. These support the report's findings under G2.0, G2.1 and EA2.1. The documented `column_map` standardises names silently, and both long-format paths cast intensities to float without a diagnostic. G2.9 applies to conversions that can lose or add information, including name standardisation. The negative verdict follows from the documented rename path alone.

- [Validation and column rename](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L38-L101)
- [Sample annotation warning](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L208-L222)
- [DIA-NN duplicate-name warnings](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L381-L393)
- [AnnData uniqueness checks](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/utils/anndata.py#L130-L160)
- [Float conversion in the peptide reader](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L473-L479)
- [Float conversion in the protein reader](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L588-L594)

## 2. IO-STD-OUTPUT: Documented returns without reader tests

The reviewer opened the three cited ranges. DIA-NN documents the AnnData shape and metadata, and the long reader documents its result and gives examples with expected printed output. The pinned `tests/read/` contains a zero-line initializer. Searches for reader aliases and calls found no return-value tests in the repository's test suite. The configured test command targets `tests/` without collecting the reader docstring examples. This leaves an EA6.0 gap regardless of whether individual output types meet EA4.0. The import APIs return containers in memory, so the G4.0 file-suffix requirement does not apply to those APIs.

- [DIA-NN return documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L674-L679)
- [DIA-NN v1.9.1 AnnData construction](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L589-L590)
- [Long-format AnnData construction](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L368-L392)
- [Long-format return documentation and example output](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L721-L754)
- [Configured test command](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/.github/workflows/format-code_perform-tests_on_push-pr.yaml#L113-L115)

## 3. IO-PRV-SOURCE: Import provenance is absent

The reviewer opened all three cited constructor ranges. Both DIA-NN handlers pass measurements and axis metadata to AnnData. Their sample metadata comes from the report's run identifiers, which can be transformed by a run parser. The run identifiers do not capture the path to the quantification report itself. The public entry point uses the DIA-NN version to select a handler and passes the path for loading. The long reader loads the input and annotation tables before dispatching and returns its matrix and metadata without recording the paths. No import path attaches the required source software, version and input-file provenance.

- [DIA-NN version resolution and dispatch](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L722-L729)
- [DIA-NN v1.0.0 construction](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L373-L377)
- [DIA-NN v1.9.1 construction](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L589-L604)
- [Long-format table loading and dispatch](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L852-L891)
- [Long-format AnnData finalisation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L368-L392)

## 4. reads DIA-NN output: Documented TSV and parquet import

The cited API page lists native DIA-NN reports and the `proteopy.read.diann` entry point. The cited source shows the public signature, TSV and parquet examples, and the dispatcher. The two registered handlers call the corresponding pandas loaders. This supports the feature as documented.

- [Reader API](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/read.rst#L10-L22)
- [Public DIA-NN reader and dispatch](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L607-L729)
- [TSV loading](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L136-L150)
- [Parquet loading](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L471-L475)

## 5. writes an analysis-ready container (e.g. SummarizedExperiment, AnnData): Incomplete implementation citation

The report names both public readers as its implementation. Its evidence link lands on the older DIA-NN handler's AnnData constructor. That range shows one object being constructed, with the return outside the range and the long reader in a different file. The README link describes AnnData as the portable object used for analysis. Both readers do return AnnData in the pinned code, as the supplemental links show. The false-claim outcome applies to the report's unsupported two-reader attribution at the cited range.

- [Report's AnnData documentation citation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L19-L23)
- [Report's sole implementation citation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L373-L377)
- [Older DIA-NN handler return](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L395)
- [Long-format AnnData constructor and return](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L368-L392)

# Not run

- Runtime parsing and returned values for real DIA-NN files, along with generic import of a MaxQuant-derived table, were not checked because the skill requires static inspection.
- Proteopy installation, tests, scripts, examples, and builds were not run under the static-only review procedure.
