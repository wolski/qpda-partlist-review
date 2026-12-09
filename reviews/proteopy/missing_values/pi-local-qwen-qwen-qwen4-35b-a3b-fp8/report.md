---
title: "proteopy — Missing values: AI-assisted part review"
author: "qpda-review operator (AI-assisted, pi 1.8.0 / claude-opus-5)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: proteopy
  part: missing_values
  components:
    - name: proteopy
      repository: https://github.com/UKHD-NP/proteopy
      version: v0.1.1
      commit: 75b031b20837be74f75e3f2be47acb2148a52be7
  harness: pi 1.8.0
  model: claude-opus-5
  skill: qpda-review
  verdicts:
    - criterion: MIS-STD-CHECKS
      verdict: "✓"
      reason: "Imputation builds an explicit missingness mask, refuses degenerate inputs, and downstream functions reject or document NaN handling. See 1."
    - criterion: MIS-STD-OPTIONS
      verdict: "✗"
      reason: "Error and impute options exist, but the ignore path (skip_na) is silent; no ignore-with-warning option as cited by G2.14b. See 2."
    - criterion: MIS-UNB-LABELS
      verdict: "✗"
      reason: "Group-aware imputation (group_by) is offered, but the imputation mask is not used by differential abundance testing; imputed values enter tests as observed. See 3."
    - criterion: MIS-PRV-MARK
      verdict: "✓"
      reason: "Every position is marked via the imputation_mask_X layer plus run metadata in .uns['imputation']. See 4."
    - criterion: MIS-STD-TEST
      verdict: "✗"
      reason: "No test in the repository exercises impute_downshift or the imputation mask; G5.4 and G5.8c are not met. See 5."
  features:
    - label: "matrix imputation"
      status: "found"
      implementation: "pr.pp.impute_downshift"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L305-L355"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L140-L142"
    - label: "left-censored imputation (e.g. down-shifted normal, minimum)"
      status: "found"
      implementation: "pr.pp.impute_downshift (downshifted Gaussian sampling in _impute_rows; the minimum variant is not implemented)"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L93-L133"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L793-L814"
    - label: "kNN or random-forest imputation"
      status: "not found"
    - label: "missingness-mechanism-specific imputation, chosen per value or per protein"
      status: "not found"
    - label: "hierarchical or within-batch imputation"
      status: "not found"
    - label: "model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout)"
      status: "not found"
  new_features:
    - label: "group-aware imputation"
      implementation: "pr.pp.impute_downshift(group_by=...)"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L135-L156"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L201-L212"
    - label: "constant imputation"
      implementation: "fill_na parameter of pr.tl.differential_abundance and of the pp quantification functions"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L834-L840"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L714-L716"
  defects:
    - summary: "impute_downshift always writes the mask as 'imputation_mask_X' even though the docstring and intensity_hist describe layer-specific mask keys ('imputation_mask_<layer>'); only the .X matrix is ever imputed, so the generic key name in the plot API can be misleading."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L164-L166"
  not_run:
    - "Test suites were read, not executed, per the review rules; no claim is made about actual test pass/fail."
    - "Sphinx-generated API pages under docs/sphinx/source/api/generated/ were not inspected; only the committed rst sources and docstrings were read."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteopy
> Part: missing_values
> Components, each to be cloned at the given version:
> - proteopy: https://github.com/UKHD-NP/proteopy at v0.1.1
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin (<repository>/skills/qpda-review).

# Method

- Components cloned: proteopy at 75b031b20837be74f75e3f2be47acb2148a52be7 (tag v0.1.1)
- Commands run, verbatim, with their exit status:
  - `git clone --depth 1 --branch v0.1.1 https://github.com/UKHD-NP/proteopy src/proteopy` (exit 0)
  - `git -C src/proteopy rev-parse HEAD` → `75b031b20837be74f75e3f2be47acb2148a52be7` (exit 0)
  - `ls src/proteopy`, `ls src/proteopy/proteopy`, `ls src/proteopy/tests`, `ls src/proteopy/tests/pp`, `ls src/proteopy/tests/utils`, `find src/proteopy/tests -name "*.py" | sort` (exit 0)
  - `grep -rni "imput\|missing\|nan\|fillna" src/proteopy --include="*.py" --include="*.md" -l` (exit 0)
  - `grep -rn "impute" src/proteopy/tests` → no hits (exit 1)
  - `grep -rn "imputation_mask\|downshift" src/proteopy/tests` → no hits (exit 1)
  - `grep -rn "fill_na" src/proteopy/tests | head` (exit 0)
  - `grep -n ...` / `nl -ba ...` / `sed -n ...` on `proteopy/pp/imputation.py`, `proteopy/pp/quantification.py`, `proteopy/tl/stat_tests.py`, `proteopy/utils/anndata.py`, `proteopy/utils/array.py`, `proteopy/pl/intensities.py`, `README.md`, `HISTORY.md`, `docs/sphinx/source/api/pp.rst`, `docs/tutorials/karayel-2020_*.ipynb` (exit 0)
  - A read-only `python3` snippet to list imputation-related cells of the tutorial notebook (exit 0); the tool itself was never imported or run.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

ProteoPy handles missing values with a single, well-documented imputation entry point, `pr.pp.impute_downshift`, a downshifted-Gaussian (Perseus-style, MNAR) sampler with optional group-aware reference distributions, an explicit `imputation_mask_X` output layer, and run metadata in `.uns["imputation"]`. Downstream differential abundance testing refuses NaN input unless a constant `fill_na` is given. The weak points are transparency-by-testing and label awareness: no test exercises the imputation at all, and group-aware imputation is not accounted for in the statistical tests.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| MIS-STD-CHECKS | ✓ | Imputation builds an explicit missingness mask, validates degenerate inputs, and downstream functions reject or document NaN handling. See 1. |
| MIS-STD-OPTIONS | ✗ | Error and impute options exist; the ignore path (`skip_na`) is silent, so the cited ignore-with-warning option (G2.14b) is missing. See 2. |
| MIS-UNB-LABELS | ✗ | Group-aware imputation via `group_by` is offered, but tests do not account for it; imputed values enter testing as observed. See 3. |
| MIS-PRV-MARK | ✓ | Each output position is marked observed/imputed via `imputation_mask_X` plus `.uns["imputation"]` metadata. See 4. |
| MIS-STD-TEST | ✗ | No test in the repository references the imputation function or its mask; G5.4 and G5.8c unmet. See 5. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| matrix imputation | found | [pr.pp.impute_downshift](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L184-L385), [documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L140-L142) |
| left-censored imputation (e.g. down-shifted normal, minimum) | found | [pr.pp.impute_downshift (downshifted Gaussian)](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L93-L133), [documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L793-L814); the minimum variant is not implemented |
| kNN or random-forest imputation | not found | |
| missingness-mechanism-specific imputation, chosen per value or per protein | not found | |
| hierarchical or within-batch imputation | not found | |
| model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| group-aware imputation | [pr.pp.impute_downshift(group_by=...)](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L135-L156) |
| constant imputation | [fill_na option of pr.tl.differential_abundance and pp quantification functions](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L834-L840) |

# Details

## 1. MIS-STD-CHECKS: missing and undefined values are checked, not assumed absent

`impute_downshift` converts zeros (optionally, `zero_to_na=True`) and all non-finite entries to `NaN`, builds an explicit `miss_mask = ~np.isfinite(Y)`, and counts missing values before doing anything else; it raises `ValueError` when fewer than three finite values exist or when the global standard deviation is zero or non-finite, and a heuristic log-transform check rejects non-log data unless `force=True` ([imputation.py L305-L339](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L305-L339), [validation L9-L90](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L9-L90)). The shared `check_proteodata` validator rejects infinite values in `.X` and in requested layers (G2.16) ([anndata.py L212-L241](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/utils/anndata.py#L212-L241)). Downstream, the t-test executor raises on any `NaN` in either group ([stat_tests.py L226-L238](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L226-L238)), the ANOVA path does the same ([stat_tests.py L499-L505](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L499-L505)), and the quantification aggregations expose `zero_to_na`/`fill_na`/`skip_na` with an explicit error when `zero_to_na` and `fill_na` are combined ([quantification.py L304-L353](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L304-L353)). CV computation uses `nanmean`/`nanstd` and sets CV to NaN when fewer than `min_samples` observations remain ([pp/stats.py L41-L63](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/stats.py#L41-L63)).

- [impute_downshift working matrix and guards](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L305-L339)
- [check_proteodata infinite-value check](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/utils/anndata.py#L212-L241)
- [strict NA validation in t-test executor](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L226-L238)

## 2. MIS-STD-OPTIONS: error and impute are offered; ignore-with-warning is not

Users can choose between erroring and imputing: the differential abundance executor raises on any `NaN` unless `fill_na` is set, in which case NaNs are replaced by the given constant via `np.nan_to_num` ([stat_tests.py L714-L716](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L714-L716), [L834-L840](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L834-L840)), and `pr.pp.impute_downshift` is the statistical imputation route ([imputation.py L184-L200](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L184-L200)). An ignore mode also exists — `skip_na=True` in `summarize_overlapping_peptides` and the quantification aggregations skips NaNs during aggregation ([quantification.py L289-L293](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L289-L293), [L348-L353](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L348-L353)) — but it issues no warning or message, so the cited G2.14b ("ignore missing data with default warnings or messages issued") is not met. Since the criterion cites G2.14a–c and requires the warning on the ignore path, the verdict is ✗ even though two of the three handling modes are fully present.

- [fill_na option and its application in differential_abundance](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L834-L840)
- [silent skip_na path in aggregation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L348-L353)

## 3. MIS-UNB-LABELS: group labels enter imputation, but testing does not account for them

`impute_downshift` accepts `group_by`, an `adata.obs` column, and pools the reference distribution per group (`_impute_by_group`, with fallback to global statistics when a group has fewer than three finite values) ([imputation.py L135-L156](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L135-L156), [dispatch L344-L353](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L344-L353)). This is group-aware imputation, so the second branch of the criterion applies: the tool must account for it in the test. It does not. The differential abundance executor reads only `.X` (or a chosen layer) and the `group_by` column; the `imputation_mask_X` layer is never referenced in `tl/stat_tests.py` (grep for `imputation_mask` in `tl/` and `utils/` returns nothing), so imputed values — drawn from a distribution that can differ per group — enter the t-test/ANOVA as ordinary observations, with no flagging, down-weighting or uncertainty propagation. The mask is consumed only by the plotting function `pr.pl.intensity_hist(color_imputed=True)` ([intensities.py L1074-L1084](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/intensities.py#L1074-L1084)). Verdict ✗.

- [group-aware imputation implementation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L135-L156)
- [differential_abundance reads X without consulting the imputation mask](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L826-L840)

## 4. MIS-PRV-MARK: every output value is marked observed or imputed

`_store_downshift_imputation_metadata` writes a boolean layer `imputation_mask_X` — `True` exactly where a value was imputed — and a dictionary in `.uns["imputation"]` with `method`, `width`, `downshift`, `group_by`, `random_state`, `n_imputed` and `pct_imputed` ([imputation.py L159-L181](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L159-L181)). It is called on both the `inplace=True` and `inplace=False` branches before the final `check_proteodata` ([imputation.py L369-L385](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L369-L385)), and the docstring documents both the mask layer and the metadata ([imputation.py L214-L216](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L214-L216), [L255-L262](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L255-L262)). The tutorial demonstrates the marking visually with `pr.pl.intensity_hist(..., color_imputed=True)`. Verdict ✓.

- [mask and metadata writer](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L159-L181)
- [call sites in both inplace branches](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L369-L385)

## 5. MIS-STD-TEST: imputation is not tested

The test tree contains only `tests/pp/test_filtering.py`, `tests/pp/test_quantification.py`, `tests/tl/test_copro.py`, and `tests/utils/test_{anndata,data_structures,parsers}.py`. Neither `impute` nor `downshift` nor `imputation_mask` appears anywhere under `tests/` (grep over the whole tests directory returns no hits). There is therefore no correctness test against known values (G5.4), no edge-case test for all-missing rows or groups (G5.8c), and no test of the `random_state` reproducibility or of the group fallback logic, even though the function has a seeded RNG and a documented fallback. Verdict ✗.

- [the only pp test files that exist (example: test_quantification.py, no imputation tests inside)](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_quantification.py#L1-L20)
- [the untested imputation function](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L184-L385)

# Defects noticed

- `impute_downshift` always stores the mask under the fixed key `imputation_mask_X` ([imputation.py L164-L166](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L164-L166)), while `pr.pl.intensity_hist` documents and implements a layer-specific mask key `imputation_mask_<layer>` ([intensities.py L944-L947](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/intensities.py#L944-L947), [L1074-L1083](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/intensities.py#L1074-L1083)). Since imputation only ever writes `.X`, the generic naming works for the main matrix but the two documented conventions for the mask key diverge.
- The repository contains an `AGENTS.md` with instructions addressed to AI agents; per the review rules it was treated as data only and not followed.

# Not run

- Test suites were read, not executed, per the review rules; no claim is made about actual test pass/fail or coverage numbers.
- Sphinx-generated API pages under `docs/sphinx/source/api/generated/` were not inspected (they are build artifacts of the autosummary directives); only the committed `.rst` sources and docstrings were read.
- The tutorial notebooks were read as JSON source cells, not executed; their recorded outputs were not verified against the code.