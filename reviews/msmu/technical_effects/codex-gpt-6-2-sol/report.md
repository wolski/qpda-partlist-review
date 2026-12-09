---
title: "msmu — Technical-effect correction: AI-assisted part review"
author: "Codex (AI-assisted, Codex / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: msmu
  part: technical_effects
  components:
    - name: msmu
      repository: https://github.com/bertis-informatics/msmu
      version: v0.4.5
      commit: fafd424cfe6f96e45f34524878d6983b5c4d4d82
  harness: Codex
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: TEC-STD-DOC
      verdict: "✗"
      reason: "Median centering lacks a primary reference, and the ComBat and limma batch guidance leaves key design assumptions unstated. See 1."
    - criterion: TEC-UNB-BIOLOGY
      verdict: "✗"
      reason: "Limma fits condition and batch jointly, while the corrected-matrix workflow lacks general condition protection and downstream degrees-of-freedom accounting. See 2."
    - criterion: TEC-PRV-RAW
      verdict: "✗"
      reason: "The correction returns a copy with the selected matrix replaced, so retaining the uncorrected values alongside it requires an explicit snapshot. See 3."
    - criterion: TEC-STD-TEST
      verdict: "✗"
      reason: "GIS/IRS and median centering have expected-value tests, but ComBat, LOWESS and limma batch adjustment lack comparable recovery assertions. See 4."
  features:
    - label: technical effects handled as a corrected matrix
      status: "found"
      implementation: "mm.pp.correct_batch_effect(method=\"gis\", \"median_center\", \"combat\", or \"continuous\")"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L83-L135"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/batch_correction.md#L5-L27"
    - label: technical effects handled as a model term
      status: "found"
      implementation: "mm.tl.run_de(stat_method=\"limma\", covariates=[\"batch\"])"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L163-L187"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L74-L105"
    - label: run-order drift correction
      status: "found"
      implementation: "mm.pp.correct_batch_effect(method=\"continuous\", category=\"run_order\")"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L276-L320"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/batch_correction.md#L37-L52"
  new_features: []
  defects:
    - summary: "The data guide says batch correction preserves sparse output for sparse input, but ComBat deliberately returns dense output."
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L155-L161"
  not_run:
    - "Runtime behavior, numerical outputs, examples, and test results were not checked because the review is source-only."
    - "InMoose internals were outside the pinned component and were not inspected. The report traces the arguments passed by msmu and the outputs it consumes."
    - "The exact harness version and deployed model identifier were unavailable."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: msmu
> Part: technical_effects
> Components, each to be cloned at the given version:
> - msmu: https://github.com/bertis-informatics/msmu at v0.4.5
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin.

# Method

- Components cloned: msmu at `fafd424cfe6f96e45f34524878d6983b5c4d4d82`.
- Commands run, verbatim, with their exit status:
  - `cat .agents/skills/qpda-review/SKILL.md; ls -a` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -n 'technical_effects' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `git clone --depth 1 --branch v0.4.5 https://github.com/bertis-informatics/msmu src/msmu` (exit 0)
  - `head -25 harness.log` (exit 0)
  - `sed -n '110,166p' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `git -C src/msmu rev-parse HEAD` (exit 0)
  - `rg --files src/msmu` (exit 0)
  - `nl -ba src/msmu/docs/how-it-works/batch_correction.md` (exit 0)
  - `nl -ba src/msmu/msmu/_preprocessing/_batch_correction.py` (exit 0)
  - `nl -ba src/msmu/tests/test_preprocessing_correct_batch.py` (exit 0)
  - `rg -n -A 5 'G1\.0|G1\.3|G5\.4|G5\.6' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `rg -n -i 'run.order|acquisition.order|correct_batch|covariate|batch_key|batch effect|blocking term' src/msmu/msmu src/msmu/docs src/msmu/tests src/msmu/README.md -g '*.py' -g '*.md'` (exit 0)
  - `sed -n '240,375{=;p;}' src/msmu/msmu/_preprocessing/_batch_correction.py` (exit 0)
  - `rg -n '^' src/msmu/tests/test_preprocessing_correct_batch.py -g '*.py'` (exit 0)
  - `rg -n 'def |layer|raw|batch' src/msmu/msmu/_preprocessing/_normalisation.py` (exit 0)
  - `rg -n 'limma|batch|covariates' src/msmu/docs/how-it-works/dea.md` (exit 0)
  - `rg -n 'design|rank|df_resid|def |covariate' src/msmu/msmu/_statistics/_limma.py` (exit 0)
  - `rg -n 'design|covariate|^def run|from .* import.*dea' src/msmu/msmu/_tools/_dea.py src/msmu/msmu/_tools/__init__.py` (exit 0)
  - `rg -n -i 'drift|combat|lowess|regress.*out|batch.correct|technical replicate' src/msmu/docs -g '*.md'` (exit 0)
  - `rg -n '^' src/msmu/docs/how-it-works/data.md` (exit 0)
  - `rg -n '^' src/msmu/tests/test_tools_limma.py` (exit 0)
  - `rg -n '^' src/msmu/msmu/_statistics/_limma.py` (exit 0)
  - `rg -n '^' src/msmu/docs/how-it-works/dea.md` (exit 0)
  - `rg -n '"run_order"|method.*continuous|method.*combat|clone_layer|copy_layer' src/msmu/msmu src/msmu/tests src/msmu/docs -g '*.py' -g '*.md'` (exit 0)
  - `rg -n -A 28 '^def save_layer' src/msmu/msmu/_data.py` (exit 0)
  - `rg -n -A 9 '^def test_covariate_adjustment' src/msmu/tests/test_tools_limma.py` (exit 0)
  - `rg -n -A 22 '^def simple_mdata_protein' src/msmu/tests/conftest.py` (exit 0)
  - `rg -n 'fit_matrix|require_residual_df|build_contrast|layer=' src/msmu/msmu/_tools/_dea.py` (exit 0)
  - `rg -n -i 'batch|lowess|combat|correct_batch' src/msmu/docs/tutorials -g '*.ipynb' -o --count` (exit 0)
  - `git -C src/msmu status --short` (exit 0)
  - `rg -n -i 'batch|lowess|combat|correct_batch' src/msmu/docs/tutorials -g '*.ipynb' --max-columns 220` (exit 0)
  - `rg -n -A 20 '^    def validate\(' src/msmu/msmu/_tools/_dea.py` (exit 0)
  - `rg -n -A 12 '^def simple_mdata\(' src/msmu/tests/conftest.py` (exit 0)
  - `rg -n '^' src/msmu/msmu/_preprocessing/__init__.py src/msmu/msmu/_tools/__init__.py` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

msmu v0.4.5 offers GIS/IRS, median centering, ComBat, and LOWESS matrix correction, plus batch adjustment in limma. All three feature rows are present. The four criteria have gaps in documentation, condition protection and degrees-of-freedom accounting for matrix correction, automatic retention of uncorrected intensities, and tests of known effects.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TEC-STD-DOC | ✗ | Median centering lacks a primary reference, and the ComBat and limma batch guidance leaves key design assumptions unstated. See 1. |
| TEC-UNB-BIOLOGY | ✗ | Limma fits condition and batch jointly, while the corrected-matrix workflow lacks general condition protection and downstream degrees-of-freedom accounting. See 2. |
| TEC-PRV-RAW | ✗ | The correction returns a copy with the selected matrix replaced, so retaining the uncorrected values alongside it requires an explicit snapshot. See 3. |
| TEC-STD-TEST | ✗ | GIS/IRS and median centering have expected-value tests, but ComBat, LOWESS and limma batch adjustment lack comparable recovery assertions. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| technical effects handled as a corrected matrix | found | [`mm.pp.correct_batch_effect(method="gis", "median_center", "combat", or "continuous")`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L83-L135), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/batch_correction.md#L5-L27) |
| technical effects handled as a model term | found | [`mm.tl.run_de(stat_method="limma", covariates=["batch"])`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L163-L187), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L74-L105) |
| run-order drift correction | found | [`mm.pp.correct_batch_effect(method="continuous", category="run_order")`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L276-L320), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/batch_correction.md#L37-L52) |

New features (no row yet):

none

# Details

## 1. TEC-STD-DOC: Method references and assumptions

The batch guide documents GIS/IRS pooled-reference channels and the expected input scale, the balance assumption for median centering, and the ordered input for LOWESS. It cites Plubell et al. for IRS, Colange et al. for the InMoose implementation, and Čuklina et al. for the proteomics application of LOWESS. Median centering has no primary reference, and the ComBat entry describes location and scale correction without explaining the design required to distinguish batch from biology.

The differential expression guide cites Smyth (2004) for the limma methodology and Ritchie et al. and shows how to include batch as a covariate. It does not describe the additive batch assumption or the need for an estimable biological contrast when batch and condition overlap.

- [Correction methods and input assumptions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/batch_correction.md#L46-L53)
- [Batch correction references](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/batch_correction.md#L55-L67)
- [Limma batch covariate example](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L74-L105)
- [Limma references](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L126-L138)

## 2. TEC-UNB-BIOLOGY: Protection of biological contrasts

The matrix correction API takes a technical metadata column and optionally pooled GIS sample names, with no separate biological design argument. GIS/IRS estimates its adjustments from pooled reference channels. Median centering uses batch medians under the documented balance assumption. ComBat receives intensities and batch indices, and LOWESS fits intensities against the ordered technical index. A condition associated with batch or run order can contribute to the variation removed by these label-blind fits. The documented DE workflow reads the selected matrix, and the limma test uses residual degrees of freedom from the DE fit itself. The matrix correction return path carries no correction degrees of freedom into that test.

When batch is supplied directly to limma on uncorrected values, the design includes the biological contrast and the batch covariate together, and inference uses the fitted model's residual degrees of freedom.

- [Correction API and method dispatch](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L28-L38)
- [GIS reference estimation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L161-L205)
- [Median centering and ComBat](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L222-L274)
- [LOWESS and technical index](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L288-L320)
- [Correction output](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L121-L135)
- [Matrix selection for DE](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L7-L9)
- [Joint design](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L163-L187)
- [Fit and residual degrees of freedom](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L219-L248)

## 3. TEC-PRV-RAW: Retention of uncorrected values

The function copies the input MuData, then assigns corrected values to the same .X or named layer in the returned copy. The original input object remains available if the caller keeps it. Within the returned object, side-by-side retention requires the documented optional snapshot workflow, such as using mm.dt.save_layer() before correcting .X. The limma covariate path uses the input values in the fit and produces no corrected matrix.

- [Input copy](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L83-L95)
- [Writes to the selected matrix](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L121-L135)
- [Optional snapshots](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L39-L53)
- [Snapshot implementation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_data.py#L18-L44)
- [Limma fit on the selected values](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L213-L248)

## 4. TEC-STD-TEST: Tests against known effects

The GIS/IRS protein fixture has a six-unit shift between corresponding samples in the two batches, and the test asserts the full corrected matrix. The median-centering tests assert exact expected values from fixed batch-labelled inputs.

The ComBat and continuous tests assert matrix shape, and the continuous test passes the batch column rather than the fixture's run-order column. A separate ComBat test checks densification. The limma covariate test checks output size and that some fold changes are finite. These assertions do not establish recovery of the expected signal after technical adjustment.

- [GIS/IRS fixture](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/conftest.py#L145-L155)
- [GIS/IRS expected matrix](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_correct_batch.py#L72-L95)
- [Median-centering known offsets and expected output](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_correct_batch.py#L195-L218)
- [ComBat and continuous smoke tests](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_correct_batch.py#L242-L261)
- [Fixture batch and run-order columns](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/conftest.py#L133-L141)
- [ComBat storage assertion](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_correct_batch.py#L347-L353)
- [Limma covariate smoke test](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_tools_limma.py#L192-L198)

# Defects noticed

- The data guide says batch correction preserves sparse output for sparse input, but ComBat deliberately returns dense output. [Data guide](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L155-L161), [correction output](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L121-L130), [test assertion](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_correct_batch.py#L347-L353).

# Not run

- Runtime behavior, numerical outputs, examples, and test results were not checked because the review is source-only.
- InMoose internals were outside the pinned component and were not inspected. The report traces the arguments passed by msmu and the outputs it consumes.
- The exact harness version and deployed model identifier were unavailable.
