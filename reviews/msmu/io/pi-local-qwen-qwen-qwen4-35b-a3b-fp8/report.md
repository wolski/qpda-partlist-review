---
title: "msmu — IO: AI-assisted part review"
author: "Wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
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
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: IO-STD-INPUT
      verdict: "✗"
      reason: "Type checks with diagnostic messages are in place, but feature/sample identifiers are not checked for uniqueness on the reader path. See 1."
    - criterion: IO-STD-OUTPUT
      verdict: "✗"
      reason: "Result structure is documented and tested against frozen goldens, but per-column types are deliberately not asserted and written files get no automatic suffix. See 2."
    - criterion: IO-PRV-SOURCE
      verdict: "✗"
      reason: "Input files (paths and SHA-256 hashes) and the source-software name are recorded with the imported data, but the search/quantification software's own version is never captured. See 3."
  features:
    - label: "reads DIA-NN output"
      status: "found"
      implementation: "msmu.read_diann (top-level export; reads report.tsv/report.parquet into a MuData)"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L98-L139"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L62-L71"
    - label: "reads MaxQuant output"
      status: "found"
      implementation: "msmu.read_maxquant (top-level export; reads evidence.txt for TMT/LFQ DDA into a MuData)"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L142-L196"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L62-L71"
    - label: "reads FragPipe output"
      status: "found"
      implementation: "msmu.read_fragpipe (top-level export; reads PSM file, plus combined_modified_peptide.tsv for LFQ, into a MuData)"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L199-L263"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L62-L71"
    - label: "reads Spectronaut output"
      status: "not found"
    - label: "reads AlphaDIA output"
      status: "not found"
    - label: "reads a generic long or wide table"
      status: "unclear"
      implementation: "msmu.io.add_quant (wide FlashLFQ-format file or DataFrame attached to a MuData); no generic long-table importer found"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_import.py#L38-L66"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_import.py#L45-L63"
      note: "add_quant accepts a user-supplied wide table (tab-separated file path/URL or pandas DataFrame), but only in the FlashLFQ schema (required 'Sequence' and 'Intensity_<sample>' columns; quant_tool must be 'flashlfq'), and is documented as FlashLFQ attachment rather than a generic importer. No long-format or schema-free wide-table entry point was found in documentation or code, so the row only partially matches."
    - label: "writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)"
      status: "found"
      implementation: "mdata.write_h5mu(...) persists the MuData/AnnData container (msmu read_h5mu reads it back); readers return MuData/AnnData directly with measurements, var and obs metadata"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_read_write_h5mu_roundtrip.py#L66-L88"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L4-L7"
  new_features:
    - label: "reads Sage output"
      implementation: "msmu.read_sage"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L20-L95"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L66"
    - label: "reads DELPI output"
      implementation: "msmu.read_delpi"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L266-L296"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L70"
    - label: "attaches FlashLFQ quantification to a MuData"
      implementation: "msmu.io.add_quant"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_import.py#L38-L119"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_import.py#L45-L63"
    - label: "exports results to CSV and Percolator/FlashLFQ input files"
      implementation: "msmu.io.write_csv, msmu.io.write_pin, msmu.io.write_flashlfq_input, msmu.io.to_readable"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_export.py#L10-L142"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_export.py#L10-L17"
  defects:
    - summary: "DiannReader class docstring describes its input as 'Path to the DIA-NN output directory', while the documented entry point and reader expect a report.tsv/report.parquet file."
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_diann.py#L12-L18"
  not_run:
    - "No code was executed: tests, goldens and examples were read, not run, so all structural claims rest on reading assertions, not on observed test outcomes."
    - "The generated API reference pages (docs/reference/*) are produced at docs-build time from docstrings and are not committed files, so only in-repo markdown, notebooks and docstrings were cited as documentation."
    - "Whether anndata or mudata raise on duplicated var/obs names at runtime could not be checked without executing the tool; the verdict for IO-STD-INPUT rests on the reader source, which contains no uniqueness assertion of its own."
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

qpda-review, from https://github.com/wolski/qpda-partlist-review.git at 33286293ff1b6dd358ccebab5420ccd5b09c3e83.

# Method

- Components cloned: msmu at fafd424cfe6f96e45f34524878d6983b5c4d4d82 (tag v0.4.5)
- Commands run, verbatim, with their exit status (all exit 0):
  - `git clone --depth 1 --branch v0.4.5 https://github.com/bertis-informatics/msmu src/msmu`
  - `git -C src/msmu rev-parse HEAD`
  - `ls -R src/msmu/msmu/_read_write src/msmu/tests | head -60`
  - `ls src/msmu/docs; head -50 src/msmu/README.md`
  - `wc -l src/msmu/msmu/_read_write/*.py; nl -ba src/msmu/msmu/_read_write/_reader_registry.py | head -120`
  - `nl -ba src/msmu/msmu/_read_write/_reader_registry.py | sed -n '120,339p'`
  - `grep -rn -i 'spectronaut\|alphadia' src/msmu --include='*.py' --include='*.md' -l`
  - `nl -ba src/msmu/msmu/_read_write/_import.py`
  - `nl -ba src/msmu/msmu/_read_write/_export.py`
  - `nl -ba src/msmu/msmu/__init__.py | head -80; nl -ba src/msmu/msmu/_read_write/__init__.py`
  - `nl -ba src/msmu/msmu/_read_write/_base_reader.py`
  - `nl -ba src/msmu/msmu/_core/_provenance.py` (several ranges)
  - `nl -ba src/msmu/msmu/_core/_tabular.py | sed -n '1,80p'`
  - `nl -ba src/msmu/msmu/_utils/_mudata.py | sed -n '60,120p'`
  - `nl -ba src/msmu/msmu/_data.py | sed -n '70,160p'`
  - `nl -ba src/msmu/msmu/_read_write/_sage.py | sed -n '70,110p'`; `nl -ba src/msmu/msmu/_read_write/_fragpipe.py | sed -n '110,150p'`
  - `nl -ba src/msmu/msmu/_read_write/_diann.py | sed -n '1,90p'`
  - `nl -ba src/msmu/tests/_parity_helpers.py` (both ranges)
  - `nl -ba src/msmu/tests/test_read_write_base_reader.py | head -120`
  - `nl -ba src/msmu/tests/test_read_write_export.py | sed -n '19,80p;160,185p'`
  - `nl -ba src/msmu/tests/test_read_write_h5mu_roundtrip.py | sed -n '60,95p'`
  - `grep -n 'def test' ...` over the read/write and provenance test files
  - `grep -rn 'unique\|duplicat\|is_unique\|has_duplicates' src/msmu/msmu ...`
  - `grep -rn 'read_\|write_' src/msmu/docs ...`; `nl -ba src/msmu/docs/how-it-works/data.md` (full read)
  - `grep -n 'EA2.1\|EA4.0\|EA6.0' .../references/standards/eda.md`; `nl -ba .../eda.md | sed -n '110,130p;210,230p;290,310p'`
  - `git -C <repository> rev-parse HEAD` and `remote -v`
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

msmu ingests search-tool output (Sage, DIA-NN, MaxQuant, FragPipe, DELPI) and returns provenance-aware MuData/AnnData containers, with frozen-golden parity tests pinning the structure of every reader and a command-provenance log that records input files, hashes and environments. The IO part is offered and well documented, but the design lacks identifier-uniqueness checks on import, does not test per-column result types, does not auto-generate file suffixes on export, and never records the version of the search/quantification software that produced the input files. All three criteria are ✗ on specific, citable gaps.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| IO-STD-INPUT | ✗ | Type checks with diagnostic messages are in place, but feature/sample identifiers are not checked for uniqueness on the reader path. See 1. |
| IO-STD-OUTPUT | ✗ | Result structure is documented and tested against frozen goldens, but per-column types are deliberately not asserted and written files get no automatic suffix. See 2. |
| IO-PRV-SOURCE | ✗ | Input files (paths and SHA-256 hashes) and the source-software name are recorded with the imported data, but the search/quantification software's own version is never captured. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| reads DIA-NN output | found | [msmu.read_diann](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L98-L139), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L62-L71) |
| reads MaxQuant output | found | [msmu.read_maxquant](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L142-L196), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L62-L71) |
| reads FragPipe output | found | [msmu.read_fragpipe](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L199-L263), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L62-L71) |
| reads Spectronaut output | not found | |
| reads AlphaDIA output | not found | |
| reads a generic long or wide table | unclear | [msmu.io.add_quant](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_import.py#L38-L66) accepts a wide FlashLFQ-format file or DataFrame, but is tool-specific; no generic long/wide importer exists |
| writes an analysis-ready container (e.g. SummarizedExperiment, AnnData) | found | [mdata.write_h5mu / mm.read_h5mu (MuData/AnnData)](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L317-L328), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L4-L7) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| reads Sage output | [msmu.read_sage](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L20-L95) |
| reads DELPI output | [msmu.read_delpi](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L266-L296) |
| attaches FlashLFQ quantification to a MuData | [msmu.io.add_quant](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_import.py#L38-L119) |
| exports results to CSV and Percolator/FlashLFQ input files | [msmu.io.write_csv / write_pin / write_flashlfq_input / to_readable](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_export.py#L10-L142) |

# Details

## 1. IO-STD-INPUT: input checks and identifier uniqueness

The readers check argument types with diagnostic messages: every registry entry point raises a `ValueError` naming the accepted types when `identification_file`/`quantification_file` is neither a string, `Path`, nor list (e.g. `read_sage` L45-L46, `read_diann` L129-L130, `read_maxquant` L168-L169, `read_fragpipe` L224-L225, `read_delpi` L283-L284 in [_reader_registry.py](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L98-L139)); unsupported file suffixes raise `Unknown file type: <suffix>` ([_base_reader.py L130-L139](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_base_reader.py#L130-L139)); invalid `label`/`acquisition` combinations raise `ValueError` (registry L90-L91, L189-L192, L257-L260); and format-specific content checks fail loudly with the offending values (Sage `scannr` without a scan token, [_sage.py L82-L89](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_sage.py#L82-L89); FragPipe `Spectrum` without a parseable scan, [_fragpipe.py L124-L131](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_fragpipe.py#L124-L131)), with tests demonstrating the raise behaviour ([test_read_write_sage_parity.py L116-L127](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_read_write_sage_parity.py#L116-L127), [test_read_write_fragpipe_parity.py L85-L92](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_read_write_fragpipe_parity.py#L85-L92)).

What is missing is the uniqueness half of the criterion (G2.9/EA2.1). The feature index is constructed by concatenating `filename` and `scan_num` in `_make_unique_index` ([_base_reader.py L215-L223](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_base_reader.py#L215-L223)) and by reader overrides (e.g. DIA-NN, [_diann.py L77-L83](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_diann.py#L77-L83)), but no code in the reader path asserts that the resulting feature identifiers, or the sample (column) identifiers, are unique — a package-wide search for `is_unique`/`duplicated` finds uniqueness checks only in `add_modality` ([_utils/_mudata.py L92-L96](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_utils/_mudata.py#L92-L96)) and `dt.map` ([_data.py L91-L92, L146-L147](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_data.py#L91-L92)), neither of which is on the import path (readers build `md.MuData(adata_dict)` directly, [_base_reader.py L535-L537](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_base_reader.py#L535-L537)). Type checks are met; the uniqueness check is not, so the criterion is ✗.

- [_reader_registry.py (read_sage/read_diann/read_maxquant/read_fragpipe validation)](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L20-L263)
- [_base_reader.py (_read_file, _make_unique_index, MuData construction)](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_base_reader.py#L114-L140)
- [_utils/_mudata.py (uniqueness checks outside the reader path)](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_utils/_mudata.py#L92-L96)

## 2. IO-STD-OUTPUT: documented and tested result types and structure

The documented design is clear: every reader docstring states `Returns: A MuData object containing the ... data` (registry L37-L38, L118-L119, L160-L161, L216-L217), and [docs/how-it-works/data.md L4-L7, L62-L100](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L4-L7) documents the container structure in detail (modalities `psm`/`peptide`/`protein`, contents of `.X`, `.var`, `.varm`, `.obs`, `.uns`, the columns migrated into `psm.var`, and where decoys and raw search results are stored). The structure is also tested: the parity tests compare each reader's output against frozen goldens, asserting the set of modalities, `obs_names`, `var_names`, `.X` shape and NaN-aware values within tolerance, and every `var` column's name and values ([_parity_helpers.py L100-L131](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/_parity_helpers.py#L100-L131)), and the export tests check written files (CSV header, Percolator PIN schema, FlashLFQ header, missing-column errors) ([test_read_write_export.py L19-L60, L90-L110](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_read_write_export.py#L19-L60)).

Two specific gaps keep this at ✗. First, EA6.0d (classes/types of all columns) is deliberately not covered: the golden comparison states "dtypes are deliberately not asserted" ([_parity_helpers.py L14-L17](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/_parity_helpers.py#L14-L17)) and the comparison function repeats "Dtypes are not asserted" (L107), so column types of returned results are neither tested nor fully pinned. Second, G4.0 (automatic file suffixes on local writes) is not addressed: `write_csv`, `write_pin` and `write_flashlfq_input` pass the user-supplied `filename` straight to `to_csv` without parsing or appending a suffix ([_export.py L10-L35, L38-L66, L116-L142](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_export.py#L10-L35)). Structure documentation and testing are strong; the cited standards are not fully met.

- [_parity_helpers.py (golden comparison: modalities, names, shape, values; dtypes excluded)](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/_parity_helpers.py#L100-L131)
- [data.md (documented container structure and reader table)](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L62-L100)
- [_export.py (writers without suffix handling)](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_export.py#L38-L66)

## 3. IO-PRV-SOURCE: source software, version and input files recorded

Every reader is decorated with `@log_provenance(file_inputs=("identification_file", ...))` (registry L20, L98, L142, L199, L266), so the import records its input files: the decorator extracts the declared path parameters as entities and stores each one's path and SHA-256 content hash (hashing on by default) in `mdata.uns["_log"]` ([_provenance.py L526-L585, L476-L502](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L476-L502); documented in [docs/how-it-works/provenance.md L12-L35](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L12-L35)). The source software's name is recorded twice: as `search_engine` (e.g. `"diann"`) in the modality's `.uns` ([_base_reader.py L430-L440](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_base_reader.py#L430-L440)) and as the recorded function name/parameters in the provenance event (e.g. `read_diann`). The environment record attached to every call includes Python and installed package versions, which contains msmu's own version ([_provenance.py L395-L427](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L395-L427)).

The gap is the source software's version. The criterion asks that the source software, its version and the input files be recorded with the imported data. No reader asks for, extracts, or records the version of the search/quantification tool that produced the file: the readers accept only a file path (or DataFrame), the `SearchResultSettings` dataclass carries no software-version field ([_base_reader.py L36-L63](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_base_reader.py#L36-L63)), and the provenance event stores only the file path/hash and the reader's own arguments. Files and software name are recorded; the version is not, so the criterion is ✗.

- [_reader_registry.py (readers decorated with log_provenance and file_inputs)](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L98-L103)
- [_provenance.py (event, input entities with path and hash, environment record)](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L454-L502)
- [provenance.md (what is recorded per call)](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L12-L23)

# Defects noticed

- The `DiannReader` class docstring describes its input as "Path to the DIA-NN output directory" ([_diann.py L12-L18](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_diann.py#L12-L18)), while the documented entry point and the reader itself expect a `report.tsv`/`report.parquet` file ([_reader_registry.py L112-L113](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L112-L113), [data.md L67](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L67)).

# Not run

- No code was executed: tests, goldens and examples were read, not run, so all structural claims rest on reading assertions, not on observed test outcomes.
- The generated API reference pages (`docs/reference/*`) are produced at docs-build time from docstrings and are not committed files, so only in-repo markdown, notebooks and docstrings were cited as documentation.
- Whether anndata or mudata raise on duplicated `var`/`obs` names at runtime could not be checked without executing the tool; the verdict for IO-STD-INPUT rests on the reader source, which contains no uniqueness assertion of its own.
- Spectronaut and AlphaDIA absence was established by searching `src/msmu` for the names (only an unrelated passing mention of "Spectronaut's site tables" in docs/how-it-works/summarization.md L235); no external roadmap was consulted.