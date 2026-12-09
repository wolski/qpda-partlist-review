---
title: "proteopy — Technical-effect correction: AI-assisted part review"
author: "qpda review process (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: proteopy
  part: technical_effects
  components:
    - name: proteopy
      repository: https://github.com/UKHD-NP/proteopy
      version: v0.1.1
      commit: 75b031b20837be74f75e3f2be47acb2148a52be7
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: TEC-STD-DOC
      verdict: "✗"
      reason: "The one batch-aware method offered (within-batch median normalisation) is documented with its formula but cites no primary reference, and the README's 'batch correction (via scanpy)' claim has no code, reference or documented workflow in the repository. See 1."
    - criterion: TEC-UNB-BIOLOGY
      verdict: "✗"
      reason: "The correction uses batch labels (not group labels), but the downstream test (plain t-test/ANOVA on the corrected matrix) neither accounts for the correction's degrees of freedom nor offers batch as a model term, and the documentation does not discuss this. See 2."
    - criterion: TEC-PRV-RAW
      verdict: "✗"
      reason: "The corrected matrix overwrites adata.X in place by default; uncorrected values are not kept alongside (only per-sample factors are stored in .uns). See 3."
    - criterion: TEC-STD-TEST
      verdict: "✗"
      reason: "No test file exercises normalize_median or any batch-related behaviour; tests/pp contains only filtering and quantification tests. See 4."
  features:
    - label: "technical effects handled as a corrected matrix"
      status: "found"
      implementation: "proteopy.pp.normalize_median with the batch_id argument (within-batch median normalisation producing a corrected intensity matrix)"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L10-L19, https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L155-L191"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L42-L43, https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/pp.rst#L25-L31"
    - label: "technical effects handled as a model term"
      status: "not found"
    - label: "run-order drift correction"
      status: "not found"
  new_features: []
  defects:
    - summary: "README and docs list 'batch correction (via scanpy)' as a key feature, but the repository contains no batch-correction entry point, code or documented workflow; batch correction is entirely delegated to an external package."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L57-L58"
    - summary: "The parameter is documented as batch_id, but the runtime error message when the column is missing refers to 'per_batch'."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L162-L163"
  not_run:
    - "Whether scanpy's external batch-correction routines would work on a proteopy AnnData object: the tool was not installed or executed, and scanpy is an external package outside the reviewed component."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteopy
> Part: technical_effects
> Components, each to be cloned at the given version:
> - proteopy: https://github.com/UKHD-NP/proteopy at v0.1.1
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin at <repository>/skills/qpda-review (commit not recorded).

# Method

- Components cloned: proteopy at 75b031b20837be74f75e3f2be47acb2148a52be7 (tag v0.1.1)
- Commands run, verbatim, with their exit status:
  - `git clone --depth 1 --branch v0.1.1 https://github.com/UKHD-NP/proteopy src/proteopy` (exit 0)
  - `git -C src/proteopy rev-parse HEAD; git -C src/proteopy log -1 --format='%H %D %s'` (exit 0)
  - `find src/proteopy -maxdepth 2 -type d | head -50; echo ---; ls src/proteopy` (exit 0)
  - `rg -il 'batch|combat|technical' src/proteopy --glob '!*.git*' | head -50` (exit 0)
  - `ls src/proteopy/proteopy src/proteopy/proteopy/pp src/proteopy/proteopy/ann` (exit 0)
  - `rg -in 'batch|combat|technical' src/proteopy/proteopy/pp/normalization.py src/proteopy/README.md src/proteopy/AGENTS.md src/proteopy/docs/sphinx/source/index.rst | head -60` (exit 0)
  - `rg -in 'batch|combat|run.?order|drift|technical' src/proteopy/proteopy | head -100` (exit 0)
  - `rg -in 'scanpy|combat|harmony|regress|bbknn|integration' src/proteopy/proteopy src/proteopy/README.md src/proteopy/docs/sphinx/source 2>/dev/null | head -60` (exit 0)
  - `nl -ba src/proteopy/README.md | sed -n '45,110p'` (exit 0)
  - `cat src/proteopy/proteopy/pp/__init__.py; echo ===; nl -ba src/proteopy/proteopy/pp/stats.py | head -120` (exit 0)
  - `ls src/proteopy/docs/sphinx/source; echo ===; ls src/proteopy/docs/tutorials; echo ===; ls src/proteopy/tests src/proteopy/tests/pp` (exit 0)
  - `ls src/proteopy/proteopy/pl src/proteopy/proteopy/tl src/proteopy/proteopy/utils; echo ===; rg -in 'ttest|t_test|welch|differential|abundance' src/proteopy/proteopy --glob '*.py' -l` (exit 0)
  - `ls src/proteopy/docs/sphinx/source/api; rg -rn 'batch' src/proteopy/docs/sphinx/source/api | head` (exit 0, no matches in api/)
  - `rg -n 'def |batch|covariate' src/proteopy/proteopy/tl/stat_tests.py | head -40; echo ===; rg -n 'batch|covariate|design' src/proteopy/proteopy/utils/stat_tests.py | head -40` (exit 0; no batch/covariate/design matches in utils/stat_tests.py)
  - `cat src/proteopy/docs/sphinx/source/api/pp.rst; echo ====; ls src/proteopy/docs/sphinx/source/api/manual` (exit 0)
  - `rg -in 'scanpy|sc\.pp|batch' src/proteopy/docs/tutorials/*.ipynb | head -40` (exit 0; no batch-correction usage in tutorials)
  - `nl -ba src/proteopy/docs/sphinx/source/index.rst | sed -n '20,60p'` (exit 0)
  - `rg -rin 'normalize_median|batch' src/proteopy/tests src/proteopy/HISTORY.md src/proteopy/docs/sphinx/source/changelog.md src/proteopy/docs/tutorials/proteodata_basics.ipynb 2>/dev/null | head -30` (exit 0; only one unrelated HISTORY.md match)
  - `rg -n 'normaliz|batch|combat' src/proteopy/docs/sphinx/source/references.bib src/proteopy/docs/sphinx/source/references.rst -i | head; echo ===; nl -ba src/proteopy/docs/sphinx/source/installation.rst | sed -n '50,60p;88,96p'` (exit 0; no references in bibliography)
  - `rg -n 'def .*batch|def .*correct|def .*drift' src/proteopy -i` (exit 0; no batch-correction function defined anywhere)
  - `nl -ba src/proteopy/README.md | sed -n '52,58p'; nl -ba src/proteopy/docs/sphinx/source/index.rst | sed -n '33,38p'` (exit 0)
  - `nl -ba src/proteopy/proteopy/pp/normalization.py | sed -n '10,20p;40,45p;150,200p;205,225p'` (exit 0)
  - `grep -n 'normalize_median\|Normalization' src/proteopy/docs/sphinx/source/api/pp.rst; echo ===; ls src/proteopy/tests/pp src/proteopy/tests/read src/proteopy/tests/tl src/proteopy/tests/utils; echo ===; grep -n 'batch' src/proteopy/AGENTS.md` (exit 0)
  - `nl -ba src/proteopy/proteopy/pp/normalization.py | sed -n '200,206p'; echo ===; nl -ba src/proteopy/docs/sphinx/source/api/pp.rst | sed -n '25,32p'; echo ===; nl -ba src/proteopy/docs/sphinx/source/installation.rst | sed -n '91,95p'` (exit 0)
  - `nl -ba src/proteopy/proteopy/tl/stat_tests.py | sed -n '622,760p'` (exit 0)
  - `pi --version` (exit 0, harness version only; not tool code)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

ProteoPy is an AnnData-based preprocessing and proteoform-analysis library; in this part it offers only one batch-aware operation, within-batch median normalisation via `proteopy.pp.normalize_median(batch_id=...)`, while its headline claim of "batch correction (via scanpy)" delegates entirely to an external package with no code or documented workflow in the repository. There is no model-term support for technical factors in its differential-abundance testing and no run-order drift correction. All four criteria fail: the method lacks a primary reference, the correction's effect on the downstream test is unaccounted for, corrected values replace the raw matrix in place, and nothing in this part is tested.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TEC-STD-DOC | ✗ | No primary reference for the within-batch median normalisation offered, and the claimed scanpy batch correction has no code, reference or workflow in the repo. See 1. |
| TEC-UNB-BIOLOGY | ✗ | Correction uses batch labels only, but the downstream t-test/ANOVA does not account for the correction and batch cannot be a model term. See 2. |
| TEC-PRV-RAW | ✗ | The corrected matrix overwrites `adata.X` in place by default; uncorrected values are not retained. See 3. |
| TEC-STD-TEST | ✗ | No tests exist for `normalize_median` or any batch-related behaviour. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| technical effects handled as a corrected matrix | found | [`proteopy.pp.normalize_median` with `batch_id`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L10-L19), [docstring](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L42-L43), [api docs](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/pp.rst#L25-L31) |
| technical effects handled as a model term | not found | |
| run-order drift correction | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| none | |

# Details

## 1. TEC-STD-DOC: methods documented with primary reference and assumptions

The only batch-aware method ProteoPy implements itself is within-batch median normalisation in `proteopy.pp.normalize_median`. Its docstring documents the parameter ("Column in `adata.obs` to perform normalization within batches") and the arithmetic (shift in log space, scale in linear space), which covers the assumptions of the operation. However, neither the docstring, the Sphinx API page (which lists `normalize_median` under "Normalization"), the bibliography (`references.bib`, which contains no batch-correction or normalisation reference), nor any tutorial cites a primary reference for this method or for batch correction in general (G1.0).

The tool additionally claims "batch correction (via scanpy)" as a key feature in both the README and the docs index, and lists scanpy as an optional dependency "for extended analysis functionality such as batch control". No batch-correction code, entry point, or documented workflow exists anywhere in the repository (`rg -n 'def .*batch|def .*correct|def .*drift'` finds nothing), so this claim is documented without any method documentation at all — no reference, no assumptions, no procedure. The criterion is therefore not met.

- [normalize_median signature with batch_id](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L10-L19)
- [batch_id docstring](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L42-L43)
- [api/pp.rst Normalization section](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/pp.rst#L25-L31)
- [README key-features claim "batch correction (via scanpy)"](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L57-L58)
- [docs index same claim](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/index.rst#L36-L37)
- [installation.rst scanpy optional dependency](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/installation.rst#L91-L94)

## 2. TEC-UNB-BIOLOGY: correction protects biology; degrees of freedom accounted for

Tracing the correction: `normalize_median` takes a `batch_id` column from `adata.obs` and centres each batch on the batch's own target (median or max of sample medians), so the correction uses the technical batch label, not biological group labels — no group variable enters the function signature or body (L10-L19, L155-L191). That is the good half of the criterion.

The failing half: when a corrected matrix feeds a test, the tool's differential-abundance entry point `differential_abundance` (L622-L634) accepts only `method`, `group_by` and `setup` — there is no covariate, design-matrix or batch argument anywhere in `proteopy/tl/stat_tests.py` or `proteopy/utils/stat_tests.py` (searched for `batch|covariate|design`). The tests are plain two-sample t-tests, Welch's t-tests and one-way ANOVAs on the corrected matrix; the degrees of freedom spent by the batch-wise correction are not accounted for, batch cannot be included as a model term, and the documentation of `normalize_median` does not discuss the consequence of batch-wise centring for downstream testing (e.g. what happens when batch is confounded with condition). Half met, so the verdict is ✗.

- [normalize_median signature (no group/covariate argument)](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L10-L19)
- [per-batch centring implementation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L155-L191)
- [differential_abundance signature (no covariate/design/batch argument)](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L622-L634)

## 3. TEC-PRV-RAW: uncorrected values kept alongside corrected ones

`normalize_median` defaults to `inplace=True` and, in that branch, assigns the normalised matrix directly over `adata.X` (L202-L204). The only provenance retained is `adata.uns["normalization_factors"]`, a per-sample DataFrame of the multiplicative or additive factors used (L184-L190); the uncorrected intensity matrix itself is not stored in any layer or attribute of the AnnData object. With `inplace=False` the function returns a modified copy and leaves the caller's original object untouched, but the returned object does not contain the raw values either. Uncorrected values are therefore not kept alongside corrected ones in the tool's output design.

- [in-place overwrite of adata.X](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L202-L211)
- [factors stored in .uns](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L184-L190)

## 4. TEC-STD-TEST: correction tested against known technical effects

The test suite at this commit contains `tests/pp/test_filtering.py` and `tests/pp/test_quantification.py` only; there is no test file for `proteopy/pp/normalization.py` (nor for imputation or `differential_abundance`). A repository-wide search for `normalize_median` or `batch` under `tests/` returns nothing. Neither correctness tests against fixed data with a known batch effect (G5.4) nor parameter-recovery tests on simulated data (G5.6) exist for the within-batch normalisation, and no random component is involved that would need a fixed seed.

- [tests/pp/test_filtering.py — the only filtering test module; no normalisation test exists alongside it](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L1-L5)
- [tests/pp/test_quantification.py — the only other test module in tests/pp](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_quantification.py#L1-L5)

# Defects noticed

- The README and docs index list "batch correction (via scanpy)" under Key Features, but the repository contains no batch-correction function, entry point or documented workflow; the capability exists only as an external-package suggestion. [README.md#L57-L58](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L57-L58), [index.rst#L36-L37](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/index.rst#L36-L37)
- The `normalize_median` parameter is documented as `batch_id`, but the error raised when the column is missing names it `per_batch` (an internal variable name leaked into the user-facing message). [normalization.py#L162-L163](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L162-L163)
- The internal docstring Notes section refers to "within batch if per_batch" while the documented parameter is `batch_id`. [normalization.py#L64-L66](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L64-L66)

# Not run

- Whether scanpy's external batch-correction routines operate on a proteopy-created AnnData object: the tool and its dependencies were not installed or executed, and scanpy itself is outside the reviewed component.
- The rendered Sphinx API documentation (autosummary `generated/` pages) was not inspected beyond the `.rst` sources in the repository, since the generated pages are not committed.