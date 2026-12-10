---
title: "msmu — Summarisation: adversary review"
author: "wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: msmu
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
      reason: "The Aggregation methods section documents both rollup families with primary references (Choi 2014, Ammar 2023), the additive model and the log-space requirement. See 1."
    - criterion: SUM-UNB-LABELS
      outcome: "confirmed"
      reason: "to_peptide, to_protein and to_ptm take no condition/group argument and aggregate_quantification groups only by peptide, protein_group or protein_site. See 2."
    - criterion: SUM-PRV-LINK
      outcome: "confirmed"
      reason: "to_protein adds the protein modality onto the original MuData, so the peptide modality with its protein_group var column is retained and the protein var stores counts, not peptide IDs. See 3."
    - criterion: SUM-STD-TEST
      outcome: "confirmed"
      reason: "Correctness (G5.4) and all-missing/single-peptide tests (G5.8c) exist; no test passes zero-length data to any summarisation entry point or rollup, so G5.8a is untested and the ✗ stands. See 4."
  feature_checks:
    - label: sum or top-N
      outcome: "confirmed"
      reason: "agg_method='sum' is accepted at all three entry points and top_n/rank_method restrict the rollup; the YAML evidence link points to a nonexistent filename but the claim is true at the cited lines. See 5."
    - label: median polish or Tukey's median polish
      outcome: "confirmed"
      reason: "_median_polish (L325–L401) fits Tukey's additive model and is wired as agg_method='median_polish' in to_protein/to_ptm; the documentation describes it. See 5."
    - label: peptide-level model without summarisation
      outcome: "confirmed"
      reason: "run_de takes an arbitrary modality, and docs/how-it-works/dea.md states the analysis compares protein or peptide abundance; no test uses modality='peptide', but the documented capability exists. See 5."
    - label: directLFQ rollup
      outcome: "confirmed"
      reason: "_directlfq_rollup (L95–L172) implements the Ammar et al. DirectLFQ rollup and is offered as agg_method='directlfq'; the label is neutral and no existing part-list row covers it. See 5."
  not_run:
    - "The actual behaviour of the code (e.g. what the rollups return for zero-length input) was not executed; all checks are source-traced at the pinned commit, as required."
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

# Method

- Components cloned: msmu at `fafd424cfe6f96e45f34524878d6983b5c4d4d82` (the `v0.4.5` annotated tag; the clone printed the same warning `refs/tags/v0.4.5 bb13d348… is not a commit!` and checked out this commit)
- Session read: the session (pi JSONL) shows the reviewer read the qpda-review skill, part list and standards, cloned msmu, ran `git rev-parse HEAD` and `git ls-remote --tags`, and then read/grepped only: `msmu/_preprocessing/_summarise.py`, `_summarisation.py`, `_infer_protein.py`, `_utils/_mudata.py`, `msmu/_tools/_dea.py`, `msmu/__init__.py`, `msmu/_preprocessing/__init__.py`, `msmu/msmu.py`, `README.md`, `tests/test_preprocessing_summarisation.py` (and greps over `tests/`), `docs/how-it-works/summarization.md`, `docs/how-it-works/dea.md`, plus greps for empty/zero-length input over `tests/`. No tool code was installed or executed; every file the report cites was opened in the session.
- Prompt check: "passed: the session's first user message equals the rendered prompt" (from input/prompt_check.txt)

# Headline

All four verdicts are confirmed and all four found/new features are confirmed; no false claims were found. Every cited evidence link resolves at the pinned commit except one YAML-level link for the "sum or top-N" feature row, which points to a nonexistent file `msmu/_preprocessing/_summarise.py#L661-L688` (that filename has no lines 661–688); the claim itself is true at the lines the body cites, so the row is confirmed with a citation defect noted in Details 5. The session shows no execution of the tool and no instructions embedded in the repository that would alter review behaviour.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| SUM-STD-DOC | ✓ | confirmed | Both matrix rollups carry primary references (Choi et al. 2014; Ammar et al. 2023), the additive model, the per-peptide response-factor terminology and the log-space requirement; the plain reductions are documented without their own reference, which the reviewer discloses. See 1. |
| SUM-UNB-LABELS | ✓ | confirmed | None of the three entry points accepts a group/condition label; aggregation groups only by peptide / protein_group / protein_site. See 2. |
| SUM-PRV-LINK | ✓ | confirmed | `to_protein` builds on the original MuData (peptide modality retained, its var carries `protein_group`/`peptide_type`), and the protein var stores `count_psm`/`count_stripped_peptide`, not peptide IDs — exactly as the report states. See 3. |
| SUM-STD-TEST | ✗ | confirmed | Correctness tests (incl. vs R `medpolish`) and all-missing/single-peptide tests exist; my independent grep over `tests/` found no zero-length input to any summarisation function, so G5.8a is genuinely untested. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| sum or top-N | confirmed | `agg_method="sum"` accepted by all three entry points; `top_n` + `rank_method` drive `_make_rank_mask` selection; docs L22 lists `sum` as a column-wise reduction. The YAML evidence URL cites `_summarise.py#L661-L688`, a file that does not have those lines — a broken citation, not a false claim (the body cites the correct range). See 5. |
| median polish or Tukey's median polish | confirmed | `_median_polish` exists at L325–L401, implements Tukey's additive model, and is selectable as `agg_method="median_polish"` in `to_protein`/`to_ptm`; docs L24–L31 describe it. See 5. |
| peptide-level model without summarisation | confirmed | `run_de(..., modality=...)` is modality-generic and dea.md L3 states it compares "protein or peptide abundance"; no test exercises `modality="peptide"`, but the criterion is documented design. See 5. |
| directLFQ rollup (new feature) | confirmed | `_directlfq_rollup` (L95–L172) implements Ammar et al. (2023) and is offered as `agg_method="directlfq"`; the label is neutral, and no existing part-list row (sum/top-N, median polish, MaxLFQ) covers it — the docs explicitly state it is distinct from classical MaxLFQ. See 5. |

# Details

## 1. SUM-STD-DOC: documentation of the methods

`docs/how-it-works/summarization.md` L18–L31 ("Aggregation methods") names the column-wise reductions (`median`, `mean`, `sum`, L22) and the two matrix rollups with primary references: `median_polish` → R's `stats::medpolish` / MSstats with the explicit model `value = overall + peptide_effect + sample_effect + residual` (L26), `directlfq` → Ammar et al. (2023), stated distinct from classical MaxLFQ (L27). L31 states the log-space requirement. L35–L51 clarify the response-factor terminology, the Tukey zero-effect convention and the "typical peptide" level. The References section (L253–L261) lists both papers with DOIs. G1.0 and G1.3 are met as claimed; the absence of a dedicated reference for median/mean/sum is disclosed by the reviewer and reasonable.

- [summarization.md Aggregation methods](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L18-L31)
- [summarization.md References](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L253-L261)

## 2. SUM-UNB-LABELS: no group labels in summarisation

The signatures of `to_peptide` (L41–L49), `to_protein` (L206–L214) and `to_ptm` (L337–L346) contain only `mdata`, `layer`, `agg_method`, `top_n`, `rank_method`, `calculate_q`, and purity/modification/multisite arguments — no condition, group or contrast factor. `SummarisationPrep` sets `_col_to_groupby` to `peptide`, `protein_group` or `protein_site` (L584, L616, L639), and `aggregate_quantification` (L661–L688) groups by that column only; the matrix rollups are applied per group. `FeatureRanker` ranks features by their own intensity columns within the group. The verdict ✓ is supported.

- [to_protein signature](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L206-L224)
- [aggregate_quantification groups by col_to_groupby only](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L661-L688)

## 3. SUM-PRV-LINK: protein values stay traceable

`to_protein` copies the input and returns `add_modality(mdata=original_mdata, adata=protein_adata, mod_name="protein")` (L319–L333), so the peptide modality is retained in the returned MuData. `_annotate_modality_with_mapping` in `_infer_protein.py` writes `protein_group` and `peptide_type` into the peptide modality's `.var` (L135–L142). The protein-level `_id_agg_dict` stores `count_psm` (sum) and `count_stripped_peptide` (nunique), not peptide IDs (`_summarisation.py` L615–L626). The report's account — link kept at container level, counts not IDs — matches the code exactly.

- [to_protein adds the protein modality to the original MuData](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L319-L333)
- [infer_protein writes protein_group and peptide_type to the peptide var](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_infer_protein.py#L135-L142)
- [protein aggregation stores counts, not peptide IDs](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L615-L626)

## 4. SUM-STD-TEST: edge-case coverage, G5.8a untested

The cited tests all exist and assert what the report claims: `test_median_polish_matches_r_medpolish_when_every_feature_is_shared` (L160–L170) checks stored R `medpolish` values on a complete and a gapped matrix; `test_median_polish_additive_matrix_recovers_column_effects` (L60–L72) recovers column effects of an additive matrix; `test_median_polish_all_missing_matrix_is_all_nan` (L154–L157) and the three directlfq missing-data tests cover G5.8c; `test_aggregator_quantification_median_polish` / `test_aggregator_quantification_directlfq` (L284+, L364+) cover the single-peptide case. For G5.8a I independently grepped all of `tests/` for empty/zero-shape inputs; the only empty-input test (`test_preprocessing_missingness.py` L121) targets a different function, and no test passes a zero-row or zero-column frame to `to_peptide`/`to_protein`/`to_ptm`, `_median_polish` or `_directlfq_rollup` (`test_median_polish_ignores_fully_missing_features` adds all-NaN *rows* to a non-empty matrix, not zero-length data). The ✗ verdict stands.

- [correctness test vs R medpolish](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_summarisation.py#L160-L170)
- [all-missing matrix test](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_summarisation.py#L154-L157)

## 5. Features: implementations, evidence links and documentation

- **sum or top-N**: `"sum"` is a valid `agg_method` in all three entry-point signatures; `top_n`/`rank_method` are wired into `SummarisationPrep.rank_tuple` (e.g. `_summarise.py` L103–L108) and drive the rank mask; docs L22 documents `sum`. Citation defect: the report's YAML `evidence` URL is `.../_summarise.py#L661-L688`, but `msmu/_preprocessing/_summarise.py` is far shorter than 661 lines and the cited lines actually live in `_summarisation.py`; the session shows the reviewer read the correct range (message 85, `nl -ba _summarisation.py | sed -n '540,690p'`), so the claim is true and only the link is broken.
- **median polish**: `_median_polish` at L325–L401 implements Tukey's sweep with R `medpolish` convergence semantics; registered in `MATRIX_ROLLUP_FUNCTIONS` (L407–L410) and reachable via `agg_method="median_polish"` in `to_protein`/`to_ptm`; docs L24–L31 describe it. Confirmed.
- **peptide-level model without summarisation**: `run_de` (`_dea.py` L341–L366) takes `modality: str` with no protein-only restriction, and `docs/how-it-works/dea.md` L3 states the analysis compares "protein or peptide abundance". No test greps found exercise `modality="peptide"` (the reviewer's own greps at messages 56/59 concur), but the capability is documented design, so the row is confirmed.
- **directLFQ rollup (new feature)**: `_directlfq_rollup` (L95–L172) calls `directlfq_estimation.calculate_peptide_and_protein_intensities` per group and is exposed as `agg_method="directlfq"`; docs L27 and the References section document it. The label is neutral; the part-list rows "sum or top-N", "median polish" and "MaxLFQ" do not cover it, and the documentation itself stresses DirectLFQ is distinct from MaxLFQ, so it is not a duplicate.

- [_summarise.py to_peptide signature](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L41-L49)
- [_summarisation.py _directlfq_rollup](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L95-L115)
- [_dea.py run_de signature](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L341-L366)
- [dea.md protein or peptide abundance](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L3-L9)

# Not run

- Runtime behaviour of the summarisation code (including what the rollups actually return for zero-length input) was not executed, per the skill's no-execution rule; all checks are source-traced at commit `fafd424cfe6f96e45f34524878d6983b5c4d4d82`.