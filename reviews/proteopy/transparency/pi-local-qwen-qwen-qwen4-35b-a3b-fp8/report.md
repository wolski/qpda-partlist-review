---
title: "proteopy — Transparency: AI-assisted part review"
author: "qpda pipeline operator (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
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
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: TRN-PRV-VALUE
      verdict: "✗"
      reason: "Imputed values are marked per value, but filtered values are never recorded. See 1."
    - criterion: TRN-PRV-STEP
      verdict: "✗"
      reason: "Only imputation records its step parameters; filtering records nothing and normalization and testing record only part of their parameters. See 2."
    - criterion: TRN-STD-REPRO
      verdict: "not claimed"
      reason: "The tool's own publication is unpublished, so no publication performance claims exist to reproduce. See 3."
  features:
    - label: "per-value filtering and imputation provenance"
      status: "unclear"
      implementation: "pr.pp.impute_downshift writes a per-value mask to .layers[\"imputation_mask_X\"] and run metadata to .uns[\"imputation\"] (provenance for imputed values only); no filtering entry point records which values were removed"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L159-L181"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L214-L216"
      note: "The row covers filtering and imputation provenance. The imputation half is found and documented (mask layer plus uns metadata, used by pr.pl.intensity_hist(color_imputed=True) and by the Karayel 2020 tutorial). The filtering half is not found: the filter functions in proteopy/pp/filtering.py only print a removal count and subset the AnnData, without recording which rows or variables were removed or with which parameters. The code therefore only partly matches the row."
    - label: "automated per-step visual QC"
      status: "not found"
    - label: "analysis report (HTML or PDF)"
      status: "not found"
  new_features:
    - label: "visualisation of imputed vs observed values"
      implementation: "pr.pl.intensity_hist with color_imputed=True, which overlays imputed values using the imputation mask layer"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/intensities.py#L1072-L1087"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/intensities.py#L941-L947"
  defects:
    - summary: "README claims 'Reproducible analyses with all processing steps tracked in a single object', but only imputation records its step parameters; filtering records nothing and normalization stores only the computed factors, not the run parameters"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L43-L44"
  not_run:
    - "The tutorial notebooks were read as source (cell sources via line-numbered grep/JSON reads); their stored outputs were not executed or verified against this commit, because nothing of the tool was run."
    - "AGENTS.md (developer/agent-facing documentation) was only searched for transparency-related terms, not read in full."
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

qpda-review, from https://github.com/wolski/qpda-partlist-review at 912e504db7a59dfd339b80b940f5d85af7d351ca.

# Method

- Components cloned: proteopy at 75b031b20837be74f75e3f2be47acb2148a52be7 (tag v0.1.1, an annotated tag whose target commit was checked out)
- Commands run, verbatim, with their exit status:
  - `git clone --depth 1 --branch v0.1.1 https://github.com/UKHD-NP/proteopy src/proteopy` (0)
  - `git -C src/proteopy rev-parse HEAD && git -C src/proteopy rev-parse v0.1.1^{commit} && git -C src/proteopy log --oneline -1` (0)
  - `ls src/proteopy && ls src/proteopy/src` (1 — `src/proteopy/src` does not exist; package lives in `proteopy/`)
  - read-only inspection with `find`, `ls`, `wc`, `grep -n`, `nl -ba`, `cat`, `head` and one `python3 -c` that only parsed the tutorial notebook JSON to read cell sources (all 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

ProteoPy v0.1.1 is an AnnData-based Python library, and its transparency story follows the AnnData container: the one preprocessing step that imputes, `impute_downshift`, records a per-value imputation mask and its run parameters inside the object, and a plotting function can colour imputed values using that mask. Everything else is opaque: the filter functions only print how many rows or variables they removed and discard them, normalization stores its factors but not its parameters, and the differential-abundance function encodes only method, grouping and design into its result key. There is no automated per-step visual QC and no HTML/PDF analysis report; the tool's own paper is unpublished, though the repository does ship tutorials that reproduce the workflows and selected figures of two published datasets. Both provenance criteria are not met; the reproduction criterion is not claimed.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TRN-PRV-VALUE | ✗ | Imputed values are marked per value, but filtered values are never recorded. See 1. |
| TRN-PRV-STEP | ✗ | Only imputation records its step parameters; filtering records nothing and normalization and testing record only part of their parameters. See 2. |
| TRN-STD-REPRO | not claimed | The tool's own publication is unpublished, so no publication performance claims exist to reproduce. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| per-value filtering and imputation provenance | unclear | Imputation provenance is found: [pr.pp.impute_downshift](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L159-L181), [documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L214-L216). No filtering provenance exists: [filter_axis prints a count and subsets](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L149-L157). Undecided because the row covers both halves and only the imputation half is provided. |
| automated per-step visual QC | not found | |
| analysis report (HTML or PDF) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| visualisation of imputed vs observed values | [pr.pl.intensity_hist(color_imputed=True)](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/intensities.py#L1072-L1087) |

# Details

## 1. TRN-PRV-VALUE: value history is recorded for imputation only, not for filtering

The criterion asks that the output record each value's history (observed, filtered, imputed). I inspected every preprocessing entry point that touches values. `pr.pp.impute_downshift` does record per-value history: it writes a boolean mask of the imputed positions to `adata.layers["imputation_mask_X"]` and the run metadata (method, width, downshift, group_by, random_state, n_imputed, pct_imputed) to `adata.uns["imputation"]` ([code](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L159-L181)), and its docstring documents both ([Returns section](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L252-L262)). Observed values are identifiable as the complement of that mask, and `pr.pl.intensity_hist(color_imputed=True)` consumes the mask to plot measured versus imputed values ([implementation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/intensities.py#L1072-L1087)).

The filtered half of the history is absent. `filter_axis`, the engine behind `filter_samples`, `filter_samples_completeness`, `filter_var` and `filter_var_completeness`, computes a keep mask, prints only the number removed, and subsets the AnnData in place or returns the subset; nothing records which observations or variables were removed, nor the threshold that removed them ([code](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L149-L157)). `filter_proteins_by_peptide_count` and `filter_samples_by_category_count` behave the same way (print counts, subset, record nothing), as does `remove_contaminants`, which does not even record the contaminant list used. Removed values are therefore unrecoverable from the output object. Since the history of filtered values is not recorded at all, the criterion is half met and receives ✗.

- [impute_downshift metadata writer](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L159-L181)
- [impute_downshift docstring: mask and metadata](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L214-L216)
- [filter_axis: print count, subset, no record](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L149-L157)
- [filter_proteins_by_peptide_count: print counts only](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L287-L293)
- [intensity_hist consumes the imputation mask](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/intensities.py#L1072-L1087)

## 2. TRN-PRV-STEP: only the imputation step records its parameters with the output

The criterion asks that each processing step and its parameters be recorded with the output. I traced what each documented entry point writes into the AnnData object.

`pr.pp.impute_downshift` is the one step that fully does this: `.uns["imputation"]` stores the method name, width, downshift, group_by, the random seed, and counts of imputed values ([code](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L159-L181)). `pr.pp.normalize_median` stores the per-sample normalization factors in `adata.uns["normalization_factors"]`, but not the run parameters (`target`, `log_space`, `fill_na`, `zeros_to_na`, `batch_id`), so the recorded factors cannot be traced back to the call that produced them ([code](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L202-L211)). The filter functions record nothing at all (see section 1). `pr.tl.differential_abundance` encodes method, grouping column, design and layer into the `.varm` key of each result table ([code](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L981-L989)), which links each result to its contrast, but the multiple-testing correction, alpha, space handling, `force` and `fill_na` used are not stored anywhere in the object.

The README claims "**Reproducible analyses** with all processing steps tracked in a single object" ([README](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L43-L44)), but the code shows that only one of the four processing steps (imputation) has its parameters recorded, and no step records the full parameter set. The criterion is half met and receives ✗; the README overclaim is listed under Defects noticed.

- [imputation step parameters in .uns](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L159-L181)
- [normalize_median stores factors, not parameters](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L202-L211)
- [filtering records nothing](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L149-L157)
- [differential_abundance result keys encode method/design only](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L981-L989)
- [README claim: all processing steps tracked](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L43-L44)

## 3. TRN-STD-REPRO: no publication of the tool exists, so no publication claims to reproduce

The criterion (standard G1.5) concerns the code needed to reproduce results claimed in the tool's associated publications. ProteoPy's own publication is unpublished: the README's citation block gives "Fichtner ID, Sahm F, Gerstung M, Bludau I. ProteoPy: an AnnData-based framework for integrated proteomics analysis. *UNPUBLISHED* (2025)" ([README](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L168-L169)). With no published performance claims, the criterion does not apply within this part, and the verdict is "not claimed".

Two observations are recorded for completeness. First, the repository ships two tutorial notebooks that reproduce published analyses: the Bludau 2021 tutorial explicitly reproduces the core COPF proteoform-inference workflow and its figures, comparing counts quantitatively with the paper (65 vs 63 proteoform-containing proteins, 59 vs 56 tissue-specific groups) ([notebook summary](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/bludau-2021_tissue-specific-proteoform-inference-across-five-mouse-organs.ipynb#L2284-L2290), [figure reproduction](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/bludau-2021_tissue-specific-proteoform-inference-across-five-mouse-organs.ipynb#L1137)); the Karayel 2020 tutorial runs the complete protein-level workflow and records the environment with `!pip freeze` for reproducibility ([notebook](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L1454-L1457)). These reproduce the results of *cited* papers, not of a publication of the tool itself. Second, no benchmark or performance-claim code beyond these tutorials was found in the repository.

- [README citation block: UNPUBLISHED](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L168-L169)
- [Bludau 2021 tutorial reproduction summary](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/bludau-2021_tissue-specific-proteoform-inference-across-five-mouse-organs.ipynb#L2284-L2290)
- [Karayel 2020 tutorial environment capture](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L1454-L1457)

# Defects noticed

- The README advertises "**Reproducible analyses** with all processing steps tracked in a single object" ([README](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L43-L44)), but the code contradicts "all": only `impute_downshift` records step parameters ([imputation.py](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L159-L181)); the filter functions record nothing ([filtering.py](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L149-L157)) and `normalize_median` stores only the factors, not the run parameters ([normalization.py](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L202-L211)).

# Not run

- The tutorial notebooks were read as source only; their stored outputs were not executed or verified against this commit, because nothing of the tool was run.
- AGENTS.md (832 lines of developer/agent-facing documentation) was searched for transparency-related terms but not read in full.