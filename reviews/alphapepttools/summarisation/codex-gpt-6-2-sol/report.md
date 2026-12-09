---
title: "alphapepttools — Summarisation: AI-assisted part review"
author: "Codex (AI-assisted, codex-cli 0.174.0 / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: alphapepttools
  part: summarisation
  components:
    - name: alphapepttools
      repository: https://github.com/MannLabs/alphapepttools
      version: v0.5.1
      commit: a72c02b051954b2bc63b8b3abf89d58c2fad7445
  harness: codex-cli 0.174.0
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: SUM-STD-DOC
      verdict: "not claimed"
      reason: "The package documents importing protein intensities but claims no precursor-to-protein summarisation method. See 1."
    - criterion: SUM-UNB-LABELS
      verdict: "not claimed"
      reason: "The AlphaQuant differential-expression wrapper forwards group labels and its backend summarisation is outside the pinned component. See 2."
    - criterion: SUM-PRV-LINK
      verdict: "not claimed"
      reason: "The package exposes cross-level feature links but claims no per-value summarisation provenance. See 3."
    - criterion: SUM-STD-TEST
      verdict: "not claimed"
      reason: "The AlphaQuant tests cover the wrapper contract and there is no claimed summarisation method to assess. See 4."
  features:
    - label: "sum or top-N"
      status: "not found"
    - label: "median polish or Tukey's median polish"
      status: "not found"
    - label: "MaxLFQ"
      status: "not found"
    - label: "robust linear model per protein"
      status: "not found"
    - label: "peptide-level model without summarisation"
      status: "not found"
  new_features: []
  defects: []
  not_run:
    - "Runtime behavior, including tests, examples and builds, was not checked because the skill requires a source-only review."
    - "AlphaQuant backend algorithms, assumptions, label use during quantification and backend tests were not checked because AlphaQuant was an optional dependency outside the supplied pinned component."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: alphapepttools
> Part: summarisation
> Components, each to be cloned at the given version:
> - alphapepttools: https://github.com/MannLabs/alphapepttools at v0.5.1
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin.

# Method

- Components cloned: alphapepttools at a72c02b051954b2bc63b8b3abf89d58c2fad7445
- Commands run, verbatim, with their exit status
  - `/bin/zsh -lc 'cat .agents/skills/qpda-review/SKILL.md; ls -a'` (exit 0)
  - `/bin/zsh -lc 'cat .agents/skills/qpda-review/references/report-template.md'` (exit 0)
  - `/bin/zsh -lc "rg -n 'summarisation|Summarisation' .agents/skills/qpda-review/references/partlist.md"` (exit 0)
  - `/bin/zsh -lc 'git clone --depth 1 --branch v0.5.1 https://github.com/MannLabs/alphapepttools src/alphapepttools'` (exit 0)
  - `/bin/zsh -lc "sed -n '135,165p' .agents/skills/qpda-review/references/partlist.md"` (exit 0)
  - `/bin/zsh -lc 'rg --files src/alphapepttools'` (exit 0)
  - `/bin/zsh -lc 'git -C src/alphapepttools rev-parse HEAD'` (exit 0)
  - `/bin/zsh -lc "rg -in 'summari[sz]|maxlfq|top.?n|iq.?lfq|median polish' src/alphapepttools -g '"'!*.ipynb'"'"` (exit 0)
  - `/bin/zsh -lc 'codex --version'` (exit 0)
  - `/bin/zsh -lc 'nl -ba src/alphapepttools/docs/api.md'` (exit 0)
  - `/bin/zsh -lc "rg -in 'quantif|roll.?up|aggregate|groupby|pivot' src/alphapepttools/src/alphapepttools/io src/alphapepttools/src/alphapepttools/tl/diff_exp"` (exit 0)
  - `/bin/zsh -lc 'nl -ba src/alphapepttools/tests/integration/test_alphaquant_pipeline.py'` (exit 0)
  - `/bin/zsh -lc 'nl -ba src/alphapepttools/README.md'` (exit 0)
  - `/bin/zsh -lc "rg -in -m 8 'maxlfq|median polish|summari[sz]ation|roll.?up|top.?[0-9]|quantification|robust linear' src/alphapepttools/docs -g '*.ipynb' -o"` (exit 0)
  - `/bin/zsh -lc "rg -n 'G1\\.0|G1\\.3|G5\\.4|G5\\.8a|G5\\.8c' .agents/skills/qpda-review/references/standards/general.md"` (exit 0)
  - `/bin/zsh -lc 'nl -ba harness.log'` (exit 0)
  - `/bin/zsh -lc 'nl -ba src/alphapepttools/src/alphapepttools/io/anndata_factory.py'` (exit 0)
  - `/bin/zsh -lc 'nl -ba src/alphapepttools/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py'` (exit 0)
  - `/bin/zsh -lc "sed -n '60,66p;110,117p;484,503p;522,536p' .agents/skills/qpda-review/references/standards/general.md"` (exit 0)
  - `/bin/zsh -lc "rg -in 'summari[sz]ation|maxlfq|roll.?up|median polish|robust linear' src/alphapepttools -g '*.ipynb'"` (exit 0)
  - `/bin/zsh -lc 'nl -ba src/alphapepttools/src/alphapepttools/io/pg_reader.py'` (exit 0)
  - `/bin/zsh -lc "sed -n '1,145p;160,215p' src/alphapepttools/src/alphapepttools/io/anndata_factory.py"` (exit 0)
  - `/bin/zsh -lc "rg -n '"'^(def test|class Test)|assert'"' src/alphapepttools/tests/io/test_anndata_factory.py"` (exit 0)
  - `/bin/zsh -lc "rg -n 'summar|MSstats|read_pg_table|read_psm_table|groupby|agg\\(' src/alphapepttools/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb"` (exit 0)
  - `/bin/zsh -lc "rg -n 'groupby\\(|\\.agg\\(|pivot_table\\(|\\.sum\\(|alphaquant' src/alphapepttools/src -g '*.py'"` (exit 0)
  - `/bin/zsh -lc 'nl -ba src/alphapepttools/src/alphapepttools/io/reader_columns.py'` (exit 0)
  - `/bin/zsh -lc 'nl -ba src/alphapepttools/docs/index.md'` (exit 0)
  - `/bin/zsh -lc 'nl -ba src/alphapepttools/src/alphapepttools/io/psm_reader.py'` (exit 0)
  - `/bin/zsh -lc "rg -n 'alphaquant|Quantification|quantification' src/alphapepttools/docs/references.bib src/alphapepttools/pyproject.toml"` (exit 0)
  - `/bin/zsh -lc "rg -n '"'^.{0,350}$'"' src/alphapepttools/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb -m 40"` (exit 0)
  - `/bin/zsh -lc "rg -n 'link|adata\\.X|create_anndata' src/alphapepttools/src/alphapepttools/io/mulink_reader.py"` (exit 0)
  - `/bin/zsh -lc "rg -n 'diff_exp_alphaquant|read_pg_table|summari[sz]ation' src/alphapepttools/docs/notebooks/tutorials/tutorial_00_data_sources.ipynb src/alphapepttools/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb -m 20"` (exit 0)
  - `/bin/zsh -lc "rg -n '"'^-.*(Summarisation|summarisation)|''^#'"' .agents/skills/qpda-review/SKILL.md"` (exit 0)
  - `/bin/zsh -lc "rg -n 'alphaquant|"'^def diff_exp_|fit'"\\(' src/alphapepttools/tests/tl/test_diff_exp.py src/alphapepttools/src/alphapepttools/tl/diff_exp/ebayes.py src/alphapepttools/src/alphapepttools/tl/diff_exp/ttest.py"` (exit 0)
  - `/bin/zsh -lc "rg -n '\"type\":\"item.started\".*\"type\":\"command_execution\"' harness.log"` (exit 0)
  - `/bin/zsh -lc "rg -n '"'^.{0,350}$'"' src/alphapepttools/src/alphapepttools/io/anndata_factory.py -m 215"` (exit 0)
  - `/bin/zsh -lc "rg -n '"'^.{0,350}$'"' src/alphapepttools/tests/tl/test_diff_exp.py -A 28 -B 3 -m 1 -e 'patch\\(\"alphapepttools.tl.diff_exp.alphaquant_wrapper.aq_pipeline'"` (exit 2)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

alphapepttools v0.5.1 imports protein intensities from quantification reports and delegates an optional differential-expression workflow to AlphaQuant. The pinned component claims no precursor-to-protein or peptide-to-protein summarisation method, so all four criteria are rated “not claimed” and all five feature rows are marked “not found”.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| SUM-STD-DOC | not claimed | The package documents importing protein intensities but claims no precursor-to-protein summarisation method. See 1. |
| SUM-UNB-LABELS | not claimed | The AlphaQuant differential-expression wrapper forwards group labels and its backend summarisation is outside the pinned component. See 2. |
| SUM-PRV-LINK | not claimed | The package exposes cross-level feature links but claims no per-value summarisation provenance. See 3. |
| SUM-STD-TEST | not claimed | The AlphaQuant tests cover the wrapper contract and there is no claimed summarisation method to assess. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| sum or top-N | not found | |
| median polish or Tukey's median polish | not found | |
| MaxLFQ | not found | |
| robust linear model per protein | not found | |
| peptide-level model without summarisation | not found | |

New features (no row yet):

none

# Details

## 1. SUM-STD-DOC: Method documentation

The TMT tutorial describes protein summarisation as a step often done by the search engine. The PSM reader documents selecting a column of already quantified intensities. The factory uses the selected feature-level column and takes the first available value per sample and feature during reshaping. The protein-group reader likewise imports an existing matrix, including optional upstream LFQ values. These entry points give no in-scope method to assess against G1.0 and G1.3.

- [TMT tutorial workflow](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb#L17-L27)
- [PSM intensity column](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/psm_reader.py#L46-L65)
- [Default intensity columns](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/reader_columns.py#L19-L33)
- [Intensity pivot](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L171-L203)
- [Importing precomputed LFQ values](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L51-L66)

## 2. SUM-UNB-LABELS: Group labels

The wrapper accepts a condition column and a pair of group names. It filters sample metadata to those groups and passes the labelled sample map and contrast to AlphaQuant. This establishes where labels enter the external pipeline. The wrapper exposes differential-expression results, and the pinned source does not establish how the backend uses labels during quantification.

- [Wrapper signature and purpose](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L152-L178)
- [Group selection and pipeline call](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L267-L308)
- [Differential-expression output](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L310-L326)

## 3. SUM-PRV-LINK: Contributors to protein values

MuLink builds a feature adjacency matrix from metadata on existing AnnData objects. Those links describe feature relationships. The AlphaQuant wrapper keeps a peptide sequence on peptide rows and peptide lists on proteoform rows. Its protein rows carry differential-expression fields and a quality score, with level-specific fields padded when stacking. None of these outputs establishes a mapping from a protein abundance in a sample to the measurements used to calculate it.

- [Cross-level feature links](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/mulink_reader.py#L96-L126)
- [Fields retained at each analysis level](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L72-L98)
- [Stacking and padding of result columns](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L122-L149)

## 4. SUM-STD-TEST: Correctness and edge-case tests

The integration fixture explicitly assigns quantification to AlphaQuant. The test checks output columns, row counts and identifiers. The unit test mocks the pipeline and supplies prebuilt result tables. These assertions cover the interface and formatting, leaving no claimed in-scope summarisation method to evaluate for reference results, single-peptide and all-missing cases under G5.4, G5.8a and G5.8c.

- [Integration fixture scope](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/integration/test_alphaquant_pipeline.py#L20-L35)
- [Integration assertions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/integration/test_alphaquant_pipeline.py#L77-L100)
- [Mocked pipeline and result assertions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L364-L389)

# Defects noticed

- none

# Not run

- Runtime behavior, including tests, examples and builds, was not checked because the skill requires a source-only review.
- AlphaQuant backend algorithms, assumptions, label use during quantification and backend tests were not checked because AlphaQuant was an optional dependency outside the supplied pinned component.
