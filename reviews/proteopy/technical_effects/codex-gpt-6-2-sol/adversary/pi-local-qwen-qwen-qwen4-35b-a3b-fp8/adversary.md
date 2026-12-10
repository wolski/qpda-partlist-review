---
title: "proteopy — Technical-effect correction: adversary review"
author: "qpda adversary run, unattended (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteopy
  part: technical_effects
  reviewed_report:
    harness: Codex
    model: GPT-6
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: TEC-STD-DOC
      outcome: "confirmed"
      reason: "The pinned docs attribute batch correction to optional Scanpy with no named method, callable workflow, primary reference, or assumptions. See 1."
    - criterion: TEC-UNB-BIOLOGY
      outcome: "confirmed"
      reason: "The tool claims no biological-group protection or correction degrees-of-freedom accounting for any correction. See 2."
    - criterion: TEC-PRV-RAW
      outcome: "confirmed"
      reason: "No documented output keeps corrected and uncorrected values together for the advertised Scanpy correction. See 3."
    - criterion: TEC-STD-TEST
      outcome: "confirmed"
      reason: "No test in the pinned test tree exercises any batch-correction workflow against known effects. See 4."
  feature_checks: []
  not_run:
    - "No feature labels to check: the report's only feature entry has status 'unclear' and new_features is empty, and input/scope.json lists no feature labels."
    - "Runtime behaviour, tests, and builds were not exercised; the adversary discipline forbids running the tool's code."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: proteopy
> Part: technical_effects
> Components, each to be cloned at the given version:
> - proteopy: https://github.com/UKHD-NP/proteopy at v0.1.1
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: proteopy at `75b031b20837be74f75e3f2be47acb2148a52be7` (tag `v0.1.1`, shallow clone; `rev-parse HEAD` matches the report's pinned commit).
- Session read: the Codex session's `custom_tool_call` inputs were extracted. They match the report's Method list exactly: clone at v0.1.1; `nl -ba` on README.md, AGENTS.md, pyproject.toml, docs/sphinx/source/api/pp.rst, api/tl.rst, proteopy/pp/normalization.py, proteopy/tl/stat_tests.py, proteopy/tl/copf.py; `sed -n` ranges on tests/tl/test_copro.py, AGENTS.md, normalization.py, stat_tests.py, and the standards file; repo-wide `rg` for combat/batch/drift/covariat/scanpy/block in code, docs, tutorials, tests, changelog; a Ruby YAML validation of the report; `git status`. Every evidence link cited by the report was opened by the session. Nothing was installed or executed; the only non-read-only actions were writing report.md and the git clone. No prompt-injection text was followed; AGENTS.md contains contributor/agent instructions, which the review itself flagged under Defects noticed.
- Prompt check: passed, quoted from input/prompt_check.txt: "passed: the session's first user message equals the rendered prompt".

# Headline

All four verdicts are confirmed; none disputed. There were no feature checks to run (the report's only feature entry is "unclear" and scope.json lists no feature labels), so there are zero false feature claims. The session shows every cited file was read, the tool was never installed or executed, and the repository's AGENTS.md agent instructions were treated as source material rather than followed.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TEC-STD-DOC | ✗ | confirmed | README and installation.rst mention Scanpy for "batch correction" only; no method, reference, or assumptions anywhere in the repo. See 1. |
| TEC-UNB-BIOLOGY | not claimed | confirmed | No correction capability is claimed with biological protection or degrees-of-freedom accounting; cited evidence matches. See 2. |
| TEC-PRV-RAW | not claimed | confirmed | The advertised Scanpy integration specifies no output holding corrected and uncorrected values; cited normalization writes match. See 3. |
| TEC-STD-TEST | ✗ | confirmed | Test tree contains no batch/ComBat/Scanpy/covariate test; the cited COPF test is a stored-result comparison, not a known-effect correction test. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| (none) | not checked | The report has no feature with status "found" and no new features; input/scope.json lists no feature labels. |

# Details

## 1. TEC-STD-DOC: no documented correction method

I checked the four cited ranges at the pinned commit. README L52-62 lists "Preprocessing including normalization, batch correction (via scanpy)" as a key feature without naming a callable method. installation.rst L93 lists scanpy as an optional dependency for "Single-cell analysis (batch correction, PCA, UMAP)". The quick start (README L128-153) shows Scanpy only for PCA and plotting. The preprocessing API page (pp.rst L25-39) lists `normalize_median` and `impute_downshift`, with no batch-correction entry. My own repo-wide search for `combat|harmony|batch_correct|batch.correction|sc.pp.|compress_batch` across .py/.rst/.md/.ipynb files found matches only in README.md, installation.rst, AGENTS.md (an illustrative function name, not code), and a passing scanpy mention in a tutorial notebook. There is no primary reference and no statement of assumptions anywhere, so G1.0/G1.3 are not met for the advertised capability. The session opened all cited files. Verdict ✗ confirmed.

- [README key features](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L52-L62)
- [Installation optional deps](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/installation.rst#L93-L93)
- [Quick start](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L128-L153)
- [Preprocessing API](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/pp.rst#L25-L39)

## 2. TEC-UNB-BIOLOGY: nothing claimed to protect biology or account for correction d.o.f.

The report's evidence matches the cited ranges: normalization.py L126-172 computes sample medians and normalizes per batch (`batch_id`), so each batch gets its own target; copf.py L126-192 pools within-batch Pearson correlations across batches by Fisher transform; stat_tests.py L622-634 shows `differential_abundance` with a single `group_by` and optional `layer`, with no batch/covariate term. Since no correction capability is claimed for the tool (the Scanpy route is unspecified), the criterion is correctly "not claimed" rather than ✗. I searched for counter-evidence (ComBat, limma, covariate models, blocking) and found none. Verdict confirmed.

- [Within-batch normalization](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L126-L172)
- [COPF batch pooling](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/copf.py#L126-L192)
- [Differential abundance signature](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L622-L637)

## 3. TEC-PRV-RAW: no documented corrected+uncorrected output

The README (L52-62) describes the Scanpy capability without specifying any storage of corrected versus uncorrected intensities. The cited normalization.py L200-211 matches the report: in-place mode writes the normalized matrix to `adata.X` and stores per-sample factors in `adata.uns["normalization_factors"]`; copy mode returns a new AnnData plus factors, leaving the caller's input object untouched. The report uses this only as adjacent-workflow context and does not claim the tool keeps raw values alongside a corrected matrix for the advertised correction. "not claimed" is the correct verdict. Verdict confirmed.

- [Normalization output writes](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L200-L211)

## 4. TEC-STD-TEST: no known-effect test for any correction

The test tree at the pinned commit contains test_quantification.py, test_filtering.py, test_copro.py, and utils tests only. My search for `combat|batch|drift|covariat|block|scanpy` under tests/ matches only stored rCOPF data TSVs, where the hits are the protein name "roadblock" — not batch-correction tests. The cited test_copro.py L136-158 is the reference comparison for pairwise peptide correlations against stored rCOPF output (pair identity plus PCC agreement within 1e-14); it is not a test of any technical-effect correction against data with a known effect (G5.4/G5.6). No callable correction workflow exists to test (see 1). Verdict ✗ confirmed.

- [COPF reference test](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/tl/test_copro.py#L136-L158)

## 5. Defects noticed: AGENTS.md illustration checked

The report's defect entry cites AGENTS.md L94-98. The cited lines match: contributor docstring guidance using "the function batch_correct" as an example argument-convention illustration. My search confirms no `batch_correct` definition exists in any .py file in the repo, so the report correctly treats it as source material with no API evidence, and I found no instruction-following problem in the reviewed session.

- [Contributor guidelines](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/AGENTS.md#L94-L98)

# Not run

- No feature checks: the report's only feature entry has status "unclear", `new_features` is empty, and input/scope.json lists no feature labels to check.
- Runtime behaviour, tests, examples, and builds were not exercised; the adversary discipline forbids running the tool's code or installing its dependencies.
- Scanpy's external implementation, defaults, and tests remain outside the supplied component scope.