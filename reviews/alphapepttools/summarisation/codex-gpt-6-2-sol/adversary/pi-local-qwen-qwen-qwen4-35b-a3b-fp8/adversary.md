---
title: "alphapepttools — Summarisation: adversary review"
author: "Wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: alphapepttools
  part: summarisation
  reviewed_report:
    harness: codex-cli 0.174.0
    model: GPT-6
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: SUM-STD-DOC
      outcome: "confirmed"
      reason: "Every cited range reads as described, and an independent search of the docs and source at the pinned commit finds no claimed precursor-to-protein summarisation method. See 1."
    - criterion: SUM-UNB-LABELS
      outcome: "confirmed"
      reason: "The cited wrapper code only filters and forwards group labels to the external AlphaQuant pipeline; there is no in-scope summarisation method whose label use could be claimed. See 2."
    - criterion: SUM-PRV-LINK
      outcome: "confirmed"
      reason: "The cited code shows cross-level feature adjacency and wrapper result formatting only; nothing in the pinned component maps a protein value to the measurements that produced it. See 3."
    - criterion: SUM-STD-TEST
      outcome: "confirmed"
      reason: "The cited tests check the wrapper contract, and with no claimed summarisation method there is no in-scope method to test against G5.4, G5.8a and G5.8c. See 4."
  feature_checks: []
  not_run:
    - "The AlphaQuant backend was not inspected because it is an optional external dependency outside the supplied pinned component; none of the report's verdicts rests on it."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: alphapepttools
> Part: summarisation
> Components, each to be cloned at the given version:
> - alphapepttools: https://github.com/MannLabs/alphapepttools at v0.5.1
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: alphapepttools at a72c02b051954b2bc63b8b3abf89d58c2fad7445 (`git clone --depth 1 --branch v0.5.1`; HEAD matches the report's pinned commit)
- Session read: the session shows the reviewer cloned the repository, then read the review skill and part list, and ran only read-only `rg`/`nl`/`sed` commands against the clone: the part list summarisation section; `rg --files`; full listings of `docs/api.md`, `tests/integration/test_alphaquant_pipeline.py`, `README.md`, `src/alphapepttools/io/anndata_factory.py`, `src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py`, `src/alphapepttools/io/pg_reader.py`, `src/alphapepttools/io/reader_columns.py`, `src/alphapepttools/io/psm_reader.py`, `docs/index.md`; targeted searches of the tutorials, study notebooks, `docs/references.bib`, `pyproject.toml`, `mulink_reader.py`, `ebayes.py`, `ttest.py` and `tests/tl/test_diff_exp.py`; a grep of the repository for `maxlfq|median polish|summari[sz]ation|roll.?up|robust linear` in `.ipynb` and non-`.ipynb` files; and standard-code lookups in the review skill's `general.md`. The session matches the report's Method list verbatim, including one `rg` command against `test_diff_exp.py` that reported exit 2 yet still emitted the needed output (lines 362–389 were visible in the session). Nothing of the tool was installed or executed; no prompt-injection text was found in the repository.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

All four verdicts are confirmed: the package at v0.5.1 documents only importing already-quantified intensities and delegating differential expression to the external AlphaQuant pipeline, and no precursor-to-protein summarisation method is claimed anywhere in the docs, source or tutorials at the pinned commit. All cited evidence links were opened by the review session and read as described. The report found no features and proposes no new features, so there are no feature claims to check and no false claims.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| SUM-STD-DOC | not claimed | confirmed | Cited ranges match, and no summarisation method is claimed in docs or source. See 1. |
| SUM-UNB-LABELS | not claimed | confirmed | The wrapper forwards labels to the external AlphaQuant pipeline; no in-scope summarisation exists. See 2. |
| SUM-PRV-LINK | not claimed | confirmed | Cited code shows feature-level links and result formatting, not per-value provenance. See 3. |
| SUM-STD-TEST | not claimed | confirmed | Cited tests cover the wrapper contract; no claimed method exists to test. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| (none) | | The report marks all five feature rows "not found" and proposes no new features, so no feature checks apply. |

# Details

## 1. SUM-STD-DOC: no claimed summarisation method

I opened every cited range at the pinned commit. `docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb` L17–L27 indeed describes protein summarization as step 2 of TMT analysis, "often being performed internally by the search engine", and the tutorial itself loads a precomputed AnnData. `psm_reader.py` L46–L65 documents selecting an already-quantified `intensity_column`; `reader_columns.py` L19–L33 gives the default intensity columns per level; `anndata_factory.py` L171–L203 reshapes with `aggfunc="first"` (picking an existing value, not computing one); `pg_reader.py` L51–L54 documents importing an existing matrix including the optional `A_LFQ` LFQ column. An independent search of `docs/`, `README.md` and all notebook markdown/cells for `summar*|maxlfq|median polish|roll.?up|robust linear` found only unrelated uses ("## Summary" headings, `top_n` as a plotting head-count, "summarize parameters" in plotting code). The verdict "not claimed" is supported.

- [TMT tutorial, protein summarization deferred to the search engine](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb#L17-L27)
- [PSM intensity column parameter](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/psm_reader.py#L46-L65)
- [Default intensity columns](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/reader_columns.py#L19-L33)
- [Intensity pivot with aggfunc first](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L171-L203)
- [PG reader imports existing intensities incl. LFQ](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/pg_reader.py#L51-L66)

## 2. SUM-UNB-LABELS: labels forwarded to an external backend

`alphaquant_wrapper.py` L152–L178 shows the `diff_exp_alphaquant` signature with `between_column` and a two-element `comparison` tuple; L267–L308 shows `_get_samplemap` filtering `adata.obs` to the two groups and `aq_pipeline.run_pipeline` receiving the sample map and contrast; L310–L326 shows reading back the AlphaQuant result files. All reads as described. The only quantification that could consume labels happens inside AlphaQuant, which is an optional external dependency and not part of the pinned component; the pinned source contains no summarisation method of its own (see 1), so "not claimed" is the correct verdict for this package. The reviewer honestly recorded the backend gap under Not run rather than claiming knowledge of it.

- [Wrapper signature and purpose](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L152-L178)
- [Group selection and pipeline call](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L267-L308)
- [Reading back and stacking results](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L310-L326)

## 3. SUM-PRV-LINK: feature links, not per-value provenance

`mulink_reader.py` L96–L126 documents `mulink_from_anndatas`, which builds a sparse cross-level adjacency from each AnnData's `.var` metadata — structural feature relationships, not a mapping from a sample's protein abundance to the precursor/peptide measurements that produced it. `alphaquant_wrapper.py` L72–L98 keeps `sequence` on peptide rows and `peptides`/`num_peptides` on proteoform rows, and L122–L149 stacks levels with NaN padding. All reads as described. Searches of `pp/` and `tl/` for aggregation found only per-sample grouping in normalisation and imputation (`groupby(group_column)`), never feature-level roll-ups. Nothing in the pinned component establishes per-value summarisation provenance, so "not claimed" stands.

- [Cross-level feature links from var metadata](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/mulink_reader.py#L96-L126)
- [Level-specific fields in wrapper results](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L72-L98)
- [Stacking and padding of result columns](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L122-L149)

## 4. SUM-STD-TEST: wrapper-contract tests only

`tests/integration/test_alphaquant_pipeline.py` L20–L35 shows the fixture with the comment that "alphaquant performs its own quantification, the protein-level data is not used"; L77–L100 asserts columns, row counts per modality, and identifier sanity, explicitly noting "the other columns are not tested due to potential changes in the alphaquant backend". `tests/tl/test_diff_exp.py` L364–L389 mocks `aq_pipeline.run_pipeline` and `pd.read_csv` and asserts the stacked columns, feature ids, and NaN padding. The session shows the reviewer saw these ranges (including L362–L389 via the context flags of the `rg` command that reported exit 2 but still emitted its output). With no claimed summarisation method in the pinned component, there is nothing against which G5.4 (correctness against known results) or the G5.8a/G5.8c edge cases could apply; "not claimed" is supported.

- [Integration fixture scope](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/integration/test_alphaquant_pipeline.py#L20-L35)
- [Integration assertions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/integration/test_alphaquant_pipeline.py#L77-L100)
- [Mocked pipeline and result assertions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L364-L389)

# Not run

- The AlphaQuant backend was not inspected because it is an optional external dependency outside the supplied pinned component; none of the report's verdicts rests on it.