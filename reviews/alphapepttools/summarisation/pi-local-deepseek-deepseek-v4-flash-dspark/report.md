---
title: "alphapepttools — Summarisation: AI-assisted part review"
author: "wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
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
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: SUM-STD-DOC
      verdict: "not claimed"
      reason: "The tool documents no summarisation method; protein aggregation is documented as done by the search engines. See 1."
    - criterion: SUM-UNB-LABELS
      verdict: "not claimed"
      reason: "The tool performs no summarisation step that could consume group labels. See 2."
    - criterion: SUM-PRV-LINK
      verdict: "not claimed"
      reason: "The tool does not produce protein values by summarising precursors or peptides, so there is no summarisation link to preserve. See 3."
    - criterion: SUM-STD-TEST
      verdict: "not claimed"
      reason: "There is no summarisation method to test; the tested 'first'-value pivot is not a summarisation method. See 4."
  features:
    - label: sum or top-N
      status: "not found"
    - label: median polish or Tukey's median polish
      status: "not found"
    - label: MaxLFQ
      status: "not found"
    - label: robust linear model per protein
      status: "not found"
    - label: peptide-level model without summarisation
      status: "found"
      implementation: "tl.diff_exp_ttest, tl.diff_exp_ebayes, tl.diff_exp_alphaquant (applied to a precursor- or peptide-level AnnData)"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L138-L180"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_02_peptidomics_pelsa.ipynb#L541-L578"
  new_features:
    - label: first-value selection from a PSM table (search-engine pre-computed feature intensity)
      implementation: "AnnDataFactory.create_anndata (via read_psm_table)"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L188-L196"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/psm_reader.py#L29-L34"
  defects:
    - summary: "The create_anndata docstring example requests level='precursors' but its sample data and the printed comment refer to proteins, and the default precursor columns are absent from the example DataFrame."
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L160-L166"
  not_run:
    - "Nothing of the tool was installed or executed (per skill rules); tests were read, not run."
    - "alphaquant and inmoose are optional dependencies (pyproject 'full' extra) and were not installed; the alphaquant path was assessed from the wrapper source and its tests, not executed."
    - "The external alphabase, mudata, mulink and alphaquant packages were not cloned, so the quantification logic inside alphaquant that rolls peptides up to proteins was read only through the alphapepttools wrapper and the integration test, not from its own source."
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

qpda-review, from https://github.com/wolski/qpda-partlist-review.git at 7341e1d8a615b5ce498bbdbc6b1340d7739532ad.

# Method

- Components cloned: alphapepttools at a72c02b051954b2bc63b8b3abf89d58c2fad7445 (`git clone --depth 1 --branch v0.5.1 https://github.com/MannLabs/alphapepttools src/alphapepttools`, exit 0; `git -C src/alphapepttools rev-parse HEAD` → `a72c02b051954b2bc63b8b3abf89d58c2fad7445`, exit 0).
- Commands run, verbatim (all read-only, all exit 0): `find src/alphapepttools -type f -not -path '*/.git/*' | sort`, `cat README.md`, `cat docs/api.md`, `cat docs/index.md`, `cat docs/tutorials.md`, `rg -n -i "summar|maxlfq|median|top.?n|aggregate|roll.?up|polish" ...`, `rg -n "^def |^class " src/alphapepttools/`, `rg -n "aggfunc|groupby\\(|\\.sum\\(|\\.mean\\(|\\.first\\(|nlargest|maxlfq|median_polish" src/alphapepttools/`, `rg -n -i "median.?polish|maxlfq|tukey|robust.?linear|rlm|quantile.?regression" src/alphapepttools/ tests/ docs/`, `nl -ba` on each cited file, and `python3` to read notebook JSON cells (markdown and code sources only, never executed).
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

alphapepttools does not provide a dedicated summarisation step that rolls precursor or peptide values up to proteins. It reads protein-group or precursor-level data produced by search engines (which perform the aggregation itself), and the only aggregation code of its own is a "first"-value pivot in `AnnDataFactory.create_anndata`. Differential-expression functions can model peptide- or precursor-level data directly without summarisation, and the `diff_exp_alphaquant` wrapper delegates peptide→protein quantification to the external alphaquant package. As a result, the four summarisation-method criteria are "not claimed", the four method feature rows are "not found", and "peptide-level model without summarisation" is found.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| SUM-STD-DOC | not claimed | The tool documents no summarisation method; protein aggregation is documented as done by the search engines. See 1. |
| SUM-UNB-LABELS | not claimed | The tool performs no summarisation step that could consume group labels. See 2. |
| SUM-PRV-LINK | not claimed | The tool does not produce protein values by summarising precursors or peptides, so there is no summarisation link to preserve. See 3. |
| SUM-STD-TEST | not claimed | There is no summarisation method to test; the tested "first"-value pivot is not a summarisation method. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| sum or top-N | not found | |
| median polish or Tukey's median polish | not found | |
| MaxLFQ | not found | |
| robust linear model per protein | not found | |
| peptide-level model without summarisation | found | [tl.diff_exp_ttest](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L138-L180), [tl.diff_exp_ebayes](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L638-L680), [tl.diff_exp_alphaquant](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L152-L226), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_02_peptidomics_pelsa.ipynb#L541-L578) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| first-value selection from a PSM table (search-engine pre-computed feature intensity) | [AnnDataFactory.create_anndata](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L188-L196) (via [read_psm_table](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/psm_reader.py#L29-L34)) |

# Details

## 1. SUM-STD-DOC: no summarisation method is documented

The part asks whether each summarisation method is documented with a primary reference and its assumptions. I searched the documentation (README, `docs/api.md`, `docs/index.md`, `docs/tutorials.md`, all tutorial and study notebooks, docstrings) and the source for any documented method that rolls precursor or peptide values up to proteins. There is none.

Instead, the tool's own documentation states that protein-level aggregation is performed by the search engines and that `alphapepttools` reads the result:

- [tutorial_00_data_sources.ipynb](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_00_data_sources.ipynb#L499) — "After search engines identify peptide spectrum matches, they aggregate peptide-level evidence to infer protein-level abundances."

`read_pg_table` reads these pre-aggregated protein group matrices rather than computing them:

- [pg_reader.py](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L19-L24) — "Read (features x observations) protein group matrices from proteomics search engines into the AnnData format … raw intensities are returned, which can be modified depending on the search engine."
- [pg_reader.py](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L51-L54) — the `measurement_regex` parameter selects among pre-computed measurement columns, e.g. reading the already-corrected `A_LFQ` value from an AlphaPept matrix (a MaxQuant-style LFQ column), not computing MaxLFQ.

The only aggregation code in the package's own source is the pivot in `AnnDataFactory.create_anndata`, which uses `aggfunc="first"`:

- [anndata_factory.py](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L188-L196) — `pd.pivot_table(..., aggfunc="first", dropna=False)`.
- [psm_reader.py](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/psm_reader.py#L29-L34) — the documented note that "The underlying pivoting function will aggregate metadata in a 'first' manner".

This is a degenerate "first"-value selection, not a documented statistical summarisation method with a primary reference, so no method is documented for this criterion.

## 2. SUM-UNB-LABELS: no summarisation step consumes group labels

The criterion asks whether summarisation uses group labels. Since the tool performs no summarisation step that rolls values up to proteins, there is no such step to audit for group-label use. The closest behaviour, the pivot in `create_anndata`, groups only by the sample-id and feature-id columns and applies `aggfunc="first"`; it is not group-label aware:

- [anndata_factory.py](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L188-L196) — `pd.pivot_table(self._psm_df, index=sample_id_column, columns=feature_id_column, values=intensity_column, aggfunc="first", dropna=False)`.

## 3. SUM-PRV-LINK: no summarisation output whose link must be preserved

The criterion asks whether each protein value keeps the link to the precursors or peptides that produced it. Because the tool does not produce protein values by summarising precursor/peptide measurements, there is no summarisation output whose provenance needs preserving. When a protein-level AnnData is created from a PSM table, the intensity comes from the search engine's protein-intensity column via the "first" pivot, and the protein AnnData does not carry a per-value link to the underlying precursors. Cross-level relationships are only reconstructed separately, by loading each level independently and linking the resulting AnnData objects:

- [mulink_reader.py](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/mulink_reader.py#L96-L133) — `mulink_from_anndatas` "Combines one AnnData per feature level (genes, proteins, peptides, precursors) into a single MuData and attaches a sparse adjacency matrix … that links features across levels", reconstructed from each AnnData's `.var`; the `.var`, `.obs` and `.X` of each input are "preserved unchanged".

This is a modality-linking capability for separately loaded data, not a summarisation provenance link on a protein value.

## 4. SUM-STD-TEST: no summarisation method is tested

The criterion asks whether summarisation methods are tested against known results and edge cases (single peptide, all missing). There is no summarisation method to test. The only aggregation behaviour that is tested is the "first"-value pivot in `create_anndata`, which is not a summarisation method:

- [test_anndata_factory.py](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/io/test_anndata_factory.py#L188-L214) — `test_create_anndata_with_duplicate_proteins` asserts that for duplicate proteins the value "first is taken" (`np.array([[100], [300]])`).
- [test_anndata_factory.py](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/io/test_anndata_factory.py#L217-L231) — `test_create_anndata_with_empty_dataframe` asserts an empty input yields a `(0, 0)` AnnData.

These test the pivot's behaviour, not a protein summarisation method, so the criterion is not claimed.

## Feature note: peptide-level model without summarisation

The tool does offer the alternative to summarisation: modelling peptide- or precursor-level measurements directly without first rolling them up to protein intensities. The differential-expression functions operate on whatever feature level the AnnData carries, and the PELSA study applies them to a precursor-level object (`adata_precursor`):

- [study_02_peptidomics_pelsa.ipynb](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_02_peptidomics_pelsa.ipynb#L541-L548) — `apt.tl.diff_exp_ttest(adata=adata_precursor, ...)`.
- [study_02_peptidomics_pelsa.ipynb](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_02_peptidomics_pelsa.ipynb#L572-L578) — `apt.tl.diff_exp_ebayes(adata=adata_precursor, ...)`.

The function entry points are `tl.diff_exp_ttest`, `tl.diff_exp_ebayes`, and `tl.diff_exp_alphaquant` (the latter also returns peptide-level results, having run the external alphaquant quantification on a precursor report).

# Defects noticed

- [anndata_factory.py](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L160-L166) — the `create_anndata` docstring example calls `create_anndata(level="precursors", ...)` on a DataFrame that carries `protein_group`/`intensity` columns, and the printed comment reads `# (2, 3) - 2 samples, 3 proteins`; the default precursor-level columns (`precursor_id`, `precursor_intensity`) are absent from that example DataFrame, so the example is internally inconsistent.

# Not run

- Nothing of the tool was installed or executed (per skill rules); tests were read, not run.
- alphaquant and inmoose are optional dependencies (`pyproject.toml` "full" extra) and were not installed; the alphaquant path was assessed from the wrapper source and its tests, not executed.
- The external alphabase, mudata, mulink and alphaquant packages were not cloned, so the quantification logic inside alphaquant that rolls peptides up to proteins was read only through the alphapepttools wrapper and the integration test, not from its own source.
