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
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: TRN-PRV-VALUE
      outcome: "confirmed"
      reason: "No per-value provenance exists; the cited flag/impute code matches the description. See 1."
    - criterion: TRN-PRV-STEP
      outcome: "confirmed"
      reason: "No step/parameter record is attached to the output; the cited lines match. See 2."
    - criterion: TRN-STD-REPRO
      outcome: "confirmed"
      reason: "Study and supplementary notebooks with downloadable data exist as cited; all cited lines verified. See 3."
  feature_checks:
    - label: "quality-control metrics recorded with the data"
      outcome: "confirmed"
      reason: "calculate_qc_metrics exists at the cited lines and writes QC metrics into adata.obs/var; documented in api.md. See 4."
  not_run:
    - "Did not check whether the external data URLs in src/alphapepttools/data/datasets.yaml are live; only read-only inspection was allowed."
    - "Did not run the study/supplementary notebooks to confirm they reproduce the preprint results; the tool's code is never executed."
    - "Did not access the associated preprint to confirm which results it claims and whether the notebooks cover all of them."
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
- Session read: pi session; reviewer cloned the repo, then read/grepped only: skill files (SKILL.md, partlist.md, report-template.md, general.md G1.5), README.md, docs (index.md, tutorials.md, references.md, references.bib, api.md), source (`__init__.py`, pp/data.py, pp/impute.py, pp/transform.py, pp/__init__.py, io/anndata_factory.py, metrics/__init__.py, metrics/sample_and_feature_level.py, metrics/feature_level.py, tl/embeddings.py via grep output, tl/plot_data_handling.py via grep output, pl/__init__.py, pl/plots.py, pl/figure.py, _decorator.py, data/datasets.py, data/datasets.yaml, data_handler.py), tests (pp/test_data.py), CHANGELOG.md, and the study/supplementary notebooks parsed with `python3 -c` (JSON/markdown printing only). Nothing of the tool was installed or executed; no repository file was modified (`git status --short` clean at the end).
- Prompt check: passed — "passed: the session's first user message equals the rendered prompt"

# Headline

All three verdicts are confirmed (two "not claimed", one ✓) and the one proposed new feature is confirmed; no false feature claims were found. Every cited evidence link resolves to the claimed code at the pinned commit, and the session shows the reviewer opened or grepped the content of every cited range. The only limitation, which the report itself records, is that the preprint and the external data URLs could not be checked.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TRN-PRV-VALUE | not claimed | confirmed | No mechanism records per-value observed/filtered/imputed history; cited lines match. See 1. |
| TRN-PRV-STEP | not claimed | confirmed | No step/parameter record attached to the output; `adata.uns` holds analysis results only. See 2. |
| TRN-STD-REPRO | ✓ | confirmed | Study and supplementary notebooks with downloadable data reproduce the publication analyses, as documented. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| quality-control metrics recorded with the data | confirmed | `calculate_qc_metrics` at the cited lines computes and stores QC metrics in `adata.obs`/`adata.var`; documented in api.md; not covered by any existing transparency row. See 4. |

# Details

## 1. TRN-PRV-VALUE: per-value history is not recorded

I re-checked the cited ranges at the pinned commit. `filter_data_completeness` (starting at L1048) with `action="drop"` subsets the matrix and returns a copy without recording dropped values; with `action="flag"` it writes one boolean column `passed_threshold_missing_values` into `adata.var` (L1215–L1223 shows the drop/flag branch and the log line) — a per-feature flag, not per-value provenance. `_impute_gaussian` (L20–L71) samples values directly into `data[na_row_idxs, i]` and returns the array; the public `impute_gaussian` assigns the result to `adata.X` or a layer without adding a mask or provenance column. `detect_special_values` (transform.py L17–L88) returns a boolean mask to the caller and does not store it in the object. I also searched the repository for any other provenance/mask mechanism (the session's greps for `provenance`, `mask`, `history`, `reproduc`); none records per-value history. The session shows the reviewer opened data.py, impute.py and transform.py in full, so every cited link was read. The verdict "not claimed" is supported by the design, not by a probe or defect.

- [filter_data_completeness, pp/data.py L1048–L1228](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1048-L1228)
- [flag/drop branch, pp/data.py L1215–L1223](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1215-L1223)
- [_impute_gaussian, pp/impute.py L20–L71](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L20-L71)
- [impute_gaussian assigns to X/layer, pp/impute.py L75–L184](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L75-L184)
- [detect_special_values, pp/transform.py L17–L88](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/transform.py#L17-L88)

## 2. TRN-PRV-STEP: processing steps and parameters are not recorded

The cited lines match at the pinned commit: `feature_level.py` L380–L388 stores analysis metrics under `adata.uns["metrics"]` (`adata.uns = _set_nested_dict(...)` at L388), and `tl/embeddings.py` L174–L184 stores PCA variance under `adata.uns[variance_key]` — analysis results, not a processing history. The study_03 notebook quotes at the cited lines confirm that reconstructing steps is a manual notebook practice ("we store the intermediate results in the `anndata.AnnData.layers` attribute" at L342; the manual `adata.layers["raw"] = adata.X.copy()` at L373–L374 after a `filter_data_completeness` call). The session never opened `tl/embeddings.py` with a read, but its grep for `\.uns|adata\.uns|uns\[` printed the exact cited lines 174 and 184, so the content of the cited range was examined. No step/parameter record attached to the output was found anywhere in the repository. The verdict "not claimed" is supported.

- [metrics stored in adata.uns, metrics/feature_level.py L380–L388](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/metrics/feature_level.py#L380-L388)
- [PCA variance stored in adata.uns, tl/embeddings.py L174–L184](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/embeddings.py#L174-L184)
- [study_03 manual layer copies](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_03_biomarker_skin.ipynb#L342)

## 3. TRN-STD-REPRO: code to reproduce the publication results is available

All cited lines match at the pinned commit. `docs/tutorials.md` L5–L35 lists the five end-to-end study notebooks (study_01–study_05) plus two supplementary notebooks. study_01 fetches its data via `apt.data.get_data("bader2020_full_diann", ...)` at L222–L226; supplementary_02 fetches the 9 GB PCA-N dataset via `apt.data.get_data("albrecht_pcan", ...)` at L56 with the warning "Careful! It's a 9GB report". `datasets.yaml` declares `bader2020_full_diann` (L48–L55), `pelsa_report_diann` (L94–L99) and `albrecht_pcan` (L140–L147) with URLs and citations. The notebooks are listed in the documentation and consume data through the documented `apt.data.get_data` entry point, so the design satisfies G1.5's requirement that the code needed to reproduce the results be included. The reviewer correctly limited itself: it could not run the notebooks nor confirm the preprint's exact claims, and both limits are recorded under Not run. The ✓ is supported by the documented design.

- [docs/tutorials.md L5–L35](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/tutorials.md#L5-L35)
- [study_01 data download, study_01_biomarker_csf.ipynb L222–L226](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_01_biomarker_csf.ipynb#L222-L226)
- [supplementary_02 data download, supplementary_02_scalability-demo_PCAn.ipynb L56](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/supplementary/supplementary_02_scalability-demo_PCAn.ipynb#L56)
- [albrecht_pcan in datasets.yaml L140–L147](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/data/datasets.yaml#L140-L147)
- [bader2020_full_diann in datasets.yaml L48–L55](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/data/datasets.yaml#L48-L55)
- [pelsa_report_diann in datasets.yaml L94–L99](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/data/datasets.yaml#L94-L99)

## 4. New feature: quality-control metrics recorded with the data

`calculate_qc_metrics` exists at the pinned commit, `src/alphapepttools/metrics/sample_and_feature_level.py` L212–L241: it computes total intensity, number of detected features and fraction complete per observation and per feature, and stores them in `adata.obs`/`adata.var` (the docstring lists the exact columns). The documentation link `docs/api.md` L56–L66 lists `metrics.calculate_qc_metrics` in the Metrics section. The label is neutral and accurate: the metrics are recorded with the data (on the AnnData object). It is not a duplicate of any transparency feature row: "per-value filtering and imputation provenance" records value histories (different), "automated per-step visual QC" generates visual checks (metrics are numeric, not visual), and "analysis report (HTML or PDF)" produces a report document (different). The session shows the reviewer opened the implementation (read at offset 212) and api.md (read plus `nl` of L56–L68). Confirmed.

- [calculate_qc_metrics, metrics/sample_and_feature_level.py L212–L241](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/metrics/sample_and_feature_level.py#L212-L241)
- [documentation, docs/api.md L56–L66](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L56-L66)

# Not run

- Did not check whether the external data URLs in `src/alphapepttools/data/datasets.yaml` are live/accessible; only read-only inspection was allowed, no downloads.
- Did not run the study/supplementary notebooks to confirm they reproduce the preprint results; the tool's code is never executed.
- Did not access the associated preprint to confirm exactly which results/performance claims it makes and whether the repository notebooks cover all of them.