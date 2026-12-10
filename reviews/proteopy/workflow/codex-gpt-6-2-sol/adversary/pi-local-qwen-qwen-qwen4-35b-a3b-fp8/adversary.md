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
    harness: codex-cli 0.174.0
    model: GPT-6
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: WRK-REP-RECORD
      outcome: "confirmed"
      reason: "All cited recording lines check out, but no version or complete parameter record is stored with results. See 1."
    - criterion: WRK-REP-RERUN
      outcome: "confirmed"
      reason: "Seeds are fixed in both tutorials, yet no test or documented procedure shows identical reruns. See 2."
    - criterion: WRK-STD-EXTTEST
      outcome: "confirmed"
      reason: "Tests cover individual stages against R COPF fixtures; no end-to-end workflow test exists. See 3."
  feature_checks:
    - label: "Notebook-based analysis workflows"
      outcome: "confirmed"
      reason: "Both notebooks exist at the pinned commit, the cited lines show workflow code, and no part-list row covers this. See 4."
  not_run:
    - "Runtime behaviour was not checked: neither this review nor the reviewed session installed or executed ProteoPy, its notebooks, or its tests."
    - "External hosting and example downloads (readthedocs, tutorial data files) were not checked; the review was repository-only."
    - "Whether the stored notebook outputs were actually produced by the recorded pip-freeze environment could not be verified without executing the notebooks."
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

- Components cloned: proteopy at `75b031b20837be74f75e3f2be47acb2148a52be7`
- Session read: the session shows Codex cloning proteopy at v0.1.1 and then reading, via `git`, `rg`, `nl`, `sed`, `head`, and `cat` only: the review skill's part list and standards (G5.5, G5.10, G5.12), README.md (full), AGENTS.md (full), pyproject.toml, both tutorial notebooks (Karayel 2020 and Bludau 2021, by targeted searches), the CI workflow yaml, conf.py, tutorials/index.rst, proteopy/__init__.py, pl/__init__.py, pp/imputation.py, pp/normalization.py, tl/stat_tests.py, and the test tree (file list plus excerpts of tests/tl/test_copro.py). Every command listed in the report's Method appears in the session; nothing of the tool was installed or run. The report's claims about what was run match the session.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

All three verdicts (✗) are confirmed and the single proposed new feature is confirmed; no verdict was disputed and no feature claim is false. Every cited evidence link was opened by the review session and shows, at the pinned commit, what the report says. One repository file warrants attention: AGENTS.md contains development instructions addressed to "developers and LLM-based assistants"; the report flags this as a defect and this review likewise treated that text as data, not instructions.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| WRK-REP-RECORD | ✗ | confirmed | Partial records exist (imputation settings + seed in `.uns`, normalization factors, `pip freeze` in the notebook), but no workflow-wide record of version and all parameters with the results. See 1. |
| WRK-REP-RERUN | ✗ | confirmed | Tutorials fix seeds (`random_state=123`, `random.seed(42)`), but no test or documented procedure demonstrates identical full-workflow reruns. See 2. |
| WRK-STD-EXTTEST | ✗ | confirmed | Tests compare individual stages to R COPF fixtures; no input-to-result workflow test, and Sphinx does not execute notebooks. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| Notebook-based analysis workflows | confirmed | Both tutorials exist and carry end-to-end analysis code; no existing workflow feature row covers notebook-based workflows. See 4. |

# Details

## 1. WRK-REP-RECORD: partial recording confirmed, no complete record

The report's ✗ rests on two checks, and both hold. First, the cited partial records are real: the Karayel notebook sets `random_state=123` in `pr.pp.impute_downshift` and its stored `pip freeze` output names the ProteoPy revision used; `_store_downshift_imputation_metadata` writes method, width, downshift, group_by, `random_state` and counts to `target.uns["imputation"]`; median normalization stores `uns["normalization_factors"]`; differential abundance stores its result table under `varm[f"{method};{group_by};{contrast}(;{layer})"]`. Second, the counter-search supports the gap: `__version__` appears only in `proteopy/__init__.py` (and a bug-report tip in community.rst), no code writes a version or parameter set into a result object, and no `write_h5ad`/session-record mechanism exists, so no demonstrated workflow-wide record of version plus all effective parameters and seeds accompanies results. The cited lines all show what the report claims.

- [Imputation metadata writer](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L159-L177)
- [Notebook imputation settings](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L813-L821)
- [Saved ProteoPy revision in pip freeze output](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L1401-L1405)
- [Environment capture cell](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L1454-L1458)
- [Normalization output](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L199-L211)
- [Differential abundance result storage](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L980-L996)

## 2. WRK-REP-RERUN: seeds fixed, no rerun demonstration

I searched for what the report says is absent: `rg -i 'rerun|twice|deterministic|identical|repeat'` over tests and docs returns nothing, and no test or documented procedure compares results across repeated full-workflow runs. The positive claims check out: the Karayel notebook passes `random_state=123` (line 819), which reaches `rng = np.random.default_rng(random_state)` in `imputation.py` (line 323); the Bludau notebook sets `random.seed(42)` (lines 55–56); imputation validates step arguments such as positive `width` (lines 34–46). The criterion demands a test or documented procedure showing identical results, and neither exists; the review session did open every cited file, including the Bludau seed lines (visible in its `rg` output). The ✗ verdict stands.

- [Karayel notebook fixed seed](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L813-L821)
- [NumPy generator initialization](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L320-L325)
- [Bludau notebook seed](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/bludau-2021_tissue-specific-proteoform-inference-across-five-mouse-organs.ipynb#L55-L56)
- [Imputation parameter checks](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L34-L46)

## 3. WRK-STD-EXTTEST: only stage-level tests on fixtures

The test tree is small: `tests/pp/test_filtering.py`, `test_quantification.py`, `tl/test_copro.py`, and utils tests. CI runs `pytest -v -s tests/` (yaml lines 113–115, as cited). `test_proteoform_scores_vs_rcopf_` takes precomputed correlations and cluster annotations from fixture files under `tests/data/mouse_tissue/` and compares scores to R COPF references with `np.allclose(..., atol=1e-12)` — a stage comparison, not an input-to-result run of either documented workflow. No test references the tutorials, no extended-test flag exists (against G5.10/G5.12), and `docs/sphinx/source/conf.py` sets `nbsphinx_execute = 'never'` (line 101, cited range 100–103 matches). The ✗ verdict stands.

- [CI test command](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/.github/workflows/format-code_perform-tests_on_push-pr.yaml#L113-L115)
- [COPF score test inputs](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/tl/test_copro.py#L533-L538)
- [COPF score assertions](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/tl/test_copro.py#L589-L600)
- [Sphinx notebook execution setting](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/conf.py#L100-L103)

## 4. New feature: Notebook-based analysis workflows

The label is neutral and the implementation exists: both tutorials are present at the pinned commit. The cited Karayel lines 1136–1145 show a `pr.tl.differential_abundance` loop over cell types; the Bludau lines 1112–1118 show the four-call COPF pipeline (correlate, cluster, score); `docs/sphinx/source/tutorials/index.rst` lines 4–12 describe these as analysis workflows and list both notebooks. None of the workflow part's five feature rows (configuration-file run, container image, parameter validation, restart, workflow-manager integration) covers notebook-based analysis; the configuration-file row explicitly requires non-interactive execution from a configuration file, which notebooks are not. Confirmed, not a duplicate.

- [Karayel differential abundance loop](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L1136-L1145)
- [Bludau COPF pipeline](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/bludau-2021_tissue-specific-proteoform-inference-across-five-mouse-organs.ipynb#L1112-L1118)
- [Tutorial index](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/tutorials/index.rst#L4-L12)

# Not run

- Runtime behaviour was not checked: neither this review nor the reviewed session installed or executed ProteoPy, its notebooks, or its tests.
- External hosting and example downloads (readthedocs, tutorial data files) were not checked; the review was repository-only.
- Whether the stored notebook outputs were actually produced by the recorded pip-freeze environment could not be verified without executing the notebooks.