---
title: "msmu — Summarisation: AI-assisted part review"
author: "wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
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
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: SUM-STD-DOC
      verdict: "✓"
      reason: "Each aggregation method is documented with a primary reference and its assumptions (G1.0, G1.3). See 1."
    - criterion: SUM-UNB-LABELS
      verdict: "✓"
      reason: "Summarisation entry points take no group/condition labels and group only by peptide, protein_group or protein_site. See 2."
    - criterion: SUM-PRV-LINK
      verdict: "✓"
      reason: "The returned MuData retains the peptide modality whose var carries protein_group, so each protein value is traceable to the peptides that produced it; the protein row itself stores counts, not peptide IDs. See 3."
    - criterion: SUM-STD-TEST
      verdict: "✗"
      reason: "Correctness (G5.4) and the all-missing / single-peptide edge cases (G5.8c) are tested, but zero-length data (G5.8a) is not covered by a test. See 4."
  features:
    - label: sum or top-N
      status: found
      implementation: "mm.pp.to_peptide / mm.pp.to_protein / mm.pp.to_ptm with agg_method='sum'; top_n + rank_method for the top-N selection"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L661-L688"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L22-L22"
    - label: median polish or Tukey's median polish
      status: found
      implementation: "mm.pp.to_protein / mm.pp.to_ptm with agg_method='median_polish'"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L325-L401"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L24-L31"
    - label: MaxLFQ
      status: not found
    - label: robust linear model per protein
      status: not found
    - label: peptide-level model without summarisation
      status: found
      implementation: "mm.tl.run_de(..., modality='peptide', ...)"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L341-L366"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L3-L9"
  new_features:
    - label: directLFQ rollup
      implementation: "mm.pp.to_protein / mm.pp.to_ptm with agg_method='directlfq'"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L95-L172"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L24-L27"
  defects: []
  not_run: []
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

qpda-review, from the local plugin at `<repository>` (skill path `<repository>/skills/qpda-review`).

# Method

- Components cloned: msmu at `fafd424cfe6f96e45f34524878d6983b5c4d4d82` (the `v0.4.5` annotated tag peels to this commit).
- Commands run, verbatim, with their exit status:
  - `git clone --depth 1 --branch v0.4.5 https://github.com/bertis-informatics/msmu src/msmu` (exit 0; warning: `refs/tags/v0.4.5 bb13d348… is not a commit!`, and the clone checked out `fafd424cfe6f96e45f34524878d6983b5c4d4d82`)
  - `git rev-parse HEAD` → `fafd424cfe6f96e45f34524878d6983b5c4d4d82`
  - `git ls-remote --tags https://github.com/bertis-informatics/msmu` (shows `bb13d348d3b5c53a5d0030fdc69c7203807a2514 refs/tags/v0.4.5` and `fafd424cfe6f96e45f34524878d6983b5c4d4d82 refs/tags/v0.4.5^{}`)
  - Read-only inspection: `ls`, `find`, `grep`, `rg`, `nl -ba`, `sed -n`.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

The `summarisation` part in `msmu` rolls PSM/precursor → peptide → protein (and PTM site) through three public `pp.to_*` entry points (`to_peptide`, `to_protein`, `to_ptm`). It offers the column-wise reductions (`median`/`mean`/`sum`) and two matrix rollups (`median_polish`, `directlfq`); it does not implement classical MaxLFQ or a per-protein robust linear model, and it can fit a peptide-level model via `tl.run_de(modality="peptide")`. Documentation and correctness/all-missing tests are strong; the one gap is that zero-length input is not tested.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| SUM-STD-DOC | ✓ | Each aggregation method is documented with a primary reference and its assumptions. See 1. |
| SUM-UNB-LABELS | ✓ | Summarisation entry points take no group/condition labels and group only by peptide, protein_group or protein_site. See 2. |
| SUM-PRV-LINK | ✓ | The returned MuData retains the peptide modality whose var carries protein_group, so each protein value is traceable to the peptides that produced it. See 3. |
| SUM-STD-TEST | ✗ | Correctness (G5.4) and all-missing / single-peptide edge cases (G5.8c) are tested, but zero-length data (G5.8a) is not. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| sum or top-N | found | [`to_protein`/`to_peptide`/`to_ptm`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L206-L271), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L22-L22) |
| median polish or Tukey's median polish | found | [`_median_polish`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L325-L401), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L24-L31) |
| MaxLFQ | not found | |
| robust linear model per protein | not found | |
| peptide-level model without summarisation | found | [`run_de`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L341-L366), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L3-L9) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| directLFQ rollup | [`_directlfq_rollup`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L95-L172) |

# Details

## 1. SUM-STD-DOC: Each method is documented with a primary reference and its assumptions

The summarisation documentation (`docs/how-it-works/summarization.md`) dedicates an "Aggregation methods" section to the two families. It names the column-wise reductions (`median`/`mean`/`sum`) and the matrix rollups, and it gives each matrix rollup a primary published reference and its assumptions: `median_polish` follows R's `stats::medpolish`, the MSstats summarisation (Choi et al. 2014), with the explicit additive model `value = overall + peptide_effect + sample_effect + residual` and the log-space requirement; `directlfq` cites Ammar et al. (2023) and is stated to be a distinct algorithm from classical MaxLFQ. Both rollups are documented as additive / log-space methods that must be applied to log2-transformed data. The References section lists both primary citations.

The G1.0 recommendation (list at least one primary reference from published academic literature) is met: this part cites Choi et al. (2014) and Ammar et al. (2023). G1.3 (clarify statistical terminology) is met: the documentation defines the additive model, the per-peptide "response factor", the Tukey convention "median peptide effect is zero", the "level of a protein's typical peptide", and the log-space assumption. The column-wise reductions (`median`/`mean`/`sum`) are described but do not carry their own dedicated published reference; they are elementary descriptive reductions, so this does not prevent the criterion from being met.

- [summarization.md Aggregation methods](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L18-L31)
- [summarization.md References](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L253-L261)
- [median_polish docstring and implementation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L325-L401)

## 2. SUM-UNB-LABELS: Summarisation does not use group labels

The three public entry points — `to_peptide`, `to_protein`, `to_ptm` — take only `mdata`, `layer`, `agg_method`, `top_n`, `rank_method`, `calculate_q`, and for `to_peptide`/`to_ptm` the purity/modification/multisite arguments. None of them accepts a condition, group, or contrast factor. Inside, `SummarisationPrep` groups by the `col_to_groupby` (peptide, protein_group, protein_site) and `Aggregator.aggregate_quantification`/`aggregate_identification` reduce within those groups only. The `FeatureRanker` ranks features by their own intensity columns, and `SummarisationPrep._make_rank_mask` builds the top-N mask from that ranking. No group label enters the rollup.

- [to_protein signature and grouping](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L206-L290)
- [to_ptm signature](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L337-L346)
- [aggregate_quantification groups by the feature column only](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L661-L688)

## 3. SUM-PRV-LINK: Each protein value keeps the link to the precursors or peptides that produced it

`to_protein` adds a new `protein` modality to the original MuData (`add_modality(mdata=original_mdata, adata=protein_adata, mod_name="protein")`), so the returned container retains the peptide modality alongside the protein one. `infer_protein` (which `to_protein` requires) writes `protein_group` and `peptide_type` into the peptide modality's `.var`. Therefore each protein row can be traced back to the peptides that produced it: the peptides whose `protein_group` equals that protein group. The protein row's `.var` additionally records `count_psm` and `count_stripped_peptide`.

The link is kept at the container level rather than as an explicit peptide-identifier column on the protein row: the protein `.var` stores counts (and PEP/q-value) but not the peptide IDs, so a user must look into the retained peptide modality's `protein_group` column to recover the list. This is a design choice that preserves the link, and it does not contradict the documentation.

- [to_protein adds protein modality to the original MuData](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L319-L333)
- [infer_protein writes protein_group / peptide_type to the peptide var](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_infer_protein.py#L135-L142)
- [protein aggregation stores count columns, not peptide IDs](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L602-L626)

## 4. SUM-STD-TEST: Methods are tested against known results and edge cases

Correctness tests (G5.4) are present and assert expected numerical results: `test_median_polish_additive_matrix_recovers_column_effects` recovers an exactly additive matrix's column effects; `test_median_polish_matches_r_medpolish_when_every_feature_is_shared` checks against the R `medpolish` output on a complete and a gapped matrix; `test_directlfq_rollup_additive_matrix_recovers_column_effects` recovers column effects for the DirectLFQ rollup; `test_feature_ranker_total_intensity` and `test_scorer_best_pep_and_score` test the ranking and PEP aggregation.

The all-`NA` edge case (G5.8c) is tested: `test_median_polish_all_missing_matrix_is_all_nan`, `test_median_polish_fully_missing_sample_is_nan`, `test_directlfq_rollup_all_missing_matrix_is_all_nan`, and `test_directlfq_rollup_fully_missing_sample_is_nan`. The single-peptide edge case is tested: `test_aggregator_quantification_median_polish` and `test_aggregator_quantification_directlfq` both assert that a protein backed by a single peptide takes that peptide's value, and `test_median_polish_single_sample_protein_keeps_its_level` covers the analogous case.

The zero-length data edge case (G5.8a) is not covered: I searched the summarisation tests and the wider preprocessing tests and found no test that passes an empty (zero-row or zero-column) input to `to_peptide`/`to_protein`/`to_ptm` or to `_median_polish`/`_directlfq_rollup`. Since G5.4 and G5.8c are met but G5.8a is not, and there is no "partial" verdict, the criterion is ✗.

- [correctness test vs R medpolish](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_summarisation.py#L160-L180)
- [additive matrix recovery test](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_summarisation.py#L60-L72)
- [all-missing matrix tests](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_summarisation.py#L154-L159)
- [single-peptide aggregator tests](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_summarisation.py#L284-L313)

# Defects noticed

none

# Not run

- none. All evidence is source-traced from the checked-out commit `fafd424cfe6f96e45f34524878d6983b5c4d4d82`; no code was installed or executed.
