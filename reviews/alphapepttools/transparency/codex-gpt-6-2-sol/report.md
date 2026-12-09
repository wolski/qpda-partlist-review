---
title: "alphapepttools — Transparency: AI-assisted part review"
author: "Codex (AI-assisted, Codex / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: alphapepttools
  part: transparency
  components:
    - name: alphapepttools
      repository: https://github.com/MannLabs/alphapepttools
      version: v0.5.1
      commit: a72c02b051954b2bc63b8b3abf89d58c2fad7445
  harness: Codex
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: TRN-PRV-VALUE
      verdict: "✗"
      reason: "Completeness flags identify whole features, and imputation returns filled values without a per-cell history. See 1."
    - criterion: TRN-PRV-STEP
      verdict: "✗"
      reason: "AnnData can carry selected processing artifacts, but it has no complete record of steps and parameters. See 2."
    - criterion: TRN-STD-REPRO
      verdict: "✓"
      reason: "The source tree includes end-to-end study notebooks and timed code for the documented scalability demonstration. See 3."
  features:
    - label: "per-value filtering and imputation provenance"
      status: "unclear"
      implementation: "pp.filter_data_completeness(action=\"flag\")"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1218-L1221"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1101-L1106"
      note: "The flag covers whole features. No imputation mask is written to the output."
    - label: "automated per-step visual QC"
      status: "not found"
    - label: "analysis report (HTML or PDF)"
      status: "not found"
  new_features:
    - label: "feature-level completeness flags"
      implementation: "pp.filter_data_completeness(action=\"flag\")"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1218-L1221"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1101-L1106"
    - label: "stored per-sample normalization factors"
      implementation: "pp.normalize(key_added=...)"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L237-L244"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L155-L156"
  defects:
    - summary: "filter_data_completeness documents KeyError for an absent requested group, but its selected-group check raises ValueError."
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1198-L1202"
  not_run:
    - "Package code, tests, study notebooks, and examples were not run under the source-only review rules."
    - "The external preprint, remote dataset availability, and claim-by-claim coverage of the publication were not checked. The review was limited to the pinned checkout."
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

# Skill

qpda-review, from local plugin.

# Method

- Components cloned: alphapepttools at `a72c02b051954b2bc63b8b3abf89d58c2fad7445`.
- Commands run, verbatim, with their exit status:
  - `cat .agents/skills/qpda-review/SKILL.md; ls -a` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -n 'transparency' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `git clone --depth 1 --branch v0.5.1 https://github.com/MannLabs/alphapepttools src/alphapepttools` (exit 0)
  - `head -30 harness.log` (exit 0)
  - `sed -n '190,240p' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `git -C src/alphapepttools rev-parse HEAD` (exit 0)
  - `rg --files src/alphapepttools` (exit 0)
  - `nl -ba src/alphapepttools/README.md` (exit 0)
  - `rg -n 'G1.5' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `nl -ba src/alphapepttools/docs/tutorials.md` (exit 0)
  - `nl -ba src/alphapepttools/tests/docs/test_docs.py` (exit 0)
  - `rg -n 'def test|assert' src/alphapepttools/tests/pp/{test_data,test_impute}.py` (exit 0)
  - `rg -n 'def |\.layers|return |mask' src/alphapepttools/src/alphapepttools/pp/{data,impute,norm}.py` (exit 0)
  - `rg -n -i 'provenance|history|\.uns\[|reportlab|savefig|write_html|logger\.' src/alphapepttools/src` (exit 0)
  - `sed -n '1048,1130p;1180,1230p' src/alphapepttools/src/alphapepttools/pp/data.py` (exit 0)
  - `rg -n 'var_colname|adata\.var\[|keep_mask|log_if_slow' src/alphapepttools/src/alphapepttools/pp/data.py` (exit 0)
  - `rg -n 'def |return |log' src/alphapepttools/src/alphapepttools/_decorator.py` (exit 0)
  - `rg -n 'def save_figure|png|pdf|fig.savefig|return fig' src/alphapepttools/src/alphapepttools/pl/figure.py` (exit 0)
  - `sed -n '145,153p' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `rg -n 'norm_factors|strategy:|layer:|def normalize' src/alphapepttools/src/alphapepttools/pp/norm.py` (exit 0)
  - `rg -n -i --max-columns 200 'figure [1-9]|reproduc|manuscript|code availability' src/alphapepttools/docs/notebooks/{studies,supplementary}` (exit 0)
  - `rg -n 'var_colname|assert .*var|assert .*shape' src/alphapepttools/tests/pp/test_data.py` (exit 0)
  - `rg -n 'save_figure|create_figure|completeness|impute_|normalize' src/alphapepttools/docs/api.md` (exit 0)
  - `rg -n 'action|boolean|adata\.X =|adata\.obs\[|return None|layer|np.where' src/alphapepttools/src/alphapepttools/pp/impute.py` (exit 0)
  - `rg -n 'groups|KeyError|ValueError|Action to|flag adds|filtered features' src/alphapepttools/src/alphapepttools/pp/data.py` (exit 0)
  - `rg -n --max-columns 200 '".*(filter_data_completeness|impute_|normalize|plot_|create_figure)' src/alphapepttools/docs/notebooks/tutorials/tutorial_01_basic_workflow.ipynb` (exit 0)
  - `rg -n --max-columns 220 '".*(import |read_|time\.|perf_counter|fit|save_figure|plot|download)' src/alphapepttools/docs/notebooks/supplementary/supplementary_02_scalability-demo_PCAn.ipynb` (exit 0)
  - `rg -n 'name =|description =|\[project.scripts\]' src/alphapepttools/pyproject.toml` (exit 0)
  - `rg -n --max-columns 160 'study_|supplementary_' src/alphapepttools/tests/run_notebook_tests.sh` (exit 0)
  - `rg -n -i 'def .*report|write_html|pdfpages|nbconvert|generate.*report|audit.trail|imputation.mask' src/alphapepttools -g '*.py' -g '*.md'` (exit 0)
  - `git -C src/alphapepttools status --short` (exit 0)
  - `rg -n --max-columns 200 'PCA|size|runtime|timing|timeit|shape|memory|pca_n' src/alphapepttools/docs/notebooks/supplementary/supplementary_02_scalability-demo_PCAn.ipynb` (exit 0)
  - `rg -n 'assert|pytest.raises' src/alphapepttools/tests/pp/test_data.py -A 1 -B 1 -m 3` (exit 0)
  - `rg -n 'key_added|adata\.X =|return None|norm_factors' src/alphapepttools/src/alphapepttools/pp/norm.py` (exit 0)
  - `rg -n --hidden -i --max-columns 180 'benchmark|preprint|code availability' src/alphapepttools -g '!*.ipynb' -g '!.git/**'` (exit 0)
  - `rg -n --max-columns 200 'apt\.pl|apt\.pp' src/alphapepttools/docs/notebooks/supplementary/supplementary_01_filtering_demo.ipynb` (exit 0)
  - `rg -n 'def |return |savefig' src/alphapepttools/src/alphapepttools/pl/figure.py -m 90` (exit 0)
  - `rg -n -A 10 -B 3 'key_added is not None|key_added$' src/alphapepttools/src/alphapepttools/pp/norm.py` (exit 0)
  - `rg -n -A 4 -B 2 'apt\.pp\.filter_data_completeness|apt\.pp\.impute_gaussian|fig, facettes = apt.pl.create_figure\(2, 3' src/alphapepttools/docs/notebooks/tutorials/tutorial_01_basic_workflow.ipynb -m 5` (exit 0)
  - `rg -n 'def .*missing|def .*pca|def .*violin' src/alphapepttools/src/alphapepttools/pl/plots.py` (exit 0)
  - `rg -n --max-columns 180 'apt\.|dataset|performance|scalability' src/alphapepttools/docs/notebooks/supplementary/supplementary_02_scalability-demo_PCAn.ipynb` (exit 0)
  - `rg -n -A 6 -B 4 'fig.savefig\(' src/alphapepttools/src/alphapepttools/pl/figure.py` (exit 0)
  - `rg -n -A 5 -B 4 'not_a_group|not found in|expected_pass_mask|passed_threshold_missing_values' src/alphapepttools/tests/pp/test_data.py -m 12` (exit 1)
  - `rg -n --max-columns 180 'apt\.pp\.|apt\.tl\.|apt\.io\.' src/alphapepttools/docs/notebooks/studies/study_01_biomarker_csf.ipynb -m 18` (exit 0)
  - `git -C src/alphapepttools ls-tree --name-only HEAD` (exit 0)
  - `rg -n -A 18 -B 2 'precursors: ad.AnnData|genes: ad.AnnData' src/alphapepttools/docs/notebooks/supplementary/supplementary_02_scalability-demo_PCAn.ipynb --max-columns 180` (exit 0)
  - `rg -n -A 6 -B 2 'Action to perform. Can be|if action == "drop"|If a requested group' src/alphapepttools/src/alphapepttools/pp/data.py` (exit 0)
  - `rg -n -A 8 -B 3 'def test_impute_gaussian\(|X_imputed, X_ref_grouped' src/alphapepttools/tests/pp/test_impute.py -m 2` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

alphapepttools supplies feature-level completeness flags, optional normalization factors, and plotting functions users call explicitly. The review found gaps in both value history and processing-step provenance. The release includes runnable notebook source for its documented scalability demonstration and end-to-end case studies.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TRN-PRV-VALUE | ✗ | Completeness flags identify whole features, and imputation returns filled values without a per-cell history. See 1. |
| TRN-PRV-STEP | ✗ | AnnData can carry selected processing artifacts, but it has no complete record of steps and parameters. See 2. |
| TRN-STD-REPRO | ✓ | The source tree includes end-to-end study notebooks and timed code for the documented scalability demonstration. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| per-value filtering and imputation provenance | unclear | [`pp.filter_data_completeness(action="flag")`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1218-L1221), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1101-L1106). The flag covers whole features. No imputation mask is written to the output. |
| automated per-step visual QC | not found |  |
| analysis report (HTML or PDF) | not found |  |

The basic workflow notebook calls plotting separately after preprocessing and PCA. `pl.save_figure()` exports a supplied figure, including to PDF, and the API provides no analysis report generator. [Explicit plotting call](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_01_basic_workflow.ipynb#L936-L942), [figure export](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pl/figure.py#L744-L752), [plotting API](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L94-L96).

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| feature-level completeness flags | [`pp.filter_data_completeness(action="flag")`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1218-L1221), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1101-L1106) |
| stored per-sample normalization factors | [`pp.normalize(key_added=...)`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L237-L244), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L155-L156) |

# Details

## 1. TRN-PRV-VALUE: Value history

Completeness filtering either writes a Boolean pass flag for each feature to `adata.var` or returns only the retained features. Gaussian, median, KNN and BPCA imputation replace the selected matrix or layer with the imputed data. The output contains no per-cell record that distinguishes observed, filtered and imputed values. The Gaussian test checks the resulting numeric matrix.

- [Completeness output](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1218-L1228)
- [Gaussian write-back](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L179-L184)
- [Median write-back](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L294-L299)
- [KNN write-back](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L451-L456)
- [BPCA write-back](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L575-L580)
- [Gaussian imputation assertions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_impute.py#L254-L259)

## 2. TRN-PRV-STEP: Processing steps and parameters

Normalization can store per-sample factors under a caller-supplied key in `adata.obs`. The completeness filter stores pass flags in flag mode and sends a threshold and feature count to the logger. The tutorial supplies the filtering cutoff and PCA component count in separate calls. The filter and imputer outputs carry no ordered record of those calls and their effective parameters.

- [Normalization output](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L237-L244)
- [Completeness output and log message](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1218-L1228)
- [Gaussian imputation output](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L179-L184)
- [Tutorial call sequence](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_01_basic_workflow.ipynb#L892-L904)

## 3. TRN-STD-REPRO: Publication reproduction code

The README cites the alphapepttools preprint. The pinned documentation indexes five end-to-end study notebooks and two supplementary notebooks. In the scalability demonstration, executable cells obtain the Albrecht dataset and time ingestion into AnnData at precursor and gene level. These cells provide source for the performance demonstration identified in the checkout under G1.5. The review did not verify full coverage against the external preprint or reproduce any numerical result.

- [Preprint citation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/README.md#L121-L130)
- [Study and supplementary notebook index](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/tutorials.md#L5-L35)
- [Scalability demonstration dataset](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/supplementary/supplementary_02_scalability-demo_PCAn.ipynb#L37-L56)
- [Timed precursor ingestion](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/supplementary/supplementary_02_scalability-demo_PCAn.ipynb#L86-L98)
- [Timed gene ingestion](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/supplementary/supplementary_02_scalability-demo_PCAn.ipynb#L338-L345)

# Defects noticed

- filter_data_completeness documents KeyError for an absent requested group, but its selected-group check raises ValueError. [Documented exception](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1124-L1125), [implementation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1198-L1202).

# Not run

- Package code, tests, study notebooks, and examples were not run under the source-only review rules.
- The external preprint, remote dataset availability, and claim-by-claim coverage of the publication were not checked. The review was limited to the pinned checkout.
