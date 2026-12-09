---
title: "proteopy — normalisation: AI-assisted part review"
author: "wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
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
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: NRM-STD-DOC
      verdict: "✗"
      reason: "The one method is documented with its formulas and parameters, but no primary reference and no stated assumptions anywhere in the repository. See 1."
    - criterion: NRM-UNB-LABELS
      verdict: "✓"
      reason: "Normalisation takes no group labels; the only covariate argument is a technical batch column. See 2."
    - criterion: NRM-PRV-RAW
      verdict: "✗"
      reason: "The default inplace call overwrites adata.X; only per-sample factors are kept, the unnormalised matrix is not retained by the function. See 3."
    - criterion: NRM-STD-TEST
      verdict: "✗"
      reason: "No test file exercises normalisation; the test suite covers filtering and quantification only. See 4."
  features:
    - label: "choice among several normalisation methods"
      status: "not found"
    - label: "median or mean centring"
      status: "found"
      implementation: "pr.pp.normalize_median (per-sample median scaling or shift, target 'median' or 'max', optional within-batch)"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L9-L211"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/pp.rst#L25-L31"
    - label: "quantile normalisation"
      status: "not found"
    - label: "variance-stabilising normalisation"
      status: "not found"
    - label: "robust scaling (e.g. z-score with robust estimators)"
      status: "not found"
  new_features: []
  defects:
    - summary: "HISTORY.md claims normalize_median() gained a 'method' parameter in v0.1.1, but the v0.1.1 signature has 'target', not 'method'."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/HISTORY.md#L32-L34"
  not_run:
    - "Nothing was installed or executed, per the skill's rules; tutorial notebooks were read as JSON, so their recorded outputs (boxplots before/after normalisation) could not be verified against the current code."
    - "The README's mention of 'batch correction (via scanpy)' was not investigated further, since batch correction belongs to the technical-effects part, not normalisation."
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

qpda-review, from local plugin (`<repository>/skills/qpda-review`).

# Method

- Components cloned: proteopy at 75b031b20837be74f75e3f2be47acb2148a52be7 (tag v0.1.1; the tag object cb12c680 points to this commit).
- Commands run, verbatim, with their exit status:
  - `git clone --depth 1 --branch v0.1.1 https://github.com/UKHD-NP/proteopy src/proteopy` (exit 0)
  - `git -C src/proteopy rev-parse HEAD` (exit 0)
  - `ls src/proteopy`, `ls src/proteopy/proteopy/pl src/proteopy/docs`, `ls src/proteopy/tests`, `ls src/proteopy/tests/pp` (exit 0)
  - `grep -rn -i "normalis\|normaliz" src/proteopy --include="*.py" -l` and follow-up greps over README.md, docs/, HISTORY.md and tests/ (exit 0; one grep over `src/proteopy/docs/tutorials/*.ipynb` and `tests` returned exit 1, i.e. no match)
  - `grep -rn -i "quantile" src/proteopy -l` (exit 1, no match)
  - `grep -rn "scanpy\|sc\.\|log1p\|normalize_total\|regress_out" src/proteopy/proteopy --include="*.py"` (exit 0; only plotting-side log transforms in `pl/intensities.py`)
  - `nl -ba` reads of `proteopy/pp/normalization.py`, `proteopy/pp/__init__.py`, `README.md`, `docs/sphinx/source/api/pp.rst`, `HISTORY.md`, `tests/pp/test_filtering.py`, and the karayel-2020 tutorial notebook (exit 0)
  - `pi --version` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

proteopy offers a single normalisation method, `pr.pp.normalize_median`: per-sample median scaling in linear space or median shifting in log space, with a choice of target ('median' or 'max') and optional per-batch operation. The method is cleanly implemented and exported, does not use group labels, but is undocumented with respect to primary references and assumptions, does not keep the unnormalised matrix alongside the normalised one, and has no tests at all. Verdicts: one ✓ (unbiasedness), three ✗ (documentation, raw-value provenance, testing).

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| NRM-STD-DOC | ✗ | Formulas and parameters are documented, but no primary reference or stated assumptions. See 1. |
| NRM-UNB-LABELS | ✓ | No group labels enter the normalisation step. See 2. |
| NRM-PRV-RAW | ✗ | Default call overwrites `adata.X`; only factors are stored, not the raw matrix. See 3. |
| NRM-STD-TEST | ✗ | No test covers normalisation. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| choice among several normalisation methods | not found | |
| median or mean centring | found | [`pr.pp.normalize_median`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L9-L211), [docs](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/pp.rst#L25-L31) |
| quantile normalisation | not found | |
| variance-stabilising normalisation | not found | |
| robust scaling (e.g. z-score with robust estimators) | not found | |

Notes on "not found" rows: searching documentation and code (`README.md`, `docs/`, docstrings, `proteopy/pp/`) found no quantile, variance-stabilising or robust-spread (z-score/MAD) normalisation; a grep for "quantile" across the repository returned nothing. `normalize_median` does use the sample median (a robust location estimate) as a per-sample scaling factor, but that behaviour is the tool's only centring method and is recorded under "median or mean centring"; no separate robust-scaling entry point exists. "Choice among several normalisation methods" is not found because `proteopy.pp` exports exactly one normalisation function ([`pp/__init__.py`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/__init__.py#L16-L18)); the `target` and `batch_id` options vary one method, not multiple methods.

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| none | |

# Details

## 1. NRM-STD-DOC: method documented without a primary reference or assumptions

The normalisation module contains one documented entry point. Its docstring gives the parameter semantics and the exact formulas (`X + target - sample_median` in log space, `X * target / sample_median` in linear space) and notes that NAs are ignored when computing sample medians. The Sphinx API page lists `proteopy.pp.normalize_median` under a "Normalization" rubric, the README shows it in a preprocessing quick-start, and the karayel-2020 tutorial calls it under a "Median normalization" heading with boxplots before and after. However, nowhere in the repository (docstring, README, docs, HISTORY.md, tutorial) is there a primary reference for median normalisation, nor any statement of its assumptions (e.g. that most proteins are not differential, that the median is an appropriate location estimator). The criterion requires both; only the mechanism description is present, so the verdict is ✗.

- [normalize_median signature and docstring](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L9-L80)
- [Sphinx API page, Normalization rubric](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/pp.rst#L25-L31)
- [README quick-start](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L140-L142)
- [Tutorial call site](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L745)

## 2. NRM-UNB-LABELS: no group labels enter normalisation

The signature of `normalize_median` is `(adata, *, log_space, target, fill_na, zeros_to_na, batch_id, inplace, force)`. No condition, group or contrast argument appears; the body computes per-sample medians and factors from the intensity matrix alone. The only experimental-design-adjacent argument is `batch_id`, a column of `adata.obs` used to normalise within technical batches — a technical covariate, not a group label, and it does not feed any test statistic. Differential abundance (`proteopy.tl.differential_abundance`, called with `group_by` elsewhere in the tutorial) receives group labels only at the testing step, after normalisation. Normalisation is therefore label-blind. ✓

- [normalize_median signature](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L9-L19)
- [batch handling in the body](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L161-L172)

## 3. NRM-PRV-RAW: the unnormalised matrix is not kept by the function

By default (`inplace=True`), `normalize_median` overwrites `adata.X` with the normalised values and stores only the per-sample factors (`"shift_log"` or `"scale_linear"`, plus the batch column when used) in `adata.uns["normalization_factors"]`. With `inplace=False`, the normalised copy plus factors are returned; the original is untouched only because it was copied, not because raw values are recorded alongside. Nothing in the function writes the pre-normalisation intensities to `adata.layers` or any other slot. The tutorial does keep raw values — but through an explicit user step (`adata.layers["raw"] = adata.X.copy()` before the log2 transform), not through the normalisation function. The design therefore does not keep unnormalised values alongside normalised ones by default. ✗

- [in-place overwrite and factors stored in uns](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L200-L211)
- [inplace default in the signature](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L17)
- [tutorial's manual raw-value preservation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L684-L688)

## 4. NRM-STD-TEST: normalisation is untested

The test suite (`tests/`) contains `tests/pp/test_filtering.py` (878 lines) and `tests/pp/test_quantification.py` (1117 lines), plus `read/`, `tl/` and `utils/` test modules. A case-insensitive search for "normal" (covering "normalisation"/"normalization") across `tests/` returned no matches: no test calls `normalize_median`, and no test asserts its formula, its NaN/zero handling, its within-batch path or its factor output. There is consequently no test against known results and no fixed seed anywhere in this part. The docstring examples (`>>> pr.pp.normalize_median(...)`) produce no asserted output. ✗

- [tests/pp directory contents (test_filtering.py, test_quantification.py only)](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L1-L10)
- [the untested module](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L9-L211)

# Defects noticed

- `HISTORY.md` (v0.1.1, "Changed") states that `normalize_median()` gained a `method` parameter, but the v0.1.1 signature defines `target` (with choices 'median'/'max') and no `method` parameter; no parameter named `method` exists in the module. The changelog contradicts the code. See [HISTORY.md#L32-L34](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/HISTORY.md#L32-L34) and [normalization.py#L9-L19](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L9-L19). This does not change any verdict.

# Not run

- Nothing was installed or executed, per the skill's ground rules; in particular the tutorial notebooks were read as raw JSON, so their recorded outputs (pre-/post-normalisation boxplots, stored factors) could not be verified against the current code.
- The README's claim of "batch correction (via scanpy)" was not investigated: batch correction belongs to the technical-effects part, and no scanpy normalisation call appears in proteopy's own code (grep found only log transforms in plotting code).
- The skill repository URL and commit for `qpda-review` were not resolvable from the prompt or the local skill directory, so they are recorded as "local plugin".