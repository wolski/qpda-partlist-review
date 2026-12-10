---
title: "proteopy — Normalisation: adversary review"
author: "qpda adversary reviewer (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteopy
  part: normalisation
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: NRM-STD-DOC
      outcome: "confirmed"
      reason: "The docstring gives formulas and parameter assumptions but no literature reference, and none exists elsewhere for this method. See 1."
    - criterion: NRM-UNB-LABELS
      outcome: "confirmed"
      reason: "The signature has no group/condition parameter and the default target is computed over all samples. See 2."
    - criterion: NRM-PRV-RAW
      outcome: "confirmed"
      reason: "The function overwrites adata.X and stores only a per-sample factor table; no raw copy or layer is written. See 3."
    - criterion: NRM-STD-TEST
      outcome: "confirmed"
      reason: "No file under tests/ mentions normalize_median or normalization_factors, and CI runs pytest on tests/ with no doctest. See 4."
  feature_checks:
    - label: median or mean centring
      outcome: "confirmed"
      reason: "normalize_median centres each sample on its median with a global or per-batch target, exactly the row's scope. See 5."
  not_run:
    - "The tool was not installed and no code was executed, as forbidden by the ground rules; the arithmetic of median centring was read, not run, so its numeric correctness is unverified here."
    - "The report's own defect claims (HISTORY.md `method` parameter, AGENTS.md instructions) were not re-checked as verdicts; they are defects, not verdicts or features, and fall outside the scope of this review."
    - "Test behaviour was judged from the test sources and the CI workflow only; no test was run."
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

qpda-adversary-review, from a local plugin at <repository>/skills/qpda-adversary-review (SKILL.md).

# Method

- Components cloned: proteopy at `75b031b20837be74f75e3f2be47acb2148a52be7` (tag `v0.1.1`, `git clone --depth 1 --branch v0.1.1`)
- Session read: the session (pi JSONL, 133 lines) shows the reviewer read `skills/qpda-review/SKILL.md`, the report template, `references/partlist.md` and `references/standards/general.md` (G1.0/G1.3/G5.4/G5.5 excerpts), then cloned the component and inspected, read-only: `proteopy/pp/normalization.py` (whole file, twice with `nl -ba`), `proteopy/pp/__init__.py`, `proteopy/__init__.py`, `proteopy/utils/anndata.py` (`check_proteodata`, `is_proteodata`), `proteopy/utils/array.py` (`is_log_transformed`), `README.md`, `HISTORY.md`, `AGENTS.md`, `pyproject.toml` (head), `docs/sphinx/source/api/pp.rst`, `docs/sphinx/source/api/index.rst`, `docs/sphinx/source/references.bib`, `docs/sphinx/source/references.rst`, and the tutorials `proteodata_basics.ipynb` and `karayel-2020_...ipynb`; greps of `tests/`, `docs/`, `proteopy/` for `normalize_median`, `normalization_factors`, `batch_id`, `normaliz`, `quantile`, `zscore`, `vst`; `find`/`ls` over `tests/`; a `python3 -c` that parsed the tutorial notebook JSON to list markdown cells (JSON parsing only, not tool code); and YAML validation of its own `report.md` with ruby/python. No install, no tool import, no test run, no repository modification. Every evidence link cited in the report was opened by the session.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

All four verdicts are confirmed and the one found feature is confirmed; there are no false feature claims. My checks found the report's evidence links accurate and the negative claims (no reference, no raw retention, no test) hold at the pinned commit, though two of them are stated a little more strongly than the cited line ranges show (details 1 and 3) and the report's enumeration of `references.bib` is incomplete.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| NRM-STD-DOC | ✗ | confirmed | Formulas and assumptions are in the docstring; no primary reference for the method anywhere in the repo. See 1. |
| NRM-UNB-LABELS | ✓ | confirmed | No group/condition parameter; default target is the global median of sample medians; `batch_id` is documented as a batch column. See 2. |
| NRM-PRV-RAW | ✗ | confirmed | `inplace=True` overwrites `.X`; only `uns["normalization_factors"]` is written; no layer or raw copy. See 3. |
| NRM-STD-TEST | ✗ | confirmed | `grep -rn "normalize_median" tests/` returns nothing and CI runs `pytest -v -s tests/` with no doctest flag. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| median or mean centring | confirmed | `_normalize_samples` computes per-sample medians and centres every sample on the same target, matching the row's scope. See 5. |

# Details

## 1. NRM-STD-DOC: formulas without a primary reference

`proteopy/pp/normalization.py` lines 56-79 hold the `Notes` block with both formulas (`X + target - sample_median` for `log_space=True`, `X * target / sample_median` for `log_space=False`) and the two `target` options, and lines 20-55 document every parameter; the docstring ends at line 80 with the `Examples` block and has no `References` section and no citation key. I confirmed the negative claim repo-wide: `docs/sphinx/source/references.bib` holds 11 entries and none is about median normalisation (`grep -in "normali|normalis|median"` over the `.bib` and `references.rst` returns nothing), `references.rst` only filters `fichtner-2026`, `bludau-2021`, `virshup-2024`/`wolf-2018`/`bredikhin-2022`, `demichev-2020`/`cox-2008`, `karayel-2020`/`williams-2018`, and `docs/sphinx/source/api/pp.rst` lines 25-31 list `normalize_median` under the Normalization rubric without any citation. The neighbouring `impute_downshift` in `proteopy/pp/imputation.py` does carry a reference list (Tyanova et al. 2016), so the absence here is a real gap rather than a house style. G1.0 is not met for this method, so the report's ✗ stands.

Two inaccuracies that do not change the verdict: the cited range `references.bib#L1-L8` shows only the `fichtner-2026` entry and therefore cannot by itself demonstrate absence (the session did read the whole file, so the claim is supported by the file, not by the link); and the report's enumeration of the bib ("ProteoPy, COPF, DIA-NN, MaxQuant, scanpy, anndata, MUON") omits three further entries, `williams-2018`, `karayel-2020` and `Tyanova-2016` (Perseus). None of the omitted entries is a median-normalisation reference.

- [docstring Notes with formulas, no References section](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L56-L80)
- [references.bib, 11 entries, none on median normalisation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/references.bib#L1-L124)
- [references.rst filters](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/references.rst#L1-L61)
- [API page, Normalization rubric](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/pp.rst#L25-L31)
- [imputation.py does cite a reference, by contrast](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L277-L278)

## 2. NRM-UNB-LABELS: no group label enters the normalisation

The signature at lines 9-19 is `adata, *, log_space, target, fill_na, zeros_to_na, batch_id, inplace, force`; there is no `group_by`, `group`, `condition` or `contrast` argument. With `batch_id=None` (the default) the code takes `idx = np.arange(n_samples)` and computes one target from all sample medians (`np.nanmedian` for `'median'`, `np.nanmax` for `'max'`, lines 135-138 and 155-160), applied identically to every sample. The `batch_id` branch (lines 161-172) loops over `batches.cat.categories` and normalises within each category; `batch_id` is documented at lines 42-43 as a "Column in ``adata.obs`` to perform normalization within batches". `grep -rn batch_id` over the repository shows the parameter appears only in `normalization.py` (plus an unrelated `batch_id` column name in `tl/copf.py`), and both the README (line 141) and the karayel tutorial call `pr.pp.normalize_median(adata, log_space=True)` with no grouping argument, so no documented usage feeds a biological label into the normalisation. The report's ✓ is supported, and its caveat about a user passing a condition column is an observation, not a verdict issue.

- [signature, no group parameter](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L9-L19)
- [global target computation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L155-L160)
- [within-batch branch](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L161-L172)
- [batch_id documented as a batch column](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L42-L43)

## 3. NRM-PRV-RAW: only factors are recorded, `.X` is overwritten

Lines 200-211 are as the report describes: `out` is built from `all_norm`, and with `inplace=True` the function assigns `adata.X = out` and `adata.uns["normalization_factors"] = factors_df`; with `inplace=False` it copies, sets `X` on the copy and returns `(adata_out, factors_df)`. `factors_df` (lines 184-187) holds `sample_index` plus a single column named `shift_log` or `scale_linear`, so the normalisation is invertible per sample but the unnormalised matrix itself is not retained anywhere in the returned object. I looked for the capability under other names and found none in this part: `grep -rn "layers\["` shows layers written only by `imputation.py` (`imputation_mask_X`), never by `normalization.py`, and no `raw` layer or backup attribute is created. The one counter-argument I could find is `impute_downshift`'s docstring example `>>> adata.layers["raw"] = adata.X` (`imputation.py` line 287), which shows the user is expected to stash raw values themselves; that is a user pattern documented in another part's docstring, not a retention mechanism provided by the normalisation entry point, so it does not overturn the ✗. Note that the report's third link is labelled "per-sample factor table stored in uns" but points at lines 184-187, which only build the frame — the write happens at line 204 — a cosmetic mismatch that does not affect the verdict.

- [inplace write of X and factors](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L200-L205)
- [inplace=False copy](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L206-L211)
- [factors_df contents](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L184-L190)
- [the raw-layer pattern lives in imputation.py, not here](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L287-L287)

## 4. NRM-STD-TEST: no test touches the method

`find tests -type f` lists 18 files; under `tests/pp/` there are only `test_filtering.py` and `test_quantification.py`, and there is no `tests/read/` test module (only `__init__.py`). `grep -rn "normalize_median" tests/` exits 1, and the broader `grep -rin "normaliz|normali|median|quantile" tests/` returns nothing, so no test file exercises the function or its `uns` entry. I also checked whether the docstring example could count as a test: `pyproject.toml` has no `[tool.pytest.ini_options]` and no `--doctest-modules`, and `.github/workflows/format-code_perform-tests_on_push-pr.yaml` line 115 runs `pytest -v -s tests/`, so the `>>> pr.pp.normalize_median(...)` example is not executed by CI and in any case asserts nothing against known results. The method is deterministic, so G5.5's fixed seed is vacuous, but G5.4 correctness testing is absent; the report's ✗ stands. The cited link `tests/pp/test_quantification.py#L1-L10` exists and shows only imports, which is consistent with the report's statement that neither file references the method.

- [tests/pp holds only two test modules](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_quantification.py#L1-L10)
- [CI runs pytest on tests/ only](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/.github/workflows/format-code_perform-tests_on_push-pr.yaml#L113-L115)
- [docstring examples are not doctests](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L68-L79)

## 5. median or mean centring: the row is covered by normalize_median

The part-list row scopes this feature as "Aligns sample intensities by centring on a sample median or mean". `_normalize_samples` (lines 126-150) computes `sample_medians = np.nanmedian(X_work, axis=1)` and, in log space, adds `target_val - sample_medians`, or in linear space multiplies by `target_val / sample_medians`, returning the per-sample factors; the same helper is used both for the global case and per batch, so every sample is centred on a common target. That is median centring, which satisfies the row (the row also allows mean centring, which the tool does not offer; the row is not thereby falsified). The cited implementation range L126-L150 shows exactly this, and the cited documentation range L56-L79 shows the formulas in the `Notes` block. `new_features` is empty, so there is no duplicate check to make. For context only: `docs/tutorials/proteodata_basics.ipynb` contains an inline, hand-written z-score normalisation in a code cell (not robust, and not a tool function), which does not change any status.

- [_normalize_samples: median centring and factors](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L126-L150)
- [docstring Notes with the formulas](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L56-L66)
- [exported from proteopy.pp](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/__init__.py#L16-L18)

# Not run

- The tool was not installed and no proteopy code was executed, per the ground rules; the median-centring arithmetic and the `is_log_transformed` mismatch guard were read only, so numeric correctness is unverified.
- The report's two defect claims (`HISTORY.md` line 33 advertising a `method` parameter that does not exist; `AGENTS.md` containing instructions for LLM agents) were not re-adjudicated: they are defects, not verdicts or features, and are out of scope here. I did confirm that `HISTORY.md` line 33 does read "`normalize_median()` gains `method` parameter".
- No test was run and no CI job was executed; test coverage was judged from the test sources and the workflow file.
- The upstream `main` branch and later releases were not fetched, so I cannot say whether a normalisation test or reference was added after `v0.1.1`.