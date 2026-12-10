---
title: "msmu — Technical-effect correction: adversary review"
author: "Codex (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: msmu
  part: technical_effects
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: Codex (version unavailable)
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: TEC-STD-DOC
      outcome: "confirmed"
      reason: "Median centering has no primary method reference in the correction documentation. See 1."
    - criterion: TEC-UNB-BIOLOGY
      outcome: "disputed"
      reason: "Limma supports batch adjustment, but the report does not establish protection of biological differences for corrected matrices. See 2."
    - criterion: TEC-PRV-RAW
      outcome: "confirmed"
      reason: "The returned object has no automatic uncorrected snapshot of the matrix being corrected. See 3."
    - criterion: TEC-STD-TEST
      outcome: "disputed"
      reason: "GIS and median centering are tested against known batch shifts, which meets the stated criterion for those corrections. See 4."
  feature_checks:
    - label: "technical effects handled as a corrected matrix"
      outcome: "confirmed"
      reason: "The public correction function dispatches all four methods and returns the corrected matrix in the selected slot. See 5."
    - label: "technical effects handled as a model term"
      outcome: "confirmed"
      reason: "The documented limma covariate parameter adds batch to the fitted inference design. See 6."
    - label: "run-order drift correction"
      outcome: "confirmed"
      reason: "The continuous method removes a per-feature LOWESS trend fitted against ordered run indices. See 7."
  not_run:
    - "Runtime tests, examples, builds, and dependency installation were outside the read-only review method."
    - "InMoose’s internal ComBat implementation and numerical behavior were outside the pinned msmu source check."
    - "Generated API reference pages were not built. The committed generator, source docstrings, and method guides were available for inspection."
    - "The exact Codex harness version was unavailable in the session metadata."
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
- Session read: The reviewer used the following direct reads: `<repository>/skills/qpda-review/SKILL.md`, `<repository>/skills/qpda-review/references/partlist.md`, `<repository>/skills/qpda-review/references/report-template.md`, `src/msmu/msmu/_preprocessing/_batch_correction.py`, `src/msmu/docs/how-it-works/batch_correction.md`, `src/msmu/docs/how-it-works/provenance.md`, `report.md (first 75 lines)`. Shell commands and the files they targeted are listed below. The reviewer wrote and edited only `report.md` in the recorded calls. The session shows no installation, execution, tests, or build of msmu. The report presents the drift search as a bare `grep`, but the recorded call pipes it through `head` and returns no output. The session does not establish a separate grep exit status.
  - `git clone --depth 1 --branch v0.4.5 https://github.com/bertis-informatics/msmu src/msmu`
  - `git -C src/msmu rev-parse HEAD && ls src/msmu`
  - `find src/msmu -type f | head -100`
  - `ls src/msmu/msmu src/msmu/docs src/msmu/docs/how-it-works 2>/dev/null`
  - `grep -rn -i -E "batch|combat|correct_batch|drift|run.order|run_order" src/msmu/msmu --include='*.py' -l`
  - `grep -n "correct_batch\|batch" src/msmu/msmu/_preprocessing/__init__.py src/msmu/msmu/__init__.py | head -40`
  - `grep -n "pp\|preprocessing\|correct_batch" src/msmu/msmu/__init__.py src/msmu/msmu/msmu.py | head -30`
  - `grep -rn -i "batch\|design\|covariate\|block" src/msmu/msmu/_tools/*.py src/msmu/msmu/_statistics/*.py 2>/dev/null | grep -v "^Binary" | head -40; ls src/msmu/msmu/_tools src/msmu/msmu/_statistics`
  - `nl -ba src/msmu/msmu/_tools/_dea.py | sed -n '340,460p'`
  - `nl -ba src/msmu/msmu/_statistics/_limma.py | head -120`
  - `nl -ba src/msmu/docs/how-it-works/dea.md | grep -n -i -A4 -B2 "covariat" | head -40`
  - `grep -rn -i "covariat" src/msmu/docs src/msmu/README.md | head -20`
  - `nl -ba src/msmu/tests/test_preprocessing_correct_batch.py | head -120`
  - `grep -n "def test_" src/msmu/tests/test_preprocessing_correct_batch.py`
  - `grep -n -i "batch\|covariat\|known effect\|inject" src/msmu/tests/test_tools_limma.py | head -20`
  - `nl -ba src/msmu/tests/test_preprocessing_correct_batch.py | sed -n '146,270p'`
  - `nl -ba src/msmu/tests/test_tools_limma.py | sed -n '100,240p'`
  - `ls <repository>/skills/qpda-review/references/standards/`
  - `grep -n -A3 "G1.0\|G1.3\|G5.4\|G5.6" <repository>/skills/qpda-review/references/standards/general.md`
  - `grep -n -B2 -A25 "def simple_mdata" src/msmu/tests/conftest.py`
  - `grep -rn -i "layer" src/msmu/docs/how-it-works/normalization.md src/msmu/docs/how-it-works/data.md | head; grep -n "def log_provenance\|class\|hash\|store\|uns" src/msmu/msmu/_core/_provenance.py | head -30`
  - `ls src/msmu/docs/tutorials; grep -rn -il "batch" src/msmu/docs/tutorials 2>/dev/null`
  - `grep -rn -i "degrees of freedom\|residual df\|dof" src/msmu/docs src/msmu/msmu --include='*.md' --include='*.py' | head -15`
  - `nl -ba src/msmu/docs/how-it-works/data.md | sed -n '30,60p'`
  - `grep -n "def \|@log_provenance" src/msmu/msmu/_preprocessing/_batch_correction.py`
  - `grep -rn -i "drift" src/msmu/msmu src/msmu/docs src/msmu/README.md | head`
  - `nl -ba src/msmu/docs/how-it-works/batch_correction.md | sed -n '1,20p'`
  - `nl -ba src/msmu/docs/how-it-works/batch_correction.md | sed -n '20,75p'`
  - `nl -ba src/msmu/docs/how-it-works/dea.md | sed -n '74,108p'`
  - `nl -ba src/msmu/msmu/_statistics/_limma.py | sed -n '120,200p'`
  - `grep -n "def save_layer\|def load_layer" src/msmu/msmu/_data.py; grep -n -i "batch\|0.4.5" src/msmu/CHANGELOG.md | head`
  - `nl -ba src/msmu/msmu/_preprocessing/_batch_correction.py | sed -n '100,140p'`
  - `nl -ba src/msmu/msmu/_preprocessing/_batch_correction.py | sed -n '243,316p'`
  - `env | grep -i "^PI_" | head`
  - `nl -ba src/msmu/msmu/_data.py | sed -n '18,47p'`
  - `grep -m1 '"version"' <home>/.local/share/fnm/node-versions/v24.11.1/installation/lib/node_modules/@earendil-works/pi-coding-agent/package.json`
  - `nl -ba src/msmu/msmu/_preprocessing/_batch_correction.py | sed -n '85,95p'`
  - `nl -ba src/msmu/tests/test_preprocessing_correct_batch.py | sed -n '140,146p;310,318p'`
  - `nl -ba src/msmu/docs/how-it-works/provenance.md | sed -n '9,25p'`
  - `nl -ba src/msmu/msmu/_preprocessing/_batch_correction.py | sed -n '75,84p'`
  - `nl -ba src/msmu/tests/test_preprocessing_correct_batch.py | sed -n '296,309p'`
- Prompt check: “passed: the session's first user message equals the rendered prompt”

# Headline

Two verdicts are confirmed and two are disputed. All three feature claims are confirmed.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TEC-STD-DOC | ✗ | confirmed | Median centering has no primary method reference in the correction documentation. See 1. |
| TEC-UNB-BIOLOGY | ✓ | disputed | Limma supports batch adjustment, but the report does not establish protection of biological differences for corrected matrices. See 2. |
| TEC-PRV-RAW | ✗ | confirmed | The returned object has no automatic uncorrected snapshot of the matrix being corrected. See 3. |
| TEC-STD-TEST | ✗ | disputed | GIS and median centering are tested against known batch shifts, which meets the stated criterion for those corrections. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| technical effects handled as a corrected matrix | confirmed | The public correction function dispatches all four methods and returns the corrected matrix in the selected slot. See 5. |
| technical effects handled as a model term | confirmed | The documented limma covariate parameter adds batch to the fitted inference design. See 6. |
| run-order drift correction | confirmed | The continuous method removes a per-feature LOWESS trend fitted against ordered run indices. See 7. |

# Details

## 1. TEC-STD-DOC: Method references and assumptions

The method guide and the full correction source were opened in the session. The guide describes GIS prerequisites, the median-centering balance assumption, ComBat’s location/scale model, and the ordering requirement for LOWESS. Median centering has no method-specific citation in those sources. The ComBat citation in the guide is for InMoose, and the report’s cited public docstring lists only InMoose and Plubell. The Čuklina citation also appears in the private `continuous` docstring. Under G1.0 and G1.3, the missing median-centering reference alone supports the negative verdict. The ComBat bullet describes the model and scaling, with little detail on assumptions.

- [Method guide and references](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/batch_correction.md#L46-L67)
- [Public docstring references](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L68-L82)
- [Median-centering implementation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L222-L241)
- [Continuous correction’s tutorial reference](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L276-L286)

## 2. TEC-UNB-BIOLOGY: Biological protection and model adjustment

The session opened the correction source, DEA guide, and cited limma design code. The correction accepts an arbitrary `.obs` column and GIS additionally uses named reference channels. Median centering subtracts per-batch feature medians and relies on comparable batch medians. With condition and batch aligned, this design has no separate biological term to distinguish a condition shift from a batch shift. The cited method notes document the balance assumption. The limma option adds covariates to the fitted design and uses residual degrees of freedom from that fit, so the report establishes that alternative. The report supplies no evidence that the correction’s degrees of freedom are carried into tests on a corrected matrix, and the limma option does not establish the criterion’s biological protection requirement for matrix correction.

- [Category and GIS parameters](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L29-L40)
- [Median-centering correction](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L222-L241)
- [Batch-design assumption](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/batch_correction.md#L46-L53)
- [Limma design and contrast weights](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L171-L187)
- [Model fit and residual degrees of freedom](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L213-L248)

## 3. TEC-PRV-RAW: Retention of the uncorrected matrix

The correction copies the input `MuData` and writes into the selected matrix of the copy. The caller can hold onto the original object. Within the returned object, the documented way to keep both versions is to save an optional snapshot before correcting. The code and documentation support the negative verdict for the default correction result. The report’s prose overstates the loss of uncorrected data and calls the data guide’s example a correction workflow. The example actually shows log transformation. The adjacent note explicitly covers batch correction. The session opened the cited correction, layer and provenance sources.

- [Input copy](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L83-L85)
- [Write to returned object](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L127-L135)
- [Optional layers and example](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L43-L53)
- [Layer copy](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_data.py#L18-L44)
- [Provenance records](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L12-L23)

## 4. TEC-STD-TEST: Known batch effect tests

The fixture assigns higher intensities to the second batch. The exact expected matrices for GIS and median centering test the batch adjustment on this fixture, meeting the criterion’s stated known-effect test for those methods and matching the expected-result principle in G5.4 and G5.6. The criterion does not explicitly require a test for every method or a joint recovery experiment with a separately injected biological effect. The two cited ComBat and LOWESS tests assert shape only, and the LOWESS test passes `batch` rather than `run_order`. ComBat also has a sparse-to-dense test, which the session saw by name only. That test checks representation. The report’s supporting test ranges are imperfect: the session skipped L121–139 and L271–295 between its reads of the linked L112–144 and L264–307 ranges, and L264–307 covers the missing-reference warning rather than sparse/dense consistency.

- [Known batch shift fixture](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/conftest.py#L132-L141)
- [GIS expected matrix](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_correct_batch.py#L45-L69)
- [Median-centering expected matrix](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_correct_batch.py#L146-L168)
- [ComBat and LOWESS shape tests](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_correct_batch.py#L242-L261)
- [ComBat storage-format test](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_correct_batch.py#L347-L353)
- [Limma covariate smoke test](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_tools_limma.py#L192-L198)

## 5. technical effects handled as a corrected matrix: Public correction entry point

The cited source contains the method dispatch and the assignment to `.X` or the named layer. The cited guide lists the four methods and shows the public `mm.pp` call.

- [Public correction function](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L29-L135)
- [Batch-correction guide](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/batch_correction.md#L5-L44)

## 6. technical effects handled as a model term: Batch covariate in limma

The cited signature exposes `stat_method="limma"` and `covariates`, and the cited guide explicitly names batch as a covariate. The signature alone shows the public API. The design builder and fit provide the implementation evidence by appending the covariates, assigning them zero contrast weight, and passing that design to `lmFit`. The guide supplies a worked call with `covariates=["batch"]`.

- [Public signature](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L340-L357)
- [Covariate use in the guide](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L74-L105)
- [Design construction](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L171-L187)
- [Inference fit](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L213-L248)

## 7. run-order drift correction: LOWESS against acquisition order

The cited method applies LOWESS and removes the fitted trend. The helper converts the covariate’s sorted unique values into indices, so the model uses acquisition order rather than preserving original time intervals. The cited guide shows the public call with `category="run_order"` and `method="continuous"`.

- [LOWESS correction](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L276-L315)
- [Ordered batch indices](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L317-L320)
- [Run-order example](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/batch_correction.md#L37-L52)

# Not run

- Runtime tests, examples, builds, and dependency installation were outside the read-only review method.
- InMoose’s internal ComBat implementation and numerical behavior were outside the pinned msmu source check.
- Generated API reference pages were not built. The committed generator, source docstrings, and method guides were available for inspection.
- The exact Codex harness version was unavailable in the session metadata.
