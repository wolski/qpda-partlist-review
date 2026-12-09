---
title: "alphapepttools — IO: AI-assisted part review"
author: "Codex (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: alphapepttools
  part: io
  components:
    - name: "alphapepttools"
      repository: "https://github.com/MannLabs/alphapepttools"
      version: "v0.5.1"
      commit: "a72c02b051954b2bc63b8b3abf89d58c2fad7445"
    - name: "alphabase"
      repository: "https://github.com/MannLabs/alphabase"
      version: "v1.8.1"
      commit: "96719ee832370292b37d10b652af78deb300ffe9"
  harness: "Codex version unavailable"
  model: "GPT-6"
  skill: qpda-review
  verdicts:
    - criterion: "IO-STD-INPUT"
      verdict: "✗"
      reason: "Reader selection and some column settings have diagnostics, but input size and types lack consistent checks and duplicate identifiers can be handled silently. See 1."
    - criterion: "IO-STD-OUTPUT"
      verdict: "✗"
      reason: "AnnData and MuData layouts have documented and tested examples, but the peptide TSV path lacks a full schema and located output tests. See 2."
    - criterion: "IO-PRV-SOURCE"
      verdict: "✗"
      reason: "The import arguments select a reader and input files, but the returned AnnData does not record the source software, version and input file list. See 3."
  features:
    - label: "reads DIA-NN output"
      status: "found"
      implementation: "io.read_pg_table(search_engine=\"diann\"), io.read_psm_table(search_engine=\"diann\")"
      evidence: "https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/diann_pg_reader.py#L6-L12"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L25-L33"
    - label: "reads MaxQuant output"
      status: "found"
      implementation: "io.read_pg_table(search_engine=\"maxquant\"), io.read_psm_table(search_engine=\"maxquant\")"
      evidence: "https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/maxquant_pg_reader.py#L107-L130"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L75-L80"
    - label: "reads FragPipe output"
      status: "found"
      implementation: "io.read_pg_table(search_engine=\"fragpipe\"), FragPipePGReader.import_file"
      evidence: "https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/fragpipe_pg_reader.py#L29-L47"
      documentation: "https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/fragpipe_pg_reader.py#L8-L20"
    - label: "reads Spectronaut output"
      status: "found"
      implementation: "io.read_pg_table(search_engine=\"spectronaut\"), io.read_psm_table(search_engine=\"spectronaut_report\")"
      evidence: "https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/spectronaut_reader.py#L90-L108"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L82-L90"
    - label: "reads AlphaDIA output"
      status: "found"
      implementation: "io.read_pg_table(search_engine=\"alphadia\"), io.read_psm_table(search_engine=\"alphadia\")"
      evidence: "https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/alphadia_pg_reader.py#L6-L12"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/psm_reader.py#L93-L99"
    - label: "reads a generic long or wide table"
      status: "found"
      implementation: "io.AnnDataFactory(psm_df=...).create_anndata(...) for a long DataFrame with user-selected columns"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L171-L207"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L17-L30"
    - label: "writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)"
      status: "found"
      implementation: "io.read_psm_table, io.read_pg_table, io.AnnDataFactory.create_anndata, io.mulink_from_anndatas (in-memory AnnData or MuData)"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L188-L207"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L117-L137"
  new_features:
    - label: "reads AlphaPept output"
      implementation: "io.read_pg_table(search_engine=\"alphapept\"), io.read_psm_table(search_engine=\"alphapept\")"
      evidence: "https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/alphapept_pg_reader.py#L135-L172"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L25-L33"
    - label: "reads directLFQ output"
      implementation: "io.read_pg_table(search_engine=\"directlfq\"), DirectLFQReader.import_file"
      evidence: "https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/directlfq_pg_reader.py#L6-L12"
      documentation: "https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/directlfq_pg_reader.py#L6-L9"
    - label: "reads mzTab protein abundances"
      implementation: "io.read_pg_table(search_engine=\"mztab\"), MZTabPGReader.import_file"
      evidence: "https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/mztab_pg_reader.py#L84-L116"
      documentation: "https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/mztab_pg_reader.py#L11-L18"
    - label: "links quantification containers across feature levels"
      implementation: "io.mulink_from_anndatas"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/mulink_reader.py#L225-L253"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/mulink_reader.py#L96-L133"
    - label: "writes standardized wide peptide or ion quantification tables"
      implementation: "AlphaBase quant_reader_manager.import_data and reformat_and_save_input_file"
      evidence: "https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/quantification/quant_reader/quant_reader_manager.py#L48-L72"
      documentation: "https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/quantification/quant_reader/quant_reader_manager.py#L9-L22"
  defects:
    - summary: "Both AnnData readers document a sample_id column in obs, while the implementation stores sample IDs in the obs index."
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L115-L129"
    - summary: "The mzTab reader docstring names razor as the default measurement, while its constructor defaults to assay."
      evidence: "https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/mztab_pg_reader.py#L20-L54"
    - summary: "The MuData builder documents a subset of feature levels but indexes a missing pairwise mapping for a single level."
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/mulink_reader.py#L198-L227"
  not_run:
    - "Installation, tests, examples, and runtime imports or writes were not run under the read-only review protocol. Fixture comparisons and dependency behavior were assessed from source only."
    - "The Codex build version and exact model variant were not exposed in this session."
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

# Skill

qpda-review, from local plugin.

# Method

- Components cloned: alphapepttools at `a72c02b051954b2bc63b8b3abf89d58c2fad7445`, alphabase at `96719ee832370292b37d10b652af78deb300ffe9`.
- Commands run, verbatim, with their exit status
  - ``cat .agents/skills/qpda-review/SKILL.md; ls -a`` (exit 0)
  - ``git clone --depth 1 --branch v0.5.1 https://github.com/MannLabs/alphapepttools src/alphapepttools`` (exit 0)
  - ``git clone --depth 1 --branch v1.8.1 https://github.com/MannLabs/alphabase src/alphabase`` (exit 0)
  - ``cat .agents/skills/qpda-review/references/report-template.md`` (exit 0)
  - ``rg -n -A 65 '^## .*([Ii]nput|[Ii]mport)|`io`' .agents/skills/qpda-review/references/partlist.md`` (exit 0)
  - ``git -C src/alphapepttools rev-parse HEAD`` (exit 0)
  - ``git -C src/alphabase rev-parse HEAD`` (exit 0)
  - ``head -15 .agents/skills/qpda-review/references/partlist.md`` (exit 0)
  - ``rg -n -A 4 'G2\.0|G2\.1\b|G2\.9|G4\.0' .agents/skills/qpda-review/references/standards/general.md`` (exit 0)
  - ``rg -n -A 4 'EA2\.1|EA4\.0|EA6\.0' .agents/skills/qpda-review/references/standards/eda.md`` (exit 0)
  - ``rg --files src/alphapepttools`` (exit 0)
  - ``rg --files src/alphabase -g '*reader*' -g '*quant*' -g '*psm*' -g '*io*'`` (exit 0)
  - ``head -20 harness.log`` (exit 0)
  - ``nl -ba src/alphapepttools/docs/api.md`` (exit 0)
  - ``rg -n -i 'diann|dia-nn|fragpipe|maxquant|spectronaut|alphadia|anndata' src/alphapepttools/README.md src/alphabase/README.md`` (exit 0)
  - ``rg -n -e . src/alphapepttools/src/alphapepttools/io/__init__.py src/alphapepttools/src/alphapepttools/io/pg_reader.py`` (exit 0)
  - ``rg -n 'def |return |raise |uns|astype|duplicat|import_file' src/alphapepttools/src/alphapepttools/io`` (exit 0)
  - ``rg -n 'def |assert |assert_' src/alphapepttools/tests/io src/alphapepttools/tests/integration/test_pg_reader.py src/alphabase/tests/integration/test_pg_readers.py`` (exit 0)
  - ``rg -n 'def |return |class |register|raise ' src/alphabase/alphabase/pg_reader src/alphabase/alphabase/quantification/quant_reader`` (exit 0)
  - ``nl -ba src/alphabase/docs/modules_pg_reader.rst`` (exit 0)
  - ``nl -ba src/alphapepttools/src/alphapepttools/io/anndata_factory.py`` (exit 0)
  - ``nl -ba src/alphapepttools/src/alphapepttools/io/psm_reader.py`` (exit 0)
  - ``rg -n -m 9 'write_h5ad|write_zarr|\.write\(|AnnDataFactory\(|mulink_from_anndatas' src/alphapepttools/docs/notebooks/tutorials src/alphapepttools/src`` (exit 0)
  - ``rg -n -e . src/alphabase/alphabase/pg_reader/__init__.py src/alphabase/alphabase/pg_reader/fragpipe_pg_reader.py src/alphabase/alphabase/pg_reader/directlfq_pg_reader.py src/alphabase/alphabase/pg_reader/diann_pg_reader.py src/alphabase/alphabase/pg_reader/alphadia_pg_reader.py`` (exit 0)
  - ``rg -n 'reformat|import_data|directlfq|generic' src/alphabase/docs -g '*.rst'`` (exit 1)
  - ``rg -n 'assert|def test' src/alphapepttools/tests/integration/test_pg_reader.py src/alphapepttools/tests/integration/test_anndata.py src/alphabase/tests/integration/test_pg_readers.py`` (exit 0)
  - ``nl -ba src/alphabase/alphabase/quantification/quant_reader/quant_reader_manager.py`` (exit 0)
  - ``rg -n -e 'import_data|quant_reader|write_csv|to_csv|write_h5ad' src/alphapepttools/src src/alphabase/tests`` (exit 0)
  - ``rg -n -e . src/alphabase/alphabase/pg_reader/pg_reader.py`` (exit 0)
  - ``rg -n -e 'class |register|def load|isinstance|concat|astype|drop_duplicate|logger|return self' src/alphabase/alphabase/psm_reader/psm_reader.py src/alphabase/alphabase/psm_reader/__init__.py src/alphabase/alphabase/psm_reader/dia_psm_reader.py`` (exit 0)
  - ``rg -n -e . src/alphapepttools/tests/io/test_pg_reader.py`` (exit 0)
  - ``rg -n 'def |assert' src/alphapepttools/tests/io/test_anndata_factory.py src/alphapepttools/tests/io/test_mulink_reader.py`` (exit 0)
  - ``rg -n -e . src/alphapepttools/src/alphapepttools/io/mulink_reader.py`` (exit 0)
  - ``rg -n 'class |register|_reader_type|def _' src/alphabase/alphabase/pg_reader/maxquant_pg_reader.py src/alphabase/alphabase/pg_reader/spectronaut_reader.py src/alphabase/alphabase/pg_reader/alphapept_pg_reader.py src/alphabase/alphabase/pg_reader/mztab_pg_reader.py`` (exit 0)
  - ``rg -n 'fragpipe|directlfq|mztab|wide|long' src/alphabase/alphabase/constants/const_files/pg_reader.yaml src/alphabase/alphabase/constants/const_files/quant_reader_config.yaml`` (exit 0)
  - ``rg -n 'assert|def test' src/alphapepttools/tests/io/test_anndata_factory.py src/alphapepttools/tests/io/test_mulink_reader.py`` (exit 0)
  - ``sed -n '209,274{=;p;}' src/alphabase/alphabase/psm_reader/psm_reader.py`` (exit 0)
  - ``sed -n '90,137{=;p;}' src/alphabase/alphabase/constants/const_files/pg_reader.yaml`` (exit 0)
  - ``sed -n '85,108{=;p;}' src/alphabase/alphabase/pg_reader/spectronaut_reader.py`` (exit 0)
  - ``sed -n '105,130{=;p;}' src/alphabase/alphabase/pg_reader/maxquant_pg_reader.py`` (exit 0)
  - ``sed -n '8,42{=;p;}' src/alphabase/alphabase/pg_reader/mztab_pg_reader.py`` (exit 0)
  - ``rg -n 'version|alphabase' src/alphapepttools/pyproject.toml`` (exit 0)
  - ``git -C src/alphabase rev-parse v1.8.1^{commit}`` (exit 0)
  - ``rg -n -A 12 'def test_read_pg_table__non_unique' src/alphapepttools/tests/io/test_pg_reader.py`` (exit 0)
  - ``rg -n 'assert|def test' src/alphapepttools/tests/io/test_psm_reader.py`` (exit 0)
  - ``rg -n -A 16 'def test_import_real_file\(self, example_fragpipe' src/alphabase/tests/integration/test_pg_readers.py`` (exit 0)
  - ``rg -n -A 5 'def register_readers' src/alphabase/alphabase/psm_reader/msfragger_reader.py`` (exit 0)
  - ``rg -n 'quant_reader_manager|\.aq_reformat' src/alphabase/alphabase src/alphapepttools/src`` (exit 0)
  - ``rg -n -A 8 'def reformat_and_write' src/alphabase/alphabase/quantification/quant_reader/wideformat_reader.py src/alphabase/alphabase/quantification/quant_reader/longformat_reader.py`` (exit 0)
  - ``rg -n 'version|model' .agents/skills/qpda-review/SKILL.md`` (exit 0)
  - ``nl -ba src/alphabase/alphabase/pg_reader/mztab_pg_reader.py`` (exit 0)
  - ``nl -ba src/alphabase/alphabase/quantification/quant_reader/wideformat_reader.py`` (exit 0)
  - ``rg -n -A 7 'assert len\(adata.var\)' src/alphapepttools/tests/io/test_pg_reader.py`` (exit 0)
  - ``rg -n 'def |return |startswith\(' src/alphabase/alphabase/quantification/quant_reader/config_dict_loader.py`` (exit 0)
  - ``rg -n 'reviewer|ignore previous|AI agent' src/alphapepttools src/alphabase -g '*.md' -g '*.rst'`` (exit 1)
  - ``ruby -ryaml -rdate -e 's = File.read("report.md"); h = YAML.safe_load(s.split(/^---\s*$\n/, 3)[1], permitted_classes: [Date]); q = h.fetch("qpda"); p = File.read(".agents/skills/qpda-review/references/partlist.md").split(/^## IO\n/, 2)[1].split(/^## Filtering\n/)[0]; abort "features" unless q["features"].map { |r| r["label"] } == p.scan(/^- ((?:reads|writes) .*)$/).flatten; abort "verdicts" unless q["verdicts"].map { |r| r["criterion"] } == p.scan(/^- (IO-[A-Z-]+) /).flatten; q["verdicts"].each_with_index { |r,i| abort "details" unless ["✓","✗","not claimed"].include?(r["verdict"]) && s.include?("## #{i+1}. #{r["criterion"]}:") }; abort "duplicates" unless (q["new_features"].map { |r| r["label"] } & q["features"].map { |r| r["label"] }).empty?; q["features"].each { |r| abort "fields" unless %w[implementation evidence documentation].all? { |k| r.key?(k) } }; s.scan(%r{https://github\.com/MannLabs/([^/]+)/blob/([0-9a-f]+)/([^#\s]+)#L(\d+)-L(\d+)}).each { |n,c,f,i,j| abort "link" unless q["components"].any? { |r| r["name"]==n && r["commit"]==c } && i.to_i <= j.to_i && File.readlines("src/#{n}/#{f}").size >= j.to_i }; puts "YAML, feature order, verdicts and link paths verified"'`` (exit 0)
  - ``git -C src/alphapepttools diff --exit-code`` (exit 0)
  - ``git -C src/alphabase diff --exit-code`` (exit 0)
  - ``rg -n -A 23 '^class SpectronautReportReader' src/alphabase/alphabase/psm_reader/dia_psm_reader.py`` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

alphapepttools delegates search-engine imports to AlphaBase and returns sample-by-feature AnnData objects. It also converts user-supplied long DataFrames and assembles linked MuData objects. The IO review found gaps in input checks, output coverage, and recorded import provenance.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| IO-STD-INPUT | ✗ | Reader selection and some column settings have diagnostics, but input size and types lack consistent checks and duplicate identifiers can be handled silently. See 1. |
| IO-STD-OUTPUT | ✗ | AnnData and MuData layouts have documented and tested examples, but the peptide TSV path lacks a full schema and located output tests. See 2. |
| IO-PRV-SOURCE | ✗ | The import arguments select a reader and input files, but the returned AnnData does not record the source software, version and input file list. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| reads DIA-NN output | found | [io.read_pg_table(search_engine="diann"), io.read_psm_table(search_engine="diann")](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/diann_pg_reader.py#L6-L12), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L25-L33) |
| reads MaxQuant output | found | [io.read_pg_table(search_engine="maxquant"), io.read_psm_table(search_engine="maxquant")](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/maxquant_pg_reader.py#L107-L130), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L75-L80) |
| reads FragPipe output | found | [io.read_pg_table(search_engine="fragpipe"), FragPipePGReader.import_file](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/fragpipe_pg_reader.py#L29-L47), [documentation](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/fragpipe_pg_reader.py#L8-L20) |
| reads Spectronaut output | found | [io.read_pg_table(search_engine="spectronaut"), io.read_psm_table(search_engine="spectronaut_report")](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/spectronaut_reader.py#L90-L108), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L82-L90) |
| reads AlphaDIA output | found | [io.read_pg_table(search_engine="alphadia"), io.read_psm_table(search_engine="alphadia")](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/alphadia_pg_reader.py#L6-L12), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/psm_reader.py#L93-L99) |
| reads a generic long or wide table | found | [io.AnnDataFactory(psm_df=...).create_anndata(...) for a long DataFrame with user-selected columns](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L171-L207), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L17-L30) |
| writes an analysis-ready container (e.g. SummarizedExperiment, AnnData) | found | [io.read_psm_table, io.read_pg_table, io.AnnDataFactory.create_anndata, io.mulink_from_anndatas (in-memory AnnData or MuData)](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L188-L207), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L117-L137) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| reads AlphaPept output | [io.read_pg_table(search_engine="alphapept"), io.read_psm_table(search_engine="alphapept")](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/alphapept_pg_reader.py#L135-L172) |
| reads directLFQ output | [io.read_pg_table(search_engine="directlfq"), DirectLFQReader.import_file](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/directlfq_pg_reader.py#L6-L12) |
| reads mzTab protein abundances | [io.read_pg_table(search_engine="mztab"), MZTabPGReader.import_file](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/mztab_pg_reader.py#L84-L116) |
| links quantification containers across feature levels | [io.mulink_from_anndatas](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/mulink_reader.py#L225-L253) |
| writes standardized wide peptide or ion quantification tables | [AlphaBase quant_reader_manager.import_data and reformat_and_save_input_file](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/quantification/quant_reader/quant_reader_manager.py#L48-L72) |

# Details

## 1. IO-STD-INPUT: Input validation and identifier checks

The protein-group provider lists available readers for an unknown key, and the base reader warns when the measurement pattern selects no columns. The PSM loader branches on list input and concatenates the files without checking for an empty list or validating each element’s type at that boundary. The AnnData factory accepts a DataFrame by contract and diagnoses unresolved column settings, then delegates table and column handling to the pivot. These are specific checks, with gaps in length and type assertions under G2.0 and G2.1.

Protein-group import checks whether the first feature index level is unique and falls back to an integer index. It uses the measurement column names directly as sample IDs without explicitly checking their uniqueness. In long form, repeated sample or feature labels across rows are expected. Repeated sample–feature pairs are reduced to the first nonmissing intensity, and repeated metadata keys retain the first row. The PSM docs describe the metadata loss, but the factory emits no diagnostic when it occurs. The Spectronaut reader also replaces filtered-value markers with missing values and casts intensities to float without a diagnostic. These paths leave gaps under EA2.1 and G2.9.

- [Protein-group provider diagnostics](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/pg_reader.py#L284-L301)
- [Measurement pattern diagnostic](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/pg_reader.py#L211-L219)
- [Single- and multiple-file PSM dispatch](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/psm_reader/psm_reader.py#L209-L219)
- [Protein-group feature and sample indices](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L115-L129)
- [Column settings and first-value pivot](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L171-L207)
- [Metadata aggregation warning in the documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/psm_reader.py#L29-L34)
- [Metadata deduplication](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L86-L103)
- [Spectronaut intensity conversion](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/spectronaut_reader.py#L90-L105)

## 2. IO-STD-OUTPUT: Output contracts and tests

The AnnData readers document the return class, matrix orientation, and the roles of X, obs and var. The factory tests compare the three data tables against expected outputs and assert dimensions and axes in a missing-value case. The protein-group integration tests compare imported matrices and feature metadata to references, and AlphaBase checks standardized DataFrames for several engines, including FragPipe. The MuData tests assert the return class, modality names, per-modality data and adjacency dimensions. These tests give substantial coverage for in-memory outputs under EA6.0.

AlphaBase’s peptide or ion reformatter documents a wide DataFrame, constructs its own `.aq_reformat.tsv` suffix and dispatches to a format-specific writer, satisfying the filename requirement in G4.0 for that path. The documented contract leaves the written column schema and types unspecified, and no test asserting that TSV’s schema or round-trip result was located. The numeric input-to-output contract in EA4.0 also has a gap in the mzTab path, which splits abundances into text fields and builds a DataFrame without numeric conversion before the shared reader selects the measurement columns.

- [Protein-group AnnData return contract](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L56-L66)
- [PSM output contract](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/psm_reader.py#L76-L86)
- [Factory output assertions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/io/test_anndata_factory.py#L157-L185)
- [Protein-group reference comparisons](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/integration/test_pg_reader.py#L40-L62)
- [FragPipe reference comparison](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/tests/integration/test_pg_readers.py#L206-L214)
- [MuData output assertions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/io/test_mulink_reader.py#L90-L117)
- [Peptide table documentation and suffix construction](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/quantification/quant_reader/quant_reader_manager.py#L9-L38)
- [Suffix and writer dispatch](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/quantification/quant_reader/quant_reader_manager.py#L48-L72)
- [Wide-table TSV writer](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/quantification/quant_reader/wideformat_reader.py#L13-L27)
- [mzTab parsing and DataFrame construction](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/mztab_pg_reader.py#L84-L113)

## 3. IO-PRV-SOURCE: Source software, version and input files

Protein-group import uses `search_engine` and `path` for dispatch and loading, then returns only the matrix and axes. For PSM import, the factory keeps the processed DataFrame and constructs AnnData from the pivot and requested metadata columns. Sample or run identifiers identify observations. The returned objects have no dedicated record of which quantification software and version produced the input or which report paths were imported. The mzTab reader extracts protein rows and headers, leaving its file-level metadata outside the returned table.

- [Protein-group dispatch, load and return](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L107-L129)
- [PSM reader selection and consumption of file paths](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L277-L291)
- [Factory state](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L48-L57)
- [AnnData construction and metadata attachment](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L188-L207)
- [mzTab protein-section extraction](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/mztab_pg_reader.py#L84-L113)

# Defects noticed

- Both AnnData readers document a sample_id column in obs, while the implementation stores sample IDs in the obs index. [Protein-group return docs](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L56-L66), [protein-group construction](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L115-L129), [PSM return docs](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/psm_reader.py#L76-L86), [PSM construction](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L188-L207).
- The mzTab reader docstring names razor as the default measurement, while its constructor defaults to assay. [mzTab reader](https://github.com/MannLabs/alphabase/blob/96719ee832370292b37d10b652af78deb300ffe9/alphabase/pg_reader/mztab_pg_reader.py#L20-L54).
- The MuData builder documents a subset of feature levels but indexes a missing pairwise mapping for a single level. [Input contract](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/mulink_reader.py#L115-L123), [pairwise mapping construction](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/mulink_reader.py#L198-L227).

# Not run

- Installation, tests, examples, and runtime imports or writes were not run under the read-only review protocol. Fixture comparisons and dependency behavior were assessed from source only.
- The Codex build version and exact model variant were not exposed in this session.
