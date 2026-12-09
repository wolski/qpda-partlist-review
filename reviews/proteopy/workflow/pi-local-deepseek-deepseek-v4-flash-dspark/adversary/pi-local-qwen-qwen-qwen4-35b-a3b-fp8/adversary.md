---
title: "proteopy — Workflow: adversary review"
author: "Wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteopy
  part: workflow
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: WRK-REP-RECORD
      outcome: "confirmed"
      reason: "All cited lines show what the report says; the version is written nowhere into result objects and the differential_abundance varm key omits the cited parameters. See 1."
    - criterion: WRK-REP-RERUN
      outcome: "confirmed"
      reason: "Seeds exist in code and tutorial, but tests/ contains no random_state, seed or default_rng usage and no rerun test or documented procedure; one citation points at a docstring rather than the default_rng call. See 2."
    - criterion: WRK-STD-EXTTEST
      outcome: "confirmed"
      reason: "All cited test and CI lines match; every test is single-module unit level, tests/read/ is empty, and no extended-test flag exists. See 3."
  feature_checks: []
  not_run:
    - "The report's five feature rows are all 'not found'; per the skill, not-found and unclear features are not checked."
    - "No code of ProteoPy was executed and no tests were run; verification is source-level only, as the original report also states."
    - "The report's two 'Defects noticed' entries were not re-verified, since the skill checks verdicts and found/new features only."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: proteopy
> Part: workflow
> Components, each to be cloned at the given version:
> - proteopy: https://github.com/UKHD-NP/proteopy at v0.1.1
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: `proteopy` at commit `75b031b20837be74f75e3f2be47acb2148a52be7` (tag `v0.1.1`, annotated tag; clone warned the tag is not a commit and checked out the same detached HEAD the report cites)
- Session read: the session shows the reviewer read the qpda-review skill files, cloned the repo, read `README.md`, `pyproject.toml`, `AGENTS.md`, `proteopy/__init__.py`, `proteopy/utils/anndata.py`, `proteopy/pp/imputation.py` (lines 1–340), `proteopy/tl/stat_tests.py` (lines 622–1021), `proteopy/pp/normalization.py` (195–215), the CI workflow, `docs/sphinx/source/index.rst`, tutorial index pages, the karayel-2020 notebook (twice, including a JSON parse of code cells with read-only `python3 -c`), `.bumpversion.cfg`, `MANIFEST.in`, `HISTORY.md`, plus many `find`/`grep`/`wc`/`nl` sweeps over `tests/`, `docs/` and the package; it then wrote and edited `report.md`. No tool code was installed or executed; no evidence link in the report was left unopened.
- Prompt check: passed — "passed: the session's first user message equals the rendered prompt" (from `input/prompt_check.txt`)

# Headline

All three verdict checks are confirmed: every cited line range shows what the report claims, and independent searches (version writes into result objects, seed usage in `tests/`, module-level test imports, extended-test flags) found no counter-evidence for any of the three ✗ verdicts. One citation in WRK-REP-RERUN points at a docstring rather than the actual `default_rng` call, a minor inaccuracy that does not change the verdict. The report proposes no new features and marks all five feature rows "not found", so there are no feature checks to run.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| WRK-REP-RECORD | ✗ | confirmed | Cited lines match; version never stored in results; DA varm key omits cited parameters. See 1. |
| WRK-REP-RERUN | ✗ | confirmed | Seeds in code/tutorial verified; no seed usage or rerun test in `tests/`. See 2. |
| WRK-STD-EXTTEST | ✗ | confirmed | Unit-level suite, empty `tests/read/`, CI runs plain pytest, no extended flag. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| (none — all five rows are "not found") | not checked | Per the skill, "not found" entries are not checked; recorded under Not run. |

# Details

## 1. WRK-REP-RECORD: cited evidence holds and no counter-evidence found

I opened every cited range at the pinned commit. `imputation.py` L159–L181 shows `_store_downshift_imputation_metadata` writing `.uns["imputation"]` with exactly the claimed keys (`method`, `width`, `downshift`, `group_by`, `random_state`, `n_imputed`, `pct_imputed`), and L254–L262 is the matching docstring. `normalization.py` L202–L209 stores `.uns["normalization_factors"]`. `__init__.py` L6 defines `__version__ = "0.1.1"`; a repo-wide grep for `__version__` shows it appears only there, and a grep for any write of version information into `.uns`/`.var`/`.varm` across `proteopy/` finds none (the only other "version" hits are DIA-NN input-format handling in `read/diann.py`). The `differential_abundance` signature (L622–L634) has the parameters `multitest_correction`, `alpha`, `setup`, `space`, `force`, `fill_na`, and the varm slot key built at L983–L986 is `method;group_by;design[;layer]` only, omitting all of them, as claimed. The ✗ verdict (partial recording, no version) is supported.

- [imputation.py L159–L181](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L159-L181)
- [imputation.py L254–L262](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L254-L262)
- [normalization.py L202–L209](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L202-L209)
- [__init__.py L6](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/__init__.py#L6)
- [stat_tests.py L622–L634](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L622-L634)
- [stat_tests.py L978–L989](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L978-L989)

## 2. WRK-REP-RERUN: seed mechanism verified; no rerun test exists

`impute_downshift` has `random_state: int | None = 42` at L192, and `rng = np.random.default_rng(random_state)` at L323. The karayel-2020 tutorial notebook source lines L813–L821 contain the imputation call with `random_state=123`, as cited. Grepping `tests/` for `random_state|seed|default_rng` returns nothing, confirming G5.5 is not exercised, and I found no documented rerun procedure in the docs. One minor citation inaccuracy: the report cites `imputation.py#L244-L245` for "passes it to a NumPy `default_rng`", but those lines are the parameter docstring ("Seed for the NumPy random generator"); the actual call is at L323. The session shows the reviewer read L1–L340 of the file, so the code was seen, and the substance of the claim holds — the verdict rests on the verified absence of any rerun test, so it stands.

- [imputation.py L192](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L192)
- [imputation.py L323](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L323)
- [karayel-2020 notebook L813–L821](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L813-L821)

## 3. WRK-STD-EXTTEST: unit-level suite confirmed, no extended-test framework

Every cited test line shows the claimed unit test: `test_filter_axis_obs_min_fraction` (test_filtering.py L212), `test_basic_grouping_strips_modifications` (test_quantification.py L113), `test_pairwise_peptide_correlations_vs_rcopf` (test_copro.py L136), `test_returns_true_for_valid_peptide_data` (test_anndata.py L10), `test_parse_welch_two_group_no_layer` (test_parsers.py L15), `test_ListDict` (test_data_structures.py L4). An exhaustive import scan of `tests/` shows each test file imports from a single `proteopy` module (plus utils helpers); no test chains read → pp → tl, and none use `datasets`, `diann` or the `read` module. `tests/read/` contains only an empty `__init__.py`. The CI workflow L113–L115 runs `pytest -v -s tests/` with no extended-test flag anywhere in `.github/` or `tests/` (grep for "extended" hits only unrelated peptide descriptions in test data files). The ✗ verdict is supported. Note that `test_copro.py` does compare against a real reference dataset, but that is a per-function comparison, not an end-to-end workflow run, so it does not satisfy the criterion.

- [test_filtering.py L212–L216](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L212-L216)
- [test_quantification.py L113–L117](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_quantification.py#L113-L117)
- [test_copro.py L136–L140](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/tl/test_copro.py#L136-L140)
- [test_anndata.py L10–L14](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/utils/test_anndata.py#L10-L14)
- [test_parsers.py L15–L19](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/utils/test_parsers.py#L15-L19)
- [test_data_structures.py L4–L8](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/utils/test_data_structures.py#L4-L8)
- [CI workflow L113–L115](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/.github/workflows/format-code_perform-tests_on_push-pr.yaml#L113-L115)

# Not run

- The report's five feature rows are all "not found"; per the skill, not-found and unclear features are not checked.
- No code of ProteoPy was executed and no tests were run; verification is source-level only, as the original report also states.
- The report's two "Defects noticed" entries were not re-verified, since the skill checks verdicts and found/new features only.