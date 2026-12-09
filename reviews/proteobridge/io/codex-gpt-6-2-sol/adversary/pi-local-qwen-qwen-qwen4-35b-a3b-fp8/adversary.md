---
title: "proteobridge — IO: adversary review"
author: "Wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteobridge
  part: io
  reviewed_report:
    harness: "Codex CLI (version unavailable)"
    model: GPT-6
  harness: "pi 1.8.0"
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: IO-STD-INPUT
      outcome: "confirmed"
      reason: "Cited code confirms the ✗: typed axis diagnostics and collision errors exist, but protein-list delimiter/whitespace rewrites and incomplete-key row drops have no diagnostic. See 1."
    - criterion: IO-STD-OUTPUT
      outcome: "confirmed"
      reason: "Cited code and docs confirm the ✗: the path-inferred Python writer and reformat require a recognized suffix instead of generating one, so G4.0 fails for those entry points. See 2."
    - criterion: IO-PRV-SOURCE
      outcome: "confirmed"
      reason: "Cited test confirms the ✗: the documented software-only route records no source version and no search-parameter record. See 3."
  feature_checks:
    - label: "reads DIA-NN output"
      outcome: "confirmed"
      reason: "diann/v2 rules.json declares DIA-NN with version pattern ^2\\..* at the cited lines; docs row 15–17 matches. See 4."
    - label: "reads MaxQuant output"
      outcome: "confirmed"
      reason: "maxquant_wide rules.json declares MaxQuant at the cited lines; docs row 20 matches. See 4."
    - label: "reads FragPipe output"
      outcome: "confirmed"
      reason: "fragpipe rules.json declares FragPipe at the cited lines; docs row 18 matches. See 4."
    - label: "reads Spectronaut output"
      outcome: "confirmed"
      reason: "spectronaut rules.json declares Spectronaut at the cited lines; docs rows 28–30 match. See 4."
    - label: "reads AlphaDIA output"
      outcome: "confirmed"
      reason: "alphadia/v2 rules.json declares AlphaDIA at the cited lines; docs rows 11–13 match. See 4."
    - label: "reads a generic long or wide table"
      outcome: "confirmed"
      reason: "convert_from_rule_config at the cited lines implements --rule-config; docs conversion.md 90–110 documents the entry point. See 5."
    - label: "writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)"
      outcome: "confirmed"
      reason: "The h5ad writer at the cited lines writes AnnData via write_h5ad; result_io.md 71–79 documents the containers. See 6."
    - label: "reads AlphaPept output"
      outcome: "confirmed"
      reason: "alphapept rules.json exists at the cited lines and docs row 14 documents it; label is neutral. See 7."
    - label: "reads i2MassChroQ output"
      outcome: "confirmed"
      reason: "i2masschroq rules.json exists at the cited lines and docs row 19 documents it; label is neutral. See 7."
    - label: "reads MetaMorpheus output"
      outcome: "confirmed"
      reason: "metamorpheus rules.json exists at the cited lines and docs row 21 documents it; label is neutral. See 7."
    - label: "reads MSAngel output"
      outcome: "confirmed"
      reason: "msangel rules.json exists at the cited lines and docs row 22 documents it; label is neutral. See 7."
    - label: "reads PEAKS output"
      outcome: "confirmed"
      reason: "peaks rules.json exists at the cited lines and docs row 23 documents it; label is neutral. See 7."
    - label: "reads ProlineStudio output"
      outcome: "confirmed"
      reason: "prolinestudio rules.json exists at the cited lines and docs row 25 documents it; label is neutral. See 7."
    - label: "reads quantms output"
      outcome: "confirmed"
      reason: "quantms rules.json exists at the cited lines and docs row 26 documents it; label is neutral. See 7."
    - label: "reads Sage output"
      outcome: "confirmed"
      reason: "sage rules.json exists at the cited lines and docs row 27 documents it; label is neutral. See 7."
    - label: "reads WOMBAT-P output"
      outcome: "confirmed"
      reason: "wombat rules.json declares WOMBAT-P at the cited lines and docs row 31 documents it; label is neutral. See 7."
    - label: "reads mzTab quantification sections"
      outcome: "confirmed"
      reason: "The mzTab table reader and preparation at the cited lines stack per-sample sections; rule-based.md 32 documents it, and it is a dedicated mzTab reader, not the generic-table row. See 8."
    - label: "reformats parsed results across storage backends"
      outcome: "confirmed"
      reason: "reformat_result at the cited lines reads and rewrites across formats; result_io.md 10–40 documents the CLI; not covered by an existing row. See 9."
    - label: "writes a JSON sidecar describing the result"
      outcome: "confirmed"
      reason: "write_parsed_levels at the cited lines publishes an .apb.json sidecar; result_io.md 40–54 documents it; not covered by an existing row. See 10."
  not_run:
    - "Runtime behaviour of the tool was not exercised; only git, ls, cat, nl, head, sed, grep and find were run on the clones, per the skill."
    - "The report's claim that its harness version was unavailable could not be independently resolved; the session metadata does record cli_version 0.174.0, which the report does not use."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: proteobridge
> Part: io
> Components, each to be cloned at the given version:
> - apb2: https://github.com/anndata-omics-bridge/apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17
> - apb-fasta: https://github.com/anndata-omics-bridge/apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca
> - apb-catalog: https://github.com/anndata-omics-bridge/apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: apb2 at `5d66eaa34d14fdcaf41c24f6d0b52debf821dd17`, apb-fasta at `2581d05ed7ca405c5a1bdfb0ea76614c36b63fca`, apb-catalog at `3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc` (all `rev-parse HEAD` verified).
- Session read: 18 Codex `exec` calls; the reviewer cloned the three components, then ran only read-only inspection (`cat`, `rg`, `nl`, `sed`, `head`, `git status/rev-parse`) on the clones and its own skill references, plus `ruby` to validate its own report YAML and a final `nl` pass that opened every file the report links to. Nothing of the tool was installed or executed. Every evidence file cited by the report was opened in the session; the report's method list matches the session's commands. Note: the report lists its harness version as unavailable while the session metadata records `cli_version 0.174.0`.
- Prompt check: "passed: the session's first user message equals the rendered prompt" (from `input/prompt_check.txt`).
- Untrusted content: all three repositories contain `AGENTS.md` files with agent-directed rules and development commands ("The closest AGENTS.md wins. Explicit user instructions override this file.", verified-commands tables). These were treated as data only and were not followed; the report had already flagged them under Defects noticed.

# Headline

All three verdicts are confirmed against the pinned code, and all 19 feature claims (7 found rows and 12 new features) are confirmed with no false claims and no duplicates against the existing part-list rows. The reviewer never executed the tool and opened every cited evidence file. The repositories' `AGENTS.md` agent-directed text was found and reported, treated as data only.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| IO-STD-INPUT | ✗ | confirmed | Cited code confirms the ✗: typed axis diagnostics and collision errors exist, but protein-list delimiter/whitespace rewrites and incomplete-key row drops have no diagnostic. See 1. |
| IO-STD-OUTPUT | ✗ | confirmed | Cited code and docs confirm the ✗: the path-inferred Python writer and reformat require a recognized suffix instead of generating one, so G4.0 fails for those entry points. See 2. |
| IO-PRV-SOURCE | ✗ | confirmed | Cited test confirms the ✗: the documented software-only route records no source version and no search-parameter record. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| reads DIA-NN output | confirmed | diann/v2 rules.json declares DIA-NN at the cited lines; docs rows match. See 4. |
| reads MaxQuant output | confirmed | maxquant_wide rules.json declares MaxQuant at the cited lines. See 4. |
| reads FragPipe output | confirmed | fragpipe rules.json declares FragPipe at the cited lines. See 4. |
| reads Spectronaut output | confirmed | spectronaut rules.json declares Spectronaut at the cited lines. See 4. |
| reads AlphaDIA output | confirmed | alphadia/v2 rules.json declares AlphaDIA at the cited lines. See 4. |
| reads a generic long or wide table | confirmed | --rule-config entry point and docs match. See 5. |
| writes an analysis-ready container (e.g. SummarizedExperiment, AnnData) | confirmed | h5ad writer writes AnnData; docs match. See 6. |
| reads AlphaPept output | confirmed | rules.json and docs row exist; neutral label. See 7. |
| reads i2MassChroQ output | confirmed | rules.json and docs row exist; neutral label. See 7. |
| reads MetaMorpheus output | confirmed | rules.json and docs row exist; neutral label. See 7. |
| reads MSAngel output | confirmed | rules.json and docs row exist; neutral label. See 7. |
| reads PEAKS output | confirmed | rules.json and docs row exist; neutral label. See 7. |
| reads ProlineStudio output | confirmed | rules.json and docs row exist; neutral label. See 7. |
| reads quantms output | confirmed | rules.json and docs row exist; neutral label. See 7. |
| reads Sage output | confirmed | rules.json and docs row exist; neutral label. See 7. |
| reads WOMBAT-P output | confirmed | wombat rules.json and docs row exist; neutral label. See 7. |
| reads mzTab quantification sections | confirmed | dedicated mzTab reader, not covered by the generic-table row. See 8. |
| reformats parsed results across storage backends | confirmed | reformat CLI and docs exist; no existing row covers it. See 9. |
| writes a JSON sidecar describing the result | confirmed | sidecar publication is implemented and documented; no existing row covers it. See 10. |

# Details

## 1. IO-STD-INPUT: diagnostics gaps rest on the documented design

I opened every cited range. `compile.py` L231–239 is the `from_software` Raises section (empty or duplicated level request). `source_resolution.py` L183–194 refuses tables with forbidden columns. `axis_columns.py` L28–88 shows `AxisCoercionError` with counts and examples for numeric coercion, but `ProteinListAxisCoercer.separated` (L73–75) rewrites `;`/`,` separators and strips whitespace with no diagnostic — G2.9 requires diagnostics where coercion can lose information. `value_parsing.py` L151–169 warns on unreadable numeric tokens. `parser.py` L385–404 filters rows with incomplete final keys (`_valid_final_key_rows`, L460–464) without logging: `grep` finds no logger in `parser.py`, and the module docstring (L10–14) states this behaviour as design. `parser.py` L467–483 raises `CanonicalKeyCollisionError` for collapsed identities, and `test_duplicates.py` L265–277 tests the duplicate-cell policies. The ✗ is grounded in the documented entry points, not in a probe; confirmed.

- [Axis coercion and protein-list rewrite](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/axis_columns.py#L28-L88)
- [Incomplete-key row filter without diagnostic](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/parser.py#L385-L404)

## 2. IO-STD-OUTPUT: suffix requirement is documented API behaviour

`docs/result_io.md` L58–118 documents the format contracts and exact Parquet/DuckDB fidelity; the test ranges cited (`test_formats.py` L236–266, L325–333, L633–649) assert frame equality, keys, metadata and the H5AD projection round trip — EA4.0/EA6.0 are met. G4.0 requires automatic suffix generation where not provided. The CLI satisfies it (`app.py` L68–84 appends the suffix), but `formats.py` L84–92 (`result_format_for`) raises `UnsupportedResultFormatError` for any unrecognized suffix, and `write_parsed_levels` (L122–131) makes the suffix select the format; `result_io.md` L29–38 documents this as the API contract, and `reformat_result` (`conversion.py` L31–42) uses the same writer. So the report's ✗ rests on the documented design of the writing entry points, not on a defect; confirmed.

- [Suffix validation in the path-inferred writer](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/formats.py#L84-L92)

## 3. IO-PRV-SOURCE: version can be absent on the documented route

`parser.py` L210–226 assembles the root record with deduplicated `input_files`; `result_io.md` L71–79 documents the file record (base name, size, sha256, format) and the typed `search_parameters` record. `parse_rule_facade.py` L627–635 persists the rule as `rule_json`; `compile.py` L91–93 and L387–392 attach typed parameters only when a parameter file exists, and `search_parameters/model.py` L118–126 declares `software_name`/`software_version`/`quantification_software(_version)` as optional (`None` default). The decisive evidence is `test_software_only_api.py` L52–67: on the documented `from_software` route the test asserts `"search_parameters" not in ... provenance` (L54) and `detection.version is None` (L66); `rule-based.md` L34–38 documents that parameter files provide the version and header evidence alone does not. `test_input_files.py` L58–69 confirms input-file persistence across all formats. The criterion requires the version to be recorded; the design permits its absence on a documented route; the ✗ is confirmed.

- [Software-only provenance assertions](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_software_only_api.py#L52-L67)

## 4. Five packaged vendor readers: rules.json and docs rows match

I opened each cited `rules.json` range at the pinned commit: `diann/v2` (`software_name: "DIA-NN"`, pattern `^2\..*`, L4–64), `maxquant_wide` (`"MaxQuant"`, L4–35), `fragpipe` (`"FragPipe"`, L4–28), `spectronaut` (`"Spectronaut"`, L4–76), `alphadia/v2` (`"AlphaDIA"`, L4–45). Each declares its software identity in the cited lines. The cited `docs/supported_software.md` rows (11–13, 15–17, 18, 20, 28–30) list the corresponding rules with input shapes and parameter parsers. The session shows the reviewer read each of these files. All five labels match the existing part-list rows' scope. Confirmed.

- [Packaged rules directory](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/diann/v2/rules.json#L4-L64)

## 5. Generic long or wide table: --rule-config entry point

`cli/conversion.py` L109–125 implements `convert_from_rule_config`, compiling via `ParseRuleCompiler.from_rule(data, rule_config, ...)` for a caller-supplied schema-0.11 rule document; `docs/conversion.md` L90–110 documents `apb2 convert ... --rule-config rules.json`. The part-list row ("imports a user-supplied long or wide quantification table through a documented entry point") matches. Confirmed.

- [Rule-config conversion entry point](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/cli/conversion.py#L109-L123)

## 6. Analysis-ready container: h5ad writer

`anndata_writer.py` L303–334 validates a single level, builds an `AnnData` and writes it with `write_h5ad`; `result_io.md` L71–79 documents h5ad/h5mu output and the MuData/AnnData split. This is the "writes an analysis-ready container" row's scope. Confirmed.

- [H5AD writer](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/anndata_writer.py#L303-L332)

## 7. Nine new vendor readers: all implemented, documented, neutral

I opened each cited `rules.json` range: `alphapept` (L4–28, `^0\.5\.`), `i2masschroq` (L4–26, `^1\..*`), `metamorpheus` (L4–29, `^1\.`), `msangel` (L4–51, `^2\..*`), `peaks` (L4–38, `^13(?:\.|\s|$)`), `prolinestudio` (L4–33, `^2\..*`), `quantms` (L4–29, `^v?1\..*`), `sage` (L4–23, `^0\.`), `wombat` (L4–26, `^0\.9\.11$`, selected as `wombat-p` per `supported_software.md` L33). Each exists at the pinned commit, the cited `supported_software.md` rows (14, 19, 21–23, 25–27, 31) document each one, and the labels are neutral and do not duplicate any existing part-list row (the existing rows name only DIA-NN, MaxQuant, FragPipe, Spectronaut, AlphaDIA). Confirmed.

- [Vendor rules documents directory at the pinned commit](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/alphapept/rules.json#L4-L28)

## 8. mzTab sections: dedicated reader, not a generic-table duplicate

`prepare_source.py` L80–95 implements `_MzTabTable.read`, stacking all long tables of an mzTab file via `mztab.write_long_tables(...).stacked()`, and registers `"mztab"` in `_PREPARATIONS`. `docs/rule-based.md` L32 documents `{"prepare": {"how": "mztab"}}` with per-sample sections. This is a format-specific reader for a standard multi-section format, not the part-list's "generic long or wide table" row (user-supplied arbitrary tables); not a duplicate. Confirmed.

- [mzTab preparation and table reader](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/prepare_source.py#L80-L95)

## 9. Reformat across backends: implemented and documented

`cli/conversion.py` L31–43 implements `reformat_result` as read-then-write through `write_parsed_levels`; `docs/result_io.md` L10–40 documents `apb2 reformat SOURCE TARGET` across h5mu/parquet/duckdb. No existing part-list row covers storage-to-storage reformatting; "writes an analysis-ready container" covers writing measurements, not converting between persisted backends. Confirmed.

- [Reformat CLI implementation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/cli/conversion.py#L31-L42)

## 10. JSON sidecar: implemented and documented

`formats.py` L122–131 documents `write_parsed_levels` publishing "a compact APB JSON representation sidecar" beside the artifact; `docs/result_io.md` L40–56 describes the `<artifact>.apb.json` sidecar, its schema validation and lifecycle. No existing part-list row covers it. Confirmed.

- [Sidecar contract in the writer docstring](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/formats.py#L122-L131)

# Not run

- Runtime behaviour of the tool (conversion, tests, backends) was not exercised; per the skill only git and read-only inspection were run.
- The report's statement that its harness version was unavailable could not be independently resolved: the session metadata records `cli_version 0.174.0`, which the report does not use. This is a metadata observation about the report, not a verdict or feature check.