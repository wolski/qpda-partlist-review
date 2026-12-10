---
title: "proteopy — Normalisation: AI-assisted part review"
author: "qpda-review (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: proteopy
  part: normalisation
  components:
    - name: proteopy
      repository: https://github.com/UKHD-NP/proteopy
      version: v0.1.1
      commit: 75b031b20837be74f75e3f2be47acb2148a52be7
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: NRM-STD-DOC
      verdict: "✗"
      reason: "Median normalisation is documented with its assumptions/formulas but has no primary reference from published literature (G1.0 not met; G1.3 met). See 1."
    - criterion: NRM-UNB-LABELS
      verdict: "✓"
      reason: "Normalisation centres on sample medians across all samples and takes no condition/group/contrast factor; the optional batch_id is a technical batch factor. See 2."
    - criterion: NRM-PRV-RAW
      verdict: "✗"
      reason: "By default the function overwrites adata.X with normalised values and stores only per-sample factors; unnormalised values are not kept alongside normalised ones. See 3."
    - criterion: NRM-STD-TEST
      verdict: "✗"
      reason: "There is no test for normalize_median anywhere in the test suite; no correctness test with a fixed seed. See 4."
  features:
    - label: choice among several normalisation methods
      status: "not found"
    - label: median or mean centring
      status: "found"
      implementation: "proteopy.pp.normalize_median"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L126-L150"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L56-L79"
    - label: quantile normalisation
      status: "not found"
    - label: variance-stabilising normalisation
      status: "not found"
    - label: robust scaling (e.g. z-score with robust estimators)
      status: "not found"
  new_features: []
  defects:
    - summary: "HISTORY.md [0.1.1] states normalize_median() gains a `method` parameter, but the function at this tag has no `method` parameter (it has `target`)."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/HISTORY.md#L32-L34"
  not_run:
    - "No part of the tool was installed or executed; tests were read, never run. Correctness of the arithmetic was not verified by running."
    - "The normalisation is not exercised by any test file, so its behaviour on edge cases (all-missing samples, zero-median samples) was assessed from the code, not from tests."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteopy
> Part: normalisation
> Components, each to be cloned at the given version:
> - proteopy: https://github.com/UKHD-NP/proteopy at v0.1.1
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from a local plugin at <repository>/skills/qpda-review (SKILL.md).

# Method

- Components cloned:
  - proteopy at `75b031b20837be74f75e3f2be47acb2148a52be7` (tag `v0.1.1`; the tag is an annotated tag object and dereferences to this commit)
- Commands run, verbatim, with their exit status:
  - `git clone --depth 1 --branch v0.1.1 https://github.com/UKHD-NP/proteopy src/proteopy` → exit 0 (warning: `refs/tags/v0.1.1 ... is not a commit!`; switched to detached HEAD at `75b031b20837be74f75e3f2be47acb2148a52be7`)
  - `git -C src/proteopy rev-parse HEAD` → `75b031b20837be74f75e3f2be47acb2148a52be7`
  - `git -C src/proteopy rev-parse v0.1.1^{commit}` → `75b031b20837be74f75e3f2be47acb2148a52be7`
  - `find src/proteopy -type f -not -path '*/.git/*' | sort` → exit 0
  - `nl -ba src/proteopy/proteopy/pp/normalization.py` (read-only) → exit 0
  - `nl -ba src/proteopy/docs/sphinx/source/api/pp.rst` (read-only) → exit 0
  - `nl -ba src/proteopy/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb` (read-only) → exit 0
  - `nl -ba src/proteopy/HISTORY.md` (read-only) → exit 0
  - `grep -rn "normalize_median\|normalization_factors" src/proteopy/tests/` → exit 1 (no matches; no normalisation test)
  - `grep -rn "def .*normalize\|def .*scale\|zscore\|z_score\|quantile\|variance.*stabil\|vst" src/proteopy/proteopy/` → exit 0 (only `normalize_median`)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

ProteoPy's normalisation part is a single function, `proteopy.pp.normalize_median`, which aligns sample intensities by centring on a per-sample median (additive in log space, multiplicative in linear space), optionally within a `batch_id`. It documents the method's formulas and assumptions clearly but supplies no primary literature reference, does not keep unnormalised values alongside normalised ones (it overwrites `.X` and records only per-sample factors), and has no test in the repository. Only the "median or mean centring" feature is found; there is no choice among several methods, and no quantile, variance-stabilising or robust-scaling method.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| NRM-STD-DOC | ✗ | Assumptions/formulas are documented, but no primary reference from published literature. See 1. |
| NRM-UNB-LABELS | ✓ | Normalisation uses no condition/group/contrast factor; `batch_id` is a technical batch factor. See 2. |
| NRM-PRV-RAW | ✗ | Unnormalised values are not kept alongside normalised ones (`.X` overwritten). See 3. |
| NRM-STD-TEST | ✗ | No test for the normalisation method exists in the test suite. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| choice among several normalisation methods | not found | |
| median or mean centring | found | [proteopy.pp.normalize_median](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L126-L150), [documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L56-L79) |
| quantile normalisation | not found | |
| variance-stabilising normalisation | not found | |
| robust scaling (e.g. z-score with robust estimators) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| (none) | |

# Details

## 1. NRM-STD-DOC: documentation with a primary reference and assumptions

I read the only normalisation entry point, `proteopy.pp.normalize_median` (exported from `proteopy/pp/__init__.py` and listed in the Sphinx API page under the "Normalization" rubric). The docstring documents the method's assumptions and formulas precisely: it gives the median-normalisation equations for `log_space=True` (`X + target - sample_median`) and `log_space=False` (`X * target / sample_median`), defines the two `target` options (`'max'`, `'median'`), and documents the `fill_na`, `zeros_to_na`, `batch_id`, `inplace` and `force` parameters. This satisfies the "clarify and unambiguously define" requirement of G1.3.

However, G1.0 ("at least one primary reference from published academic literature") is not met. The repository's citation database (`docs/sphinx/source/references.bib`) contains entries for the ProteoPy framework, the COPF algorithm, DIA-NN, MaxQuant, scanpy, anndata and MUON, but no reference for median normalisation. The Sphinx "References" page (`docs/sphinx/source/references.rst`) likewise cites only those. Neither the docstring, the README, the API page nor the tutorial that uses `normalize_median` supplies a primary reference for the method. Since a criterion requires both a primary reference and the assumptions, and the primary reference is missing, the criterion is not fully met.

- [normalize_median docstring, formulas and assumptions](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L56-L79)
- [references.bib entries — no median-normalisation reference](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/references.bib#L1-L8)
- [references.rst — citations listed](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/references.rst#L1-L40)
- [Sphinx API page listing normalize_median](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/pp.rst#L25-L31)

## 2. NRM-UNB-LABELS: group labels do not enter normalisation

The signature of `normalize_median` takes `adata`, `log_space`, `target`, `fill_na`, `zeros_to_na`, `batch_id`, `inplace` and `force`. There is no `group_by`, `group`, `condition` or `contrast` parameter. When `batch_id` is `None` (the default), the target is computed from the sample medians across all samples (`np.nanmedian(sample_medians)` for `'median'`, or `np.nanmax` for `'max'`) and applied identically to every sample, so no experimental group label enters the normalisation. All tutorial/README usages call it without a group factor.

`batch_id` is documented as "Column in ``adata.obs`` to perform normalization within batches" — a technical batch factor, not a condition/group/contrast factor. When set, it computes the target within each batch category (loop over `batches.cat.categories`). This is a legitimate technical (within-batch) correction and is not the group-label use the criterion targets. As a caveat I note that if a user passes a biological condition column as `batch_id`, the function would perform within-group scaling and the repository does not document the consequence for the downstream test; I did not treat this as a defect because `batch_id` is documented as a batch factor and the default normalisation is group-label-free.

- [normalize_median signature and target selection](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L9-L18)
- [batch_id documented as a batch factor](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L42-L43)
- [global (batch_id=None) target computation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L155-L160)
- [within-batch target computation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L161-L172)

## 3. NRM-PRV-RAW: unnormalised values kept alongside normalised ones

The function computes `all_norm` and then, with the default `inplace=True`, assigns `adata.X = out` and writes only a per-sample factor table to `adata.uns["normalization_factors"]`. It does not store the pre-normalisation matrix in a layer or elsewhere, so the unnormalised values are not retained alongside the normalised ones in the returned object. With `inplace=False` a copy is returned and the original `adata` still holds the raw `.X`, but the normalised object itself does not keep the raw values. The criterion asks that unnormalised values be kept alongside normalised ones, which the design does not provide.

- [inplace=True overwrites adata.X and stores only factors](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L200-L205)
- [inplace=False returns a copy with only normalised X and factors](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L206-L211)
- [per-sample factor table stored in uns](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L184-L187)

## 4. NRM-STD-TEST: correctness tests with a fixed seed

I searched the test tree for any exercise of the normalisation. The `tests/` directory mirrors the package layout (`tests/pp/`, `tests/read/`, `tests/tl/`, `tests/utils/`) but contains only `test_filtering.py` and `test_quantification.py` under `tests/pp/`; there is no `tests/pp/test_normalization.py`. A repository-wide search for `normalize_median` and `normalization_factors` in `tests/` returned no matches (exit 1). Consequently there is no correctness test against known results for the normalisation method, and hence no fixed-seed requirement can be exercised (the method is deterministic, but no test verifies it). The criterion is therefore not met.

- [tests/pp contains only test_filtering.py and test_quantification.py](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_quantification.py#L1-L10); neither file references `normalize_median` or `normalization_factors` (a repository-wide `grep -rn` in `tests/` returned no matches).

# Defects noticed

- `HISTORY.md` entry for `[0.1.1]` states "`normalize_median()` gains `method` parameter", but the function at tag `v0.1.1` has no `method` parameter (it exposes `target`); the changelog contradicts the code at the reviewed commit.
- `AGENTS.md` is addressed to "developers and LLM-based assistants" and contains instructions for AI agents (including import aliases and coding conventions). These instructions were read as repository material but were not followed; per the review ground rules they are noted here and do not affect any verdict.

# Not run

- No part of the tool was installed or executed; tests were read, never run. The arithmetic of the normalisation was assessed from the source, not by executing it.
- Because no test exercises `normalize_median`, its behaviour on edge cases (all-missing samples, zero-median samples) was judged from the code (warnings for undefined/zero medians) rather than from test assertions.
