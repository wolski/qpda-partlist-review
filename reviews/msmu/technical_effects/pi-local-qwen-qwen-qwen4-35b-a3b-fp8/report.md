---
title: "msmu — Technical-effect correction: AI-assisted part review"
author: "QPDA reviewer (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: msmu
  part: technical_effects
  components:
    - name: msmu
      repository: https://github.com/bertis-informatics/msmu
      version: v0.4.5
      commit: fafd424cfe6f96e45f34524878d6983b5c4d4d82
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: TEC-STD-DOC
      verdict: "✗"
      reason: "Assumptions are documented for all four methods, but median_center has no primary reference and combat cites only the inmoose wrapper paper, not the primary ComBat publication. See 1."
    - criterion: TEC-UNB-BIOLOGY
      verdict: "✓"
      reason: "Correction reads only the batch/category column, never group labels, and the tool additionally offers batch as a limma model term via run_de covariates. See 2."
    - criterion: TEC-PRV-RAW
      verdict: "✗"
      reason: "The correction overwrites .X or the chosen layer and keeps no copy of uncorrected values; retention is only possible via the separate, manual dt.save_layer step. See 3."
    - criterion: TEC-STD-TEST
      verdict: "✗"
      reason: "gis and median_center are tested against exact expected matrices on fixtures with known batch structure, but combat and continuous are only shape-checked and no parameter-recovery test exists. See 4."
  features:
    - label: "technical effects handled as a corrected matrix"
      status: "found"
      implementation: "mm.pp.correct_batch_effect (methods gis, median_center, combat, continuous)"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L29-L135"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/batch_correction.md#L5-L44"
    - label: "technical effects handled as a model term"
      status: "found"
      implementation: "mm.tl.run_de(..., stat_method=\"limma\", covariates=[...])"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L340-L357"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L74-L78"
    - label: "run-order drift correction"
      status: "found"
      implementation: "mm.pp.correct_batch_effect(method=\"continuous\") — lowess trend removal against an ordered covariate such as run/acquisition order"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L276-L315"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/batch_correction.md#L37-L52"
  new_features: []
  defects: []
  not_run:
    - "Tests were read, not run; no test execution or installation was performed."
    - "The numeric behaviour of inmoose's pycombat_norm (external dependency used by method='combat') was not inspected; only msmu's call site and its shape-only test were read."
    - "The mkdocs reference pages (docs/reference/...) are generated at documentation build time and are not present in the repository at this commit, so the in-repo how-it-works pages and code docstrings were used as documentation evidence."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: msmu
> Part: technical_effects
> Components, each to be cloned at the given version:
> - msmu: https://github.com/bertis-informatics/msmu at v0.4.5
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin at <repository>/skills/qpda-review.

# Method

- Components cloned: msmu at fafd424cfe6f96e45f34524878d6983b5c4d4d82 (tag v0.4.5; the tag is annotated, so HEAD is the commit it points to)
- Commands run, verbatim, with their exit status:
  - `git clone --depth 1 --branch v0.4.5 https://github.com/bertis-informatics/msmu src/msmu` (exit 0)
  - `git -C src/msmu rev-parse HEAD && ls src/msmu` (exit 0)
  - `find src/msmu -type f | head -100` (exit 0)
  - `grep -rn -i -E "batch|combat|correct_batch|drift|run.order|run_order" src/msmu/msmu --include='*.py' -l` (exit 0)
  - `grep -rn -i "drift" src/msmu/msmu src/msmu/docs src/msmu/README.md` (exit 0, no matches)
  - `nl -ba` / `sed -n` / `grep -n` reads of `msmu/_preprocessing/_batch_correction.py`, `msmu/_tools/_dea.py`, `msmu/_statistics/_limma.py`, `msmu/_data.py`, `msmu/_core/_provenance.py`, `docs/how-it-works/batch_correction.md`, `docs/how-it-works/dea.md`, `docs/how-it-works/data.md`, `docs/how-it-works/provenance.md`, `tests/test_preprocessing_correct_batch.py`, `tests/test_tools_limma.py`, `tests/conftest.py`, `CHANGELOG.md`, `msmu/__init__.py`, `msmu/_preprocessing/__init__.py` (all exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

msmu offers technical-effect correction through one entry point, `mm.pp.correct_batch_effect`, with four methods (GIS/IRS, median centering, ComBat via inmoose, and a continuous lowess correction aimed at ordered covariates such as run order), and additionally supports batch as a model term in the limma differential-expression engine via `covariates`. The design documentation for the methods is detailed and the corrections never use group labels. The weaker points are documentation completeness (no primary reference for median centering, only the wrapper paper for ComBat), the fact that uncorrected values are not kept by the correction itself, and a test suite that pins exact expected outputs only for two of the four methods.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TEC-STD-DOC | ✗ | Assumptions documented for all four methods; median_center lacks any primary reference and combat cites only the inmoose paper. See 1. |
| TEC-UNB-BIOLOGY | ✓ | Corrections use only the batch/category column; batch is also available as a limma model term instead. See 2. |
| TEC-PRV-RAW | ✗ | Corrected matrix overwrites the input in place; keeping uncorrected values requires a separate manual `save_layer` call. See 3. |
| TEC-STD-TEST | ✗ | Exact-value tests exist for gis and median_center only; combat and continuous are shape-checked, and no known-effect recovery test exists. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| technical effects handled as a corrected matrix | found | [correct_batch_effect](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L29-L135), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/batch_correction.md#L5-L44) |
| technical effects handled as a model term | found | [run_de(covariates=...)](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L340-L357), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L74-L78) |
| run-order drift correction | found | [correct_batch_effect(method="continuous")](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L276-L315), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/batch_correction.md#L37-L52) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| none | |

# Details

## 1. TEC-STD-DOC: method references and assumptions

The batch-correction documentation lists the four methods and gives, for each, an interpretation note with its assumptions: `gis` "needs the pooled reference (GIS) channels ... present in every plex" and "assumes log-transformed input"; `median_center` "assumes a balanced design (batch medians comparable)"; `combat` "models batch location/scale and handles its own scaling"; `continuous` is "lowess against an ordered covariate ... not a nominal batch label" ([batch_correction.md L46-L53](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/batch_correction.md#L46-L53)). The function docstring repeats the method list and adds the scale-restoration behaviour ([_batch_correction.py L29-L82](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L29-L82)).

On references (G1.0, cited by the criterion): `gis` cites Plubell et al. 2017 and `continuous` cites Čuklina et al. 2021, both in the docstring and the documentation reference section ([batch_correction.md L55-L67](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/batch_correction.md#L55-L67)). However, `median_center` has no primary reference anywhere in the repository (the method at [_batch_correction.py L222-L241](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L222-L241) carries no reference, and no median-centering citation appears in the docs), and `combat`'s only citation is Colange et al. 2025, the inmoose wrapper paper — a published reference for the implementation used, but not the primary ComBat publication. Since the criterion requires each method to be documented with a primary reference, and two of four lack one, the verdict is ✗ despite the assumptions being well documented.

- [correct_batch_effect docstring and references](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L29-L82)
- [Method assumptions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/batch_correction.md#L46-L53)
- [Reference section](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/batch_correction.md#L55-L67)
- [median_center implementation (no reference)](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L222-L241)

## 2. TEC-UNB-BIOLOGY: group labels and degrees of freedom

`correct_batch_effect` takes a single `category` column from `.obs` as the batch factor ([_batch_correction.py L29-L40](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L29-L40)); the batch labels enter only through `_make_batch_matrix`, which reads `self.mdata.obs[self.category]` and nothing else ([_batch_correction.py L317-L320](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L317-L320)). No condition, group or contrast factor is read anywhere in the correction code, so the correction cannot be steered by biological labels; the one biological-adjacent safeguard documented is that `median_center` "assumes a balanced design (batch medians comparable)" and that correction should be done "after summarizing to peptide/protein" so features are shared across batches ([batch_correction.md L46-L53](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/batch_correction.md#L46-L53)).

The criterion's alternative — "or batch is a model term instead" — is offered: `run_de` accepts `covariates: list[str] | None` ("limma only — `.obs` columns to adjust for", [_dea.py L340-L357, L384](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L340-L357)), and the limma engine appends the covariate columns to the means-model design with zero contrast weight, so covariate coefficients are estimated and their degrees of freedom consumed in the fit ([_limma.py L92-L107](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L92-L107), [_limma.py L171-L187](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L171-L187)). The DEA documentation shows `covariates=["batch"]` as the worked example ([dea.md L74-L78, L93-L105](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L74-L105)). Both limbs of the criterion are met: no group labels in the correction, and batch available as a model term.

- [correct_batch_effect signature](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L29-L40)
- [_make_batch_matrix reads only the category column](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L317-L320)
- [run_de covariates parameter](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L340-L357)
- [Covariate columns appended to the design](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L171-L187)

## 3. TEC-PRV-RAW: uncorrected values alongside corrected ones

`correct_batch_effect` works on a copy but writes the corrected array back over its input location: `if layer is None: adata.X = corrected_arr else: adata.layers[layer] = corrected_arr` ([_batch_correction.py L127-L135](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L127-L135)). There is no option to write the result to a new layer or to retain the pre-correction matrix; after the call, the uncorrected values exist only inside the recorded provenance log as input/output content hashes, not as values ([provenance.md L12-L23](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L12-L23)).

What is met: the tool documents and implements a mechanism for keeping uncorrected values — `dt.save_layer` copies `.X` into a named layer before processing ([_data.py L18-L44](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_data.py#L18-L44)), and the data documentation shows exactly this workflow around `correct_batch_effect`, while stating plainly that layers "are optional snapshots" and that `correct_batch_effect` "do[es] not create those layers automatically" ([data.md L43-L53](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L43-L53)). What is not met: the correction itself does not keep uncorrected values alongside corrected ones — that is left to a separate, manual user step, so by default the output object contains only corrected values. Half met, hence ✗.

- [Correction writes over .X / the chosen layer](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L127-L135)
- [save_layer implementation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_data.py#L18-L44)
- [Data documentation: layers are optional snapshots](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L43-L53)

## 4. TEC-STD-TEST: testing against data with a known technical effect

The fixture used by the batch-correction tests builds an intensity matrix with a known batch structure: samples s1–gis1 in batch b1 and s3–gis2 in batch b2, with b2 carrying a systematic upward shift ([conftest.py L132-L141](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/conftest.py#L132-L141)). Against this fixture, `gis` and `median_center` are tested with exact expected corrected matrices, pinning both the correction and the abundance-scale restore ([test_preprocessing_correct_batch.py L45-L69](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_correct_batch.py#L45-L69), [L146-L168](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_correct_batch.py#L146-L168)), plus block-diagonal restore-skipping, orphan-feature restore, missing-GIS-error, sparse/dense-consistency and warning-path cases (e.g. [L112-L144](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_correct_batch.py#L112-L144), [L264-L307](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_correct_batch.py#L264-L307)).

However, the `combat` and `continuous` methods are tested only for output shape (`assert out["psm"].X.shape == (6, 2)`, [L242-L261](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_correct_batch.py#L242-L261)), so no test demonstrates that either removes the known technical effect. Nor is there a parameter-recovery test (G5.6) anywhere in this part: no test injects a known technical effect together with a known biological difference and asserts the effect is removed while the biological difference survives; the only related assertion is that a limma covariate-adjusted run produces finite results ([test_tools_limma.py L192-L198](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_tools_limma.py#L192-L198)). Half met, hence ✗.

- [Fixture with known batch structure](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/conftest.py#L132-L141)
- [Exact-value gis test](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_correct_batch.py#L45-L69)
- [Exact-value median_center test](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_correct_batch.py#L146-L168)
- [combat/continuous shape-only tests](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_correct_batch.py#L242-L261)

# Defects noticed

- none

# Not run

- Tests were read, not run; no installation, execution or test-suite run was performed (per skill ground rules).
- The numeric behaviour of inmoose's `pycombat_norm` (the external dependency behind `method="combat"`) was not inspected; only msmu's call site ([_batch_correction.py L243-L274](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L243-L274)) and its shape-only test were read.
- The mkdocs API reference pages under `docs/reference/` are generated at documentation build time (`docs/gen_ref_pages.py`) and are not committed at this tag, so the in-repo `docs/how-it-works/` pages and code docstrings served as the documentation evidence.