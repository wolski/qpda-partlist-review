---
title: "alphapepttools — IO: AI-assisted part review"
author: "wolski (AI-assisted, pi 1.8.0 / claude)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: alphapepttools
  part: io
  components:
    - name: alphapepttools
      repository: https://github.com/MannLabs/alphapepttools
      version: v0.5.1
      commit: a72c02b051954b2bc63b8b3abf89d58c2fad7445
    - name: alphabase
      repository: https://github.com/MannLabs/alphabase
      version: v1.8.1
      commit: 96719ee832370292b37d10b652af78deb300ffe9
  harness: pi 1.8.0
  model: claude
  skill: qpda-review
  verdicts:
    - criterion: IO-STD-INPUT
      verdict: "✗"
      reason: "The read entry points do not assert lengths/types of their arguments, and feature/sample identifier uniqueness is not affirmed with a diagnostic (non-unique indices are silently flattened or aggregated with 'first'). See 1."
    - criterion: IO-STD-OUTPUT
      verdict: "✓"
      reason: "The returned AnnData structure (X, obs, var) is documented in the docstrings and tested for dimensions, names and values; no local-file writing occurs so G4.0 is not applicable. See 2."
    - criterion: IO-PRV-SOURCE
      verdict: "not claimed"
      reason: "The imported AnnData does not record the source software, its version or the input file paths. See 3."
  features:
    - label: reads DIA-NN output
      status: "found"
      implementation: "alphapepttools.io.read_pg_table(path, search_engine='diann') and alphapepttools.io.read_psm_table(file_paths, search_engine='diann')"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L107-L113 ; https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/diann_pg_reader.py#L6-L12 ; https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/psm_reader/dia_psm_reader.py#L40-L143"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/psm_reader.py#L36-L44 ; https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L25-L31"
    - label: reads MaxQuant output
      status: "found"
      implementation: "alphapepttools.io.read_pg_table(path, search_engine='maxquant') and alphapepttools.io.read_psm_table(file_paths, search_engine='maxquant')"
      evidence: "https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/maxquant_pg_reader.py#L11-L130 ; https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/psm_reader/maxquant_reader.py#L195-L263"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/psm_reader.py#L36-L44 ; https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L25-L31"
    - label: reads FragPipe output
      status: "found"
      implementation: "alphapepttools.io.read_pg_table(path, search_engine='fragpipe') and alphapepttools.io.read_psm_table(file_paths, search_engine='msfragger_psm_tsv')"
      evidence: "https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/fragpipe_pg_reader.py#L8-L47 ; https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/psm_reader/msfragger_reader.py#L577-L581 ; https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/constants/const_files/pg_reader.yaml#L92-L107"
      documentation: "https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/fragpipe_pg_reader.py#L8-L27 ; https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/constants/const_files/pg_reader.yaml#L92-L107"
    - label: reads Spectronaut output
      status: "found"
      implementation: "alphapepttools.io.read_pg_table(path, search_engine='spectronaut') and alphapepttools.io.read_psm_table(file_paths, search_engine='spectronaut')"
      evidence: "https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/spectronaut_reader.py#L12-L108 ; https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/psm_reader/dia_psm_reader.py#L13-L143"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/psm_reader.py#L36-L44 ; https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L25-L31"
    - label: reads AlphaDIA output
      status: "found"
      implementation: "alphapepttools.io.read_pg_table(path, search_engine='alphadia') and alphapepttools.io.read_psm_table(file_paths, search_engine='alphadia')"
      evidence: "https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/alphadia_pg_reader.py#L6-L12 ; https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/psm_reader/alphadia_reader.py#L10-L34"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/psm_reader.py#L36-L44 ; https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L25-L31"
    - label: reads a generic long or wide table
      status: "found"
      implementation: "alphapepttools.io.AnnDataFactory(psm_df=<DataFrame>).create_anndata(...) for a user-supplied long table (sample_id, feature_id, intensity)"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L17-L57 ; https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L105-L207"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L21-L56 ; https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L132-L169"
    - label: writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)
      status: "found"
      implementation: "alphapepttools.io.read_psm_table(...) and alphapepttools.io.read_pg_table(...) return an ad.AnnData container holding measurements (X), sample metadata (obs) and feature metadata (var)"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L128-L129 ; https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L198-L207"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/psm_reader.py#L76-L86 ; https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L56-L66"
  new_features:
    - label: reads AlphaPept output
      implementation: "alphapepttools.io.read_pg_table(path, search_engine='alphapept') and alphapepttools.io.read_psm_table(file_paths, search_engine='alphapept')"
      evidence: "https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/alphapept_pg_reader.py#L7-L300 ; https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/psm_reader/alphapept_reader.py#L76-L84"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/psm_reader.py#L36-L44 ; https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L25-L31"
    - label: reads MZTab output
      implementation: "alphapepttools.io.read_pg_table(path, search_engine='mztab')"
      evidence: "https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/mztab_pg_reader.py#L116 ; https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/constants/const_files/pg_reader.yaml#L110-L120"
      documentation: "https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/constants/const_files/pg_reader.yaml#L110-L120"
    - label: reads DirectLFQ output
      implementation: "alphapepttools.io.read_pg_table(path, search_engine='directlfq')"
      evidence: "https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/directlfq_pg_reader.py#L12 ; https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/constants/const_files/pg_reader.yaml#L123-L127"
      documentation: "https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/constants/const_files/pg_reader.yaml#L123-L127"
  defects:
    - summary: "The read_pg_table and read_psm_table docstrings list a 'Supported formats' set that is narrower than what the underlying alphabase reader providers actually register (FragPipe, MZTab, DirectLFQ, pFind, Sage, OpenSWATH, AlphaPept are omitted)."
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/psm_reader.py#L36-L44 ; https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L25-L31"
  not_run:
    - "No code of the tool was executed. All conclusions are from reading source, configuration and test files only."
---
