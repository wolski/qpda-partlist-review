---
title: "msdap — Normalisation: AI-assisted part review"
author: "Codex (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-08
qpda:
  schema: 1
  kind: review
  tool: msdap
  part: normalisation
  components:
    - name: msdap
      repository: https://github.com/ftwkoopmans/msdap
      version: 8af39053b3b0df82601ee63d75eda275b7cedf6a
      commit: 8af39053b3b0df82601ee63d75eda275b7cedf6a
  harness: Codex (version unavailable)
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: NRM-STD-DOC
      verdict: "✗"
      reason: "Several methods have references and descriptions, but primary references and assumptions are incomplete. See 1."
    - criterion: NRM-UNB-LABELS
      verdict: "✗"
      reason: "Documentation explains selected effects of group-aware scaling and contrast-specific inputs, but leaves the consequences for downstream tests incomplete. See 2."
    - criterion: NRM-PRV-RAW
      verdict: "✓"
      reason: "The main pipeline keeps input peptide intensities alongside the normalised analysis columns. See 3."
    - criterion: NRM-STD-TEST
      verdict: "✗"
      reason: "Tests compare repeat runs, and no active normalisation test against known outputs was found. See 4."
  features:
    - label: "choice among several normalisation methods"
      status: "found"
      implementation: "analysis_quickstart(norm_algorithm = ...), normalize_matrix(algorithm = ...)"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L787-L795"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L50-L57"
    - label: "median or mean centring"
      status: "found"
      implementation: "analysis_quickstart(norm_algorithm = \"median\"), normalize_matrix(algorithm = \"median\")"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L185-L190"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L2-L6"
    - label: "quantile normalisation"
      status: "unclear"
      implementation: "analysis_quickstart(norm_algorithm = \"my_norm\") with the documented custom example"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/custom_norm_dea.md#L101-L114"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/custom_norm_dea.md#L63-L79"
      note: "The example is described as quantile normalisation and aligns a single percentile. It does not match full empirical distributions across samples."
    - label: "variance-stabilising normalisation"
      status: "found"
      implementation: "analysis_quickstart(norm_algorithm = \"vsn\"), normalize_matrix(algorithm = \"vsn\")"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L83-L86"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L8-L10"
    - label: "robust scaling (e.g. z-score with robust estimators)"
      status: "found"
      implementation: "analysis_quickstart(norm_algorithm = \"rlr\"), normalize_matrix(algorithm = \"rlr\")"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L231-L247"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L12"
  new_features:
    - label: "cyclic loess normalisation"
      implementation: "analysis_quickstart(norm_algorithm = \"loess\")"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L73-L76"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L8"
    - label: "MS-EmpiRe log-fold-change mode normalisation"
      implementation: "analysis_quickstart(norm_algorithm = \"msempire\")"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L201-L216"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L14"
    - label: "within-group variation minimisation"
      implementation: "analysis_quickstart(norm_algorithm = \"vw\")"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L102-L108"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L28"
    - label: "within-group log-fold-change mode alignment"
      implementation: "analysis_quickstart(norm_algorithm = \"mw\")"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L110-L116"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L30"
    - label: "within-group variation minimisation with between-group mode alignment"
      implementation: "analysis_quickstart(norm_algorithm = \"vwmb\")"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L88-L93"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L16-L20"
    - label: "within- and between-group log-fold-change mode alignment"
      implementation: "analysis_quickstart(norm_algorithm = \"mwmb\")"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L95-L100"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L22"
    - label: "between-group log-fold-change mode alignment at peptide level"
      implementation: "analysis_quickstart(norm_algorithm = \"modebetween\")"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L118-L124"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L24"
    - label: "between-group log-fold-change mode alignment using protein abundances"
      implementation: "analysis_quickstart(norm_algorithm = \"modebetween_protein\")"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/normalize_vwmb.R#L177-L201"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L26"
    - label: "pairwise mode scaling using protein abundances"
      implementation: "analysis_quickstart(norm_algorithm = \"pairscale_mode_protein\")"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L291-L310"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L32"
    - label: "single-quantile sample centring"
      implementation: "analysis_quickstart(norm_algorithm = \"my_norm\") with the documented custom example"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/custom_norm_dea.md#L101-L114"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/custom_norm_dea.md#L63-L79"
  defects:
    - summary: "The custom-normalisation guide calls its example quantile normalisation, but the code only aligns the 95th percentile by a column shift."
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/custom_norm_dea.md#L101-L114"
    - summary: "The pairscale option is described and logged as within- and between-group scaling, but its computed cluster assignments are not passed to pairscale_mode()."
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L282-L310"
    - summary: "The reproducibility test iterates through options that require protein IDs, but its matrix calls omit group_by_rows."
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_normalization_reproducibility.R#L12-L21"
  not_run:
    - "MS-DAP, its tests, examples and exports were not executed. The qpda-review skill requires source inspection only."
    - "Dependency internals and external publications were not checked. The review used the pinned MSDAP component and the skill references."
    - "The harness version and exact model ID were not exposed in the session."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: msdap
> Part: normalisation
> Components, each to be cloned at the given version:
> - msdap: https://github.com/ftwkoopmans/msdap at 8af39053b3b0df82601ee63d75eda275b7cedf6a
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin.

# Method

- Components cloned: msdap at 8af39053b3b0df82601ee63d75eda275b7cedf6a.
- Commands run, verbatim, with their exit status
  - ``cat .agents/skills/qpda-review/SKILL.md`` (exit 0)
  - ``git init -q src/msdap`` (exit 0)
  - ``cat .agents/skills/qpda-review/references/report-template.md`` (exit 0)
  - ``rg -A 85 'id: normalisation' .agents/skills/qpda-review/references/partlist.yaml`` (exit 0)
  - ``git -C src/msdap fetch -q --depth 1 https://github.com/ftwkoopmans/msdap 8af39053b3b0df82601ee63d75eda275b7cedf6a`` (exit 0)
  - ``rg -n 'G1\.0|G1\.3|G5\.4|G5\.5' .agents/skills/qpda-review/references/standards/general.md`` (exit 0)
  - ``git -C src/msdap checkout -q --detach FETCH_HEAD`` (exit 0)
  - ``git -C src/msdap rev-parse HEAD`` (exit 0)
  - ``ls -a src/msdap`` (exit 0)
  - ``rg -n -i 'normalize|normalise|normalization|normalisation' src/msdap/R src/msdap/tests`` (exit 0)
  - ``sed -n '60,68p;110,116p;484,507p' .agents/skills/qpda-review/references/standards/general.md`` (exit 0)
  - ``nl -ba src/msdap/R/util_normalization.R`` (exit 0)
  - ``rg -l -i 'normali[sz]|quantile|centering' src/msdap/doc src/msdap/man src/msdap/README.md src/msdap/tests`` (exit 0)
  - ``rg -n 'median|intensity_qc_basic|colname|intensity_raw|intensity_norm' src/msdap/R/filter_peptides.R`` (exit 0)
  - ``nl -ba src/msdap/tests/testthat/test_normalization_reproducibility.R`` (exit 0)
  - ``nl -ba src/msdap/tests/testthat/test_normalization.R`` (exit 0)
  - ``rg -n -i 'quantile norm|normalizequantile|robust scal|scale_between_quantiles|normali[sz]|10\.1021' src/msdap/README.md src/msdap/doc/userguide.md src/msdap/doc/differential_expression_analysis.md`` (exit 0)
  - ``rg -n 'scale_between_quantiles|normalize_matrix|normalize_vwmb|pairscale|set.seed' src/msdap/tests/testthat src/msdap/R/merge_replicate_samples.R src/msdap/R/plot_normalization.R`` (exit 0)
  - ``nl -ba src/msdap/R/quickstart.R`` (exit 0)
  - ``nl -ba src/msdap/R/filter_peptides.R | sed -n '370,465p;720,826p'`` (exit 0)
  - ``rg -n -i 'scale_between_quantiles|quantile.norm|normalizequantile|robust scal|median absolute deviation|prepare_test_datasets' src/msdap`` (exit 0)
  - ``nl -ba src/msdap/R/normalize_vwmb.R | sed -n '2,20p;75,138p;170,204p'`` (exit 0)
  - ``nl -ba src/msdap/R/dea.R | sed -n '25,95p'`` (exit 0)
  - ``nl -ba src/msdap/README.md | sed -n '24,34p;117,126p'`` (exit 0)
  - ``rg --files src/msdap/tests`` (exit 0)
  - ``git -C src/msdap status --short`` (exit 0)
  - ``nl -ba src/msdap/doc/custom_norm_dea.md | sed -n '45,125p'`` (exit 0)
  - ``nl -ba src/msdap/tests/prepare_test_datasets.R`` (exit 0)
  - ``nl -ba src/msdap/tests/testthat/test_pipeline-vs-msempire.R | sed -n '20,75p'`` (exit 0)
  - ``rg -n 'get_column_intensity\(' src/msdap/R/dea.R`` (exit 0)
  - ``nl -ba src/msdap/R/filter_peptides.R | sed -n '325,348p'`` (exit 0)
  - ``rg -n -i 'normalize\.quantiles|robust.*(scale|z.score)|mad\(' src/msdap/R src/msdap/doc`` (exit 0)
  - ``nl -ba src/msdap/doc/custom_norm_dea.md | sed -n '125,165p'`` (exit 0)
  - ``nl -ba src/msdap/R/dea.R | sed -n '187,212p'`` (exit 0)
  - ``nl -ba src/msdap/R/util_generic.R | sed -n '667,692p'`` (exit 0)
  - ``rg -n -i 'normaliz|expect_' src/msdap/tests/testthat/test_pipeline-vs-msqrob.R`` (exit 0)
  - ``nl -ba src/msdap/R/normalize_vwmb.R | sed -n '140,169p'`` (exit 0)
  - ``nl -ba src/msdap/tests/testthat/test_pipeline-vs-msqrob.R | sed -n '78,101p'`` (exit 0)
  - ``rg -n 'my_norm|norm_algorithm' src/msdap/doc/custom_norm_dea.md`` (exit 0)
  - ``nl -ba src/msdap/R/merge_replicate_samples.R | sed -n '40,95p'`` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

MSDAP normalises peptide intensities using selectable methods, including methods that estimate scaling factors from protein abundances. The pipeline retains the original intensities alongside its analysis columns. The review found gaps in method documentation, the explanation of group-aware normalisation for downstream tests, and correctness testing against known results.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| NRM-STD-DOC | ✗ | Several methods have references and descriptions, but primary references and assumptions are incomplete. See 1. |
| NRM-UNB-LABELS | ✗ | Documentation explains selected effects of group-aware scaling and contrast-specific inputs, but leaves the consequences for downstream tests incomplete. See 2. |
| NRM-PRV-RAW | ✓ | The main pipeline keeps input peptide intensities alongside the normalised analysis columns. See 3. |
| NRM-STD-TEST | ✗ | Tests compare repeat runs, and no active normalisation test against known outputs was found. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| choice among several normalisation methods | found | [analysis_quickstart(norm_algorithm = ...), normalize_matrix(algorithm = ...)](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L787-L795), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L50-L57) |
| median or mean centring | found | [analysis_quickstart(norm_algorithm = "median"), normalize_matrix(algorithm = "median")](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L185-L190), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L2-L6) |
| quantile normalisation | unclear | [analysis_quickstart(norm_algorithm = "my_norm") with the documented custom example](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/custom_norm_dea.md#L101-L114), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/custom_norm_dea.md#L63-L79). The example is described as quantile normalisation and aligns a single percentile. It does not match full empirical distributions across samples. |
| variance-stabilising normalisation | found | [analysis_quickstart(norm_algorithm = "vsn"), normalize_matrix(algorithm = "vsn")](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L83-L86), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L8-L10) |
| robust scaling (e.g. z-score with robust estimators) | found | [analysis_quickstart(norm_algorithm = "rlr"), normalize_matrix(algorithm = "rlr")](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L231-L247), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L12) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| cyclic loess normalisation | [analysis_quickstart(norm_algorithm = "loess")](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L73-L76), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L8) |
| MS-EmpiRe log-fold-change mode normalisation | [analysis_quickstart(norm_algorithm = "msempire")](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L201-L216), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L14) |
| within-group variation minimisation | [analysis_quickstart(norm_algorithm = "vw")](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L102-L108), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L28) |
| within-group log-fold-change mode alignment | [analysis_quickstart(norm_algorithm = "mw")](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L110-L116), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L30) |
| within-group variation minimisation with between-group mode alignment | [analysis_quickstart(norm_algorithm = "vwmb")](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L88-L93), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L16-L20) |
| within- and between-group log-fold-change mode alignment | [analysis_quickstart(norm_algorithm = "mwmb")](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L95-L100), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L22) |
| between-group log-fold-change mode alignment at peptide level | [analysis_quickstart(norm_algorithm = "modebetween")](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L118-L124), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L24) |
| between-group log-fold-change mode alignment using protein abundances | [analysis_quickstart(norm_algorithm = "modebetween_protein")](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/normalize_vwmb.R#L177-L201), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L26) |
| pairwise mode scaling using protein abundances | [analysis_quickstart(norm_algorithm = "pairscale_mode_protein")](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L291-L310), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L32) |
| single-quantile sample centring | [analysis_quickstart(norm_algorithm = "my_norm") with the documented custom example](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/custom_norm_dea.md#L101-L114), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/custom_norm_dea.md#L63-L79) |

# Details

## 1. NRM-STD-DOC: Method references and assumptions

The algorithm catalogue gives literature identifiers for cyclic loess, VSN, robust linear regression and MS-EmpiRe. Quickstart points readers to the MS-DAP paper for the mode-between workflow. The catalogue explains what median centring does and links pairscale to its source repository. Median centring lacks a primary citation and a statement of when a shared sample median is appropriate, and the pairscale entry leaves its assumptions unstated. This falls short of G1.0 and G1.3 as applied to each method.

- [Algorithm catalogue](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L2-L32)
- [Quickstart method guidance](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L50-L59)
- [MS-DAP paper citation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/README.md#L25-L31)

## 2. NRM-UNB-LABELS: Sample groups and downstream tests

The peptide-table wrapper looks up `dataset$samples$group` and passes it as `group_by_cols`. Median, cyclic loess, RLR and VSN operate on the intensity matrix without consuming these labels. VWMB and related options scale samples within or between groups, and MS-EmpiRe receives the labels as its condition field. The differential-expression loop selects the intensity column for the current contrast.

Quickstart warns that per-contrast selection and normalisation complicate interpretation and states that protein-level mode-between centres the log-fold-change mode at zero. VWMB help also describes possible averaging of covariate-specific effects. The MS-EmpiRe entry describes within-group clustering but leaves its consequences for interpreting downstream tests unstated. The documented implications therefore cover only some group-aware paths.

- [Label lookup and dispatch](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L787-L795)
- [Matrix algorithm branches](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L65-L134)
- [MS-EmpiRe description](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L12-L14)
- [MS-EmpiRe condition metadata](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L194-L216)
- [Variation and mode objectives](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/normalize_vwmb.R#L5-L18)
- [Contrast-specific interpretation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L30-L40)
- [Fold-change target](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L85-L87)
- [Differential-expression input selection](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L187-L199)

## 3. NRM-PRV-RAW: Retention of input intensities

The pipeline copies `intensity` into a global or contrast-specific column and normalises the derived columns. The helper replaces the selected column via a join keyed by peptide and sample. Quickstart returns the dataset and saves it as `dataset.RData` when file output is enabled. Direct use of the matrix helper returns a normalised matrix, and direct use of the table helper replaces the column chosen by the caller.

- [Global intensity copy](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L333-L344)
- [Contrast intensity copy](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L386-L389)
- [Derived-column normalisation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L428-L440)
- [Join of normalised values](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L797-L825)
- [Dataset export](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L259-L273)
- [Dataset return](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L289-L293)

## 4. NRM-STD-TEST: Correctness against known results

The active test uses benchmark matrices and compares a fresh normalisation result with the first result from the same method after advancing the random-number state. It checks reproducibility without an independent expected result or a fixed seed in that test. The separate data-integrity example and its seed are commented out. The custom single-quantile example prints a worked result without an assertion. These checks leave the correctness coverage required by G5.4 and G5.5 incomplete.

- [Repeat-run assertions](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_normalization_reproducibility.R#L1-L29)
- [Benchmark matrix fixtures](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/prepare_test_datasets.R#L56-L70)
- [Commented normalisation example](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_normalization.R#L2-L45)
- [Worked custom example](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/custom_norm_dea.md#L116-L138)

# Defects noticed

- The custom-normalisation guide calls its example quantile normalisation, but the code only aligns the 95th percentile by a column shift. [Code](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/custom_norm_dea.md#L101-L114), [Description](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/custom_norm_dea.md#L63-L67)
- The pairscale option is described and logged as within- and between-group scaling, but its computed cluster assignments are not passed to pairscale_mode(). [Code](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L282-L310), [Algorithm description](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L32)
- The reproducibility test iterates through options that require protein IDs, but its matrix calls omit group_by_rows. [Code](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_normalization_reproducibility.R#L12-L21), [Required protein identifiers](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L126-L152)

# Not run

- MS-DAP, its tests, examples and exports were not executed. The qpda-review skill requires source inspection only.
- Dependency internals and external publications were not checked. The review used the pinned MSDAP component and the skill references.
- The harness version and exact model ID were not exposed in the session.
