---
title: "alphapepttools — Summarisation: adversary review"
author: "wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: alphapepttools
  part: summarisation
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: SUM-STD-DOC
      outcome: "confirmed"
      reason: "No summarisation method is implemented or documented in the package; aggregation is delegated to search engines or the external alphaquant package, as the report states. See 1."
    - criterion: SUM-UNB-LABELS
      outcome: "confirmed"
      reason: "The only aggregation in the package source is a group-agnostic 'first'-value pivot; no summarisation step consumes group labels. See 2."
    - criterion: SUM-PRV-LINK
      outcome: "confirmed"
      reason: "No protein value is produced by summarising precursors or peptides inside the package, so there is no summarisation provenance link; cross-level links are a separate modality-linking feature. See 3."
    - criterion: SUM-STD-TEST
      outcome: "confirmed"
      reason: "No summarisation method exists to test; the only tested aggregation behaviour is the pivot, correctly characterised as not a summarisation method. See 4."
  feature_checks:
    - label: peptide-level model without summarisation
      outcome: "confirmed"
      reason: "tl.diff_exp_ttest, tl.diff_exp_ebayes and tl.diff_exp_alphaquant exist at the pinned commit and the PELSA study documents applying ttest and ebayes to a precursor-level AnnData. See 5."
    - label: first-value selection from a PSM table (search-engine pre-computed feature intensity)
      outcome: "confirmed"
      reason: "The aggfunc='first' pivot in create_anndata exists and is described in the read_psm_table docstring; the label is neutral and no existing part-list row covers it. See 6."
  not_run:
    - "The external alphabase, mudata, mulink and alphaquant packages were not cloned, so what alphaquant computes internally (peptide-to-protein quantification) was assessed only through the alphapepttools wrapper source, as in the report."
    - "Nothing of the tool was installed or executed; all verification was read-only inspection at the pinned commit, per the skill rules."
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

# Method

- Components cloned: alphapepttools at a72c02b051954b2bc63b8b3abf89d58c2fad7445 (`git clone --depth 1 --branch v0.5.1`, `rev-parse HEAD` matches the report's pinned commit)
- Session read: the pi session shows the reviewer cloned the repo, listed and read the tree, `cat`'d README/api.md/index.md/tutorials.md/CHANGELOG/references.bib/pyproject.toml, ran read-only `rg` searches for summarisation terms (`summar|maxlfq|median|top.?n|aggregate|roll.?up|polish`, `median.?polish|maxlfq|tukey|robust.?linear|rlm|quantile.?regression`, `aggfunc|groupby(|.sum(|.mean(|.first(|nlargest|maxlfq|median_polish`), read `anndata_factory.py`, `reader_columns.py`, `psm_reader.py`, `pg_reader.py`, `mulink_reader.py`, `alphaquant_wrapper.py`, `ttest.py`, `utils.py`, `tools.py`, `tests/integration/test_alphaquant_pipeline.py`, `tests/io/test_anndata_factory.py`, `tests/tl/test_diff_exp.py`, parsed the tutorial and study notebook JSON with `python3` (JSON parsing only, notebooks never executed), and `nl -ba`'d every file it cites. Every evidence link in the report was opened by the session; no tool code was installed or executed; no repository file was modified (`git status --porcelain` clean at the end).
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

All four verdicts are confirmed and both checked features are confirmed; there are no false feature claims. The package genuinely contains no summarisation method: its only aggregation code is a group-agnostic `aggfunc="first"` pivot, protein intensities are read pre-aggregated from search engines, and peptide-to-protein quantification is delegated to the external alphaquant package (which the report transparently lists under Not run). The one defect the report noticed (an internally inconsistent docstring example) is real and correctly placed in the report's Defects noticed list.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| SUM-STD-DOC | not claimed | confirmed | No summarisation method is implemented or documented in the package; aggregation is delegated to search engines or the external alphaquant package. See 1. |
| SUM-UNB-LABELS | not claimed | confirmed | The only aggregation in the package source is a group-agnostic "first"-value pivot. See 2. |
| SUM-PRV-LINK | not claimed | confirmed | No protein value is produced by summarising precursors or peptides inside the package. See 3. |
| SUM-STD-TEST | not claimed | confirmed | No summarisation method exists to test; only the pivot is tested. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| peptide-level model without summarisation | confirmed | The three diff-exp entry points exist and are documented on a precursor-level AnnData in the PELSA study. See 5. |
| first-value selection from a PSM table (search-engine pre-computed feature intensity) | confirmed | The `aggfunc="first"` pivot exists, is documented in `read_psm_table`, is not covered by any existing row, and the label is neutral. See 6. |

# Details

## 1. SUM-STD-DOC: no documented summarisation method

I re-ran the report's searches independently. `rg -i "maxlfq|median.?polish|tukey|robust.?linear|top.?n"` over the package source hits only top-N PCA-loading plots (`plot_data_handling.py`, `plots.py`), unrelated to summarisation. The tutorial states that search engines "aggregate peptide-level evidence to infer protein-level abundances" and `read_pg_table` reads those pre-aggregated matrices; `pg_reader.py` L51-54 only selects among pre-computed measurement columns such as `A_LFQ` rather than computing LFQ. The one caveat I probed adversarially: `diff_exp_alphaquant` runs the external AlphaQuant pipeline, which does quantify peptides up to proteins internally. But the alphapepttools docstring documents no aggregation method or primary reference for it (it only says "Calculate differential expression using AlphaQuant" and points at the external package), the report discloses this limitation under Not run, and alphaquant is an external component not cloned here. The verdict "not claimed" for this tool and part stands.

- [tutorial_00_data_sources.ipynb L499](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_00_data_sources.ipynb#L499)
- [pg_reader.py L19-L24, L51-L54](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L19-L54)
- [alphaquant_wrapper.py L152-L226](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L152-L226)

## 2. SUM-UNB-LABELS: no summarisation step consumes group labels

`anndata_factory.py` L188-196 pivots on `sample_id_column` x `feature_id_column` with `aggfunc="first", dropna=False`; no group/condition column is involved, exactly as the report quotes. Independent `rg` over the source for `groupby|.sum(|.mean(|.first(|nlargest` finds no other aggregation that could consume labels. The cited lines match verbatim.

- [anndata_factory.py L188-L196](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L188-L196)

## 3. SUM-PRV-LINK: no summarisation output whose link must be preserved

Since verdicts 1 and 2 establish there is no in-package summarisation step, there is no summarisation output to carry provenance. The report's treatment of `mulink_from_anndatas` (L96-133: builds a MuData with a cross-level adjacency matrix reconstructed from `.var`, preserving each input's `.var`/`.obs`/`.X` unchanged) is accurate: it links separately loaded levels and is a modality-linking capability, not summarisation provenance. I also checked the study notebook's "Custom precursor aggregation" section (`top_peptides_to_proteins`, study_02 L638-662): it is a user-defined notebook function that maps each protein to its most significant peptide's annotation, is not part of the package, and does not summarise intensities, so it does not create a summarisation link either.

- [mulink_reader.py L96-L133](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/mulink_reader.py#L96-L133)
- [study_02_peptidomics_pelsa.ipynb L638-L662](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_02_peptidomics_pelsa.ipynb#L638-L662)

## 4. SUM-STD-TEST: no summarisation method is tested

The cited tests match: `test_create_anndata_with_duplicate_proteins` (L188-214) asserts the first value is taken (`np.array([[100], [300]])` with the comment "first is taken") and `test_create_anndata_with_empty_dataframe` (L217-231) asserts a `(0, 0)` result. Both test the pivot's mechanics, not a statistical summarisation method, so no summarisation method is tested and the criterion is not claimed. The report's characterisation of the pivot as "not a summarisation method" is a judgement, but a defensible one given the degenerate `aggfunc="first"` semantics; it is also consistent with the report not claiming the pivot as a found summarisation feature.

- [test_anndata_factory.py L188-L231](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/io/test_anndata_factory.py#L188-L231)

## 5. Feature: peptide-level model without summarisation

`diff_exp_ttest` (ttest.py L138) and `diff_exp_ebayes` (ebayes.py L638) exist at the cited lines and operate directly on `adata.X` at whatever feature level the AnnData carries; `diff_exp_alphaquant` (alphaquant_wrapper.py L152) stacks protein/proteoform/peptide results and its docstring example runs on `adata_precursor`. The documentation link is accurate: study_02 L541-548 calls `apt.tl.diff_exp_ttest(adata=adata_precursor, ...)` and L572-578 calls `apt.tl.diff_exp_ebayes(adata=adata_precursor, ...)`; the ttest docstring's own example (ttest.py L184-185) also uses `adata=adata_precursor`. This matches the part-list row "Fits a model to peptide-level measurements directly, without first rolling them up to protein intensities". Not a duplicate of any other row. Confirmed.

- [ttest.py L138-L180](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L138-L180)
- [ebayes.py L638-L680](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L638-L680)
- [study_02_peptidomics_pelsa.ipynb L541-L578](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_02_peptidomics_pelsa.ipynb#L541-L578)

## 6. New feature: first-value selection from a PSM table

The implementation exists: `create_anndata` pivots with `aggfunc="first"` (anndata_factory.py L188-196, cited lines match), and the documentation link `psm_reader.py` L29-34 carries the note that "The underlying pivoting function will aggregate metadata in a 'first' manner". The label is neutral and descriptive. I compared it against the existing summarisation rows: "sum or top-N" requires summing or aggregating the N highest-intensity inputs, which a first-value selection is not; the other rows (median polish, MaxLFQ, robust linear model, peptide-level model) do not cover it either, so it is not a duplicate. Minor note: the parenthetical "search-engine pre-computed feature intensity" slightly understates that alphapepttools itself performs the first-value roll-up, but the intensity column indeed comes from the search engine's PSM table, so the label's substance holds. Confirmed.

- [anndata_factory.py L188-L196](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L188-L196)
- [psm_reader.py L29-L34](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/psm_reader.py#L29-L34)

The report's noticed defect also checks out: the `create_anndata` docstring example (L160-166) calls `level="precursors"` on a DataFrame whose columns are `protein_group`/`intensity`, while `FEATURE_LEVEL_CONFIG["precursors"]` requires `precursor_intensity`/`precursor_id` (reader_columns.py L29-33), so the example would raise a `ValueError` as written; correctly filed as a defect, not used to support any verdict.

# Not run

- The external alphabase, mudata, mulink and alphaquant packages were not cloned, so what alphaquant computes internally (peptide-to-protein quantification) was assessed only through the alphapepttools wrapper source, as in the report.
- Nothing of the tool was installed or executed; all verification was read-only inspection at the pinned commit, per the skill rules.