---
title: "alphapepttools — Transparency: adversary review"
author: "Wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: alphapepttools
  part: transparency
  reviewed_report:
    harness: Codex
    model: GPT-6
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: TRN-PRV-VALUE
      outcome: "confirmed"
      reason: "Cited ranges match; imputers write only filled data back and no per-value mask or history exists anywhere in src. See 1."
    - criterion: TRN-PRV-STEP
      outcome: "confirmed"
      reason: "Cited ranges match; no ordered step/parameter record exists — .uns is used only for PCA and metrics storage. See 2."
    - criterion: TRN-STD-REPRO
      outcome: "confirmed"
      reason: "README citation, notebook index, and the timed Albrecht ingestion cells all exist as cited. See 3."
  feature_checks:
    - label: "feature-level completeness flags"
      outcome: "confirmed"
      reason: "action=\"flag\" writes a boolean pass column to adata.var as documented; not covered by the per-value provenance row. See 4."
    - label: "stored per-sample normalization factors"
      outcome: "confirmed"
      reason: "normalize(key_added=...) stores one factor per observation in adata.obs as documented; no part-list row covers it. See 5."
  not_run:
    - "The external preprint, remote dataset availability, and claim-by-claim coverage of the publication were not checked, matching the report's own Not run list."
    - "No package code, tests, or notebooks were executed; verification was read-only against the pinned checkout."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: alphapepttools
> Part: transparency
> Components, each to be cloned at the given version:
> - alphapepttools: https://github.com/MannLabs/alphapepttools at v0.5.1
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: alphapepttools at a72c02b051954b2bc63b8b3abf89d58c2fad7445 (tag v0.5.1)
- Session read: Codex JSONL. The session shows the reviewer ran `git clone --depth 1 --branch v0.5.1`, `git rev-parse HEAD`, `git status --short`, `git ls-tree`, and read-only inspection only (`nl`, `sed -n`, `rg`, `cat`, `head`) of the skill files, README, docs, tutorials index, api.md, pp/{data,impute,norm}.py, _decorator.py, pl/{figure,plots}.py, tests/pp/{test_data,test_impute}.py, the tutorial and study/supplementary notebooks, and pyproject.toml, plus a ruby YAML self-check of its own report. Nothing of the tool was installed or executed; no repository file was modified. Every evidence link cited in the report was opened in the session (via sed/rg with context) and every cited range was re-opened here with `nl -ba`.
- Prompt check: passed, quoted from input/prompt_check.txt: "passed: the session's first user message equals the rendered prompt"

# Headline

All three verdicts (TRN-PRV-VALUE ✗, TRN-PRV-STEP ✗, TRN-STD-REPRO ✓) are confirmed against the code at the pinned commit, and both proposed new features are confirmed as accurate, neutral labels not covered by existing part-list rows. No false feature claims were found, and the reviewer's cited ranges all show what the report says they show. The session installed and executed nothing, and no instructions directed at reviewers or AI agents were found in the repository text.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TRN-PRV-VALUE | ✗ | confirmed | Flag mode records whole-feature pass flags; all four imputers replace X/layer with filled data and no per-cell history exists. See 1. |
| TRN-PRV-STEP | ✗ | confirmed | Outputs carry no ordered record of steps and parameters; logging and .uns storage do not amount to such a record. See 2. |
| TRN-STD-REPRO | ✓ | confirmed | Preprint citation, five study plus two supplementary notebooks, and timed dataset ingestion cells exist as cited. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| feature-level completeness flags | confirmed | `action="flag"` adds the documented boolean column to `adata.var`; distinct from the per-value provenance row. See 4. |
| stored per-sample normalization factors | confirmed | Per-observation factors are stored under a caller key in `adata.obs` and documented; no existing row covers it. See 5. |

# Details

## 1. TRN-PRV-VALUE: value history gap confirmed

I opened every cited range. `pp/data.py` L1218-L1228 shows the two outcomes of completeness filtering: `drop` returns `adata[:, keep_mask].copy()` and `flag` writes `adata.var[var_colname] = keep_mask` — a per-feature Boolean, not per-value. All four imputers (`impute_gaussian`, `impute_nanmedian`, `impute_knn`, `impute_bpca`) end with the identical write-back at impute.py L179-L184, L294-L299, L451-L456, L575-L580: `adata.X = data` or `adata.layers[layer] = data`, then `return None if inplace else adata`. The test cited at test_impute.py L254-L259 asserts only numeric closeness of the imputed matrix. I also searched the whole `src` tree for any mask, history, or observed/imputed marking (`rg -i 'history|provenance|imputed|was_missing|missing_mask|observed_mask'`): the only `.uns` writes concern PCA variance and metrics storage, and no imputation mask is written to `obs`, `var`, or `layers`. The ✗ verdict is supported.

- [Completeness output](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1218-L1228)
- [Gaussian write-back](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L179-L184)
- [BPCA write-back](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L575-L580)
- [Gaussian imputation assertions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_impute.py#L254-L259)

## 2. TRN-PRV-STEP: processing-step record gap confirmed

The cited ranges match: norm.py L237-L244 shows the normalized data written back and optional `adata.obs[key_added] = norm_factors`; data.py L1218-L1228 shows the flag/drop outcomes plus a `logging.info` message; impute.py L179-L184 shows the Gaussian write-back; tutorial_01 L892-L904 shows the filtering cutoff (`max_missing_fraction=0.25`), imputation, and `n_comps=10` supplied in separate calls. Adversarial search: a repo-wide search for step or parameter recording (`uns[`, `history`, `provenance`, `params`, `record`) found nothing that stores an ordered record of calls and effective parameters; `_decorator.py` is a `deprecated_copy` helper, not a logging or provenance mechanism, and `.uns` usage is limited to PCA embeddings and metrics. The ✗ verdict is supported. The report's defect note also checks out: data.py L1124-L1125 documents `KeyError` for an absent requested group while L1201-L1202 raises `ValueError`.

- [Normalization output](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L237-L244)
- [Tutorial call sequence](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_01_basic_workflow.ipynb#L892-L904)
- [Documented KeyError](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1124-L1125)
- [ValueError raised instead](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1198-L1202)

## 3. TRN-STD-REPRO: reproduction code confirmed

README.md L121-L130 contains the Citation section referencing the bioRxiv preprint (2026). docs/tutorials.md L5-L35 indexes exactly five end-to-end study notebooks and two supplementary notebooks, and all seven files exist under `docs/notebooks/`. In supplementary_02, L37-L56 fetches the Albrecht dataset via `apt.data.get_data("albrecht_pcan", ...)`, L86-L98 is a `%%time`-timed precursor-level `apt.io.read_psm_table` ingestion, and L338-L345 is the timed gene-level ingestion; five `%%time` cells appear in the notebook. These are executable source cells for the documented scalability demonstration, satisfying G1.5 at the code-availability level; the report itself did not (and could not, source-only) verify claim-by-claim coverage against the external preprint. The ✓ verdict is supported.

- [Preprint citation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/README.md#L121-L130)
- [Notebook index](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/tutorials.md#L5-L35)
- [Scalability demonstration dataset](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/supplementary/supplementary_02_scalability-demo_PCAn.ipynb#L37-L56)
- [Timed precursor ingestion](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/supplementary/supplementary_02_scalability-demo_PCAn.ipynb#L86-L98)
- [Timed gene ingestion](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/supplementary/supplementary_02_scalability-demo_PCAn.ipynb#L338-L345)

## 4. feature-level completeness flags: confirmed, not a duplicate

`filter_data_completeness` with `action="flag"` writes `adata.var[var_colname] = keep_mask` (data.py L1221), and the parameter documentation at L1101-L1106 describes exactly this behaviour, so the implementation exists, the evidence lines show it, and the documentation describes it. The label is neutral. Compared with the part list: the existing transparency row "per-value filtering and imputation provenance" covers recording *which individual values* were removed or imputed, whereas this feature records a single per-feature pass flag, a different granularity and capability, so it is not a duplicate of that row. Confirmed.

- [Flag documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1101-L1106)
- [Flag write](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1218-L1221)

## 5. stored per-sample normalization factors: confirmed, not covered by an existing row

`normalize` builds `norm_factors` with one entry per observation (`np.empty(data.shape[0])`, norm.py L229, filled per group at L233) and stores them at `adata.obs[key_added] = norm_factors` when `key_added` is given (L241-L242); the docstring at L155-L156 documents this. The implementation matches the label "per-sample", the evidence and documentation links show it, and the label is neutral. No feature row in the Normalisation part of the part list (choice among methods, centring, quantile, variance-stabilising, robust scaling) nor in Transparency covers storing normalization factors, so it is not a duplicate. Confirmed.

- [key_added documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L155-L156)
- [Factor storage](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L237-L244)

# Not run

- The external preprint, remote dataset availability, and claim-by-claim coverage of the publication were not checked, matching the reviewed report's own Not run list.
- No package code, tests, or notebooks were executed; all verification was read-only inspection of the pinned checkout (a72c02b051954b2bc63b8b3abf89d58c2fad7445).