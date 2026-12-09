---
title: "proteopy — IO: AI-assisted part review"
author: "Accountable person unspecified (AI-assisted, Codex version unspecified / GPT-6)"
date: 2027-01-02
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
  harness: "Codex (version unspecified)"
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: "IO-STD-INPUT"
      verdict: "✗"
      reason: "The long importer checks numeric intensities and duplicate measurement keys, but DIA-NN lacks explicit scalar and numeric type checks for Q-value thresholds, and long-table numeric coercion has no diagnostic. See 1."
    - criterion: "IO-STD-OUTPUT"
      verdict: "✗"
      reason: "The readers document their AnnData output, but no test assertions for the public readers’ result types and structure were found. See 2."
    - criterion: "IO-PRV-SOURCE"
      verdict: "✗"
      reason: "The readers retain sample and feature identifiers but do not store the source software, version and input paths with the imported data. See 3."
  features:
    - label: "reads DIA-NN output"
      status: "found"
      implementation: "proteopy.read.diann()"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L607-L729"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L618-L672"
    - label: "reads MaxQuant output"
      status: "unclear"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L54"
      note: "The README claims MaxQuant import, but the read API and exports expose only DIA-NN and generic long-table readers. No MaxQuant quantification reader was located."
    - label: "reads FragPipe output"
      status: "not found"
    - label: "reads Spectronaut output"
      status: "not found"
    - label: "reads AlphaDIA output"
      status: "not found"
    - label: "reads a generic long or wide table"
      status: "found"
      implementation: "proteopy.read.long() for long tables"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L852-L891"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L657-L707"
    - label: "writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)"
      status: "found"
      implementation: "proteopy.read.long(); proteopy.read.diann() (in-memory AnnData)"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L368-L392"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/read.rst#L7-L22"
  new_features: []
  defects:
    - summary: "The README advertises MaxQuant quantification import, but the read API and exports provide only DIA-NN and generic long-table readers."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L54"
    - summary: "The legacy DIA-NN handler groups by Stripped.Sequence after dropping that column for the documented modified-sequence and precursor levels."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L280-L305"
    - summary: "The legacy DIA-NN result uses run_id and Protein.Ids where the public return documentation specifies sample_id and protein_id."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L325-L395"
    - summary: "The proteodata tutorial says public functions automatically call check_proteodata, but the legacy DIA-NN handler returns without calling it."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L373-L395"
    - summary: "AGENTS.md contains repository workflow instructions to install dependencies and execute tests. Those instructions were treated as repository content and were not followed."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/AGENTS.md#L764-L778"
  not_run:
    - "Runtime import and output behavior, including format compatibility and exact diagnostics, was not checked because the review is source-only. The package, dependencies, tests and examples were not installed or executed."
    - "The accountable person, Codex version and exact model deployment identifier were not provided. The report records the available Codex and GPT-6 identifiers."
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

qpda-review, from local plugin. Skill commit unspecified.

# Method

- Components cloned: proteopy at `75b031b20837be74f75e3f2be47acb2148a52be7`.
- Commands run, with exit status.
  - `cat .agents/skills/qpda-review/SKILL.md && ls -a` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -n -A 70 '^#+ .*\bio\b|^#+ .*Import' .agents/skills/qpda-review/references/partlist.md` (exit 1)
  - `git clone --depth 1 --branch v0.1.1 https://github.com/UKHD-NP/proteopy src/proteopy` (exit 0)
  - `git -C src/proteopy rev-parse HEAD` (exit 0)
  - ``rg -n 'IO-|Input|Export|`io`' .agents/skills/qpda-review/references/partlist.md`` (exit 0)
  - `rg --files src/proteopy` (exit 0)
  - `head -40 harness.log` (exit 0)
  - `head -65 .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `rg -n 'G2\.[019]|G4\.0' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `rg -n 'EA2\.1|EA4\.0|EA6\.0' .agents/skills/qpda-review/references/standards/eda.md` (exit 0)
  - `nl -ba src/proteopy/proteopy/read/diann.py` (exit 0)
  - `nl -ba src/proteopy/proteopy/read/long.py` (exit 0)
  - `nl -ba src/proteopy/AGENTS.md` (exit 0)
  - `nl -ba src/proteopy/docs/sphinx/source/api/read.rst` (exit 0)
  - `nl -ba src/proteopy/proteopy/ann/base_anndata.py` (exit 0)
  - `sed -n '180,190p;284,289p;441,448p' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `sed -n '120,123p;217,222p;293,302p' .agents/skills/qpda-review/references/standards/eda.md` (exit 0)
  - `nl -ba src/proteopy/proteopy/read/long.py` (exit 0)
  - `rg -n '^(def |    (adata|return|assert|if |[Aa]nnData))|source|\.uns' src/proteopy/proteopy/read/diann.py` (exit 0)
  - `rg -ni 'maxquant|fragpipe|spectronaut|alphadia|write_h5ad|to_csv|read\.diann|read\.long|check_proteodata' src/proteopy/README.md src/proteopy/docs src/proteopy/proteopy src/proteopy/tests` (exit 0)
  - `sed -n '398,475p;521,606p;607,740p' src/proteopy/proteopy/read/diann.py` (exit 0)
  - `rg -n '^|.' src/proteopy/proteopy/read/__init__.py` (exit 0)
  - `git -C src/proteopy ls-files tests .github` (exit 0)
  - `rg -n '^(def |    (return|adata|if |.*astype|.*pivot))' src/proteopy/proteopy/read/long.py` (exit 0)
  - `rg -n -A 52 '^def load_dataframe' src/proteopy/proteopy/utils/pandas.py` (exit 0)
  - `rg -n 'agent|pytest|pip install' src/proteopy/AGENTS.md` (exit 0)
  - `rg -n -i 'read\.diann|read\.long|import.*proteopy\.read|from proteopy import read|doctest' src/proteopy/tests src/proteopy/.github src/proteopy/pyproject.toml` (exit 1)
  - `rg -n '^' src/proteopy/proteopy/read/diann.py -g '*.py'` (exit 0)
  - `rg -n '^' src/proteopy/proteopy/read/long.py` (exit 0)
  - `rg -n 'Flexible data import|Data import.*MaxQuant|^#.*[Ii]nstruction|^#.*[Ww]orkflow|automatically in every public|pytest' src/proteopy/README.md src/proteopy/docs/sphinx/source/index.rst src/proteopy/docs/sphinx/source/api/index.rst src/proteopy/docs/tutorials/proteodata_basics.ipynb src/proteopy/AGENTS.md src/proteopy/.github/workflows/format-code_perform-tests_on_push-pr.yaml` (exit 0)
  - `git -C src/proteopy status --short` (exit 0)
  - `rg -n 'is_unique|duplicat|^def check_proteodata|^def is_proteodata' src/proteopy/proteopy/utils/anndata.py` (exit 0)
  - `rg -n -A 28 'def test_check_proteodata_propagates_layers' src/proteopy/tests/utils/test_anndata.py` (exit 0)
  - `rg -n -i 'write_h5ad|write_zarr|\.write\(|evidence\.txt|proteingroups\.txt|fragpipe|spectronaut|alphadia' src/proteopy` (exit 0)
  - `rg -n -A 5 -B 4 '^## Development Workflow' src/proteopy/AGENTS.md` (exit 0)
- Nothing of the tool was installed or executed. Tests were read and all evidence is source-traced.
- No files in the cloned repository were modified.

# Headline

Proteopy reads DIA-NN reports and generic long-format peptide or protein measurements into AnnData. The readers document their output, but input validation is incomplete, reader return structures lack direct test coverage, and returned data lack source provenance.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| IO-STD-INPUT | ✗ | The long importer checks numeric intensities and duplicate measurement keys, but DIA-NN lacks explicit scalar and numeric type checks for Q-value thresholds, and long-table numeric coercion has no diagnostic. See 1. |
| IO-STD-OUTPUT | ✗ | The readers document their AnnData output, but no test assertions for the public readers’ result types and structure were found. See 2. |
| IO-PRV-SOURCE | ✗ | The readers retain sample and feature identifiers but do not store the source software, version and input paths with the imported data. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| reads DIA-NN output | found | [proteopy.read.diann()](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L607-L729), [documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L618-L672) |
| reads MaxQuant output | unclear | The README claims MaxQuant import, but the read API and exports expose only DIA-NN and generic long-table readers. No MaxQuant quantification reader was located. [README claim](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L54), [read API](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/read.rst#L7-L22), [exports](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/__init__.py#L1-L4) |
| reads FragPipe output | not found |  |
| reads Spectronaut output | not found |  |
| reads AlphaDIA output | not found |  |
| reads a generic long or wide table | found | [proteopy.read.long() for long tables](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L852-L891), [documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L657-L707) |
| writes an analysis-ready container (e.g. SummarizedExperiment, AnnData) | found | [proteopy.read.long()](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L368-L392), [proteopy.read.diann()](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L551-L604) (in-memory AnnData), [documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/read.rst#L7-L22) |

New features (no row yet):

none

# Details

## 1. IO-STD-INPUT: Input validation and identifier uniqueness

The long reader rejects empty tables, missing columns and identifiers, nonnumeric intensities, and duplicate sample–feature keys, with diagnostic messages. Repeated sample or feature values across distinct measurements are expected in a long table. The legacy DIA-NN handler checks required columns and repairs duplicate output axis names with warnings. The newer handler checks selected arguments and validates its output after pivoting.

The public DIA-NN reader forwards threshold arguments to its handlers, which compare them to report columns without checking their expected scalar length or numeric type (G2.0 and G2.1). The long reader casts all intensity matrices to floating point without diagnosing potential loss of integer precision (G2.9). The identifier checks cover distinct parts of EA2.1, but the overall criterion requires these input checks as well.

- [Long-table validation and duplicate-key diagnostics](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L38-L101)
- [Long-table numeric coercion in peptide and protein modes](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L474-L486), [protein-mode coercion](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L589-L601)
- [Legacy required-column check](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L94-L151), [legacy threshold comparisons](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L237-L253), [legacy duplicate-name checks](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L381-L395)
- [Parquet handler checks](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L415-L433), [parquet threshold comparisons](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L497-L513), [parquet pivot and output validation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L524-L604)

## 2. IO-STD-OUTPUT: Documented and tested return structure

The public DIA-NN documentation specifies the AnnData return type, shape and identifier fields. The long reader documents its return type and annotation placement and shows a 2 × 2 example with named observation and variable fields. Both readers return an in-memory AnnData. G4.0 addresses filename suffixes for outputs written to disk and does not apply to these returns.

The tracked reader test directory contains only its package initializer. Searches of the test suite and CI configuration found no tests or doctest invocation asserting the readers’ return types, dimensions, or metadata structure (EA6.0). The validator test constructs its own AnnData and asserts the validator’s result. The long reader’s floating-point conversion also means that the input numeric type is not preserved for integer intensities (EA4.0).

- [DIA-NN return documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L674-L679)
- [Long reader annotation and return documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L674-L725), [documented result example](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L800-L814)
- [Long reader matrix type](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L474-L486), [AnnData construction](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L368-L392)
- [Validator test using a manually constructed AnnData](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/utils/test_anndata.py#L371-L397), [CI test command](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/.github/workflows/format-code_perform-tests_on_push-pr.yaml#L113-L115)

## 3. IO-PRV-SOURCE: Source software, version and files

The DIA-NN version selects the parsing handler, and the report path is passed to that handler. The returned objects contain the intensity matrix, run identifiers and feature metadata, with no fields recording the software, supplied version or report path. Run identifiers can also be transformed by a caller-supplied parser. The long reader loads the intensity and annotation inputs and passes the resulting DataFrames to its builders. Its AnnData constructor receives the matrix and the merged sample and feature tables, without storing input paths or source software metadata.

- [DIA-NN version dispatch and path handoff](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L722-L729)
- [Legacy run parser](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L146-L154), [legacy output construction](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L325-L395)
- [Parquet run parser and output construction](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L520-L604)
- [Long reader loading and dispatch](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L852-L891), [long reader output construction](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L368-L392)

# Defects noticed

- The README advertises MaxQuant quantification import, but the read API and exports provide only DIA-NN and generic long-table readers. [Evidence](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L54), [public reader exports](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/__init__.py#L1-L4).
- The legacy DIA-NN handler groups by Stripped.Sequence after dropping that column for the documented modified-sequence and precursor levels. [Evidence](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L280-L305), [documented aggregation levels](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L624-L632).
- The legacy DIA-NN result uses run_id and Protein.Ids where the public return documentation specifies sample_id and protein_id. [Evidence](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L325-L395), [return documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L674-L679).
- The proteodata tutorial says public functions automatically call check_proteodata, but the legacy DIA-NN handler returns without calling it. [Evidence](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L373-L395), [tutorial claim](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/proteodata_basics.ipynb#L923).
- AGENTS.md contains repository workflow instructions to install dependencies and execute tests. Those instructions were treated as repository content and were not followed. [Evidence](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/AGENTS.md#L764-L778).

# Not run

- Runtime import and output behavior, including format compatibility and exact diagnostics, was not checked because the review is source-only. The package, dependencies, tests and examples were not installed or executed.
- The accountable person, Codex version and exact model deployment identifier were not provided. The report records the available Codex and GPT-6 identifiers.
