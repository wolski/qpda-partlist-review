---
title: "proteopy — transparency: adversary review"
author: "qpda adversary run (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteopy
  part: transparency
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: TRN-PRV-VALUE
      outcome: "confirmed"
      reason: "Imputation provenance exists but filtering provenance and raw pre-normalisation values are not recorded; no counter-evidence found elsewhere in the code. See 1."
    - criterion: TRN-PRV-STEP
      outcome: "confirmed"
      reason: "Only imputation records its parameters; normalisation, filtering, quantification and import record nothing or only partial metadata, as the cited lines show. See 2."
    - criterion: TRN-STD-REPRO
      outcome: "confirmed"
      reason: "The cited tutorials are shipped, indexed, and contain the claimed reproduction statements; the ProteoPy paper is indeed marked UNPUBLISHED. See 3."
  feature_checks: []
  not_run:
    - "The report contains no feature entries with status \"found\" and no new features, so no feature claims were checked (scope.json lists no feature labels)."
    - "Could not execute the package or the tutorial notebooks; per the skill the tool's code must not be run, so the reproduced numbers (e.g. Bludau 2021: 65 vs 63 proteins) remain source-traced only."
    - "Could not verify that the tutorial notebooks run end-to-end on current dependencies; only their sources were inspected."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: proteopy
> Part: transparency
> Components, each to be cloned at the given version:
> - proteopy: https://github.com/UKHD-NP/proteopy at v0.1.1
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: proteopy at 75b031b20837be74f75e3f2be47acb2148a52be7 (`git clone --depth 1 --branch v0.1.1`; the annotated tag resolves to this commit, confirmed with `git -C src/proteopy rev-parse HEAD`).
- Session read: the review session (pi JSONL, 94 tool calls) shows the reviewer read the qpda-review skill and its references, cloned the repo, and then performed read-only inspection only: it read README.md, pyproject.toml, proteopy/pp/{filtering,imputation,normalization,quantification}.py, proteopy/pl/intensities.py, proteopy/read/{__init__,long}.py, proteopy/utils/anndata.py, proteopy/tl/stat_tests.py (partial), docs/sphinx/source/{index.rst,tutorials/index.rst,api/pl.rst}, and grepped/sed-viewed the two tutorial notebooks and AGENTS.md. Every evidence link cited in the report was opened by the session. No installation or execution of the tool appears in the session.
- Prompt check: "passed: the session's first user message equals the rendered prompt" (input/prompt_check.txt).

# Headline

All three verdicts are confirmed: the two ✗ verdicts (per-value history, per-step parameter recording) survive counter-searches of the codebase, and the ✓ verdict (reproducibility code) is supported by the shipped, indexed tutorial notebooks. No feature claims were checked because the report contains no "found" features and no new features. The prompt check passed and the session shows no execution of the tool. Note: the repository contains an `AGENTS.md` "Repository Guidelines" document addressed to developers and LLM-based assistants; its instructions were not followed by either session, per the skill.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TRN-PRV-VALUE | ✗ | confirmed | Imputation mask and run metadata exist, but no filtering provenance and no automatic raw-value retention anywhere in the package. See 1. |
| TRN-PRV-STEP | ✗ | confirmed | Cited lines show imputation records full parameters, normalisation only factors, DE only result slots, and filtering/quantification/import record nothing. See 2. |
| TRN-STD-REPRO | ✓ | confirmed | Both cited tutorial notebooks exist in the repo, are listed in the tutorials index, and contain the claimed reproduction statements; the paper citation is marked UNPUBLISHED. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| (none) | — | The report has no feature entries with status "found" and no new features; scope.json lists no feature labels. |

# Details

## 1. TRN-PRV-VALUE: imputation provenance yes, filtering/raw provenance no

Verified against the pinned commit. `impute_downshift` writes `target.layers["imputation_mask_X"]` (True where imputed) and `.uns["imputation"]` with method, width, downshift, group_by, random_state, n_imputed, pct_imputed (imputation.py L159-181), and the docstring/Returns section document this (L214-262). The filtering functions only print counts of removed items (`print(f"{n_removed} {axis_name} removed")` at filtering.py L149-151; L289-304 for `filter_proteins_by_peptide_count`) and subset obs/var in place without recording what was dropped. `normalize_median` stores only `.uns["normalization_factors"]` (normalization.py L200-209), and the imputation docstring example has the user store `adata.layers["raw"] = adata.X` by hand (L286-289). Counter-search: grepping all `layers[` writes and `.uns` writes in `proteopy/` found no filtering-mask storage and no automatic raw-layer retention beyond what the report describes. The ✗ verdict stands.

- [imputation mask and metadata written](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L159-L181)
- [filtering prints counts only](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L149-L158)
- [normalisation stores only factors](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L200-L209)

## 2. TRN-PRV-STEP: partial per-step recording only

Every cited range shows what the report says. Imputation stores its full parameter set in `.uns["imputation"]` (imputation.py L167-181). `normalize_median` stores only per-sample/per-batch factors, not its own parameters (normalization.py L200-209). `differential_abundance` stores result DataFrames in `.varm` under a slot key `method;group_by;design[;layer]` (stat_tests.py L978-989) — the key encodes no alpha, correction method, space or fill_na. Filtering prints counts only (filtering.py L149-158). The read path builds the AnnData with `X`, `obs`, `var` only (`_finalize_adata`, read/long.py L368-392); I additionally checked `read/diann.py`, which likewise constructs `ad.AnnData(X=..., obs=..., var=...)` (L373, L589) with no source/version metadata in `.uns`, so the report's claim holds for both import paths. Counter-search for any per-step log or history mechanism in `.uns` found only clustering-result storage, not processing provenance. The ✗ verdict stands.

- [imputation parameters in .uns](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L167-L181)
- [DE results in varm with encoded slot key](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L978-L989)
- [read builds AnnData with X/obs/var only](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L368-L392)

## 3. TRN-STD-REPRO: tutorials shipped and indexed

The ProteoPy paper citation in README.md L169 and docs/sphinx/source/index.rst L110 is marked `UNPUBLISHED` (2025), so there are no published performance claims from the tool's own publication; the report's reading that the associated claims are the reproduction of cited workflows is reasonable. The Bludau et al. 2021 notebook states at L2284-2290 that COPF identified 65 proteins with proteoform groups comparable to the 63 in the original study and reproduces the tissue-specific assignments; the Karayel et al. 2020 notebook states at L1303-1306 that ProteoPy reproduces the key data-processing steps. Both notebooks are shipped under `docs/tutorials/` and listed in `docs/sphinx/source/tutorials/index.rst` L10-12, and the Bludau notebook sets `random.seed(42)` for reproducibility (L55-56). All four cited ranges were verified at the pinned commit. The ✓ verdict stands, subject to the caveat (also in the report's Not run) that the notebooks were not executed.

- [Bludau reproduced-results summary](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/bludau-2021_tissue-specific-proteoform-inference-across-five-mouse-organs.ipynb#L2284-L2290)
- [Karayel reproduce-processing-steps claim](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L1303-L1306)
- [tutorials index lists both notebooks](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/tutorials/index.rst#L10-L12)

# Not run

- No feature claims checked: the report has no "found" features and no new features, and scope.json lists no feature labels.
- The tool and its notebooks were not executed (per the skill), so the reproduced numbers claimed in the tutorials (e.g. 65 vs 63 proteins) and end-to-end runnability on current dependencies remain source-traced only.
- The report's three "Defects noticed" items were not part of the scope (scope.json lists only criteria); I spot-checked their cited lines (README.md L43-44, intensities.py L954, AGENTS.md L1-8) and they show what the report says, but no formal defect verification was performed.