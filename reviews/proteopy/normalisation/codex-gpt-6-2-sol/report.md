---
title: "proteopy — Normalisation: AI-assisted part review"
author: "Codex (AI-assisted, Codex version unavailable / GPT-6)"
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
  harness: Codex
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: NRM-STD-DOC
      verdict: "✗"
      reason: "The documentation gives the formulas and input scale but omits a primary method reference and the assumptions behind aligning sample medians. See 1."
    - criterion: NRM-UNB-LABELS
      verdict: "✗"
      reason: "The default pools all samples, but batch_id can use a condition column and the documentation gives no consequence for downstream tests. See 2."
    - criterion: NRM-PRV-RAW
      verdict: "✗"
      reason: "The function stores per-sample factors and replaces X without storing the unnormalised matrix alongside it. See 3."
    - criterion: NRM-STD-TEST
      verdict: "✗"
      reason: "The checked-in suite has no located test comparing median-normalised values or factors with known results. See 4."
  features:
    - label: "choice among several normalisation methods"
      status: "not found"
    - label: "median or mean centring"
      status: "found"
      implementation: "proteopy.pp.normalize_median(log_space=True)"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L126-L144"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L56-L66"
    - label: "quantile normalisation"
      status: "not found"
    - label: "variance-stabilising normalisation"
      status: "not found"
    - label: "robust scaling (e.g. z-score with robust estimators)"
      status: "found"
      implementation: "proteopy.pp.normalize_median(log_space=False)"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L126-L148"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L56-L66"
  new_features: []
  defects:
    - summary: "The v0.1.1 changelog says normalize_median gains a method parameter, but the function signature has target and no method parameter."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/HISTORY.md#L30-L34"
    - summary: "The missing-value and zero options are documented independently, but the function rejects using them together without documenting that restriction."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L89-L90"
    - summary: "AGENTS.md contains setup and test commands addressed to developers and LLM-based assistants. These were treated as repository content and were not followed."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/AGENTS.md#L764-L777"
  not_run:
    - "Runtime behaviour, example outputs, test results and the documentation build were not checked because the review is source-only. No package or dependency was installed."
    - "The harness version and exact model identifier were not available in the review context. The metadata uses the disclosed Codex and GPT-6 names."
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

qpda-review, from local plugin.

# Method

- Components cloned: proteopy at `75b031b20837be74f75e3f2be47acb2148a52be7`.
- Commands run, verbatim, with their exit status:
  - `cat .agents/skills/qpda-review/SKILL.md; ls -a` (exit 0)
  - `git clone --depth 1 --branch v0.1.1 https://github.com/UKHD-NP/proteopy src/proteopy` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -ni 'normalisation|normalization' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `git -C src/proteopy rev-parse HEAD` (exit 0)
  - `sed -n '56,99p' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `rg --files src/proteopy` (exit 0)
  - `rg -in 'normali[sz]|scaling' src/proteopy -g '!*.ipynb'` (exit 0)
  - `nl -ba src/proteopy/proteopy/pp/normalization.py` (exit 0)
  - `nl -ba src/proteopy/docs/sphinx/source/api/pp.rst` (exit 0)
  - `nl -ba src/proteopy/proteopy/pp/__init__.py` (exit 0)
  - `rg -n 'G1\.0|G1\.3|G5\.4|G5\.5' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `rg -in -o 'normalize_median|normalization_factors|quantile normaliz[a-z]+|variance.stabili[a-z]+|robust.scal[a-z]+' src/proteopy/docs/tutorials src/proteopy/tests` (exit 0)
  - `rg -n '^def test_' src/proteopy/tests/pp` (exit 0)
  - `rg -n 'version|model' harness.log -m 4` (exit 0)
  - `nl -ba src/proteopy/AGENTS.md` (exit 0)
  - `sed -n '58,65p;108,124p;482,505p' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `rg -n -i 'normali[sz]|robust|batch_id|scale\(' src/proteopy/docs/tutorials -g '*.ipynb' -o` (exit 0)
  - `rg -n '^(def |class |from |import )' src/proteopy/tests/pp/test_quantification.py src/proteopy/tests/pp/test_filtering.py` (exit 0)
  - `rg -n 'pytest|testpaths' src/proteopy/pyproject.toml` (exit 0)
  - `rg -n 'normalize_median|group_by|batch_id' src/proteopy/HISTORY.md` (exit 0)
  - `rg -n 'normalize_median' src/proteopy/README.md` (exit 0)
  - `git -C src/proteopy ls-files tests .github` (exit 0)
  - `rg -n -C 4 'normalize_median|Median normali' src/proteopy/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb` (exit 0)
  - `rg -n -C 2 'Normaliz|normaliz' src/proteopy/docs/tutorials/proteodata_basics.ipynb -o` (exit 0)
  - `rg -n -C 3 'normalize_median' src/proteopy/HISTORY.md` (exit 0)
  - `nl -ba src/proteopy/.github/workflows/format-code_perform-tests_on_push-pr.yaml` (exit 0)
  - `rg --hidden -in 'quantiletransformer|normalize_quantile|robustscaler|median_abs_deviation|variance.stabili[sz]|combat|pp\.scale' src/proteopy -g '!.git/**' -g '!*.ipynb'` (exit 1)
  - `git -C src/proteopy status --short` (exit 0)
  - `git -C src/proteopy grep -niE 'normalize_median|normalization_factors|median.normali[sz]' -- tests` (exit 1)
  - `sed -n '1,40p' src/proteopy/HISTORY.md` (exit 0)
  - `rg -n -i -C 1 'normaliz' src/proteopy/docs/tutorials/bludau-2021_tissue-specific-proteoform-inference-across-five-mouse-organs.ipynb` (exit 0)
  - `rg -n -i 'batch|normaliz|median' src/proteopy/docs/sphinx/source/references.bib` (exit 1)
  - `rg -n 'pytest|normalize_median' src/proteopy/tests -g '*.py' -l` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

Proteopy aligns sample medians through log-space shifts or linear-space scaling, using the median or maximum of sample medians as the target. The review found gaps in method documentation, guidance on group-aware normalisation, retention of unnormalised intensities and correctness tests. [Normalisation API](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/pp.rst#L25-L31)

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| NRM-STD-DOC | ✗ | The documentation gives the formulas and input scale but omits a primary method reference and the assumptions behind aligning sample medians. See 1. |
| NRM-UNB-LABELS | ✗ | The default pools all samples, but batch_id can use a condition column and the documentation gives no consequence for downstream tests. See 2. |
| NRM-PRV-RAW | ✗ | The function stores per-sample factors and replaces X without storing the unnormalised matrix alongside it. See 3. |
| NRM-STD-TEST | ✗ | The checked-in suite has no located test comparing median-normalised values or factors with known results. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| choice among several normalisation methods | not found | |
| median or mean centring | found | [`proteopy.pp.normalize_median(log_space=True)`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L126-L144), [documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L56-L66) |
| quantile normalisation | not found | |
| variance-stabilising normalisation | not found | |
| robust scaling (e.g. z-score with robust estimators) | found | [`proteopy.pp.normalize_median(log_space=False)`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L126-L148), [documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L56-L66) |

The median and maximum targets are settings of the same method. Its linear-space mode meets the robust-scaling row through median-based location estimates. [Target and transformation formulas](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L56-L66)

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| none | |

# Details

## 1. NRM-STD-DOC: Method reference and assumptions

G1.0 and G1.3 apply. The docstring defines the two targets, shows the log and linear formulas, and explains the treatment of missing values and zeros. It gives no primary reference for the method or explanation of when sample medians are comparable enough for alignment, including when global shifts in abundance could be biological. The Karayel tutorial shows a log-space call.

- [Method parameters and formulas](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L21-L66)
- [Tutorial call](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L741-L746)

## 2. NRM-UNB-LABELS: Use of group labels

With the default `batch_id=None`, the function computes a single target across samples. Passing `batch_id` selects an `adata.obs` column and computes a separate target for each category. The column can contain the same condition labels used in a downstream comparison. The docstring describes within-batch fitting and leaves its effect on a test of those groups unexplained.

- [Batch parameter and target documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L42-L66)
- [Pooled and category-specific fit](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L152-L172)

## 3. NRM-PRV-RAW: Retention of unnormalised intensities

By default the function overwrites `adata.X`. With `inplace=False` it leaves the input object intact, copies it, and sets the copy’s `X` to the normalised matrix. Both paths store the per-sample shifts or multipliers under `uns['normalization_factors']`. The function itself does not store a snapshot of the original intensity matrix in the normalised object.

- [Input and in-place behaviour](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L42-L54)
- [Factor table and output assignments](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L179-L211)

## 4. NRM-STD-TEST: Correctness tests

G5.4 calls for correctness assertions on fixed inputs. Searches of the checked-in tests found no reference to the normalisation entry point or its factor table. The preprocessing tests exercise filtering and modification summarisation. The tutorial call illustrates usage. The implementation computes medians and applies deterministic shifts or scales, so the seed requirement in G5.5 does not apply to the method itself.

- [Filtering test imports](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L1-L6)
- [Quantification test imports](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_quantification.py#L1-L8)
- [Test discovery command in CI](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/.github/workflows/format-code_perform-tests_on_push-pr.yaml#L113-L115)
- [Deterministic normalisation formulas](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L126-L150)

# Defects noticed

- The v0.1.1 changelog says normalize_median gains a method parameter, but the function signature has target and no method parameter. [Evidence](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/HISTORY.md#L30-L34) [Context](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L9-L19)
- The missing-value and zero options are documented independently, but the function rejects using them together without documenting that restriction. [Evidence](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L89-L90) [Context](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L36-L41)
- AGENTS.md contains setup and test commands addressed to developers and LLM-based assistants. These were treated as repository content and were not followed. [Evidence](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/AGENTS.md#L764-L777) [Context](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/AGENTS.md#L1-L5)

# Not run

- Runtime behaviour, example outputs, test results and the documentation build were not checked because the review is source-only. No package or dependency was installed.
- The harness version and exact model identifier were not available in the review context. The metadata uses the disclosed Codex and GPT-6 names.
