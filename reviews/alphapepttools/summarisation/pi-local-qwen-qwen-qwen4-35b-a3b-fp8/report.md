---
title: "alphapepttools — Summarisation: AI-assisted part review"
author: "qpda automation (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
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
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: SUM-STD-DOC
      verdict: "not claimed"
      reason: "The tool offers no summarisation method, so there is no method to document. See 1."
    - criterion: SUM-UNB-LABELS
      verdict: "not claimed"
      reason: "The tool performs no summarisation step, so group labels cannot enter one. See 2."
    - criterion: SUM-PRV-LINK
      verdict: "not claimed"
      reason: "No summarisation is performed, so no protein value is produced from precursors or peptides by this tool. See 3."
    - criterion: SUM-STD-TEST
      verdict: "not claimed"
      reason: "There is no summarisation method to test against known results or edge cases. See 4."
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
  new_features:
    - label: "first-value selection when collapsing PSM intensities to protein level"
      implementation: "AnnDataFactory.create_anndata (reached via io.read_psm_table with level=\"proteins\")"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L188-L203"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/psm_reader.py#L29-L34"
  defects: []
  not_run:
    - "Whether alphabase (an external dependency, not among the reviewed components) performs any aggregation inside its PSM readers was not checked; in alphapepttools itself the PSM-to-feature pivot uses aggfunc=\"first\" (selection, not aggregation)."
    - "Tutorial and study notebooks were only searched by keyword (summar, aggregat, LFQ, median polish, top-n, protein level, PSM), not read cell by cell."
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

qpda-review, from local plugin (skills/qpda-review under the qpda-partlist-review project).

# Method

- Components cloned: alphapepttools at a72c02b051954b2bc63b8b3abf89d58c2fad7445 (tag v0.5.1)
- Commands run, verbatim, with their exit status:
  - `git clone --depth 1 --branch v0.5.1 https://github.com/MannLabs/alphapepttools src/alphapepttools` — exit 0
  - `git -C src/alphapepttools rev-parse HEAD` — exit 0
  - `ls`, `find`, `wc`, `head` on the repository tree — exit 0
  - `grep -rn`/`grep -rni` over `src/alphapepttools/src`, `tests`, `docs`, `README.md`, `CHANGELOG.md` for: `summar`, `aggregat`, `roll`, `maxlfq`, `median polish`, `top.n`, `robust.*regress`, `peptide.level`, `lfq`, `aggfunc`, `pivot`, `groupby`, `protein` — exit 0
  - `nl -ba` reads of the cited files at the line ranges given below — exit 0
  - `pi --version` — exit 0
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

alphapepttools v0.5.1 is a scverse-native downstream processing toolkit built around AnnData; it does not offer any summarisation method that rolls precursor or peptide values up to proteins. Its only collapse from PSM-level data is a pivot that keeps the first intensity value per (sample, feature) pair (`aggfunc="first"`), which is a selection, not an aggregation, and its own docstring warns that information is thereby lost. Protein-level matrices are otherwise expected to come pre-summarised from the search engine via `read_pg_table`. Consequently every summarisation criterion is "not claimed" and every feature row is "not found".

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| SUM-STD-DOC | not claimed | The tool offers no summarisation method, so there is no method to document. See 1. |
| SUM-UNB-LABELS | not claimed | The tool performs no summarisation step, so group labels cannot enter one. See 2. |
| SUM-PRV-LINK | not claimed | No summarisation is performed, so no protein value is produced from precursors or peptides by this tool. See 3. |
| SUM-STD-TEST | not claimed | There is no summarisation method to test against known results or edge cases. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| sum or top-N | not found | |
| median polish or Tukey's median polish | not found | |
| MaxLFQ | not found | |
| robust linear model per protein | not found | |
| peptide-level model without summarisation | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| first-value selection when collapsing PSM intensities to protein level | [`AnnDataFactory.create_anndata`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L188-L203), reached via [`io.read_psm_table`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/psm_reader.py#L10-L21) |

# Details

## 1. SUM-STD-DOC: documentation of summarisation methods

The part is not offered, so there is no method whose documentation, primary reference or assumptions could be judged. I searched the source tree, tests, `docs/`, `README.md` and `CHANGELOG.md` for any summarisation entry point (`summar*`, `aggregat*`, `roll*`, `maxlfq`, `LFQ`, `median polish`, `top-n`, `robust regression`, `peptide level`). The exported API contains no such function: the preprocessing exports are batch correction, filtering, imputation, normalisation and transformation ([pp/__init__.py L1-L5](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/__init__.py#L1-L5)), the analysis exports are differential expression, embeddings and plotting helpers ([tl/__init__.py L1-L13](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/__init__.py#L1-L13)), and the IO exports are the AnnData factory, the protein-group reader, the PSM reader and the multi-omic link reader ([io/__init__.py L1-L7](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/__init__.py#L1-L7)). The README describes the tool's scope as standardised loading plus standalone preprocessing/plotting/statistics functions on AnnData, with proteins or precursors as feature levels, and mentions no roll-up step ([README.md L24-L36](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/README.md#L24-L36)).

- [pp/__init__.py exports](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/__init__.py#L1-L5)
- [tl/__init__.py exports](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/__init__.py#L1-L13)
- [io/__init__.py exports](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/__init__.py#L1-L7)
- [README scope statement](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/README.md#L24-L36)

## 2. SUM-UNB-LABELS: group labels in summarisation

Not claimed: the tool performs no summarisation step in this part, so the question of group labels entering it does not arise. The only place PSM rows are collapsed onto feature identifiers is the pivot in `AnnDataFactory.create_anndata`, which groups by `sample_id_column` and `feature_id_column` only — no group or condition column is used — and even there the "aggregation" is `aggfunc="first"`, i.e. a selection of one value rather than a summarisation method ([anndata_factory.py L188-L196](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L188-L196)). Group columns appear elsewhere in the package (normalisation, imputation, differential expression), but never in a roll-up.

- [pivot in create_anndata](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L188-L196)

## 3. SUM-PRV-LINK: link from protein values to their precursors/peptides

Not claimed: alphapepttools produces no protein abundances by summarising precursors or peptides, so there is no produced protein value whose provenance link could be inspected. `read_pg_table` reads protein group matrices that were already summarised by the search engine (AlphaDIA, AlphaPept, DIA-NN, MaxQuant, Spectronaut) and documents that raw intensities are returned per engine ([pg_reader.py L17-L31](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L17-L31)); it does not derive protein values from precursor values. The PSM reader, when asked for `level="proteins"`, pivots with `aggfunc="first"` and its docstring explicitly warns that finer-grained metadata is lost in the "first" aggregation and that one should keep metadata applicable to the feature level ([psm_reader.py L29-L34](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/psm_reader.py#L29-L34)) — i.e. the tool discards rather than retains the precursor-level link.

- [read_pg_table docstring](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L17-L31)
- [psm_reader "first" aggregation note](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/psm_reader.py#L29-L34)
- [pivot with aggfunc="first"](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L188-L203)

## 4. SUM-STD-TEST: tests of summarisation methods

Not claimed: there is no summarisation method, hence nothing tested against known results or edge cases (single peptide, all missing). I searched the test tree for summarisation-related tests; none exist. The tests touching the PSM reader are delegation tests that mock `AnnDataFactory` and assert argument passing ([test_psm_reader.py L1-L34](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/io/test_psm_reader.py#L1-L34)); the integration tests compare against pre-summarised reference protein-group parquets produced by the search engines, not against an in-tool summarisation.

- [test_psm_reader.py delegation tests](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/io/test_psm_reader.py#L1-L34)
- [integration test comparing against pre-summarised reference parquets](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/integration/test_pg_reader.py#L9-L20)

# Defects noticed

- none

# Not run

- Whether alphabase (an external dependency, not among the reviewed components) performs any aggregation inside its PSM or protein-group readers was not checked; within alphapepttools itself the PSM-to-feature pivot uses `aggfunc="first"` (selection, not aggregation), so no in-tool summarisation exists regardless.
- Tutorial and study notebooks under `docs/notebooks/` were searched by keyword (`summar`, `aggregat`, `LFQ`, `median polish`, `top-n`, `protein level`, `PSM`) but not read cell by cell; no summarisation entry point was found in code or exported API, so a notebook-only method is considered unlikely.