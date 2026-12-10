---
title: "msmu — IO: adversary review"
author: "Accountable person unspecified (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: msmu
  part: io
  reviewed_report:
    harness: "Codex (version unspecified)"
    model: GPT-6
  harness: "pi 1.8.0"
  model: "Qwen/Qwen4-35B-A3B-FP8"
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: "IO-STD-INPUT"
      outcome: "confirmed"
      reason: "The cited lines show the unchecked empty-list path, index sets without uniqueness checks, and silent stringification; no length or uniqueness assertions exist elsewhere in the read path. See 1."
    - criterion: "IO-STD-OUTPUT"
      outcome: "confirmed"
      reason: "The shared parity helper explicitly does not assert dtypes, only the .X matrix dtype is tested, and the delimited writers pass filenames through with no suffix generation. See 2."
    - criterion: "IO-PRV-SOURCE"
      outcome: "confirmed"
      reason: "No field, parameter, or extraction anywhere in the readers or provenance records the version of the upstream software; only package and msmu-source versions are logged. See 3."
  feature_checks:
    - label: "reads DIA-NN output"
      outcome: "confirmed"
      reason: "read_diann exists at the cited lines and the reader-table row in data.md documents it. See 4."
    - label: "reads MaxQuant output"
      outcome: "confirmed"
      reason: "read_maxquant exists at the cited lines and the reader-table row in data.md documents it. See 4."
    - label: "reads FragPipe output"
      outcome: "confirmed"
      reason: "read_fragpipe exists at the cited lines and the reader-table row in data.md documents it. See 4."
    - label: "writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)"
      outcome: "confirmed"
      reason: "The builder constructs MuData with AnnData modalities carrying .X, .var and .obs; the tutorial documents write_h5mu at the cited lines and the round-trip test exercises it. See 4."
    - label: "reads Sage output"
      outcome: "confirmed"
      reason: "read_sage exists at the cited lines, data.md line 66 documents it, and the label is neutral with no part-list row covering Sage. See 4."
    - label: "reads DELPI output"
      outcome: "confirmed"
      reason: "read_delpi exists and does what the label says; the cited evidence range shows DelpiReader internals rather than the entry point, but the implementation and documentation links hold. See 4."
    - label: "attaches FlashLFQ peptide quantification"
      outcome: "confirmed"
      reason: "add_quant exists at the cited lines, is exported as msmu.io.add_quant, and its docstring describes the FlashLFQ attachment. See 4."
    - label: "reads a saved MuData container"
      outcome: "confirmed"
      reason: "read_h5mu exists at the cited lines and its docstring documents reading a saved H5MU file. See 4."
    - label: "exports modality results as delimited tables"
      outcome: "confirmed"
      reason: "write_csv and to_readable exist at the cited lines and are exported through msmu.io. See 4."
    - label: "exports identification tables for FlashLFQ"
      outcome: "confirmed"
      reason: "write_flashlfq_input exists at the cited lines and writes the FlashLFQ identification format. See 4."
    - label: "exports identification tables for Percolator"
      outcome: "confirmed"
      reason: "write_pin exists at the cited lines and builds the Percolator .pin table from the psm modality. See 4."
  not_run:
    - "Runtime behaviour (executing readers, writers, tutorials and tests) was not checked because the adversary skill forbids running the tool's code; all verdict checks rest on source inspection at the pinned commit."
    - "The reviewed report's Codex CLI version could not be checked beyond session metadata (cli_version 0.174.0); the report itself states the version as unspecified."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: msmu
> Part: io
> Components, each to be cloned at the given version:
> - msmu: https://github.com/bertis-informatics/msmu at v0.4.5
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: msmu at `fafd424cfe6f96e45f34524878d6983b5c4d4d82` (matches the report's pinned commit; `git rev-parse HEAD` in the clone confirms).
- Session read: the session is Codex JSONL with 12 `custom_tool_call` exec blocks. It shows: reading the qpda-review skill, report template and partlist; cloning msmu at v0.4.5; `rg`/`nl`/`sed`/`head` inspection of `msmu/__init__.py`, `_read_write/` (`_reader_registry.py`, `_base_reader.py`, `_diann.py`, `_export.py`, `_import.py`, `_delpi.py`, `_reader_utils.py`), `_core/_provenance.py`, `docs/how-it-works/data.md`, `docs/how-it-works/provenance.md`, `docs/how-it-works/summarization.md`, `docs/tutorials/dia-lfq.ipynb`, and tests (`_parity_helpers.py`, `test_read_write_h5mu_roundtrip.py`, `test_read_write_export.py`, `test_read_write_diann_sparse.py`, `test_provenance_file_inputs.py`); rendering and writing report.md via a JS script; and a final `cat report.md` self-check. The command list matches the report's Method section verbatim. Only read-only commands (`cat`, `git clone`, `rg`, `nl`, `sed`, `head`, `ls`, `git rev-parse`, `git status`) appear; nothing of the tool was installed or executed, and no repository file was modified. I spot-checked the session outputs and confirmed the reviewer saw the content of every cited range, including `summarization.md:235`, `dia-lfq.ipynb:460`, and `_provenance.py` lines 395–428, 452–465 (context), 475–490, 553–580, 617–668. A scan for injected instructions in the repository found none.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

All 3 verdicts are confirmed and all 11 feature checks (4 found features plus 7 new features) are confirmed; there are no disputed verdicts and no false feature claims. The prompt check passed, the review session ran only read-only commands and never installed or executed the tool, and the repository contains no instructions aimed at reviewers.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| IO-STD-INPUT | ✗ | confirmed | The cited lines show the unchecked empty-list path, index sets without uniqueness checks, and silent stringification; no length or uniqueness assertions exist elsewhere in the read path. See 1. |
| IO-STD-OUTPUT | ✗ | confirmed | The shared parity helper explicitly does not assert dtypes, only the .X matrix dtype is tested, and the delimited writers pass filenames through with no suffix generation. See 2. |
| IO-PRV-SOURCE | ✗ | confirmed | No field, parameter, or extraction anywhere in the readers or provenance records the version of the upstream software; only package and msmu-source versions are logged. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| reads DIA-NN output | confirmed | read_diann exists at the cited lines and the reader-table row in data.md documents it. See 4. |
| reads MaxQuant output | confirmed | read_maxquant exists at the cited lines and the reader-table row in data.md documents it. See 4. |
| reads FragPipe output | confirmed | read_fragpipe exists at the cited lines and the reader-table row in data.md documents it. See 4. |
| writes an analysis-ready container (e.g. SummarizedExperiment, AnnData) | confirmed | The builder constructs MuData with AnnData modalities carrying .X, .var and .obs; the tutorial documents write_h5mu at the cited lines and the round-trip test exercises it. See 4. |
| reads Sage output | confirmed | read_sage exists at the cited lines, data.md line 66 documents it, and the label is neutral with no part-list row covering Sage. See 4. |
| reads DELPI output | confirmed | read_delpi exists and does what the label says; the cited evidence range shows DelpiReader internals rather than the entry point, but the implementation and documentation links hold. See 4. |
| attaches FlashLFQ peptide quantification | confirmed | add_quant exists at the cited lines, is exported as msmu.io.add_quant, and its docstring describes the FlashLFQ attachment. See 4. |
| reads a saved MuData container | confirmed | read_h5mu exists at the cited lines and its docstring documents reading a saved H5MU file. See 4. |
| exports modality results as delimited tables | confirmed | write_csv and to_readable exist at the cited lines and are exported through msmu.io. See 4. |
| exports identification tables for FlashLFQ | confirmed | write_flashlfq_input exists at the cited lines and writes the FlashLFQ identification format. See 4. |
| exports identification tables for Percolator | confirmed | write_pin exists at the cited lines and builds the Percolator .pin table from the psm modality. See 4. |

# Details

## 1. IO-STD-INPUT: no length, uniqueness, or conversion diagnostics

I re-checked each cited range at the pinned commit and searched for counter-evidence.

- [Converter file-list handling](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_base_reader.py#L142-L176): `_read_files` merges with `pl.concat(...) if len(frames) > 1 else frames[0]`, so an empty list reaches `frames[0]` and raises a bare `IndexError` with no diagnostic (G2.0). The public readers (`read_sage`, `read_diann`, `read_maxquant`, `read_fragpipe`, `read_delpi` in `_reader_registry.py`) only wrap scalar arguments into lists and type-check; none rejects an empty list. `rg` for length checks (`len(file_paths)`, `not file_paths`, `empty`) in `msmu/_read_write/` found nothing.
- [Shared index construction](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_base_reader.py#L216-L223) and [DIA-NN index](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_diann.py#L77-L83): both `_make_unique_index` implementations build `filename + "." + scan/Precursor.Id` and call `set_index` without asserting uniqueness (EA2.1). `rg` for `is_unique`/`duplicated`/uniqueness assertions across `msmu/_read_write/` found no such check.
- [Conversion without diagnostics](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_base_reader.py#L225-L237): `_stringify_cols` casts columns with `.astype(str)` and `_make_h5_safe_varm_columns` (L240–L260) rewrites names and appends numeric suffixes, neither emitting a logger message (G2.9). Type and suffix checks do exist at [L93–L139](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_base_reader.py#L93-L139), matching the report's more measured statement.

The session shows the reviewer read all of these ranges (full `nl` of the registry, `sed`/`rg` slices of `_base_reader.py`, context `rg` around `_diann.py`). The ✗ verdict is supported by the design, not by a runtime probe.

## 2. IO-STD-OUTPUT: documented and largely tested, with the cited gaps

- [Shared parity helper](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/_parity_helpers.py#L100-L131): the docstring states "Dtypes are not asserted"; assertions cover modality set, obs/var names, `.X` shape and values, var column names, and per-column values. I searched all `test_read_write_*` tests for `dtype`: the only output-type assertions are `.X` dtype checks ([sparse test L69–L75](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_read_write_diann_sparse.py#L69-L75) and `test_read_write_import.py` for `add_quant`); no test asserts the class/type of individual annotation columns (EA6.0d gap), as the report claims.
- [Round-trip test](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_read_write_h5mu_roundtrip.py#L66-L88) exercises `write_h5mu`/`read_h5mu` with the parity helper, as cited.
- [Delimited export](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_export.py#L38-L66): `write_csv` passes the supplied `filename` and `sep` straight to `df.to_csv`; `rg` for suffix generation across `msmu/` found none on any writer path (G4.0 gap). `write_flashlfq_input` and `write_pin` likewise write the given filename unchanged.
- The documented layout at [data.md L25–L35](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L25-L35) and reader outputs at L64–L93 match the report's description. The ✗ verdict rests on the design-level test and naming gaps, confirmed.

## 3. IO-PRV-SOURCE: upstream software version is not recorded

- The readers are wrapped with [`@log_provenance(file_inputs=...)`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L98-L119) (and equivalents at L142, L199, L266), so file paths/URLs are captured as provenance entities ([_provenance.py L454–L483](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L454-L483)), the reader function and parameters at [L553–L584](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L553-L584), and the history is attached to `.uns["_log"]` at [L646–L666](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L646-L666).
- [`_base_environment`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L395-L427) records Python, installed package versions and the msmu source commit — versions of msmu's own environment, not of the upstream tool.
- [`SearchResultSettings`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_base_reader.py#L36-L63) and [`_update_default_adata_uns`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_base_reader.py#L430-L440) store only tool names, no version field. `rg -i version` over `msmu/_read_write/` returns nothing, and `docs/how-it-works/provenance.md` mentions only Python/package versions. I found no mechanism (in any reader, any component, or the docs) that captures the version of DIA-NN, MaxQuant, FragPipe, Sage or DELPI that produced a report. The ✗ verdict is confirmed.

## 4. Features: all four found features and seven new features hold at the pinned commit

- Readers: [read_diann](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L121-L139), [read_maxquant](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L163-L196), [read_fragpipe](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L219-L263), [read_sage](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L21-L95) all exist and return `md.MuData`; the documentation links point to exactly the corresponding rows of the reader table in [data.md L64–L71](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L64-L71) (L66 Sage, L67 DIA-NN, L68 MaxQuant, L69 FragPipe, L70 DELPI). The cited evidence ranges for the three existing rows sit inside the respective function bodies, as claimed.
- "writes an analysis-ready container": [`_build_mudata` L442–L486](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_base_reader.py#L442-L486) constructs MuData with AnnData modalities holding `.X` (float32 or sparse), `.var` feature metadata and `.obs`; the cited [tutorial lines 458–462](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/dia-lfq.ipynb) contain `mdata.write_h5mu("dia_lfq_PXD012988_raw.h5mu")` at L460, and the round-trip test exercises the write path. The container claim holds.
- "reads a saved MuData container": [read_h5mu](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L317-L328) exists; the evidence range (L327–L328) and documentation range (L317–L326, the docstring) match.
- "reads DELPI output": `read_delpi` exists at [registry L267–L296](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L267-L296) and is exported in `msmu/__init__.py`. One imprecision: the cited evidence range [_delpi.py L72–L85](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_delpi.py#L72-L85) shows `DelpiReader._extract_quant_from_raw` (quantification extraction inside the reader class that `read_delpi` instantiates), not the `read_delpi` entry point itself. The implementation exists, does what the label says, and the documentation link is correct, so the feature is confirmed with the evidence range noted as imprecise.
- Exporters: [write_csv/to_readable](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_export.py#L38-L66), [write_flashlfq_input](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_export.py#L10-L35), [write_pin](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_export.py#L69-L142) and [add_quant](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_import.py#L38-L119) all exist, are exported through `msmu._read_write` as `msmu.io` (`msmu/__init__.py` L10, L64), and each cited evidence/documentation range shows the corresponding body or docstring. `add_quant` validates `quant_tool="flashlfq"`, requires `Sequence` and `Intensity_*` columns, and attaches or fills the peptide modality, matching its label.
- Label neutrality and duplication: none of the seven new-feature labels is promotional, and none duplicates a row in the IO part list (which covers only DIA-NN, MaxQuant, FragPipe, Spectronaut, AlphaDIA, generic tables and container writing).

I also verified the report's two defects are accurate as stated: the [internal DIA-NN docstring](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_diann.py#L12-L18) says "Path to the DIA-NN output directory" while the public wrapper expects report files, and the [converter comment](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_base_reader.py#L29-L33) advertises a "read_* DataFrame-input API" that `read_diann` rejects (its argument check at registry L124–L130 accepts only str, Path or list).

# Not run

- Runtime behaviour (executing readers, writers, tutorials and tests) was not checked because the adversary skill forbids running the tool's code; all verdict checks rest on source inspection at the pinned commit.
- The reviewed report's Codex CLI version could not be checked beyond session metadata (cli_version 0.174.0); the report itself states the version as unspecified.