---
title: "msmu — Technical-effect correction: adversary review"
author: "Codex (AI-assisted, Codex CLI version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: msmu
  part: technical_effects
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: "Codex CLI version unavailable"
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: TEC-STD-DOC
      outcome: "disputed"
      reason: "Median centering has a documented assumption and lacks the primary reference required for each method. See 1."
    - criterion: TEC-UNB-BIOLOGY
      outcome: "confirmed"
      reason: "The documented limma design can include batch alongside the biological contrast. See 2."
    - criterion: TEC-PRV-RAW
      outcome: "confirmed"
      reason: "Correction replaces the selected matrix in the returned copy and retaining a snapshot requires a separate step. See 3."
    - criterion: TEC-STD-TEST
      outcome: "confirmed"
      reason: "GIS and median-centering tests check hand-computed output on a fixture with known batch differences. See 4."
  feature_checks:
    - label: technical effects handled as a corrected matrix
      outcome: "confirmed"
      reason: "The public correction function dispatches all four methods and returns the corrected matrix. See 5."
    - label: technical effects handled as a model term
      outcome: "confirmed"
      reason: "The documented batch covariate enters the limma design used for inference. See 6."
    - label: run-order drift correction
      outcome: "confirmed"
      reason: "The continuous method fits and removes per-feature LOWESS trends using ordered batch indices. See 7."
  not_run:
    - "Runtime validation of msmu, its tests and its dependencies was excluded by the skill."
    - "Published generated API pages and external dependency source were outside the pinned clone."
    - "The exact Codex harness version was unavailable in the supplied session metadata."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: msmu
> Part: technical_effects
> Components, each to be cloned at the given version:
> - msmu: https://github.com/bertis-informatics/msmu at v0.4.5
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: msmu at `fafd424cfe6f96e45f34524878d6983b5c4d4d82` (v0.4.5).
- Session read:
  - The reviewer opened the review skill, part list, report template and general standards, plus msmu's README, package exports, batch correction and normalization modules, DEA and limma modules, DE base and provenance modules, the batch and DEA guides, the test fixtures and the batch tests. Shell output opened the cited limma test at lines 185–215.
  - The session records the pinned clone, Git revision, tag and status checks, directory and file listings, searches for covariates, batch correction and raw storage, and line-numbered reads. It records harness metadata and date checks, report writing and editing, citation listing and YAML validation.
  - The YAML checks ran against the report. The first Python parse failed for lack of PyYAML and the later Ruby parse succeeded. The session shows no msmu installation, tool execution or test run. It shows reads of msmu's calls into InMoose and statsmodels. The report's statement about reading the dependencies' behavior from source goes beyond those wrapper reads.
- Prompt check: “passed: the session's first user message equals the rendered prompt”

# Headline

Three verdicts were confirmed and one was disputed. All three feature claims were confirmed, with zero false claims.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TEC-STD-DOC | ✓ | disputed | Median centering has a documented assumption and lacks the primary reference required for each method. See 1. |
| TEC-UNB-BIOLOGY | ✓ | confirmed | The documented limma design can include batch alongside the biological contrast. See 2. |
| TEC-PRV-RAW | ✗ | confirmed | Correction replaces the selected matrix in the returned copy and retaining a snapshot requires a separate step. See 3. |
| TEC-STD-TEST | ✓ | confirmed | GIS and median-centering tests check hand-computed output on a fixture with known batch differences. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| technical effects handled as a corrected matrix | confirmed | The public correction function dispatches all four methods and returns the corrected matrix. See 5. |
| technical effects handled as a model term | confirmed | The documented batch covariate enters the limma design used for inference. See 6. |
| run-order drift correction | confirmed | The continuous method fits and removes per-feature LOWESS trends using ordered batch indices. See 7. |

# Details

## 1. TEC-STD-DOC: Per-method references

The criterion explicitly requires a primary reference and assumptions for each method. The general G1.0 minimum of one primary reference does not override that wording. The batch guide explains the balanced-design assumption for median centering and supplies references for the other three methods. The entry-point docstring cites the GIS application and the InMoose implementation paper. The continuous helper points to the Čuklina tutorial, so the reported omission from the top-level References list is accurate.

- [Method guide and bibliography](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/batch_correction.md#L5-L67)
- [Entry-point docstring](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L42-L81)
- [Continuous method reference](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L276-L287)

## 2. TEC-UNB-BIOLOGY: Biological contrast with batch in the model

The reviewer opened all four cited ranges. The corrected-matrix guide describes the assumptions for choosing a method and says that restoring the abundance scale adds a per-feature constant. That statement applies to scale restoration. The limma alternative supports the positive verdict because the documented biological contrast can be fit with batch in the same design. The corrected-matrix documentation does not describe charging the earlier correction against the degrees of freedom of a subsequent test.

- [Limma covariate parameter](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L364-L387)
- [Covariate encoding](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L92-L107)
- [Design assembly](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L171-L178)
- [Documented batch adjustment](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L74-L105)
- [Correction assumptions and scale](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/batch_correction.md#L46-L53)

## 3. TEC-PRV-RAW: Original values in the corrected object

The function copies its input and writes to the selected slot on that copy. The caller can keep the input object or create a snapshot layer. The data guide explicitly describes these layers as optional and says correction does not create them. The separate PTM adjustment docstring explicitly names `correct_batch_effect` as using the same overwrite contract. The cited sources were opened in the session.

- [Copy and matrix replacement](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L83-L135)
- [Overwrite contract and snapshot example](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L596-L604)
- [Optional processing snapshots](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L39-L45)

## 4. TEC-STD-TEST: Fixed batch fixture and expected outputs

The reviewer opened all cited test files, including `test_tools_limma.py` at lines 185–215. The fixture specifies two batches with fixed intensity differences. GIS checks the pooled references align at the expected levels. Median centering checks the expected values after subtracting known batch medians and restoring the overall medians. These are fixed-data correctness checks under G5.4 and check expected results for known fixture properties under G5.6. The cited continuous and ComBat tests assert shape, and the cited limma smoke test asserts feature count and a finite fold change. The report's broader claim that ComBat is only shape-tested overlooks a separate dense-output assertion for sparse input. That assertion still leaves numerical ComBat correction unchecked by those tests.

- [Fixed intensities and batch assignments](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/conftest.py#L132-L141)
- [GIS expected matrix](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_correct_batch.py#L45-L69)
- [Median centering expected matrix](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_correct_batch.py#L146-L168)
- [ComBat and continuous shape assertions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_correct_batch.py#L242-L261)
- [Limma covariate smoke test](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_tools_limma.py#L192-L198)
- [ComBat dense-output assertion](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_correct_batch.py#L347-L353)

## 5. technical effects handled as a corrected matrix: Public correction entry point

The preprocessing namespace exports `correct_batch_effect`. The cited implementation dispatches each method in the documented list and writes the resulting array to `.X` or the selected layer on the returned copy.

- [Preprocessing export](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/__init__.py#L12-L27)
- [Correction dispatch and output](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L28-L135)
- [Documented methods and usage](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/batch_correction.md#L5-L53)

## 6. technical effects handled as a model term: Batch covariate in the fitted design

The cited helper constructs numeric or categorical covariate columns. The design builder appends them to the biological cell columns. The DEA engine passes the resulting contrast to the limma fit, matching the public example with `covariates=["batch"]`.

- [Covariate encoding](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L92-L107)
- [Design assembly](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L171-L178)
- [Contrast construction](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L287-L299)
- [Fit call](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L319-L322)
- [Documented `run_de` example](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L74-L105)

## 7. run-order drift correction: LOWESS against acquisition order

The documentation shows `category="run_order"` with `method="continuous"`. The helper fits LOWESS feature by feature against indices ordered by the sorted unique covariate values and removes the fitted trend. The helper's docstring warns that numeric order stored as strings sorts lexicographically.

- [Run-order example](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/batch_correction.md#L38-L43)
- [Trend fitting and removal](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L276-L315)

# Not run

- Runtime validation of msmu, its tests and its dependencies was excluded by the skill.
- Published generated API pages and external dependency source were outside the pinned clone.
- The exact Codex harness version was unavailable in the supplied session metadata.
