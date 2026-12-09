---
title: "proteopy — Technical-effect correction: AI-assisted part review"
author: "Codex (AI-assisted, Codex version unavailable / GPT-6)"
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
  harness: Codex
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: TEC-STD-DOC
      verdict: "✗"
      reason: "The advertised Scanpy workflow gives no correction method, primary reference, or assumptions. See 1."
    - criterion: TEC-UNB-BIOLOGY
      verdict: "not claimed"
      reason: "Biological-group protection and correction-specific degrees of freedom are unspecified for the advertised integration. See 2."
    - criterion: TEC-PRV-RAW
      verdict: "not claimed"
      reason: "The advertised integration specifies no output containing both corrected and uncorrected values. See 3."
    - criterion: TEC-STD-TEST
      verdict: "✗"
      reason: "The pinned repository provides no known-effect test for its advertised correction workflow. See 4."
  features:
    - label: technical effects handled as a corrected matrix
      status: "unclear"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L52-L62"
      note: "The README advertises optional Scanpy batch correction without naming a callable method. The native normalization calculates separate within-batch targets."
    - label: technical effects handled as a model term
      status: "not found"
    - label: run-order drift correction
      status: "not found"
  new_features: []
  defects:
    - summary: "The repository’s AGENTS.md gives contributor instructions and uses batch_correct as an illustrative function name. The instructions were treated as source material, and the example supplies no evidence of a callable API."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/AGENTS.md#L94-L98"
  not_run:
    - "Runtime behavior, tests, examples, and builds were not checked because the skill requires source-only review."
    - "Scanpy’s external implementation, defaults, and tests were outside the supplied component scope."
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

qpda-review, from local plugin.

# Method

- Components cloned: proteopy at `75b031b20837be74f75e3f2be47acb2148a52be7`.
- `cat .agents/skills/qpda-review/SKILL.md; ls -a` (exit 0)
- `git clone --depth 1 --branch v0.1.1 https://github.com/UKHD-NP/proteopy src/proteopy` (exit 0)
- `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
- `rg -n 'technical_effects' .agents/skills/qpda-review/references/partlist.md` (exit 0)
- `sed -n '110,166p' .agents/skills/qpda-review/references/partlist.md` (exit 0)
- `git -C src/proteopy rev-parse HEAD` (exit 0)
- `rg --files src/proteopy` (exit 0)
- `cat harness.log` (exit 0)
- `rg -in 'batch|combat|technical|confound|covariat|drift' src/proteopy -g '*.py' -g '*.md' -g '*.rst'` (exit 0)
- `nl -ba src/proteopy/docs/sphinx/source/api/pp.rst` (exit 0)
- `nl -ba src/proteopy/docs/sphinx/source/api/tl.rst` (exit 0)
- `nl -ba src/proteopy/proteopy/pp/normalization.py` (exit 0)
- `nl -ba src/proteopy/proteopy/tl/stat_tests.py` (exit 0)
- `nl -ba src/proteopy/proteopy/tl/copf.py` (exit 0)
- `rg -n --max-columns 220 'combat|ComBat|batch correction|batch_key|batch_id|run.order|covariat|scanpy' src/proteopy/docs/tutorials src/proteopy/tests` (exit 0)
- `rg -n 'G1\.0|G1\.3|G5\.4|G5\.6' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
- `nl -ba src/proteopy/README.md` (exit 0)
- `nl -ba src/proteopy/AGENTS.md` (exit 0)
- `nl -ba src/proteopy/pyproject.toml` (exit 0)
- `rg -n 'G1\.0|G1\.3|G5\.4|G5\.6' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
- `rg -n 'def differential_abundance|adata\.X|stats\.ttest_ind|stats\.f_oneway|group_by :|layer :' src/proteopy/proteopy/tl/stat_tests.py` (exit 0)
- `rg -n 'scanpy|optional-dependencies' src/proteopy/pyproject.toml` (exit 0)
- `rg -n -i 'combat|batch|drift|covariat|block|scanpy' src/proteopy/tests` (exit 1)
- `rg -n '^(#|.*[Bb]atch)' src/proteopy/AGENTS.md` (exit 0)
- `rg -n --only-matching -i 'combat|batch correction|batch_key|batch_id|run.order|sc\.pp\.[a-z_]+' src/proteopy/docs/tutorials` (exit 0)
- `rg -n 'pairwise_peptide|^def test_|assert ' src/proteopy/tests/tl/test_copro.py` (exit 0)
- `rg -n 'batch|scanpy' src/proteopy/docs/sphinx/source/installation.rst` (exit 0)
- `sed -n '60,70p;110,122p;484,512p' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
- `rg -n '^|$' src/proteopy/proteopy/tl/copf.py -m 192` (exit 0)
- `rg -n 'batch_correct|combat|harmony|limma|lowess|loess|run.order|injection.order|MixedLM|ols\(' src/proteopy -g '*.py' -g '*.rst' -g '*.md'` (exit 0)
- `rg -n 'X =|_execute_|group_by|effect' src/proteopy/proteopy/tl/stat_tests.py` (exit 0)
- `sed -n '320,341p;580,609p;622,650p;823,835p;920,949p' src/proteopy/proteopy/tl/stat_tests.py` (exit 0)
- `rg -n '^|$' src/proteopy/tests/tl/test_copro.py -m 159` (exit 0)
- `sed -n '89,99p' src/proteopy/AGENTS.md` (exit 0)
- `rg -n -i 'batch|drift|combat|scanpy|covariat' src/proteopy/docs/sphinx/source/changelog.md src/proteopy/HISTORY.md src/proteopy/proteopy/pp/__init__.py src/proteopy/proteopy/tl/__init__.py` (exit 1)
- `rg -n -A 12 -e '^def differential_abundance' -e '^    # Determine executor' src/proteopy/proteopy/tl/stat_tests.py` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

proteopy v0.1.1 advertises batch correction through optional Scanpy without specifying a correction method or a callable workflow. Its native batch-aware operations normalize within batches or pool peptide correlations. The advertised correction has documentation and test coverage gaps in the pinned repository.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TEC-STD-DOC | ✗ | The advertised Scanpy workflow gives no correction method, primary reference, or assumptions. See 1. |
| TEC-UNB-BIOLOGY | not claimed | Biological-group protection and correction-specific degrees of freedom are unspecified for the advertised integration. See 2. |
| TEC-PRV-RAW | not claimed | The advertised integration specifies no output containing both corrected and uncorrected values. See 3. |
| TEC-STD-TEST | ✗ | The pinned repository provides no known-effect test for its advertised correction workflow. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| technical effects handled as a corrected matrix | unclear | The README advertises optional Scanpy batch correction without naming a callable method. The native normalization calculates separate within-batch targets. [README](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L52-L62), [within-batch normalization](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L155-L172) |
| technical effects handled as a model term | not found | |
| run-order drift correction | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| none | |

# Details

## 1. TEC-STD-DOC: Method documentation

The README and installation guide attribute batch correction to optional Scanpy. The quick start shows Scanpy PCA and a plot, and the preprocessing API lists median normalization. The pinned documentation gives no callable batch-correction workflow, primary method reference, or assumptions about the technical effect and its relation to biological groups.

- [README feature claim](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L52-L62)
- [Installation guide](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/installation.rst#L93-L93)
- [Quick start](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L128-L153)
- [Preprocessing API](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/pp.rst#L25-L39)

## 2. TEC-UNB-BIOLOGY: Biological signal and inference

Median normalization can calculate a separate sample-median target within each batch, so differences between batch targets can persist. COPF can pool within-batch Pearson correlations after Fisher transformation. Its output is a peptide-pair correlation table. Differential abundance takes a single sample grouping and an optional intensity layer. The advertised Scanpy integration leaves the choice of correction, preservation of biological effects, and connection to inference unspecified.

- [Within-batch normalization](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L126-L172)
- [Batch pooling implementation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/copf.py#L126-L192)
- [Differential abundance signature](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L622-L637)
- [README feature claim](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L52-L62)

## 3. TEC-PRV-RAW: Uncorrected values

The README describes the Scanpy capability without specifying how corrected and uncorrected intensities would be stored. In the adjacent median-normalization workflow, both modes write the normalization result to `.X` on the destination object and store the factors in `.uns`. Copy mode leaves the caller’s input object available separately.

- [README feature claim](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L52-L62)
- [Normalization output writes](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L200-L211)

## 4. TEC-STD-TEST: Testing against known effects

The test tree was searched for batch, drift, covariates, blocking, ComBat, and Scanpy. The relevant-looking COPF reference test compares peptide-pair correlations from the unstratified helper with stored rCOPF results. Its assertions cover pair identity and correlation agreement. The pinned repository shows no test of the advertised Scanpy integration against data with a known technical effect.

- [COPF reference test](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/tl/test_copro.py#L136-L158)
- [README feature claim](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L52-L62)

# Defects noticed

- The repository’s AGENTS.md gives contributor instructions and uses batch_correct as an illustrative function name. The instructions were treated as source material, and the example supplies no evidence of a callable API. [Contributor guidelines](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/AGENTS.md#L94-L98)

# Not run

- Runtime behavior, tests, examples, and builds were not checked because the skill requires source-only review.
- Scanpy’s external implementation, defaults, and tests were outside the supplied component scope.
