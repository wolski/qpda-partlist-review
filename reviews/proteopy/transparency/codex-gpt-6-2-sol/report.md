---
title: "proteopy — Transparency: AI-assisted part review"
author: "Unspecified (AI-assisted, Codex version unspecified / GPT-6)"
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
  harness: "Codex version unspecified"
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: "TRN-PRV-VALUE"
      verdict: "✗"
      reason: "Downshift imputation marks individual entries, but completeness filtering discards removed entries without retaining their history. See 1."
    - criterion: "TRN-PRV-STEP"
      verdict: "✗"
      reason: "AnnData retains selected imputation settings and normalization factors, but no complete ordered record of processing steps and parameters. See 2."
    - criterion: "TRN-STD-REPRO"
      verdict: "not claimed"
      reason: "The package paper is listed as unpublished, and the COPF notebook provides code for a scoped reproduction of earlier work. See 3."
  features:
    - label: "per-value filtering and imputation provenance"
      status: "unclear"
      implementation: "proteopy.pp.impute_downshift; proteopy.pp.filter_var_completeness"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L159-L181"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L250-L262"
      note: "The output marks individual imputed entries. The completeness filter subsets the object without preserving a record of removed values."
    - label: "automated per-step visual QC"
      status: "not found"
    - label: "analysis report (HTML or PDF)"
      status: "not found"
  new_features:
    - label: "user-invoked imputation diagnostic histogram"
      implementation: "proteopy.pl.intensity_hist(color_imputed=True)"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/intensities.py#L1163-L1181"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/intensities.py#L937-L947"
    - label: "stored imputation run metadata"
      implementation: "proteopy.pp.impute_downshift"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L167-L181"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L250-L262"
    - label: "stored per-sample normalization factors"
      implementation: "proteopy.pp.normalize_median"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L200-L211"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L50-L62"
    - label: "multi-page PDF plot export"
      implementation: "proteopy.pl.peptide_intensities(save=...); proteopy.pl.box(save=...)"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/intensities.py#L508-L512"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/intensities.py#L94-L100"
  defects:
    - summary: "The README promises tracking of all processing steps in one object, but completeness filtering retains neither its thresholds nor a removal record in the output."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L142-L163"
    - summary: "The README Quick Start calls proteopy.pl.volcano_plot, while the plotting namespace exports proteopy.pl.volcano."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/__init__.py#L28-L28"
    - summary: "The README tutorial URLs use old notebook paths absent from this checkout. The Sphinx tutorial index lists the replacement notebooks."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L120-L126"
    - summary: "AGENTS.md contains development instructions addressed in part to LLM-based assistants."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/AGENTS.md#L1-L5"
  not_run:
    - "ProteoPy, its dependencies, tests, documentation build, examples, and notebooks were not installed or executed. This was a source-only review."
    - "External data availability, publication material outside the pinned repository, and agreement of rerun results with published figures were not checked."
    - "The old workflow and COPF reproduction notebook aliases have no targets in the pinned checkout. The current tracked tutorial notebooks were inspected instead."
    - "The accountable reviewer’s identity and exact Codex harness version were not supplied."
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

qpda-review, from local plugin.

# Method

- Components cloned: proteopy at `75b031b20837be74f75e3f2be47acb2148a52be7`.
- Commands run, with exit status:
  - `cat .agents/skills/qpda-review/SKILL.md; ls -a` (exit 0)
  - `git clone --depth 1 --branch v0.1.1 https://github.com/UKHD-NP/proteopy src/proteopy` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -n -i 'transparency' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `sed -n '190,235p' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `git -C src/proteopy rev-parse HEAD` (exit 0)
  - `git -C src/proteopy ls-files` (exit 0)
  - `head -30 harness.log` (exit 0)
  - `nl -ba src/proteopy/README.md` (exit 0)
  - `nl -ba src/proteopy/AGENTS.md` (exit 0)
  - `nl -ba src/proteopy/docs/sphinx/source/tutorials/index.rst` (exit 0)
  - `rg -n 'G1\.5' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `rg -n -i 'provenance|history|logg|report|savefig|inplace|\.uns\[|\.layers\[' src/proteopy/proteopy` (exit 0)
  - `sed -n '143,152p' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `rg -n '^(def |    (target|adata|adata_out|mask_filt|n_imputed|params|return)|    .*imputation_mask)' src/proteopy/proteopy/pp/imputation.py src/proteopy/proteopy/pp/filtering.py` (exit 0)
  - `rg -n 'reproduc|^    "(pr\.|#|.*(PXD|github|data_path))' src/proteopy/docs/sphinx/source/tutorials/proteoform-inference_bludau-2021_reproduction.ipynb` (exit 2)
  - `rg -n 'assert|^def test' src/proteopy/tests/pp/test_filtering.py src/proteopy/tests/tl/test_copro.py` (exit 0)
  - `rg -n 'PdfPages|^def |imput.*mask' src/proteopy/proteopy/pl/intensities.py` (exit 0)
  - `nl -ba src/proteopy/proteopy/pp/imputation.py` (exit 0)
  - `rg -n -A 28 -B 15 'mask_filt = ' src/proteopy/proteopy/pp/filtering.py` (exit 0)
  - `rg -n -A 15 -B 8 'normalization_factors' src/proteopy/proteopy/pp/normalization.py` (exit 0)
  - `ls -l src/proteopy/docs/sphinx/source/tutorials` (exit 0)
  - `rg -n -i -g '*.ipynb' --max-columns 220 'reproduc|pr\.pl\.|write_h5ad|pr\.pp\.|pr\.tl\.' src/proteopy/docs/tutorials` (exit 0)
  - `rg -n -i 'provenance|imputation_mask|PdfPages|to_html|nbconvert|history' src/proteopy/tests src/proteopy/proteopy src/proteopy/docs/sphinx/source/api` (exit 0)
  - `rg -n -A 13 -B 5 'This notebook reproduced|^    "# .*proteoform|pr.tl.pairwise|pr.pl.proteoform_intensities' src/proteopy/docs/tutorials/bludau-2021_tissue-specific-proteoform-inference-across-five-mouse-organs.ipynb` (exit 0)
  - `rg -n -A 15 -B 3 'adata =|PXD|quantification|generate' src/proteopy/docs/tutorials/bludau-2021_tissue-specific-proteoform-inference-across-five-mouse-organs.ipynb` (exit 0)
  - `rg -n -A 13 -B 4 'color_imputed :|Resolve the imputation|ax.hist\(|pdf_pages.savefig' src/proteopy/proteopy/pl/intensities.py` (exit 0)
  - `rg -n -A 12 -B 4 'Per-sample factors|factors_df =' src/proteopy/proteopy/pp/normalization.py` (exit 0)
  - `rg -n -i 'fichtner|preprint|performance|benchmark|reproduc' src/proteopy/README.md src/proteopy/HISTORY.md src/proteopy/docs/sphinx/source -g '*.rst' -g '*.bib'` (exit 0)
  - `rg -n -i 'matplotlib|proteopy\.pl|\.hist\(|\.plot\(|to_html|PdfPages|render_report' src/proteopy/proteopy/pp src/proteopy/proteopy/tl src/proteopy/proteopy/pl/__init__.py` (exit 1)
  - `nl -ba src/proteopy/docs/sphinx/source/references.bib` (exit 0)
  - `nl -ba src/proteopy/docs/sphinx/source/references.rst` (exit 0)
  - `rg -n -A 6 -B 4 'download.williams|n_proteoform|n_proteins|session_info' src/proteopy/docs/tutorials/bludau-2021_tissue-specific-proteoform-inference-across-five-mouse-organs.ipynb` (exit 0)
  - `rg -n -A 12 -B 7 'Observed|Measured|Imputed|histplot\(' src/proteopy/proteopy/pl/intensities.py` (exit 0)
  - `rg -n -i 'report|pdf|html|workflow' src/proteopy/pyproject.toml src/proteopy/docs/sphinx/source/api/pl.rst src/proteopy/proteopy/pl/__init__.py` (exit 1)
  - `git -C src/proteopy status --short` (exit 0)
  - `rg -n 'filter_var_completeness|volcano_plot|volcano|intensity_hist' src/proteopy/proteopy/pp/__init__.py src/proteopy/proteopy/pl/__init__.py src/proteopy/proteopy/pp/filtering.py` (exit 0)
  - `rg -n -A 8 -B 5 'format|PDF' src/proteopy/proteopy/pl/intensities.py` (exit 0)
  - `rg -n -A 12 -B 4 'def test_filter_axis_var_min_fraction' src/proteopy/tests/pp/test_filtering.py` (exit 0)
  - `rg -n -i 'codex|harness|author' .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -n 'volcano_plot|^def volcano\(' src/proteopy/proteopy` (exit 0)
  - `rg -n -A 16 'def test_filter_axis_var_min_fraction\(' src/proteopy/tests/pp/test_filtering.py` (exit 0)
  - `rg -n -A 7 -B 3 'filter_var_completeness = ' src/proteopy/proteopy/pp/filtering.py` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

ProteoPy v0.1.1 stores a per-value imputation mask, selected run settings and sample normalization factors. Filtering leaves no per-value history in the output, and the processing functions lack a complete step and parameter record. The in-repository COPF tutorial supplies code for a scoped reproduction of earlier work, and the repository lists ProteoPy’s own paper as unpublished.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TRN-PRV-VALUE | ✗ | Downshift imputation marks individual entries, but completeness filtering discards removed entries without retaining their history. See 1. |
| TRN-PRV-STEP | ✗ | AnnData retains selected imputation settings and normalization factors, but no complete ordered record of processing steps and parameters. See 2. |
| TRN-STD-REPRO | not claimed | The package paper is listed as unpublished, and the COPF notebook provides code for a scoped reproduction of earlier work. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| per-value filtering and imputation provenance | unclear | [proteopy.pp.impute_downshift](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L159-L181) stores a per-value mask ([documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L250-L262)). [Completeness filtering](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L142-L163) does not retain a removal mask. |
| automated per-step visual QC | not found | |
| analysis report (HTML or PDF) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| user-invoked imputation diagnostic histogram | [proteopy.pl.intensity_hist(color_imputed=True)](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/intensities.py#L1163-L1181) |
| stored imputation run metadata | [proteopy.pp.impute_downshift](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L167-L181) |
| stored per-sample normalization factors | [proteopy.pp.normalize_median](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L200-L211) |
| multi-page PDF plot export | [proteopy.pl.peptide_intensities(save=...); proteopy.pl.box(save=...)](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/intensities.py#L508-L512) |

# Details

## 1. TRN-PRV-VALUE: Per-value history

`impute_downshift` derives a boolean mask from missing positions after optional zero conversion, then saves it as `.layers["imputation_mask_X"]` on the modified or returned AnnData. The documented mask distinguishes values imputed by that operation from unmarked entries. The code writes to a fixed layer key, so the object holds a single mask at that key.

`filter_var_completeness` delegates to `filter_axis`, which computes a keep mask, prints a removal count and uses the mask to subset the matrix. The filtering test checks the variable names that survive. The returned or modified object has no record at that entry point of the cells that disappeared, so the criterion covering observed, filtered and imputed values is unmet.

- [Imputation mask and run metadata](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L159-L181)
- [Documented output](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L250-L262)
- [Missing-position mask](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L308-L321)
- [Returned and in-place outputs](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L369-L385)
- [Completeness entry point](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L213-L218)
- [Filtering output and removal count](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L142-L163)
- [Completeness filtering assertions](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L483-L498)

## 2. TRN-PRV-STEP: Processing steps and parameters

The README describes tracking processing in one AnnData object. The imputation function stores the method, width, downshift, grouping, seed argument and summary counts under `.uns["imputation"]`. It omits the `zero_to_na` setting. Median normalization stores a table of sample shifts or scales and optional batch labels. Completeness filtering applies thresholds and prints the removal count without storing the thresholds or a step entry. These outputs provide selected metadata and no ordered record covering each processing step and its parameters.

The Karayel notebook calls plotting functions explicitly around normalization and after imputation. The plotting API also supports exporting multiple figures to PDF. The source inspection found neither automatic step-triggered visual QC nor an entry point assembling the analysis into an HTML or PDF report.

- [README processing-tracking claim](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L41-L44)
- [Imputation settings written to AnnData](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L159-L193)
- [Normalization factor table](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L180-L190)
- [Normalization output](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L200-L211)
- [Filtering output](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L142-L163)
- [Explicit normalization QC calls](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L727-L784)
- [Explicit imputation histogram calls](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L814-L875)
- [PDF figure export documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/intensities.py#L94-L100)
- [PDF figure export implementation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/intensities.py#L508-L512)

## 3. TRN-STD-REPRO: Code for publication claims

G1.5 applies to results supporting software performance claims in an associated publication. The pinned README and reference page label the ProteoPy framework paper unpublished and cite Bludau et al. (2021) for the original COPF algorithm. No published performance claims for this ProteoPy package were identified in the pinned materials, so the verdict is `not claimed`.

The mouse-tissue tutorial provides code to obtain and import the inputs, run COPF, and generate selected results from the earlier workflow. The tutorial identifies which figures it revisits and reports small differences in aggregate counts. The repository also contains tests whose assertions compare Python COPF correlations and proteoform scores with reference outputs. This evidence establishes the availability of code for the stated tutorial scope.

- [Package and COPF citations](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L164-L184)
- [Sphinx publication references](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/references.rst#L7-L27)
- [Tutorial input preparation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/bludau-2021_tissue-specific-proteoform-inference-across-five-mouse-organs.ipynb#L88-L97)
- [Tutorial data import](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/bludau-2021_tissue-specific-proteoform-inference-across-five-mouse-organs.ipynb#L204-L213)
- [Tutorial COPF workflow](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/bludau-2021_tissue-specific-proteoform-inference-across-five-mouse-organs.ipynb#L1113-L1117)
- [Tutorial example plot](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/bludau-2021_tissue-specific-proteoform-inference-across-five-mouse-organs.ipynb#L1242-L1249)
- [Tutorial reproduction scope and discrepancies](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/bludau-2021_tissue-specific-proteoform-inference-across-five-mouse-organs.ipynb#L2282-L2290)
- [Reference correlation assertions](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/tl/test_copro.py#L155-L158)
- [Reference score assertions](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/tl/test_copro.py#L589-L595)

# Defects noticed

- The README promises tracking of all processing steps in one object, but completeness filtering retains neither its thresholds nor a removal record in the output. [README claim](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L41-L44) · [filtering output](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L142-L163)
- The README Quick Start calls proteopy.pl.volcano_plot, while the plotting namespace exports proteopy.pl.volcano. [Quick Start](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L144-L148) · [plotting export](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/__init__.py#L28-L28)
- The README tutorial URLs use old notebook paths absent from this checkout. The Sphinx tutorial index lists the replacement notebooks. [README links](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L120-L126) · [Sphinx tutorial index](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/tutorials/index.rst#L7-L12)
- The repository contains development instructions addressed in part to LLM-based assistants in `AGENTS.md`. They were treated as source material for this review. [Repository guidelines](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/AGENTS.md#L1-L5)

# Not run

- ProteoPy, its dependencies, tests, documentation build, examples, and notebooks were not installed or executed. This was a source-only review.
- External data availability, publication material outside the pinned repository, and agreement of rerun results with published figures were not checked.
- The old workflow and COPF reproduction notebook aliases have no targets in the pinned checkout. The current tracked tutorial notebooks were inspected instead.
- The accountable reviewer’s identity and exact Codex harness version were not supplied.
