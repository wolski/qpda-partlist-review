---
title: "msmu — IO: adversary review"
author: "Wolski (AI-assisted, Codex 0.174.0 / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: msmu
  part: io
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: Codex 0.174.0
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: "IO-STD-INPUT"
      outcome: "disputed"
      reason: "The reviewer only saw grep matches from the cited Sage and FragPipe tests, and one base-reader anchor omits the code it describes. See 1."
    - criterion: "IO-STD-OUTPUT"
      outcome: "disputed"
      reason: "The cited export-test link omits the PIN schema assertion, and the session never returned that assertion's lines. See 2."
    - criterion: "IO-PRV-SOURCE"
      outcome: "confirmed"
      reason: "Reader metadata and provenance identify the source tool and input files, with no field for the producing software version. See 3."
  feature_checks:
    - label: "reads DIA-NN output"
      outcome: "confirmed"
      reason: "The documented public reader imports DIA-NN TSV or Parquet precursor reports. See 4."
    - label: "reads MaxQuant output"
      outcome: "confirmed"
      reason: "The documented public reader imports MaxQuant DDA evidence for TMT and label-free workflows. See 5."
    - label: "reads FragPipe output"
      outcome: "confirmed"
      reason: "The documented public reader imports FragPipe PSMs and accepts the optional LFQ quantification file. See 6."
    - label: "writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)"
      outcome: "false claim"
      reason: "The supplied documentation link describes the container format but does not document writing it. See 7."
    - label: "reads Sage output"
      outcome: "confirmed"
      reason: "The documented public reader imports Sage output with TMT and LFQ branches. See 8."
    - label: "reads DELPI output"
      outcome: "confirmed"
      reason: "The documented public reader imports a DELPI output table and returns MuData. See 9."
    - label: "attaches FlashLFQ quantification to a MuData"
      outcome: "duplicate"
      reason: "The documented wide-table import is covered by the existing reads a generic long or wide table row. See 10."
    - label: "exports results to CSV and Percolator/FlashLFQ input files"
      outcome: "false claim"
      reason: "The supplied documentation anchor covers FlashLFQ only, leaving the CSV and Percolator portions unsupported by that link. See 11."
  not_run:
    - "Runtime behavior including dependency-level handling of duplicate observation or feature names, test outcomes, and round-trip execution was not checked because the skill requires static inspection."
    - "Generated API reference pages were not built because the skill prohibits running repository code. Committed guidance and docstrings were available."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: msmu
> Part: io
> Components, each to be cloned at the given version:
> - msmu: https://github.com/bertis-informatics/msmu at v0.4.5
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: msmu at fafd424cfe6f96e45f34524878d6983b5c4d4d82 (tag v0.4.5)
- Session read: the pi log records direct reads of the review skill, part list, report template, general standards and `docs/how-it-works/data.md`. It records a write to `report.md` and the following shell calls. The report's command list is a summary despite being described as verbatim. The full data-guide read used pi's read tool, and the two export-test slices were separate shell calls. The log shows test assertions and example snippets being read, with no direct opening of the frozen golden files.
  - `env | grep -i '^PI_' | sort`
  - `grep -n 'EA2.1\|EA4.0\|EA6.0' <repository>/skills/qpda-review/references/standards/eda.md | head`
  - `git clone --depth 1 --branch v0.4.5 https://github.com/bertis-informatics/msmu src/msmu`
  - `git -C src/msmu rev-parse HEAD`
  - `ls src/msmu; echo ---; ls src/msmu/msmu 2>/dev/null`
  - `ls -R src/msmu/msmu/_read_write src/msmu/tests | head -60`
  - `ls src/msmu/docs; head -50 src/msmu/README.md`
  - `wc -l src/msmu/msmu/_read_write/*.py; echo ---; nl -ba src/msmu/msmu/_read_write/_reader_registry.py | head -120`
  - `ls src/msmu/tests | grep -i 'read\|import\|export\|io'`
  - `nl -ba src/msmu/msmu/_read_write/_reader_registry.py | sed -n '120,339p'`
  - `grep -rn -i 'spectronaut\|alphadia' src/msmu --include='*.py' --include='*.md' -l`
  - `grep -n -i 'spectronaut\|alphadia' src/msmu/docs/how-it-works/summarization.md`
  - `nl -ba src/msmu/msmu/_read_write/_import.py`
  - `nl -ba src/msmu/msmu/_read_write/_export.py`
  - `nl -ba src/msmu/msmu/__init__.py | head -80; echo ===; nl -ba src/msmu/msmu/_read_write/__init__.py`
  - `nl -ba src/msmu/msmu/_read_write/_base_reader.py`
  - `wc -l src/msmu/msmu/_core/_provenance.py; ls src/msmu/msmu/_core; ls src/msmu/docs/tutorials src/msmu/docs/how-it-works`
  - `nl -ba src/msmu/msmu/_core/_provenance.py | head -140`
  - `grep -n 'file_inputs\|def log_provenance\|def _env\|environments\|version' src/msmu/msmu/_core/_provenance.py | head -40`
  - `grep -n '' src/msmu/docs/how-it-works/provenance.md | head -80`
  - `nl -ba src/msmu/msmu/_core/_provenance.py | sed -n '380,677p'`
  - `grep -rn 'unique\|duplicat' src/msmu/msmu/_read_write/*.py src/msmu/msmu/_core/_tabular.py | head -30`
  - `nl -ba src/msmu/msmu/_read_write/_diann.py | sed -n '1,90p'`
  - `grep -rn 'unique\|duplicate' src/msmu/tests/test_read_write_base_reader.py src/msmu/tests/test_read_write_diann_parity.py src/msmu/tests/test_read_write_maxquant_parity.py src/msmu/tests/test_read_write_fragpipe_parity.py src/msmu/tests/test_read_write_reader_registry.py 2>/dev/null | head`
  - `nl -ba src/msmu/tests/test_read_write_base_reader.py | head -120`
  - `ls src/msmu/docs; find src/msmu/docs -name '*.md' | head -40; grep -rn 'read_diann\|read_maxquant\|read_fragpipe' src/msmu/docs --include='*.md' -l`
  - `grep -rn 'read_\|write_' src/msmu/docs/index.md | head -30`
  - `grep -n 'read_\|DIA-NN\|MaxQuant\|FragPipe\|Sage\|container\|h5mu' src/msmu/docs/how-it-works/data.md | head -40; echo ===; wc -l src/msmu/docs/how-it-works/data.md`
  - `head -60 src/msmu/docs/gen_ref_pages.py; echo ===; grep -rn 'read_diann' src/msmu/docs/tutorials/*.ipynb | head -5`
  - `grep -rn 'write_csv\|write_pin\|write_flashlfq\|write_h5mu' src/msmu/docs -r | head -20`
  - `grep -n 'def test' src/msmu/tests/test_read_write_reader_registry.py src/msmu/tests/test_read_write_import.py src/msmu/tests/test_read_write_export.py src/msmu/tests/test_read_write_h5mu_roundtrip.py src/msmu/tests/test_provenance_file_inputs.py`
  - `grep -n 'def test\|raises\|assert' src/msmu/tests/test_read_write_diann_parity.py | head -40`
  - `grep -rn 'ValueError\|TypeError\|raises' src/msmu/tests/test_read_write_maxquant_parity.py src/msmu/tests/test_read_write_fragpipe_parity.py src/msmu/tests/test_read_write_sage_parity.py | head -30`
  - `nl -ba src/msmu/tests/_parity_helpers.py | head -100`
  - `nl -ba src/msmu/tests/test_read_write_export.py | sed -n '19,80p'`
  - `grep -rn 'is_unique\|duplicated\|index.duplicated\|has_duplicates' src/msmu/msmu | head`
  - `grep -rn 'G2\|unique' src/msmu/docs/how-it-works/data.md src/msmu/docs/index.md | head`
  - `nl -ba src/msmu/msmu/_utils/_mudata.py | sed -n '60,120p'`
  - `nl -ba src/msmu/msmu/_data.py | sed -n '70,160p'`
  - `grep -n 'raise\|assert\|check' src/msmu/msmu/_read_write/_maxquant.py src/msmu/msmu/_read_write/_sage.py src/msmu/msmu/_read_write/_fragpipe.py | head -30`
  - `nl -ba src/msmu/msmu/_core/_tabular.py | sed -n '1,80p'`
  - `nl -ba src/msmu/msmu/_read_write/_sage.py | sed -n '70,110p'; echo ===; nl -ba src/msmu/msmu/_read_write/_fragpipe.py | sed -n '110,150p'`
  - `nl -ba src/msmu/tests/_parity_helpers.py | sed -n '100,170p'`
  - `nl -ba <repository>/skills/qpda-review/references/standards/eda.md | sed -n '110,130p;210,230p;290,310p'`
  - `grep -n 'MuData\|AnnData\|Sage\|DIA-NN\|MaxQuant\|FragPipe\|Flexible data ingestion' src/msmu/README.md | head`
  - `nl -ba src/msmu/tests/test_read_write_h5mu_roundtrip.py | sed -n '60,95p'; echo ===; nl -ba src/msmu/tests/test_read_write_export.py | sed -n '160,185p'`
  - `pi --version 2>/dev/null || pi -v 2>/dev/null || echo "pi version unavailable"`
  - `grep -n 'def read_delimited\|Expected exactly one file' src/msmu/msmu/_core/_tabular.py; git -C src/msmu log -1 --format='%H %d %s'`
  - `git -C <repository> rev-parse HEAD 2>/dev/null || echo "not a git repo"`
  - `git -C <repository> remote -v 2>/dev/null | head -2`
  - `grep -n 'fundamental data format\|MuData.*mudata.readthedocs' src/msmu/docs/how-it-works/data.md | head; grep -n 'Reads DIA-NN output\|report.tsv' src/msmu/msmu/_read_write/_reader_registry.py | head -3`
  - Report-only validation attempted one Python/PyYAML command and three Ruby/Psych commands. PyYAML was unavailable, the first two Ruby commands failed on date handling, and the final Ruby command parsed the report and checked its pinned blob URLs.
- Prompt check: passed, quoted from `input/prompt_check.txt`
  > passed: the session's first user message equals the rendered prompt

# Headline

One verdict is confirmed and two are disputed. Two feature claims fail the documentation-link check and one proposed feature duplicates an existing row. The session shows source inspection and report validation, with no msmu installation or execution.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| IO-STD-INPUT | ✗ | disputed | The reviewer only saw grep matches from the cited Sage and FragPipe tests, and one base-reader anchor omits the code it describes. See 1. |
| IO-STD-OUTPUT | ✗ | disputed | The cited export-test link omits the PIN schema assertion, and the session never returned that assertion's lines. See 2. |
| IO-PRV-SOURCE | ✗ | confirmed | Reader metadata and provenance identify the source tool and input files, with no field for the producing software version. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| reads DIA-NN output | confirmed | The documented public reader imports DIA-NN TSV or Parquet precursor reports. See 4. |
| reads MaxQuant output | confirmed | The documented public reader imports MaxQuant DDA evidence for TMT and label-free workflows. See 5. |
| reads FragPipe output | confirmed | The documented public reader imports FragPipe PSMs and accepts the optional LFQ quantification file. See 6. |
| writes an analysis-ready container (e.g. SummarizedExperiment, AnnData) | false claim | The supplied documentation link describes the container format but does not document writing it. See 7. |
| reads Sage output | confirmed | The documented public reader imports Sage output with TMT and LFQ branches. See 8. |
| reads DELPI output | confirmed | The documented public reader imports a DELPI output table and returns MuData. See 9. |
| attaches FlashLFQ quantification to a MuData | duplicate | The documented wide-table import is covered by the existing reads a generic long or wide table row. See 10. |
| exports results to CSV and Percolator/FlashLFQ input files | false claim | The supplied documentation anchor covers FlashLFQ only, leaving the CSV and Percolator portions unsupported by that link. See 11. |

# Details

## 1. IO-STD-INPUT: Input validation and session coverage

Reader argument guards and scan errors are visible. G2.0 addresses input length, G2.1 addresses type assertions, and G2.9 addresses diagnostics for conversions that add or lose information. The cited type guards alone do not establish conversion diagnostics. Under EA2.1, building an index with `set_index` does not affirm uniqueness. DIA-NN constructs unique sample labels by collapsing runs, while its feature path forms composite keys without an explicit uniqueness assertion. Explicit observation-index checks in `add_modality` are outside the search-reader path. The missing feature check still supports a negative design assessment. The report's final `_base_reader.py` anchor at lines 114–140 covers file loading only. The cited Sage and FragPipe test ranges were never opened in full by the reviewer. The grep output contains the test names and `raises` clauses, with the fixtures and calls omitted.

- [msmu/_read_write/_reader_registry.py lines 20–54](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L20-L54)
- [msmu/_read_write/_base_reader.py lines 114–140](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_base_reader.py#L114-L140)
- [msmu/_read_write/_base_reader.py lines 215–223](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_base_reader.py#L215-L223)
- [msmu/_read_write/_base_reader.py lines 535–537](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_base_reader.py#L535-L537)
- [msmu/_read_write/_diann.py lines 77–105](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_diann.py#L77-L105)
- [msmu/_utils/_mudata.py lines 92–96](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_utils/_mudata.py#L92-L96)
- [tests/test_read_write_sage_parity.py lines 116–129](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_read_write_sage_parity.py#L116-L129)
- [tests/test_read_write_fragpipe_parity.py lines 85–93](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_read_write_fragpipe_parity.py#L85-L93)

## 2. IO-STD-OUTPUT: Output assertions and misplaced anchors

The container and imported columns are documented. The golden helper checks modality names, axes, matrix shape and values, and feature-column names and values. It deliberately skips dtype equality, leaving the full EA6.0d check uncovered. EA4.0 concerns consistency with input types. The evidence does not establish that consistency across reader outputs. The three writer implementations forward filenames directly to `to_csv`, supporting the G4.0 gap. However, the report's link to export-test lines 19–60 covers CSV and FlashLFQ, while the PIN schema assertion is at lines 90–109. The session showed the PIN test name and read lines 19–80 and 160 onward, leaving the cited assertion body unopened. The first data-guide link also points only to the format overview even though its text references the reader section. The report's negative conclusion has source support despite these citation gaps.

- [docs/how-it-works/data.md lines 4–7](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L4-L7)
- [docs/how-it-works/data.md lines 62–100](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L62-L100)
- [tests/_parity_helpers.py lines 100–131](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/_parity_helpers.py#L100-L131)
- [tests/test_read_write_export.py lines 19–60](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_read_write_export.py#L19-L60)
- [tests/test_read_write_export.py lines 90–109](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_read_write_export.py#L90-L109)
- [msmu/_read_write/_export.py lines 10–66](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_export.py#L10-L66)
- [msmu/_read_write/_export.py lines 116–142](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_export.py#L116-L142)

## 3. IO-PRV-SOURCE: Producing software version

The reviewer opened the registry and provenance source and returned the cited provenance guide ranges using a line-numbered grep. The decorators register file arguments, the logger records file paths and hashes when hashing succeeds, and the reader stores `search_engine` and `quantification`. The installed Python distribution inventory describes the runtime environment. Neither it nor the reader settings identifies the version that produced a specific search or quantification input. The design supports the reported negative verdict.

- [msmu/_read_write/_reader_registry.py lines 98–103](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L98-L103)
- [msmu/_read_write/_base_reader.py lines 36–63](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_base_reader.py#L36-L63)
- [msmu/_read_write/_base_reader.py lines 430–440](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_base_reader.py#L430-L440)
- [msmu/_core/_provenance.py lines 395–427](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L395-L427)
- [msmu/_core/_provenance.py lines 454–502](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L454-L502)
- [msmu/_core/_provenance.py lines 553–585](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L553-L585)
- [docs/how-it-works/provenance.md lines 12–35](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L12-L35)

## 4. reads DIA-NN output: DIA-NN precursor reports

`read_diann` dispatches to `DiannReader` and returns `MuData`. The data guide lists both input formats and the precursor scope. The internal class docstring uses directory wording, which is the separate documentation mismatch already recorded by the report.

- [msmu/_read_write/_reader_registry.py lines 98–139](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L98-L139)
- [docs/how-it-works/data.md lines 62–71](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L62-L71)
- [msmu/_read_write/_diann.py lines 12–18](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_diann.py#L12-L18)

## 5. reads MaxQuant output: MaxQuant DDA evidence

`read_maxquant` dispatches to the TMT or LFQ reader for DDA and returns `MuData`. The guide identifies `evidence.txt` and those modes.

- [msmu/_read_write/_reader_registry.py lines 142–196](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L142-L196)
- [docs/how-it-works/data.md lines 62–71](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L62-L71)

## 6. reads FragPipe output: FragPipe PSM and LFQ tables

`read_fragpipe` dispatches to the DDA TMT or LFQ reader and returns `MuData`. The guide names the PSM table and `combined_modified_peptide.tsv` for LFQ quantification.

- [msmu/_read_write/_reader_registry.py lines 199–263](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L199-L263)
- [docs/how-it-works/data.md lines 62–76](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L62-L76)

## 7. writes an analysis-ready container (e.g. SummarizedExperiment, AnnData): H5MU write evidence and documentation

The YAML evidence contains an H5MU write/read round-trip test. The body link at registry lines 317–328 wraps the read operation only. The supplied documentation anchor explains the MuData/AnnData structure and omits the write call. The DDA-LFQ tutorial does show `mdata.write_h5mu`, so this is a citation failure on a supported workflow.

- [tests/test_read_write_h5mu_roundtrip.py lines 66–88](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_read_write_h5mu_roundtrip.py#L66-L88)
- [msmu/_read_write/_reader_registry.py lines 317–328](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L317-L328)
- [docs/how-it-works/data.md lines 4–7](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L4-L7)
- [docs/tutorials/dda-lfq.ipynb lines 445–448](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/dda-lfq.ipynb#L445-L448)

## 8. reads Sage output: Sage readers

`read_sage` loads the identification table, takes the appropriate quantification file when supplied, and returns `MuData`. The neutral label describes a tool-specific reader absent from the existing IO rows.

- [msmu/_read_write/_reader_registry.py lines 20–95](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L20-L95)
- [docs/how-it-works/data.md lines 66](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L66)

## 9. reads DELPI output: DELPI reader

`read_delpi` loads the supplied table, calls `DelpiReader.read`, and returns the resulting container. The documentation table identifies the DELPI input. The neutral label describes a tool-specific reader absent from the existing IO rows.

- [msmu/_read_write/_reader_registry.py lines 266–296](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L266-L296)
- [docs/how-it-works/data.md lines 70](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L70)

## 10. attaches FlashLFQ quantification to a MuData: Wide-table quantification import

The row's scope explicitly includes importing a user-supplied wide quantification table through a documented entry point. `io.add_quant` reads that table from a path or DataFrame, matches its `Intensity_<sample>` columns to the samples, and fills or creates the peptide modality. The neutral proposal describes the FlashLFQ-specific implementation of this scope.

- [msmu/_read_write/_import.py lines 38–119](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_import.py#L38-L119)
- [docs/how-it-works/data.md lines 73–76](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L73-L76)

## 11. exports results to CSV and Percolator/FlashLFQ input files: Export docstring coverage

The implementation range contains all three writers, and the public IO namespace exposes them. Lines 10–17 document only `write_flashlfq_input`. The CSV/TSV and Percolator docstrings occur separately at lines 38–58 and 69–79. The label is neutral and describes text exports outside the existing analysis-ready container row.

- [msmu/_read_write/_export.py lines 10–17](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_export.py#L10-L17)
- [msmu/_read_write/_export.py lines 38–66](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_export.py#L38-L66)
- [msmu/_read_write/_export.py lines 69–79](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_export.py#L69-L79)
- [msmu/_read_write/_export.py lines 116–142](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_export.py#L116-L142)
- [msmu/_read_write/__init__.py lines 10–25](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/__init__.py#L10-L25)

# Not run

- Runtime behavior including dependency-level handling of duplicate observation or feature names, test outcomes, and round-trip execution was not checked because the skill requires static inspection.
- Generated API reference pages were not built because the skill prohibits running repository code. Committed guidance and docstrings were available.
