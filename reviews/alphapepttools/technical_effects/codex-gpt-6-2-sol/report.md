---
title: "alphapepttools — Technical-effect correction: AI-assisted part review"
author: "Codex (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: alphapepttools
  part: technical_effects
  components:
    - name: alphapepttools
      repository: https://github.com/MannLabs/alphapepttools
      version: v0.5.1
      commit: a72c02b051954b2bc63b8b3abf89d58c2fad7445
  harness: "Codex version unavailable"
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: TEC-STD-DOC
      verdict: "✗"
      reason: "ComBat and IRS have primary references, but the batch-adjusted eBayes method lacks a primary citation and explicit assumptions for the joint fit. See 1."
    - criterion: TEC-UNB-BIOLOGY
      verdict: "✗"
      reason: "The joint eBayes fit accounts for batch and ComBat can retain supplied biological covariates, but virtual-reference IRS uses all samples in each run without protecting condition differences. See 2."
    - criterion: TEC-PRV-RAW
      verdict: "✗"
      reason: "The tutorials can preserve inputs using copied layers or objects, but the default matrix methods overwrite the selected values without saving them alongside the output. See 3."
    - criterion: TEC-STD-TEST
      verdict: "✗"
      reason: "IRS and the batch-adjusted eBayes fit have known-effect tests, but the ComBat wrapper tests check Scanpy agreement without asserting recovery from an independently specified batch effect. See 4."
  features:
    - label: technical effects handled as a corrected matrix
      status: "found"
      implementation: "pp.scanpy_pycombat; pp.irs"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L191-L228"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L130-L159"
    - label: technical effects handled as a model term
      status: "found"
      implementation: "tl.diff_exp_ebayes(categorical_covariate_column=...)"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L775-L804"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L718-L730"
    - label: run-order drift correction
      status: "not found"
  new_features: []
  defects:
    - summary: "The design-matrix docstring describes the columns as features in its return description even though they are condition and covariate indicators."
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L75-L87"
  not_run:
    - "Runtime behavior, test outcomes, and notebook outputs were not verified by execution, as required by the read-only review. The tool and its dependencies were not installed."
    - "Scanpy and InMoose internals were outside the pinned component and were not inspected. The review traced the wrapper calls in alphapepttools."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: alphapepttools
> Part: technical_effects
> Components, each to be cloned at the given version:
> - alphapepttools: https://github.com/MannLabs/alphapepttools at v0.5.1
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin.

# Method

- Components cloned: alphapepttools at a72c02b051954b2bc63b8b3abf89d58c2fad7445.
- Commands run, verbatim, with their exit status
  - `cat .agents/skills/qpda-review/SKILL.md` (exit 0)
  - `git clone --depth 1 --branch v0.5.1 https://github.com/MannLabs/alphapepttools src/alphapepttools` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -n -A 95 'technical_effects' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `git -C src/alphapepttools rev-parse HEAD` (exit 0)
  - `rg --files --hidden -g '!.git' src/alphapepttools` (exit 0)
  - `rg -in --hidden -g '!.git' -g '!*.ipynb' -g '!uv.lock' 'batch|drift|covariate|blocking|run.order|combat|technical effect|confound|formula' src/alphapepttools` (exit 0)
  - `rg -n 'G1\.0|G1\.3|G5\.4|G5\.6' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `ls -a` (exit 0)
  - `sed -n '60,69p;110,121p;484,513p' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `nl -ba src/alphapepttools/src/alphapepttools/pp/batch_correction.py` (exit 0)
  - `nl -ba src/alphapepttools/tests/pp/test_batch_correction.py` (exit 0)
  - `nl -ba src/alphapepttools/docs/api.md` (exit 0)
  - `rg -n --max-columns 200 'scanpy_pycombat|combat\(|run.order|drift|categorical_covariate_column' src/alphapepttools/docs/notebooks` (exit 0)
  - `sed -n '128,225p;630,819p' src/alphapepttools/src/alphapepttools/tl/diff_exp/ebayes.py` (exit 0)
  - `rg -n --max-columns 220 'diff_exp|combat|batch effect|Johnson|Smyth' src/alphapepttools/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb src/alphapepttools/docs/notebooks/studies/study_03_biomarker_skin.ipynb src/alphapepttools/docs/notebooks/studies/study_01_biomarker_csf.ipynb src/alphapepttools/docs/references.bib src/alphapepttools/README.md` (exit 0)
  - `rg -in --hidden -g '!.git' --max-columns 200 'run.?order|acquisition.?order|\bdrift\b|lowess|loess|removeBatchEffect|batch correction' src/alphapepttools` (exit 0)
  - `sed -n '1285,1354p' src/alphapepttools/tests/tl/test_diff_exp.py` (exit 0)
  - `head -30 harness.log` (exit 0)
  - `rg -n '^' src/alphapepttools/src/alphapepttools/tl/diff_exp/ebayes.py` (exit 0)
  - `rg -n 'Smyth|limma|IRS|Internal Reference' src/alphapepttools/docs/references.bib src/alphapepttools/src/alphapepttools/pp/norm.py src/alphapepttools/tests/pp/test_norm.py` (exit 0)
  - `rg -n --max-columns 220 -C 4 'apt.pp.scanpy_pycombat|apt.tl.diff_exp_ebayes|ttest|shifting of the data' src/alphapepttools/docs/notebooks/studies/study_01_biomarker_csf.ipynb src/alphapepttools/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb` (exit 0)
  - `rg -n '^' src/alphapepttools/tests/tl/test_diff_exp.py` (exit 0)
  - `rg -n '^## Technical' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `head -1 harness.log` (exit 0)
  - `rg -n -A 170 '^def irs' src/alphapepttools/src/alphapepttools/pp/norm.py` (exit 0)
  - `rg -n -A 150 '^class TestIRS' src/alphapepttools/tests/pp/test_norm.py` (exit 0)
  - `rg -n --max-columns 180 -C 3 'log2_combat|diff_exp|ttest' src/alphapepttools/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb` (exit 0)
  - `git -C src/alphapepttools status --short` (exit 0)
  - `rg -n --max-columns 150 'Smyth|Ritchie|limma' src/alphapepttools/docs src/alphapepttools/README.md -g '!*.ipynb'` (exit 1)
  - `rg -n -i --max-columns 200 'apt\.pp\.irs|diff_exp|t-test|wilcox|mann.whitney|uncorrected' src/alphapepttools/docs/notebooks/studies/study_03_biomarker_skin.ipynb src/alphapepttools/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb` (exit 0)
  - `rg -n 'Smyth|Ritchie|limma|additiv|full rank' src/alphapepttools/src/alphapepttools/tl/diff_exp/ebayes.py` (exit 0)
  - `rg -in --hidden -g '!.git' --max-columns 200 'run.?order|acquisition.?order|\bdrift\b|lowess|loess' src/alphapepttools` (exit 0)
  - `rg -n -i 'batch|preprocess|normaliz' src/alphapepttools/README.md` (exit 0)
  - `rg -n 'scanpy_pycombat|diff_exp_ebayes|\birs\b' src/alphapepttools/src/alphapepttools/pp/__init__.py src/alphapepttools/src/alphapepttools/tl/__init__.py` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

alphapepttools v0.5.1 handles batch effects through ComBat and internal reference scaling on intensity matrices and through a categorical covariate in differential-expression inference. The source review found no dedicated run-order drift correction, and each of the four criteria had a documented design or test coverage gap.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TEC-STD-DOC | ✗ | ComBat and IRS have primary references, but the batch-adjusted eBayes method lacks a primary citation and explicit assumptions for the joint fit. See 1. |
| TEC-UNB-BIOLOGY | ✗ | The joint eBayes fit accounts for batch and ComBat can retain supplied biological covariates, but virtual-reference IRS uses all samples in each run without protecting condition differences. See 2. |
| TEC-PRV-RAW | ✗ | The tutorials can preserve inputs using copied layers or objects, but the default matrix methods overwrite the selected values without saving them alongside the output. See 3. |
| TEC-STD-TEST | ✗ | IRS and the batch-adjusted eBayes fit have known-effect tests, but the ComBat wrapper tests check Scanpy agreement without asserting recovery from an independently specified batch effect. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| technical effects handled as a corrected matrix | found | [pp.scanpy_pycombat](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L191-L228), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L130-L159). [pp.irs](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L321-L359), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L257-L293). |
| technical effects handled as a model term | found | [tl.diff_exp_ebayes(categorical_covariate_column=...)](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L775-L804), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L718-L730). |
| run-order drift correction | not found | |

New features (no row yet):

none

# Details

## 1. TEC-STD-DOC: References and assumptions

The ComBat docstring cites Johnson et al. and requires a NaN-free intensity matrix. The TMT tutorial describes plex-specific shifts and scales and gives the approximate normality assumption and log-transform guidance. IRS cites Plubell et al. and describes the shared reference, multiplicative rescaling and the option to use the run mean.

The eBayes API names Limma, identifies the categorical covariate and illustrates adjustment for batch. Its design-matrix helper explains indicator coding. The public documentation supplies no primary reference for the moderated model and leaves the additive batch effect and the need for an estimable condition contrast implicit.

- [ComBat inputs and primary reference](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L130-L147), [reference list](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L186-L189), [TMT tutorial assumptions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb#L778-L782)
- [IRS method and primary reference](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L257-L298)
- [eBayes public documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L647-L759), [covariate coding](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L63-L87)

## 2. TEC-UNB-BIOLOGY: Biological signal and inference

ComBat passes the caller's optional biological covariates to Scanpy along with the batch factor. The wrapper returns the corrected intensities without passing correction degrees of freedom to a later test. In the CSF workflow, ComBat is illustrated for PCA and differential expression fits an uncorrected input with a covariate. In that model, condition and batch indicators enter the same fit, and residual degrees of freedom use observed sample count minus fitted design rank before moderation.

IRS with a shared reference estimates scaling from reference samples. With the documented virtual reference, it estimates scaling from all samples within each plex. No condition term enters that calculation, so a change in the condition mix across plexes can enter the scaling estimate.

- [ComBat covariate documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L143-L150), [Scanpy call and returned matrix](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L202-L228)
- [CSF plate correction for PCA](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_01_biomarker_csf.ipynb#L1706-L1714), [CSF covariate-adjusted inference](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_01_biomarker_csf.ipynb#L1988-L1993)
- [Joint design](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L102-L116), [Rank-based degrees of freedom](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L193-L212), [Fit and moderation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L775-L804)
- [IRS reference selection and scaling](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L321-L352)

## 3. TEC-PRV-RAW: Retention of uncorrected values

ComBat and IRS replace the selected layer or `adata.X`. Using `inplace=False` keeps the original in the caller's original object, while the returned copy contains corrected values at the selected location. The TMT tutorial demonstrates creating a separate layer before ComBat. The model-term approach reads the input intensities for inference and does not produce a corrected intensity matrix.

- [ComBat copy and replacement behavior](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L148-L159), [ComBat assignment](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L221-L228)
- [IRS copy behavior](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L283-L293), [IRS assignment](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L350-L359)
- [Separate ComBat layer in the TMT tutorial](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb#L800-L805), [Input to the joint model](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L153-L161)

## 4. TEC-STD-TEST: Known technical effects in tests

The IRS tests check corrected intensities against hand-calculated scaling factors for both explicit and virtual references. The eBayes test generates an unevenly distributed batch with known feature-specific offsets and checks that the adjusted condition effect comes within a stated tolerance of the simulated effect. This is evidence of correctness and parameter-recovery test design under G5.4 and G5.6.

ComBat's tests check agreement with a direct call to the same Scanpy routine and cover replacement of the intended matrix and preservation of the input in copy mode. The docstring simulates batch offsets but does not assert their removal. The wrapper therefore has a correctness comparison without a known-effect recovery assertion.

- [IRS known scaling factors](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_norm.py#L195-L267), [IRS assertions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_norm.py#L269-L337)
- [Simulated batch offsets and adjusted effect assertion](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L1285-L1350)
- [ComBat reference and assertions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_batch_correction.py#L64-L119), [ComBat offset example](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L170-L184)

# Defects noticed

- The design-matrix docstring describes the columns as features in its return description even though they are condition and covariate indicators. [Design-matrix return description](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L75-L87), [Indicator construction](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L102-L116).

# Not run

- Runtime behavior, test outcomes, and notebook outputs were not verified by execution, as required by the read-only review. The tool and its dependencies were not installed.
- Scanpy and InMoose internals were outside the pinned component and were not inspected. The review traced the wrapper calls in alphapepttools.
