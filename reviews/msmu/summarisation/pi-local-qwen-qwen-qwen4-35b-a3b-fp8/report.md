---
title: "msmu — Summarisation: AI-assisted part review"
author: "Pi coding agent (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: msmu
  part: summarisation
  components:
    - name: msmu
      repository: https://github.com/bertis-informatics/msmu
      version: v0.4.5
      commit: fafd424cfe6f96e45f34524878d6983b5c4d4d82
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: SUM-STD-DOC
      verdict: "✓"
      reason: "The literature-derived rollups (median polish, DirectLFQ) are documented with primary references, the log-space assumption and detailed missing-value rules; column-wise reductions are documented with their assumptions. See 1."
    - criterion: SUM-UNB-LABELS
      verdict: "✓"
      reason: "No condition, group or contrast parameter reaches any summarisation entry point; grouping is by feature identity only. See 2."
    - criterion: SUM-PRV-LINK
      verdict: "✓"
      reason: "The protein output keeps the peptide modality whose var maps every peptide to its protein_group, so each protein value stays linked to the peptides that produced it, plus per-protein contributing counts. See 3."
    - criterion: SUM-STD-TEST
      verdict: "✗"
      reason: "median_polish and directlfq are tested against R's medpolish and edge cases (single feature, all-missing), but the column-wise reductions and the top-N path have no value-level correctness tests and zero-length input is untested. See 4."
  features:
    - label: "sum or top-N"
      status: "found"
      implementation: "mm.pp.to_protein and mm.pp.to_peptide (agg_method=\"sum\", top_n, rank_method); mm.pp.collapse_obs (agg_method=\"sum\" for fractions/replicates)"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L41-L49 ; https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L206-L214 ; https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L661-L688 ; https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L414-L491"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L93 ; https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L131-L148"
    - label: "median polish or Tukey's median polish"
      status: "found"
      implementation: "mm.pp.to_protein and mm.pp.to_ptm with agg_method=\"median_polish\""
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L325-L401 ; https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L267-L322 ; https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L673-L682"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L26 ; https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L33-L51"
    - label: "MaxLFQ"
      status: "not found"
    - label: "robust linear model per protein"
      status: "not found"
    - label: "peptide-level model without summarisation"
      status: "found"
      implementation: "mm.tl.run_de with modality=\"peptide\" tests peptide-level quantification directly, without to_protein"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L341-L366"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L3-L9"
  new_features:
    - label: "DirectLFQ aggregation"
      implementation: "mm.pp.to_protein and mm.pp.to_ptm with agg_method=\"directlfq\""
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L95-L172 ; https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L404-L411"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L27"
    - label: "Column-wise median or mean summarisation"
      implementation: "mm.pp.to_peptide, mm.pp.to_protein and mm.pp.to_ptm with agg_method=\"median\" or \"mean\""
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L661-L688"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L22"
    - label: "Fraction or technical-replicate collapsing"
      implementation: "mm.pp.collapse_obs"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_collapse.py#L48-L141"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_collapse.py#L56-L116 ; https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L155-L161"
    - label: "Summarisation to PTM-site level"
      implementation: "mm.pp.to_ptm"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L337-L346"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L150-L152"
  defects: []
  not_run:
  - "No code, tests, scripts or notebooks were installed or executed (skill rule); all evidence is source-traced."
  - "The behaviour of the external directlfq package called by _directlfq_rollup was not verified beyond the call site in msmu source."
  - "The API reference pages (docs/reference/...) are generated at docs build time by docs/gen_ref_pages.py and are not committed at this tag, so docstrings in the source stand in for them; rendered reference pages were not checked."
  - "The tutorial notebooks under docs/tutorials/ were not opened in full; only source and docs pages relevant to summarisation were read."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: msmu
> Part: summarisation
> Components, each to be cloned at the given version:
> - msmu: https://github.com/bertis-informatics/msmu at v0.4.5
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin (skills directory of this working environment); commit unknown.

# Method

- Components cloned: msmu at fafd424cfe6f96e45f34524878d6983b5c4d4d82 (tag v0.4.5)
- Commands run, verbatim, with their exit status:
  - `git clone --depth 1 --branch v0.4.5 https://github.com/bertis-informatics/msmu src/msmu` — exit 0
  - `git -C src/msmu rev-parse HEAD` — exit 0
  - `find`, `ls`, `grep -rn`, `nl -ba`, `sed -n` inspections of the clone — all exit 0
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

msmu summarises PSM/precursor and peptide values up the hierarchy through `to_peptide`, `to_protein` and `to_ptm`, offering column-wise reductions (median, mean, sum), top-N selection, and two matrix rollups (Tukey's median polish and DirectLFQ) at the protein/PTM step, all documented with references and assumptions and free of group labels. Documentation and provenance are strong: the output keeps the peptide modality linked to protein groups, and the matrix rollups are tested against R's `medpolish` and edge cases. The one gap is testing of the simpler methods: the column-wise reductions and the top-N path of the `to_*` functions have no value-level correctness tests and zero-length input is untested.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| SUM-STD-DOC | ✓ | Median polish and DirectLFQ carry primary references (Choi et al. 2014; Ammar et al. 2023), the log-space assumption and explicit missing-value rules; column-wise reductions are documented with their assumptions. See 1. |
| SUM-UNB-LABELS | ✓ | No condition/group/contrast argument exists in any summarisation entry point; grouping is by peptide, protein group or site identity only. See 2. |
| SUM-PRV-LINK | ✓ | `to_protein` returns the original MuData with the peptide modality retained, whose var maps every peptide to its `protein_group`; protein var additionally records `count_psm` and `count_stripped_peptide`. See 3. |
| SUM-STD-TEST | ✗ | median_polish and directlfq are tested against R's medpolish and edge cases (single feature, all-missing, fully-missing samples), but column-wise reductions and top-N in the `to_*` paths lack value-level correctness tests and zero-length (G5.8a) input is untested. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| sum or top-N | found | [`to_protein` / `to_peptide` with `agg_method="sum"`, `top_n`, `rank_method`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L206-L214), [`collapse_obs(agg_method="sum")`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_collapse.py#L48-L55), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L93) |
| median polish or Tukey's median polish | found | [`to_protein` / `to_ptm` with `agg_method="median_polish"`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L325-L401), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L26) |
| MaxLFQ | not found | |
| robust linear model per protein | not found | |
| peptide-level model without summarisation | found | [`run_de(modality="peptide")`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L341-L366), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L3-L9) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| DirectLFQ aggregation | [`to_protein` / `to_ptm` with `agg_method="directlfq"`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L95-L172) |
| Column-wise median or mean summarisation | [`agg_method="median"` / `"mean"` in `to_peptide` / `to_protein` / `to_ptm`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L661-L688) |
| Fraction or technical-replicate collapsing | [`collapse_obs`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_collapse.py#L48-L141) |
| Summarisation to PTM-site level | [`to_ptm`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L337-L346) |

# Details

## 1. SUM-STD-DOC: methods documented with references and assumptions

The committed documentation page `docs/how-it-works/summarization.md` describes both aggregation families. The matrix rollups carry primary references: `median_polish` is tied to R's `stats::medpolish` as used by MSstats with Choi et al. (2014), and `directlfq` to Ammar et al. (2023), with both papers listed in a References section at the end of the page (L253–L261). Their assumptions are explicit: both are additive/log-space methods that "must be applied to log2-transformed data" (L31), and the page devotes a section (L33–L51) to how peptides missing from some samples are treated under median polish, including a worked example and the three comparability rules implemented in `_median_polish` / `_polish_comparable_samples` (`msmu/_preprocessing/_summarisation.py` L207–L401). The column-wise reductions are documented as "make no assumption about the relationship between features" (L22), and `top_n`/`rank_method` are documented with the caveat that the ranking skips missing values and so favours peptides observed in few samples (L131). The function docstrings in `_summarise.py` (e.g. `to_protein` L206–L246, `to_ptm` L337–L365) repeat these assumptions at the API level. G1.0 is met (two primary references are listed) and G1.3 is met for the part's statistical terminology (response factors, median polish, log-space additivity).

- [Aggregation methods and references in summarization.md](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L18-L31)
- [Missing values in median polish](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L33-L51)
- [References section](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L253-L261)
- [`warn_if_not_log_scale` guards the log-space assumption in code](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L185-L204)

## 2. SUM-UNB-LABELS: summarisation does not use group labels

The signatures of the part's entry points — `to_peptide` (`_summarise.py` L41–L49), `to_protein` (L206–L214), `to_ptm` (L337–L346) and `collapse_obs` (`_collapse.py` L49–L55) — take no condition, group, contrast or category parameter. Inside, `Aggregator` groups the quantification and identification frames solely by a feature-identity column (`peptide`, `protein_group`, `protein_site`; `_summarisation.py` L584, L616, L639, L661–L688), and the matrix rollups operate on a protein group's feature-by-sample submatrix without reference to any experimental design (`_summarisation.py` L267–L401). A grep of `_summarise.py`, `_summarisation.py` and `_collapse.py` for `condition|category|ctrl|expr` finds no use of design variables. Group labels therefore never enter summarisation.

- [`to_protein` signature](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L206-L214)
- [`Aggregator.aggregate_quantification` groups by feature identity only](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L661-L688)

## 3. SUM-PRV-LINK: protein values stay linked to their peptides

`to_protein` builds the protein modality from the aggregated quantification and identification frames and adds it to a copy of the *original* MuData (`_summarise.py` L319–L333), so the peptide modality — including its var columns `protein_group` and `peptide_type`, added by `infer_protein` (`_infer_protein.py` L141–L142) — is retained in the returned object. The protein var additionally records, per protein group, `count_psm` (summed) and `count_stripped_peptide` (nunique) plus the aggregated PEP/q-value (`_summarisation.py` L615–L626, L651–L659). Each protein value can therefore be traced to the peptides that produced it: the set of contributing peptides is exactly the unique peptides of that `protein_group` observed in the sample, recoverable by joining on `protein_group` within the same object. The link is kept at group level via retained identifiers rather than as a stored constituent list per value, and per-sample contributing membership is derivable from the retained peptide quantification rather than recorded directly; the provenance log additionally ties the output to its inputs by hash (`docs/how-it-works/provenance.md` L12–L23). On balance the documented design keeps the link.

- [`to_protein` retains the original MuData and adds the protein modality](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L319-L333)
- [Protein-level contributing counts in the var aggregation dict](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L615-L626)
- [`infer_protein` writes `protein_group`/`peptide_type` into the peptide var that is retained](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_infer_protein.py#L134-L142)

## 4. SUM-STD-TEST: matrix rollups well tested; column-wise reductions and top-N are not

The two non-trivial methods are tested against known results and edge cases. `test_median_polish_matches_r_medpolish_when_every_feature_is_shared` (`test_preprocessing_summarisation.py` L160–L170) pins `_median_polish` against R's `medpolish(..., na.rm=TRUE)` outputs; single-peptide behaviour is tested (a one-peptide protein group reduces to that peptide's value, L284–L312; a single-feature DirectLFQ block, L340–L342); all-missing edge cases are tested (all-NaN matrix yields all-NaN, L154–L157 and L359–L361; fully-missing sample columns yield NaN, L106–L117 and L345–L356; all-NaN feature rows are dropped, L120–L151), satisfying G5.4 and G5.8c for these methods. What is not met: the column-wise reductions in the `to_*` paths have no value-level correctness tests — `test_aggregator_peptide_quantification` (L34–L57) asserts only counts and shape, and the TMT tests (`test_preprocessing_tmt.py` L116–L129, L160–L172) compare the sparse and dense paths for consistency rather than against known values; the top-N path of `to_protein` is covered only by a signature-default test (L412–L419) and a rank-mask NaN check on `SummarisationPrep` (L403–L409), never end-to-end; and no test exercises zero-length input (G5.8a) for any summarisation method. Since the criterion covers the methods offered and only half is met, the verdict is ✗.

- [median_polish vs R medpolish](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_summarisation.py#L160-L170)
- [Single-peptide protein group under median_polish](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_summarisation.py#L284-L312)
- [All-missing edge cases](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_summarisation.py#L154-L157)
- [Shape-only assertion for the column-wise median aggregator](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_summarisation.py#L34-L57)
- [top_n covered only by a default-signature test](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_summarisation.py#L412-L419)

# Defects noticed

- none

# Not run

- No code, tests, scripts or notebooks were installed or executed (skill rule); all evidence is source-traced.
- The behaviour of the external `directlfq` package called by `_directlfq_rollup` was not verified beyond the call site in msmu source.
- The API reference pages (`docs/reference/...`) are generated at docs build time by `docs/gen_ref_pages.py` and are not committed at this tag, so docstrings in the source stand in for them; rendered reference pages were not checked.
- The tutorial notebooks under `docs/tutorials/` were not opened in full; only source and docs pages relevant to summarisation were read.