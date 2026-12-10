---
title: "msmu — IO: adversary review"
author: "qpda-adversary-review (AI-assisted, Codex CLI 0.174.0 / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: msmu
  part: io
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: Codex CLI 0.174.0
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: IO-STD-INPUT
      outcome: "disputed"
      reason: "The cited header suffixing is bypassed by search-result readers, and the SDRF test cannot establish the claimed absence of reader checks. See 1."
    - criterion: IO-STD-OUTPUT
      outcome: "confirmed"
      reason: "Documented table exporters pass the caller’s filename directly to `to_csv`, so they do not supply missing extensions under G4.0. See 2."
    - criterion: IO-PRV-SOURCE
      outcome: "confirmed"
      reason: "Reader metadata and provenance capture engine names and file identities but provide no field for the upstream search engine version. See 3."
  feature_checks:
    - label: "reads DIA-NN output"
      outcome: "confirmed"
      reason: "The documented dispatcher invokes `DiannReader`, which imports precursor quantities from a report. See 4."
    - label: "reads MaxQuant output"
      outcome: "confirmed"
      reason: "The documented DDA dispatcher selects the cited TMT and label-free MaxQuant readers. See 5."
    - label: "reads FragPipe output"
      outcome: "confirmed"
      reason: "The cited TMT and label-free implementations are used by the documented FragPipe DDA entry point. See 6."
    - label: "reads a generic long or wide table"
      outcome: "false claim"
      reason: "The cited API requires a FlashLFQ-specific wide peptide schema and an existing MuData object. See 7."
    - label: "writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)"
      outcome: "confirmed"
      reason: "The reader populates AnnData modalities with measurements and metadata, and a public-path test covers H5MU serialization. See 8."
    - label: "reads Sage output"
      outcome: "confirmed"
      reason: "The cited dispatcher exposes documented Sage TMT and label-free import. See 9."
    - label: "reads DELPI output"
      outcome: "confirmed"
      reason: "The cited `read_delpi` function routes the documented DELPI table to `DelpiReader`. See 10."
    - label: "writes result tables (CSV/TSV/Percolator PIN)"
      outcome: "false claim"
      reason: "The cited spans omit two named implementations and document only the CSV/TSV writer. See 11."
  not_run:
    - "Runtime behavior, dependency warnings and test results were not checked because the adversary skill requires source-only inspection."
    - "Generated API reference pages were not built. In-repository documentation and docstrings were checked."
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

- Components cloned: msmu at `fafd424cfe6f96e45f34524878d6983b5c4d4d82` (tag `v0.4.5`).
- Session read: The reviewer opened the review skill, part list, report template and general and EDA standards. In msmu it opened `README.md`, `docs/index.md`, `docs/how-it-works/{data,provenance}.md`, `msmu/__init__.py`, `msmu/_provenance.py`, `msmu/_core/{_provenance,_tabular}.py`, and `msmu/_read_write/{__init__,_base_reader,_reader_registry,_diann,_maxquant,_fragpipe,_sage,_import,_export}.py`. It opened `tests/_parity_helpers.py`, `tests/test_provenance_file_inputs.py` and the read/write tests for the registry, base reader, import, export, SDRF and Sage, DIA-NN, MaxQuant and FragPipe parity. It searched `_delpi.py` for the reader class. The shell calls show clone and HEAD verification, directory listings, file searches and numbered excerpts, metadata checks using `env`, `pi --version` and `date`, plus Python and Ruby attempts to validate the review Markdown. File writes and edits targeted `report.md`. Every file cited in the verdicts was opened, including the SDRF test via a numbered excerpt. No claimed msmu execution or installation is missing from the log because the report claims none and the session shows none.
- Prompt check: “passed: the session's first user message equals the rendered prompt”

# Headline

Two verdicts are confirmed and one is disputed. Two of eight feature checks are false claims under the exact evidence requirement. The mechanical prompt check passed, and the recorded session shows no msmu installation or execution.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| IO-STD-INPUT | ✗ | disputed | The cited header suffixing is bypassed by search-result readers, and the SDRF test cannot establish the claimed absence of reader checks. See 1. |
| IO-STD-OUTPUT | ✗ | confirmed | Documented table exporters pass the caller’s filename directly to `to_csv`, so they do not supply missing extensions under G4.0. See 2. |
| IO-PRV-SOURCE | ✗ | confirmed | Reader metadata and provenance capture engine names and file identities but provide no field for the upstream search engine version. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| reads DIA-NN output | confirmed | The documented dispatcher invokes `DiannReader`, which imports precursor quantities from a report. See 4. |
| reads MaxQuant output | confirmed | The documented DDA dispatcher selects the cited TMT and label-free MaxQuant readers. See 5. |
| reads FragPipe output | confirmed | The cited TMT and label-free implementations are used by the documented FragPipe DDA entry point. See 6. |
| reads a generic long or wide table | false claim | The cited API requires a FlashLFQ-specific wide peptide schema and an existing MuData object. See 7. |
| writes an analysis-ready container (e.g. SummarizedExperiment, AnnData) | confirmed | The reader populates AnnData modalities with measurements and metadata, and a public-path test covers H5MU serialization. See 8. |
| reads Sage output | confirmed | The cited dispatcher exposes documented Sage TMT and label-free import. See 9. |
| reads DELPI output | confirmed | The cited `read_delpi` function routes the documented DELPI table to `DelpiReader`. See 10. |
| writes result tables (CSV/TSV/Percolator PIN) | false claim | The cited spans omit two named implementations and document only the CSV/TSV writer. See 11. |

# Details

## 1. IO-STD-INPUT: Validation and uniqueness

G2.0 and G2.1 concern input length and type, G2.9 concerns conversion diagnostics, and EA2.1 requires affirmation of index uniqueness. The DIA-NN and MaxQuant dispatchers check outer input types and supported modes. The common feature builder sets a composite index without checking it and the HDF5-safe rewrite is silent. However, the search-result converter calls `read_delimited` without `pandas_headers=True`, so it bypasses the cited duplicate-header helper. `add_quant` opts into that helper. The SDRF citation tests one metadata operation and does not support the report’s broader negative claim. DELPI’s quantification pivot also enforces a unique cell per feature/run combination indirectly. The negative rating may still be warranted for incomplete validation, but its stated evidence overgeneralizes.

- [Reader dispatch checks](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L121-L195)
- [Reader text parsing](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_base_reader.py#L114-L140)
- [Feature index and column rewrite](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_base_reader.py#L215-L277)
- [Header handling switch](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_tabular.py#L24-L49)
- [FlashLFQ import opts in](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_import.py#L16-L20)
- [SDRF test](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_read_write_sdrf.py#L527-L530)
- [DELPI pivot](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_delpi.py#L65-L87)

## 2. IO-STD-OUTPUT: Output structure and filenames

The documentation describes the modality layout and the base reader constructs the container. The cited parity span checks modality sets, axis names and matrix shape. Its value and `.var` assertions continue at lines 124–131, and the helper explicitly excludes dtype assertions. EA4.0 addresses consistency with input types, which is narrower than a general claim about consistent return classes. The negative verdict still follows from the documented direct filename forwarding in all three table writers.

- [Container documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L25-L35)
- [Container metadata and construction](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_base_reader.py#L430-L537)
- [FlashLFQ and CSV/TSV writers](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_export.py#L10-L66)
- [PIN writer](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_export.py#L69-L142)
- [Parity checks and their limits](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/_parity_helpers.py#L100-L131)

## 3. IO-PRV-SOURCE: Source software provenance

The settings and modality annotations carry a search engine name. The reader decorators register file inputs, and `_entity` stores paths or URLs and attempts content hashing when enabled. The environment captures installed Python distributions and msmu source information. I found no reader argument or import step that identifies and records the version of the external search engine that produced the table. A raw column or filename could incidentally contain version information, but the design provides no version capture contract.

- [Reader provenance registration](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L20-L26)
- [Reader settings](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_base_reader.py#L36-L65)
- [Modality annotations](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_base_reader.py#L430-L440)
- [File entities](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L476-L503)
- [Environment capture](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L396-L427)

## 4. reads DIA-NN output: DIA-NN report import

The cited reader class extracts run, precursor and quantity columns and constructs sparse quantification. The registry and documentation expose this through `read_diann` for TSV or Parquet reports.

- [DIA-NN reader](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_diann.py#L12-L158)
- [Public dispatch](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L98-L139)
- [Reader formats](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L64-L71)

## 5. reads MaxQuant output: MaxQuant DDA import

Both reader classes are present in the cited range and the registry calls the selected implementation. The documentation limits this capability to the implemented DDA modes.

- [MaxQuant implementations](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_maxquant.py#L116-L195)
- [Public dispatch](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L143-L196)
- [Reader formats](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L64-L74)

## 6. reads FragPipe output: FragPipe DDA import

The cited classes implement FragPipe input handling and the registry dispatches to them. The user documentation identifies the PSM and optional label-free quantification inputs.

- [FragPipe implementations](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_fragpipe.py#L172-L260)
- [Public dispatch](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L199-L263)
- [Reader formats](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L64-L74)

## 7. reads a generic long or wide table: FlashLFQ-specific import

`add_quant` accepts a user-supplied file or DataFrame, including one manually prepared to match FlashLFQ. It rejects other `quant_tool` choices and requires `Sequence` and `Intensity_<sample>` headers. The documentation describes attaching FlashLFQ quantification to existing sample metadata. The cited entry point provides neither generic table ingestion nor a configurable mapping for alternate schemas.

- [Import contract and schema checks](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_import.py#L38-L119)
- [Documented FlashLFQ workflow](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L73-L76)

## 8. writes an analysis-ready container (e.g. SummarizedExperiment, AnnData): Container construction and persistence

The cited builder writes the quantitative matrix and annotations into analysis-ready AnnData modalities and assembles them into MuData. The cited documentation explains that layout. The builder returns the container to its caller. The separate H5MU round-trip test shows the explicit save step through `mdata.write_h5mu` and verifies the restored data.

- [Container builder](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_base_reader.py#L442-L537)
- [Container layout](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L25-L35)
- [H5MU round-trip test](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_read_write_h5mu_roundtrip.py#L66-L88)

## 9. reads Sage output: Sage import

`read_sage` dispatches to the matching Sage reader and returns its MuData. The documentation names the identification and quantification inputs. The label describes a distinct source format and no current IO feature row covers Sage.

- [Sage dispatch](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L20-L95)
- [Sage input documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L64-L71)

## 10. reads DELPI output: DELPI import

The public function calls the DELPI implementation, which builds quantification from the DELPI-specific run, index and area fields. The label describes a distinct source format and no current IO feature row covers DELPI.

- [DELPI dispatch](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L266-L296)
- [DELPI quantification transform](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_delpi.py#L65-L87)
- [DELPI input documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L64-L71)

## 11. writes result tables (CSV/TSV/Percolator PIN): Exporter evidence coverage

All three file writers exist, so the formats themselves are real, and result tables are distinct from the existing analysis-ready container row. The report’s evidence at lines 38–142 supports `write_csv` and `write_pin` only. `write_flashlfq_input` is above that span, while `to_readable` is below it and returns a DataFrame. The documentation link covers only `write_csv`. The exact implementation bundle and documentation claim therefore fail the evidence-range check.

- [Cited implementation span](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_export.py#L38-L142)
- [Cited CSV/TSV docstring](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_export.py#L47-L57)
- [FlashLFQ writer](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_export.py#L10-L35)
- [PIN docstring](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_export.py#L69-L79)
- [DataFrame conversion](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_export.py#L145-L182)

# Not run

- Runtime behavior, dependency warnings and test results were not checked because the adversary skill requires source-only inspection.
- Generated API reference pages were not built. In-repository documentation and docstrings were checked.
