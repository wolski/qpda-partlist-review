---
title: "msmu — IO: AI-assisted part review"
author: "Accountable person unspecified (AI-assisted, Codex version unspecified / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: msmu
  part: io
  components:
    - name: msmu
      repository: https://github.com/bertis-informatics/msmu
      version: v0.4.5
      commit: fafd424cfe6f96e45f34524878d6983b5c4d4d82
  harness: "Codex (version unspecified)"
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: "IO-STD-INPUT"
      verdict: "✗"
      reason: "Readers diagnose some invalid inputs, but omit explicit checks for empty file lists and duplicate feature keys and perform some conversions without diagnostics. See 1."
    - criterion: "IO-STD-OUTPUT"
      verdict: "✗"
      reason: "MuData layout and round-trip behavior are documented and tested, but shared reader tests omit column types and delimited writers do not infer suffixes. See 2."
    - criterion: "IO-PRV-SOURCE"
      verdict: "✗"
      reason: "Imports record software names and file paths or URLs, but do not record the version that generated each source report. See 3."
  features:
    - label: "reads DIA-NN output"
      status: "found"
      implementation: "msmu.read_diann"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L121-L139"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L67-L67"
    - label: "reads MaxQuant output"
      status: "found"
      implementation: "msmu.read_maxquant"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L163-L196"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L68-L68"
    - label: "reads FragPipe output"
      status: "found"
      implementation: "msmu.read_fragpipe"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L219-L263"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L69-L69"
    - label: "reads Spectronaut output"
      status: "not found"
    - label: "reads AlphaDIA output"
      status: "not found"
    - label: "reads a generic long or wide table"
      status: "not found"
    - label: "writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)"
      status: "found"
      implementation: "mdata.write_h5mu (provided by MuData)"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_base_reader.py#L442-L486"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/dia-lfq.ipynb#L458-L462"
  new_features:
    - label: "reads Sage output"
      implementation: "msmu.read_sage"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L40-L95"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L66-L66"
    - label: "reads DELPI output"
      implementation: "msmu.read_delpi"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_delpi.py#L72-L85"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L70-L70"
    - label: "attaches FlashLFQ peptide quantification"
      implementation: "msmu.io.add_quant"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_import.py#L65-L119"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_import.py#L45-L63"
    - label: "reads a saved MuData container"
      implementation: "msmu.read_h5mu"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L327-L328"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L317-L326"
    - label: "exports modality results as delimited tables"
      implementation: "msmu.io.write_csv, msmu.io.to_readable"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_export.py#L59-L66"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_export.py#L46-L58"
    - label: "exports identification tables for FlashLFQ"
      implementation: "msmu.io.write_flashlfq_input"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_export.py#L18-L35"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_export.py#L10-L17"
    - label: "exports identification tables for Percolator"
      implementation: "msmu.io.write_pin"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_export.py#L95-L142"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_export.py#L69-L79"
  defects:
    - summary: "The internal DIA-NN reader docstring describes a directory, while the public reader expects report files."
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_diann.py#L12-L18"
    - summary: "The converter comment describes direct DataFrame input for read_* readers, while the public DIA-NN wrapper rejects a standalone DataFrame."
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_base_reader.py#L30-L33"
  not_run:
    - "Installation, reader and writer execution, tutorial examples, tests, and runtime confirmation of file parsing, diagnostics and H5MU round trips were outside the source-only review method."
    - "The harness release and accountable person were unavailable in the supplied context."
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

# Skill

qpda-review, from local plugin.

# Method

- Components cloned: msmu at `fafd424cfe6f96e45f34524878d6983b5c4d4d82`.
- Commands run, verbatim, with their exit status
  - `cat .agents/skills/qpda-review/SKILL.md && ls -a` (exit 0)
  - `git clone --depth 1 --branch v0.4.5 https://github.com/bertis-informatics/msmu src/msmu` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -n '^#|IO-' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `git -C src/msmu rev-parse HEAD` (exit 0)
  - `sed -n '1,32p' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `rg -n -A 2 'G2\.0|G2\.1\b|G2\.9|G4\.0|EA2\.1|EA4\.0|EA6\.0' .agents/skills/qpda-review/references/standards` (exit 0)
  - `rg --files src/msmu` (exit 0)
  - `head -35 harness.log` (exit 0)
  - `rg -n '^(def|class) |raise |warn|unique|version|source_files' src/msmu/msmu/_read_write` (exit 0)
  - `rg -n -i 'spectronaut|alphadia|from_dataframe|read_table|read_quant|read_sage|read_delpi|read_cptac|read_fragpipe|read_maxquant|read_diann|flashlfq|write_h5mu' src/msmu/README.md src/msmu/docs src/msmu/msmu -g '*.md' -g '*.py'` (exit 0)
  - `nl -ba src/msmu/msmu/__init__.py` (exit 0)
  - `nl -ba src/msmu/msmu/_read_write/_reader_registry.py` (exit 0)
  - `rg -n 'write\(|h5mu|from.*table|DataFrame|unique|version|sources' src/msmu/docs/how-it-works/data.md src/msmu/docs/how-it-works/provenance.md src/msmu/msmu/_core/_sources.py src/msmu/tests/test_provenance_file_inputs.py` (exit 0)
  - `nl -ba src/msmu/tests/test_read_write_h5mu_roundtrip.py` (exit 0)
  - `nl -ba src/msmu/msmu/_read_write/_export.py` (exit 0)
  - `rg -n 'assert|^def ' src/msmu/tests/_parity_helpers.py src/msmu/tests/test_read_write_export.py src/msmu/tests/test_read_write_reader_registry.py` (exit 0)
  - `rg -n -i 'write_h5mu|mudata.write|alphadia|spectronaut|generic (table|quant)|from_dataframe' src/msmu/docs src/msmu/msmu src/msmu/tests -g '*.ipynb' -g '*.md' -g '*.py' --max-columns 230` (exit 0)
  - `rg -n -C 3 'def convert|def _make_unique_index|AnnData\(|MuData\(|drop_duplicates|strict=False|is_unique' src/msmu/msmu/_read_write/_base_reader.py src/msmu/msmu/_read_write/_diann.py` (exit 0)
  - `rg -n -C 2 'file_input|distribution|packages|\.uns\[|def log_provenance|function_path' src/msmu/msmu/_core/_provenance.py` (exit 0)
  - `nl -ba src/msmu/msmu/_read_write/_import.py` (exit 0)
  - `rg -n '^' src/msmu/msmu/_read_write/_base_reader.py -m 1` (exit 0)
  - `sed -n '145,176p;216,239p;540,600p' src/msmu/msmu/_read_write/_base_reader.py` (exit 0)
  - `rg -n -C 2 'def _describe|def _file|"path"|"environment_id"' src/msmu/msmu/_core/_provenance.py` (exit 0)
  - `rg -n -C 2 'source|tool|version|read_' src/msmu/msmu/_read_write/_base_reader.py -g '*.py'` (exit 0)
  - `rg -n -C 2 'write_h5mu' src/msmu/docs/tutorials/dia-lfq.ipynb --max-columns 180` (exit 0)
  - `rg -n '^.{0,240}$' src/msmu/docs/how-it-works/data.md -m 120` (exit 0)
  - `rg -n '^' src/msmu/msmu/_read_write/_base_reader.py | sed -n '37,65p;216,239p;430,489p;518,537p'` (exit 0)
  - `rg -n '^' src/msmu/msmu/_core/_provenance.py | sed -n '395,428p;475,490p;553,580p;617,668p'` (exit 0)
  - `rg -n -i 'def .*\b(read|import|load|add)|AnnData\(.*(df|frame)|spectronaut|alphadia' src/msmu/msmu/_data.py src/msmu/msmu/_read_write/__init__.py src/msmu/msmu/_utils/_mudata.py src/msmu/README.md src/msmu/CHANGELOG.md` (exit 0)
  - `rg -n '^' src/msmu/msmu/_read_write/_diann.py | sed -n '12,44p;77,115p'` (exit 0)
  - `rg -n '^' src/msmu/msmu/_read_write/_reader_utils.py` (exit 0)
  - `git -C src/msmu status --short` (exit 0)
  - `rg -n -i 'model|codex [0-9]|author' .agents -g '*.md' --max-count 2` (exit 0)
  - `rg -n -A 21 'def _extract_quant' src/msmu/msmu/_read_write/_maxquant.py src/msmu/msmu/_read_write/_fragpipe.py src/msmu/msmu/_read_write/_sage.py src/msmu/msmu/_read_write/_delpi.py` (exit 0)
  - `rg -n -A 10 '^def test_' src/msmu/tests/test_read_write_diann_sparse.py --max-count 4` (exit 0)
  - `rg -n -A 18 'def add_modality' src/msmu/msmu/_utils/_mudata.py` (exit 0)
  - `rg -n 'search_engine|quantification|file path|versions|\.uns' src/msmu/docs/how-it-works/provenance.md` (exit 0)
  - `rg -n -A 33 'class LfqFragPipeReader' src/msmu/msmu/_read_write/_fragpipe.py` (exit 0)
  - `rg -n -A 38 'class LfqSageReader' src/msmu/msmu/_read_write/_sage.py` (exit 0)
  - `rg -n -A 7 '^def test_write_csv|^def test_mdata_write_h5mu' src/msmu/tests/test_read_write_export.py` (exit 0)
  - `rg -n -A 13 -B 3 'class DiannReader|def _convert_to_path' src/msmu/msmu/_read_write/_diann.py src/msmu/msmu/_read_write/_base_reader.py` (exit 0)
  - `rg -n -A 8 'Add a modality' src/msmu/msmu/_utils/_mudata.py` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

msmu converts supported quantification reports into MuData with AnnData modalities and documents saving the container as H5MU. Input validation leaves empty file lists and duplicate feature keys unchecked, output tests omit some type assertions, and import provenance lacks the upstream software version.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| IO-STD-INPUT | ✗ | Readers diagnose some invalid inputs, but omit explicit checks for empty file lists and duplicate feature keys and perform some conversions without diagnostics. See 1. |
| IO-STD-OUTPUT | ✗ | MuData layout and round-trip behavior are documented and tested, but shared reader tests omit column types and delimited writers do not infer suffixes. See 2. |
| IO-PRV-SOURCE | ✗ | Imports record software names and file paths or URLs, but do not record the version that generated each source report. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| reads DIA-NN output | found | [msmu.read_diann](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L121-L139), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L67-L67) |
| reads MaxQuant output | found | [msmu.read_maxquant](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L163-L196), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L68-L68) |
| reads FragPipe output | found | [msmu.read_fragpipe](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L219-L263), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L69-L69) |
| reads Spectronaut output | not found |  |
| reads AlphaDIA output | not found |  |
| reads a generic long or wide table | not found |  |
| writes an analysis-ready container (e.g. SummarizedExperiment, AnnData) | found | [mdata.write_h5mu (provided by MuData)](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_base_reader.py#L442-L486), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/dia-lfq.ipynb#L458-L462) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| reads Sage output | [msmu.read_sage](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L40-L95) |
| reads DELPI output | [msmu.read_delpi](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_delpi.py#L72-L85) |
| attaches FlashLFQ peptide quantification | [msmu.io.add_quant](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_import.py#L65-L119) |
| reads a saved MuData container | [msmu.read_h5mu](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L327-L328) |
| exports modality results as delimited tables | [msmu.io.write_csv, msmu.io.to_readable](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_export.py#L59-L66) |
| exports identification tables for FlashLFQ | [msmu.io.write_flashlfq_input](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_export.py#L18-L35) |
| exports identification tables for Percolator | [msmu.io.write_pin](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_export.py#L95-L142) |

# Details

## 1. IO-STD-INPUT: Input validation

The converter checks item types and file suffixes. The Sage reader diagnoses a missing TMT quantification file. The shared converter indexes the first frame when there are zero or one frames, so an empty input list has no explicit length check or diagnostic (G2.0). The DIA-NN reader constructs its sample axis from unique runs, but the shared filename/scan key and DIA-NN filename/precursor key are set as indices without affirming feature-key uniqueness (EA2.1).

The type checks cover source arguments and formats (G2.1). When raw search results are retained, the shared builder stringifies selected columns without a conversion diagnostic and rewrites names for H5MU compatibility (G2.9). The public API and reader guide enumerate source-specific schemas. The lower-level converter handles tabular formats, and `io.add_quant` accepts a user-supplied wide table in the FlashLFQ schema. Neither provides a documented generic quantification schema. The Spectronaut mention in the summarization guide concerns site-level estimates.

- [Converter type and suffix checks](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_base_reader.py#L93-L139)
- [Converter file-list handling](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_base_reader.py#L142-L176)
- [Sage required TMT input](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L40-L58)
- [Shared index construction and conversion](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_base_reader.py#L216-L237)
- [DIA-NN feature and sample keys](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_diann.py#L77-L110)
- [Raw-table conversion before storage](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_base_reader.py#L442-L456)
- [Public reader exports](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/__init__.py#L49-L65)
- [Documented reader formats](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L55-L76)
- [Spectronaut reference](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L235-L235)

## 2. IO-STD-OUTPUT: Output structure and file naming

The data guide describes MuData modalities, the measurement matrix, sample and feature annotations, and the source-dependent output layout. The builder uses numeric float32 matrices with separate annotation tables. The shared parity assertions cover modality names, both axes, matrix shape and values, and feature annotation columns. The MaxQuant round-trip test checks those properties through `write_h5mu` and `read_h5mu`, and the DIA-NN sparse test asserts the matrix dtype. This supports the documented result types and layout (EA4.0), with a test gap for the types of individual annotation columns (EA6.0).

The CSV/TSV writer passes the supplied filename and separator directly to pandas, with no suffix generation (G4.0). The H5MU path uses the MuData method documented in the tutorial and exercised by the round-trip test.

- [Documented container layout](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L25-L35)
- [Documented reader outputs](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L64-L93)
- [Sparse and dense container construction](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_base_reader.py#L458-L486)
- [Shared parity assertions and dtype exclusions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/_parity_helpers.py#L100-L131)
- [DIA-NN sparse dtype assertion](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_read_write_diann_sparse.py#L69-L75)
- [MaxQuant H5MU round-trip assertions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_read_write_h5mu_roundtrip.py#L66-L88)
- [Delimited export implementation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_export.py#L38-L66)

## 3. IO-PRV-SOURCE: Upstream software and input files

The import registry marks file arguments for provenance capture. The shared reader stores the search engine and quantification tool names in modality `.uns`. The provenance wrapper records file paths or URLs and the reader function, and writes the event history to the imported MuData's `.uns["_log"]`. The environment record captures installed Python package versions and the msmu source revision. The reader settings and output metadata have no field for the version of the upstream software that generated the report.

- [File input declaration for DIA-NN](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L98-L119)
- [File input declarations and reader parameters for FragPipe](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L199-L218)
- [Reader settings schema](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_base_reader.py#L37-L63)
- [Stored software names](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_base_reader.py#L430-L440)
- [File path and URL entities](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L454-L483)
- [Input and reader identity capture](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L553-L579)
- [Logged environment fields](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L395-L427)
- [History attached to the result](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L646-L666)

# Defects noticed

- The internal DIA-NN reader docstring describes a directory, while the public reader expects report files. [Internal docstring](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_diann.py#L12-L18), [public reader contract](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L104-L119).
- The converter comment describes direct DataFrame input for read_* readers, while the public DIA-NN wrapper rejects a standalone DataFrame. [Converter comment](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_base_reader.py#L30-L33), [public argument validation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L124-L132).

# Not run

- Installation, reader and writer execution, tutorial examples, tests, and runtime confirmation of file parsing, diagnostics and H5MU round trips were outside the source-only review method.
- The harness release and accountable person were unavailable in the supplied context.
