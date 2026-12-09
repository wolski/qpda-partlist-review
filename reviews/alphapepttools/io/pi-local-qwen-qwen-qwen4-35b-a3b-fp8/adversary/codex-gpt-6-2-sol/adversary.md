---
title: "alphapepttools — IO: adversary review"
author: "Unattended AI agent (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: alphapepttools
  part: io
  reviewed_report:
    harness: "pi 1.8.0"
    model: "Qwen/Qwen4-35B-A3B-FP8"
  harness: "Codex (version unavailable)"
  model: "GPT-6"
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: IO-STD-INPUT
      outcome: "confirmed"
      reason: "The readers provide targeted checks but lack systematic input length and type assertions and do not affirm identifier uniqueness throughout import. See 1."
    - criterion: IO-STD-OUTPUT
      outcome: "disputed"
      reason: "The docstrings promise a sample_id column in obs, but the cited constructors and tests put sample IDs in the obs index. See 2."
    - criterion: IO-PRV-SOURCE
      outcome: "confirmed"
      reason: "The public import paths consume reader names and paths without recording the source software, version, and report files together in the output. See 3."
  feature_checks:
    - label: "reads DIA-NN output"
      outcome: "confirmed"
      reason: "The diann key is documented and registered on both the protein-group and PSM import paths. See 4."
    - label: "reads MaxQuant output"
      outcome: "confirmed"
      reason: "The maxquant key is documented and registered on both the protein-group and PSM import paths. See 5."
    - label: "reads FragPipe output"
      outcome: "confirmed"
      reason: "The documented FragPipe protein.tsv reader is registered under fragpipe and reachable through read_pg_table. See 6."
    - label: "reads Spectronaut output"
      outcome: "confirmed"
      reason: "The spectronaut key is documented and registered on both the protein-group and PSM import paths. See 7."
    - label: "reads AlphaDIA output"
      outcome: "confirmed"
      reason: "The alphadia key is documented and registered on both the protein-group and PSM import paths. See 8."
    - label: "writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)"
      outcome: "confirmed"
      reason: "Both public reader paths return an AnnData containing intensities and sample and feature axes with metadata. See 9."
    - label: "reads AlphaPept output"
      outcome: "confirmed"
      reason: "The alphapept key is documented and registered on both the protein-group and PSM import paths. See 10."
    - label: "cross-level feature-linkage container (MuLink)"
      outcome: "confirmed"
      reason: "The public function combines AnnData modalities into MuData and attaches an adjacency matrix for cross-level feature links. See 11."
  not_run:
    - "Neither tool code nor dependencies were installed or executed during this audit. Tests, examples, builds, real report imports, and runtime warnings were not exercised under the skill’s read-only procedure."
    - "The reviewed session does not show alphabase unit-test bodies being opened. Its directory listing cannot substantiate the report’s claim that those tests were read."
    - "The adversary harness version and exact deployed model identifier were not available in the session context."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: alphapepttools
> Part: io
> Components, each to be cloned at the given version:
> - alphapepttools: https://github.com/MannLabs/alphapepttools at v0.5.1
> - alphabase: https://github.com/MannLabs/alphabase at v1.8.1
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: alphapepttools at `a72c02b051954b2bc63b8b3abf89d58c2fad7445` (v0.5.1) and alphabase at `96719ee832370292b37d10b652af78deb300ffe9` (v1.8.1).
- Session read:
  - The reviewer opened the review skill, report template, part list and general and EDA standards.
  - The reviewer opened all seven `alphapepttools/io` modules (`__init__.py`, `anndata_factory.py`, `mulink_reader.py`, `pg_reader.py`, `psm_reader.py`, `reader_columns.py`, and `utils.py`), the IO tests `test_anndata_factory.py`, `test_pg_reader.py`, and `test_psm_reader.py`, and excerpts from `docs/api.md` and `tests/integration/test_pg_reader.py`. Documentation and notebook searches returned excerpts.
  - In alphabase, the reviewer opened both reader packages’ `__init__.py` and base reader modules, the FragPipe PG reader, and excerpts from the AlphaPept PG reader and `pg_reader.yaml`. Registry searches exposed other reader registration lines. The alphabase unit-test directories were listed, with no test-body reads shown.
  - Shell calls cloned and inspected Git repositories (`clone`, `rev-parse`, `describe`, `log`, `tag`, `remote get-url`, and `status`), inspected paths and text (`ls`, `find`, `wc`, `grep`, `head`, `sed`, `nl`, and `sort`), and queried shell metadata (`env`, `date`, `cat`, `which`, and `echo`). Tool calls wrote and edited `report.md`. A Node dependency probe and Python and Ruby report-validation commands also appear in the session. The successful Ruby command parsed the report YAML. The log shows no installation or execution of either reviewed package.
- Prompt check: `passed: the session's first user message equals the rendered prompt`

# Headline

Two verdicts are confirmed and one is disputed. All eight checked features are confirmed, with zero false feature claims. The session shows no installation or execution of either package, and it shows directory listings as the only inspection of alphabase unit tests.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| IO-STD-INPUT | ✗ | confirmed | The readers provide targeted checks but lack systematic input length and type assertions and do not affirm identifier uniqueness throughout import. See 1. |
| IO-STD-OUTPUT | ✓ | disputed | The docstrings promise a sample_id column in obs, but the cited constructors and tests put sample IDs in the obs index. See 2. |
| IO-PRV-SOURCE | ✗ | confirmed | The public import paths consume reader names and paths without recording the source software, version, and report files together in the output. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| reads DIA-NN output | confirmed | The diann key is documented and registered on both the protein-group and PSM import paths. See 4. |
| reads MaxQuant output | confirmed | The maxquant key is documented and registered on both the protein-group and PSM import paths. See 5. |
| reads FragPipe output | confirmed | The documented FragPipe protein.tsv reader is registered under fragpipe and reachable through read_pg_table. See 6. |
| reads Spectronaut output | confirmed | The spectronaut key is documented and registered on both the protein-group and PSM import paths. See 7. |
| reads AlphaDIA output | confirmed | The alphadia key is documented and registered on both the protein-group and PSM import paths. See 8. |
| writes an analysis-ready container (e.g. SummarizedExperiment, AnnData) | confirmed | Both public reader paths return an AnnData containing intensities and sample and feature axes with metadata. See 9. |
| reads AlphaPept output | confirmed | The alphapept key is documented and registered on both the protein-group and PSM import paths. See 10. |
| cross-level feature-linkage container (MuLink) | confirmed | The public function combines AnnData modalities into MuData and attaches an adjacency matrix for cross-level feature links. See 11. |

# Details

## 1. IO-STD-INPUT: Targeted checks and duplicate handling

The cited files were opened in the session. The factory raises diagnostic errors when it cannot resolve required column names, and the test beginning at line 352 exercises that case. The PG provider reports unknown reader names, and the PG wrapper checks the first feature index level and retains duplicate identifiers as metadata under a positional index. The PSM pivot takes the first nonmissing value per sample-feature pair, as the duplicate-protein test demonstrates. Alphabase branches on list and stream inputs, but these are dispatch paths. The public import paths still lack the systematic checks required by G2.0 and G2.1, and downstream aggregation does not affirm uniqueness before processing under EA2.1. The G2.9 diagnostic requirement concerns conversions that add or lose information, so unrelated missing-argument and reader-selection errors cannot establish it.

- [Factory metadata deduplication](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L93-L95)
- [Required-column checks and PSM pivot](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L177-L196)
- [Missing-column diagnostic test](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/io/test_anndata_factory.py#L342-L374)
- [Duplicate-protein test](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/io/test_anndata_factory.py#L188-L214)
- [PG feature-index handling](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L115-L129)
- [PG reader diagnostics](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/pg_reader.py#L284-L301)
- [PSM input dispatch](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/psm_reader/psm_reader.py#L209-L219)

## 2. IO-STD-OUTPUT: Documented sample metadata differs from the tested structure

The session opened the cited files. The two reader docstrings describe an `obs` column named `sample_id`. The PG constructor uses `df.columns` as the `obs` index, and the default PSM factory likewise constructs `obs` from the pivot index. The cited PG tests check `obs_names` and `var` metadata. The factory comparisons verify `obs`, `var`, and matrix data against references whose sample IDs are also in the index. The tests therefore cover several EA6.0 properties of the implemented output, but do not establish the advertised reader structure. G4.0 concerns file suffixes and does not apply to these in-memory returns. Naming a target container does not in itself demonstrate EA4.0 type consistency.

- [PG documented sample metadata](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L60-L66)
- [PSM documented sample metadata](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/psm_reader.py#L76-L86)
- [PG AnnData constructor](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L128-L129)
- [Factory AnnData constructor](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L198-L207)
- [PG tests for observation names and feature metadata](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/io/test_pg_reader.py#L66-L100)
- [Factory comparison assertions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/io/test_anndata_factory.py#L157-L159)

## 3. IO-PRV-SOURCE: Import provenance is absent by default

The session opened every file cited for this verdict. The PG path returns the transposed matrix with sample and feature metadata. The PSM wrapper passes the selected engine and report paths to `from_files`, which keeps the loaded table for `create_anndata`. Sample names and optional metadata from input columns can survive in `obs` or `var`. Neither path has a documented mechanism that records the engine, engine version, and report paths with the imported data.

- [PG import and construction](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L109-L129)
- [PSM wrapper delegates import](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/psm_reader.py#L132-L144)
- [Factory loads and retains the table](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L284-L291)
- [Factory constructs the output](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L198-L207)

## 4. reads DIA-NN output: Reader registration and public dispatch

The report’s evidence anchor shows the protein-group registration, and the linked PG docstring lists its key. The PSM docstring and separate alphabase registration support the second public entry point through `AnnDataFactory.from_files`.

- [Reported PG registration](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/diann_pg_reader.py#L12)
- [PG format documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L25-L31)
- [PSM format documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/psm_reader.py#L36-L42)
- [PSM registration](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/psm_reader/dia_psm_reader.py#L142)
- [PSM reader dispatch](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L284-L291)

## 5. reads MaxQuant output: Reader registration and public dispatch

The report’s evidence anchor shows the protein-group registration, and the linked PG docstring lists its key. The PSM docstring and separate alphabase registration support the second public entry point through `AnnDataFactory.from_files`.

- [Reported PG registration](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/maxquant_pg_reader.py#L130)
- [PG format documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L25-L31)
- [PSM format documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/psm_reader.py#L36-L42)
- [PSM registration](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/psm_reader/maxquant_reader.py#L270)
- [PSM reader dispatch](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L284-L291)

## 6. reads FragPipe output: FragPipe report support

The pinned `FragPipePGReader` documents and registers `protein.tsv` support. The PG wrapper dispatches through that provider. The report’s broader “PG only” characterization overlooks the separate `msfragger` and `msfragger_psm_tsv` keys for MSFragger `psm.tsv` on the PSM provider, which the PSM wrapper uses. The named protein-group implementation supports the feature as reported.

- [FragPipe protein.tsv documentation](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/fragpipe_pg_reader.py#L9-L24)
- [FragPipe PG registration](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/fragpipe_pg_reader.py#L47)
- [MSFragger psm.tsv documentation](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/psm_reader/msfragger_reader.py#L362-L365)
- [MSFragger PSM registrations](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/psm_reader/msfragger_reader.py#L577-L581)
- [PSM registration startup](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/psm_reader/__init__.py#L76-L82)

## 7. reads Spectronaut output: Reader registration and public dispatch

The report’s evidence anchor shows the protein-group registration, and the linked PG docstring lists its key. The PSM docstring and separate alphabase registration support the second public entry point through `AnnDataFactory.from_files`.

- [Reported PG registration](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/spectronaut_reader.py#L108)
- [PG format documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L25-L31)
- [PSM format documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/psm_reader.py#L36-L42)
- [PSM registration](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/psm_reader/dia_psm_reader.py#L138-L143)
- [PSM reader dispatch](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L284-L291)

## 8. reads AlphaDIA output: Reader registration and public dispatch

The report’s evidence anchor shows the protein-group registration, and the linked PG docstring lists its key. The PSM docstring and separate alphabase registration support the second public entry point through `AnnDataFactory.from_files`.

- [Reported PG registration](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/alphadia_pg_reader.py#L12)
- [PG format documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L25-L31)
- [PSM format documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/psm_reader.py#L36-L42)
- [PSM registration](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/psm_reader/alphadia_reader.py#L31-L34)
- [PSM reader dispatch](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L284-L291)

## 9. writes an analysis-ready container (e.g. SummarizedExperiment, AnnData): In-memory AnnData

The cited return statement constructs the PG `AnnData` from transposed intensity values, a sample index, and a feature table. The PSM entry point returns the factory’s `AnnData` built from the pivoted intensities and its observation and variable annotations. This meets the row’s scope of placing the data into a downstream analysis container. See the output verdict for the narrower docstring mismatch about the location of sample IDs.

- [PG result documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L60-L66)
- [PG result construction](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L115-L129)
- [PSM result construction](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L188-L207)

## 10. reads AlphaPept output: Reader registration and public dispatch

The report’s evidence anchor shows the protein-group registration, and the linked PG docstring lists its key. The PSM docstring and separate alphabase registration support the second public entry point through `AnnDataFactory.from_files`. The label is neutral, and the existing IO rows do not cover this engine. The AlphaPept PG integration test also calls this key.

- [Reported PG registration](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/alphapept_pg_reader.py#L294)
- [PG format documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L25-L31)
- [PSM format documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/psm_reader.py#L36-L42)
- [PSM registration](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/psm_reader/alphapept_reader.py#L101-L103)
- [PSM reader dispatch](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L284-L291)

## 11. cross-level feature-linkage container (MuLink): Cross-level mapping in MuData

The cited API autosummary exposes the `mulink_from_anndatas` docstring through generated documentation. The pinned entry point reconstructs cross-level links from feature metadata, aligns the sparse adjacency matrix with the MuData variable order, and adds it through the MuLink accessor. The neutral proposed label captures cross-level linkage, behavior beyond the IO row for storing measurements with sample and feature metadata in an analysis-ready container.

- [Public API autosummary](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L112-L128)
- [Function signature and linkage documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/mulink_reader.py#L96-L113)
- [MuData construction and linkage attachment](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/mulink_reader.py#L236-L253)

# Not run

- Neither tool code nor dependencies were installed or executed during this audit. Tests, examples, builds, real report imports, and runtime warnings were not exercised under the skill’s read-only procedure.
- The reviewed session does not show alphabase unit-test bodies being opened. Its directory listing cannot substantiate the report’s claim that those tests were read.
- The adversary harness version and exact deployed model identifier were not available in the session context.
