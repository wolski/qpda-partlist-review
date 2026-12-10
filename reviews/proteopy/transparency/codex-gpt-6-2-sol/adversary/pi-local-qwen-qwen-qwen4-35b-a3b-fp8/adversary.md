---
title: "proteopy — Transparency: adversary review"
author: "Unspecified (AI-assisted, pi / Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteopy
  part: transparency
  reviewed_report:
    harness: "Codex version unspecified"
    model: GPT-6
  harness: "pi (version unspecified)"
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: TRN-PRV-VALUE
      outcome: "confirmed"
      reason: "Imputation stores a per-value mask in .layers, while filter_var_completeness subsets without a removal record. See 1."
    - criterion: TRN-PRV-STEP
      outcome: "confirmed"
      reason: "Selected metadata (.uns[\"imputation\"], normalization_factors) is stored, but the mask metadata omits zero_to_na and no ordered step-and-parameter record exists. See 2."
    - criterion: TRN-STD-REPRO
      outcome: "confirmed"
      reason: "The pinned README and Sphinx references label the package paper UNPUBLISHED; the COPF tutorial supplies scoped reproduction code. See 3."
  feature_checks:
    - label: "user-invoked imputation diagnostic histogram"
      outcome: "confirmed"
      reason: "intensity_hist(color_imputed=True) overlays Imputed/Measured values at the cited lines. See 4."
    - label: "stored imputation run metadata"
      outcome: "confirmed"
      reason: "impute_downshift writes method, width, downshift, group_by, random_state and counts to .uns[\"imputation\"]. See 5."
    - label: "stored per-sample normalization factors"
      outcome: "confirmed"
      reason: "normalize_median stores a factors table in .uns[\"normalization_factors\"] on both paths. See 6."
    - label: "multi-page PDF plot export"
      outcome: "confirmed"
      reason: "peptide_intensities and box build a matplotlib PdfPages stack when saving multi-protein/multi-key selections. See 7."
  not_run:
    - "ProteoPy and its dependencies were not installed and no tool code, tests or notebooks were executed, per adversary discipline; all checks are source-only at the pinned commit."
    - "The report's Defects noticed entries were not re-verified in full; only the AGENTS.md text was opened (as required by the untrusted-data rule)."
    - "The reviewed report's author and exact Codex harness version were not supplied; the session metadata shows Codex CLI 0.174.0 but the report left the version unspecified."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteopy
> Part: transparency
> Components, each to be cloned at the given version:
> - proteopy: https://github.com/UKHD-NP/proteopy at v0.1.1
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: proteopy at `75b031b20837be74f75e3f2be47acb2148a52be7` (tag v0.1.1)
- Session read: the Codex session shows a read-only inspection run — clone of proteopy at v0.1.1, `git rev-parse HEAD`, and read-only greps/`nl`/`sed` over README.md, AGENTS.md, `proteopy/pp/imputation.py`, `proteopy/pp/filtering.py`, `proteopy/pp/normalization.py`, `proteopy/pl/intensities.py`, `proteopy/pl/__init__.py`, `proteopy/pp/__init__.py`, the Sphinx tutorial index and references, `docs/tutorials/*.ipynb` (karayel-2020 and bludau-2021 notebooks), `tests/pp/test_filtering.py` and `tests/tl/test_copro.py`, plus reads of the qpda-review skill files and harness.log. Nothing was installed or executed; no commands wrote to the clone. The session's command list matches the report's Method section, and every evidence link in the report was covered by a command in the session.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

All three verdict checks are confirmed and all four proposed new-feature checks are confirmed; there are no false feature claims. The repository's `AGENTS.md` contains development instructions addressed to developers and LLM-based assistants, which the report itself flagged; the text was treated as data only. No defects were found in the report's evidence handling.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TRN-PRV-VALUE | ✗ | confirmed | Imputation writes a per-value mask to `.layers["imputation_mask_X"]`, but `filter_var_completeness` → `filter_axis` prints a removal count and subsets without retaining which entries were removed. See 1. |
| TRN-PRV-STEP | ✗ | confirmed | `.uns["imputation"]` and `.uns["normalization_factors"]` hold selected metadata, but `zero_to_na` is omitted from the imputation metadata, filtering stores no threshold or step entry, and no ordered step-and-parameter record exists. See 2. |
| TRN-STD-REPRO | not claimed | confirmed | The pinned README and `references.rst` label the ProteoPy paper UNPUBLISHED; no published performance claim was found in the pinned materials, and the COPF tutorial provides scoped reproduction code. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| user-invoked imputation diagnostic histogram | confirmed | `intensity_hist` with `color_imputed=True` overlays "Imputed"/"Measured" values using the mask layer; the parameter is documented at the cited lines. See 4. |
| stored imputation run metadata | confirmed | `_store_downshift_imputation_metadata` writes method, width, downshift, group_by, random_state, n_imputed and pct_imputed to `.uns["imputation"]` on both in-place and copy paths. See 5. |
| stored per-sample normalization factors | confirmed | `normalize_median` builds a factors DataFrame (shift or scale, optional batch column) and stores it in `.uns["normalization_factors"]` in both branches. See 6. |
| multi-page PDF plot export | confirmed | `peptide_intensities` (multi-protein) and `box` (multi-key) open a `matplotlib.backends.pdf.PdfPages` stack when `save` is given; documented as "a PDF stack". See 7. |

The report's other feature entries have status "unclear" or "not found" and are not checked per the skill.

# Details

## 1. TRN-PRV-VALUE: per-value history after filtering and imputation

Re-verified at the pinned commit. `impute_downshift` builds `miss_mask = ~np.isfinite(Y)` (line 320) and stores it as `.layers["imputation_mask_X"]` (lines 164–166) on both the in-place and the returned object (lines 369–385); the docstring's Returns section documents the mask (lines 250–262). `filter_var_completeness` is a `partial_with_docsig(filter_axis, axis=1, ...)` (lines 213–218); `filter_axis` computes `mask_filt`, prints `"{n_removed} {axis_name} removed"`, then calls `_inplace_subset_obs/_var` or subsets the object (lines 142–163). No mask, layer or `uns` entry records the removed entries, and the test `test_filter_axis_var_min_fraction` only asserts surviving variable names (lines 483–498). The report's ✗ verdict stands; the session's commands opened every cited range.

- [Imputation mask and metadata](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L159-L181)
- [Filtering output](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L142-L163)
- [Completeness entry point](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L213-L218)

## 2. TRN-PRV-STEP: processing steps and parameters

Re-verified. The `.uns["imputation"]` dict (lines 168–181) contains method, width, downshift, group_by, random_state, n_imputed, pct_imputed — and not `zero_to_na`, confirming the report's omission claim. Median normalization stores a per-sample factors table including the factor name and optional batch labels (lines 184–190, 200–211). `filter_axis` stores nothing at all. The README claim "all processing steps tracked in a single object" is at lines 41–44. The karayel-2020 notebook calls `pr.pl.intensity_box_per_sample` around normalization (lines 727, 777) and `pr.pl.intensity_hist` after `pr.pp.impute_downshift` (lines 814, 861, 868), i.e. QC is explicit, and a grep over `proteopy/pp`, `proteopy/tl` and `proteopy/pl/__init__.py` found no report-assembly entry point. The ✗ verdict stands.

- [Imputation metadata dict](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L167-L181)
- [Normalization output](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L200-L211)
- [README tracking claim](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L41-L44)

## 3. TRN-STD-REPRO: no claimed publication results

Re-verified. README lines 168–169 cite the ProteoPy paper as "*UNPUBLISHED* (2025)" and lines 182–184 cite Bludau et al. (2021) for the COPF algorithm; `references.rst` repeats the UNPUBLISHED bibtex entry (lines 12–19). The bludau-2021 tutorial contains download (`pr.download.williams_2018`), import (`pr.read.long`), the COPF pipeline (`pr.tl.pairwise_peptide_correlations`, `pr.tl.proteoform_scores`), example plots, and a Summary acknowledging small count discrepancies versus the published figures (e.g. 65 vs 63 proteins). `tests/tl/test_copro.py` asserts equality with rCOPF reference correlations (lines 155–158) and proteoform scores (lines 589–598). With no publication of the package itself, `not claimed` is the right verdict.

- [Package citation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L164-L184)
- [Sphinx references](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/references.rst#L7-L27)
- [Reference score assertions](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/tl/test_copro.py#L589-L595)

## 4. user-invoked imputation diagnostic histogram

`intensity_hist` (defined at line 905) accepts `color_imputed` (line 908); the docstring at lines 941–947 describes overlaying imputed values via a mask layer. The cited lines 1163–1181 build a hue-split histplot with status labels "Imputed"/"Measured" (lines 1135, 1166). The label is neutral and no part-list Transparency row covers a user-invoked imputation histogram ("automated per-step visual QC" is explicitly automated; "per-value filtering and imputation provenance" covers output records, not plots). Confirmed.

- [Documented parameter](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/intensities.py#L941-L947)
- [Overlay implementation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/intensities.py#L1163-L1181)

## 5. stored imputation run metadata

`_store_downshift_imputation_metadata` (lines 159–181) writes the mask and the `.uns["imputation"]` dict; both the in-place and copy branches call it (lines 369–385). The stored keys match the label. Not covered by an existing part-list Transparency row: the provenance row covers per-value masks, not step parameters. Confirmed.

- [Metadata writer](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L159-L181)

## 6. stored per-sample normalization factors

`normalize_median` builds `factors_df` with `sample_index` and `shift_log`/`scale_linear` plus an optional per-batch column (lines 184–190) and stores it as `.uns["normalization_factors"]` in both branches, returning it when not in place (lines 200–211). The docstring documents per-sample factors as an output (lines 53–54). Confirmed.

- [Factors storage](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L200-L211)
- [Documented output](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L49-L54)

## 7. multi-page PDF plot export

`peptide_intensities` opens `PdfPages(save_path)` when more than one protein is saved (lines 353–355) and writes each figure with `pdf_pages.savefig` (lines 506–512); `box` does the same for multi-key selections (lines 2195–2200). The docstring at lines 96–98 states "Multi-protein selections are written to a PDF stack". This is figure export, not an analysis report, so it does not duplicate the "analysis report (HTML or PDF)" row. Confirmed.

- [PDF export implementation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/intensities.py#L505-L512)
- [Documented PDF stack](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/intensities.py#L94-L100)

# Not run

- ProteoPy and its dependencies were not installed and no tool code, tests or notebooks were executed, per adversary discipline; all checks are source-only at the pinned commit.
- The report's Defects noticed entries were not re-verified in full; only the AGENTS.md text was opened (as required by the untrusted-data rule). AGENTS.md contains development guidelines addressed to developers and LLM-based assistants; no adversarial instructions were found.
- The reviewed report's author and exact Codex harness version were not supplied; the session metadata shows Codex CLI 0.174.0 but the report left the version unspecified.