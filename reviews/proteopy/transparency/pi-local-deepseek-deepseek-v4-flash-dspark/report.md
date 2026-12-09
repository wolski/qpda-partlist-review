---
title: "proteopy — transparency: AI-assisted part review"
author: "AI reviewer (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: proteopy
  part: transparency
  components:
    - name: proteopy
      repository: https://github.com/UKHD-NP/proteopy
      version: v0.1.1
      commit: 75b031b20837be74f75e3f2be47acb2148a52be7
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: TRN-PRV-VALUE
      verdict: "✗"
      reason: "Imputed values are marked in an imputation mask, but filtered features/samples and raw pre-normalisation values are not recorded. See 1."
    - criterion: TRN-PRV-STEP
      verdict: "✗"
      reason: "Only some processing steps record their parameters; normalisation, filtering, quantification and import record nothing or only partial metadata. See 2."
    - criterion: TRN-STD-REPRO
      verdict: "✓"
      reason: "Tutorial notebooks that reproduce the cited workflows (Bludau et al. 2021, Karayel et al. 2020) are included in the repository. See 3."
  features:
    - label: per-value filtering and imputation provenance
      status: "unclear"
      implementation: "pr.pp.impute_downshift (writes .layers['imputation_mask_X'] and .uns['imputation'])"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L159-L181"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L214-L262"
      note: "Per-value imputation provenance is implemented and documented (imputation_mask_X), but the row also covers filtering provenance, which the tool does not offer: its filters remove whole features/samples and only print counts, so no per-value filtering provenance is recorded. The row is therefore only partly met."
    - label: automated per-step visual QC
      status: "not found"
    - label: analysis report (HTML or PDF)
      status: "not found"
  new_features: []
  defects:
    - summary: "README claims all processing steps are tracked in a single object, but the implementation records metadata only for some steps (imputation parameters, normalisation factors, DE varm keys), not a per-step log for every step."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L43-L44"
    - summary: "The intensity_hist docstring references copro.utils.array.is_log_transformed, but the package module is proteopy.utils.array."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/intensities.py#L954"
    - summary: "AGENTS.md contains a 'Repository Guidelines' document addressed to developers and LLM-based assistants, including agent-directed instructions."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/AGENTS.md#L1-L8"
  not_run:
    - "Could not execute the package or the tutorial notebooks to confirm that the reproduced numbers claimed (e.g. Bludau et al. 2021: 65 vs 63 proteins) are actually produced; per the skill the tool must not be run, so this is only source-traced."
    - "Could not verify that the tutorial notebooks run end-to-end on current dependencies; only the notebook sources were inspected."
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

# Skill

qpda-review, from local plugin (`<repository>/skills/qpda-review`). No git commit known for the skill; the part list, standards and report template live under its `references/`.

# Method

- Components cloned: `proteopy` at commit `75b031b20837be74f75e3f2be47acb2148a52be7`. The tag `v0.1.1` is an annotated tag; `git clone --depth 1 --branch v0.1.1` reported `refs/tags/v0.1.1 ... is not a commit!` and checked out the underlying commit, confirmed by `git -C src/proteopy rev-parse HEAD` → `75b031b20837be74f75e3f2be47acb2148a52be7` and `git -C src/proteopy log -1 --format='%H %s'` → `75b031b20837be74f75e3f2be47acb2148a52be7 Bump version: 0.1.0 → 0.1.1`.
- Commands run, verbatim, with exit status:
  - `git clone --depth 1 --branch v0.1.1 https://github.com/UKHD-NP/proteopy src/proteopy` → exit 0
  - `git -C src/proteopy rev-parse HEAD` → exit 0
  - `git -C src/proteopy log -1 --format='%H %s'` → exit 0
  - `git -C src/proteopy tag -n1 v0.1.1` → exit 0
  - read-only inspection only: `ls`, `find`, `grep`, `rg`, `nl -ba`, `sed -n`, `wc -l`, `head`, `cat`.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repository were modified.

# Headline

ProteoPy is an AnnData-based Python framework for quantitative proteomics. For the transparency part it records per-value imputation provenance (a `.layers["imputation_mask_X"]` mask plus `.uns["imputation"]` run metadata) and exposes a family of manual QC plotting functions, but it does not keep a comprehensive per-step parameter log or per-value filtering provenance, and it produces no HTML/PDF analysis report. The tutorial notebooks reproduce the published workflows the tool cites, which satisfies the reproducibility standard, but the README's claim that all processing steps are tracked in one object is not borne out by the code.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TRN-PRV-VALUE | ✗ | Only imputed values are marked (imputation mask); filtered features/samples and raw pre-normalisation values are not recorded. See 1. |
| TRN-PRV-STEP | ✗ | Only some steps record metadata; imputation records its parameters, but normalisation records only factors (not parameters), and filtering, quantification and import record nothing. See 2. |
| TRN-STD-REPRO | ✓ | Tutorial notebooks reproducing the cited published workflows are included in the repository. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| per-value filtering and imputation provenance | unclear | [pr.pp.impute_downshift](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L159-L181), [documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L214-L262) — imputation provenance is recorded, but per-value filtering provenance is not (filters drop whole features/samples and only print counts), so the combined row is only partly met. |
| automated per-step visual QC | not found | |
| analysis report (HTML or PDF) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| (none) | |

# Details

## 1. TRN-PRV-VALUE: per-value history (observed, filtered, imputed)

The tool's value-modifying step, imputation, records per-value provenance. `impute_downshift` writes a boolean mask to `.layers["imputation_mask_X"]` (True where a value was imputed) and stores run metadata in `.uns["imputation"]`; the observed values are the complement of the mask. This is documented in the function docstring and in the Returns section.

However, the design does not record each value's full history. The filtering functions (`filter_axis`, `filter_proteins_by_peptide_count`, `filter_samples_by_category_count`, `remove_zero_variance_vars`, `remove_contaminants`) remove whole features or samples and only print how many were removed; they do not record which features/samples were dropped, so there is no filtering provenance. Raw (pre-normalisation) intensities are not retained automatically either — the imputation docstring example has the user store `adata.layers["raw"] = adata.X` by hand, and `normalize_median` writes only `adata.uns["normalization_factors"]`, not the raw matrix. Because filtering provenance and raw values are absent, the output does not record each value's history as the criterion requires.

- [imputation mask and metadata written](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L159-L181)
- [documentation of the mask and metadata](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L214-L262)
- [filter_axis prints counts but does not record removed items](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L149-L158)
- [filter_proteins_by_peptide_count prints counts only](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L289-L304)
- [normalise_median records only factors, not the raw matrix](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L200-L209)
- [example storing raw layer by hand](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L286-L289)

## 2. TRN-PRV-STEP: each processing step and its parameters recorded

The tool records run metadata for some steps but not for all, and not always the parameters. `impute_downshift` stores a full parameter set in `.uns["imputation"]` (method, downshift, width, group_by, random_state, n_imputed, pct_imputed). `normalize_median` stores per-sample factors in `.uns["normalization_factors"]` but not its own parameters (`log_space`, `target`, `batch_id`, `fill_na`, `zeros_to_na`). `differential_abundance` stores results in `adata.varm` with a slot key that encodes method, group_by, design and layer, but not `alpha`, `multitest_correction`, `space` or `fill_na`. The filtering and quantification functions record nothing, and the read/import path builds the AnnData with only `X`, `obs` and `var` (no source/version/input-file metadata). Consequently not each processing step and its parameters are recorded with the output.

- [imputation parameters stored in .uns](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L167-L181)
- [normalisation stores only factors](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L200-L209)
- [filtering records nothing (prints counts only)](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L149-L158)
- [differential_abundance slot key and storage in varm](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L978-L989)
- [read builds AnnData with X/obs/var only, no source metadata](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L368-L392)

## 3. TRN-STD-REPRO: code to reproduce the tool's claimed results

The ProteoPy paper itself is cited as UNPUBLISHED, so there are no published performance claims from ProteoPy's own publication. The tool's associated claims are the reproducibility of the workflows it cites: the tutorial notebook for Bludau et al. (2021) states COPF identified 65 proteins with proteoform groups (comparable to 63 in the original), and reproduces the tissue-specific proteoform assignments, while the Karayel et al. (2020) tutorial states ProteoPy can reproduce the key data-processing steps. Both notebooks are shipped in the repository under `docs/tutorials/` and are listed in the tutorials index, and the Bludau notebook sets a random seed for reproducibility. Per the skill this is judged on the availability of the code, which is present; the notebooks were not executed.

- [Bludau et al. 2021 reproduced-results summary](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/bludau-2021_tissue-specific-proteoform-inference-across-five-mouse-organs.ipynb#L2284-L2290)
- [Karayel et al. 2020 reproduce-processing-steps claim](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L1303-L1306)
- [tutorials index lists both notebooks](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/tutorials/index.rst#L10-L12)
- [random seed set for reproducibility in the Bludau notebook](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/bludau-2021_tissue-specific-proteoform-inference-across-five-mouse-organs.ipynb#L55-L56)

# Defects noticed

- The README claims "Reproducible analyses with all processing steps tracked in a single object", but the implementation records metadata only for some steps (imputation parameters, normalisation factors, DE `varm` keys), not a per-step log for every step: [README.md#L43-L44](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L43-L44).
- The `intensity_hist` docstring references `copro.utils.array.is_log_transformed`, but the package module is `proteopy.utils.array`: [intensities.py#L954](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/intensities.py#L954).
- `AGENTS.md` is a "Repository Guidelines" document that "serves as a reference for developers and LLM-based assistants", containing agent-directed instructions. These were not followed; noted per the skill: [AGENTS.md#L1-L8](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/AGENTS.md#L1-L8).

# Not run

- Could not execute the package or the tutorial notebooks to confirm the reproduced numbers claimed (e.g. Bludau et al. 2021: 65 vs 63 proteins) actually hold; per the skill the tool must not be run, so the G1.5 evidence is source-traced only.
- Could not verify the tutorial notebooks run end-to-end on current dependencies; only the notebook sources were inspected.
- Did not run any tests or any code; no files in the cloned repository were modified.
