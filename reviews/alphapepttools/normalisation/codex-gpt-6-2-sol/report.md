---
title: "alphapepttools — Normalisation: AI-assisted part review"
author: "Accountable reviewer unspecified (AI-assisted, Codex version unspecified / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: alphapepttools
  part: normalisation
  components:
    - name: alphapepttools
      repository: https://github.com/MannLabs/alphapepttools
      version: v0.5.1
      commit: a72c02b051954b2bc63b8b3abf89d58c2fad7445
  harness: "Codex (version unspecified)"
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: NRM-STD-DOC
      verdict: "✗"
      reason: "IRS has a primary reference and documented assumptions. Total-intensity scaling lacks method-specific primary citations, and feature scaling gives software references and formulas with little guidance on assumptions. See 1."
    - criterion: NRM-UNB-LABELS
      verdict: "✗"
      reason: "Default total-intensity scaling and feature scaling use no group labels. Optional group-wise scaling can use a condition column, and the effect on downstream testing is undocumented. See 2."
    - criterion: NRM-PRV-RAW
      verdict: "✗"
      reason: "A caller-created layer can retain raw values alongside scaled values. The default overwrites the selected matrix without storing its original values. See 3."
    - criterion: NRM-STD-TEST
      verdict: "✓"
      reason: "Deterministic fixtures test both total-intensity targets, both IRS reference modes, and standard and robust feature scaling against known results. See 4."
  features:
    - label: "choice among several normalisation methods"
      status: "found"
      implementation: "pp.normalize(strategy=\"total_mean\" | \"total_median\")"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L210-L233"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L126-L154"
    - label: "median or mean centring"
      status: "not found"
    - label: "quantile normalisation"
      status: "not found"
    - label: "variance-stabilising normalisation"
      status: "not found"
    - label: "robust scaling (e.g. z-score with robust estimators)"
      status: "found"
      implementation: "pp.scale_and_center(scaler=\"robust\")"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L902-L915"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L822-L845"
  new_features:
    - label: "total-intensity scaling to a mean or median sample total"
      implementation: "pp.normalize(strategy=\"total_mean\" | \"total_median\")"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L69-L122"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L135-L154"
    - label: "internal reference scaling"
      implementation: "pp.irs()"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L321-L357"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L248-L298"
    - label: "feature-wise mean centring and standard-deviation scaling"
      implementation: "pp.scale_and_center(scaler=\"standard\")"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L902-L915"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L822-L845"
  defects:
    - summary: "Grouped total-intensity normalisation can truncate fractional results when the selected matrix has integer dtype."
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L218-L233"
  not_run:
    - "Runtime behaviour, tests, tutorial notebooks and documentation build were not checked because the skill requires source-only review."
    - "The Codex harness version and accountable reviewer identity were not provided in the available metadata."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: alphapepttools
> Part: normalisation
> Components, each to be cloned at the given version:
> - alphapepttools: https://github.com/MannLabs/alphapepttools at v0.5.1
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin.

# Method

- Components cloned: alphapepttools at `a72c02b051954b2bc63b8b3abf89d58c2fad7445`
- Commands run, verbatim, with their exit status
  - `cat .agents/skills/qpda-review/SKILL.md; ls -a` (exit 0)
  - `git clone --depth 1 --branch v0.5.1 https://github.com/MannLabs/alphapepttools src/alphapepttools` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -n -i 'normalisation|normalization' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `git -C src/alphapepttools rev-parse HEAD` (exit 0)
  - `sed -n '56,95p' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `rg --files src/alphapepttools` (exit 0)
  - `rg -in 'normali[sz]|median cent|quantile|vsn' src/alphapepttools -g '*.py' -g '*.md' -g '*.rst'` (exit 0)
  - `nl -ba src/alphapepttools/src/alphapepttools/pp/norm.py` (exit 0)
  - `nl -ba src/alphapepttools/tests/pp/test_norm.py` (exit 0)
  - `rg -n 'G1\.0|G1\.3|G5\.4|G5\.5' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `rg -n 'def .*scal|pp\.scale|RobustScaler|pp\.normalize|pp\.irs|quantile normal|variance.stabili' src/alphapepttools -g '*.py' -g '*.md' -g '*.ipynb' --max-columns 230` (exit 0)
  - `nl -ba harness.log` (exit 0)
  - `nl -ba src/alphapepttools/docs/api.md` (exit 0)
  - `sed -n '60,66p;110,117p;484,505p' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `rg -n '^' src/alphapepttools/src/alphapepttools/pp/data.py | sed -n '811,925p'` (exit 0)
  - `rg -n '^' src/alphapepttools/tests/pp/test_data.py | sed -n '720,905p'` (exit 0)
  - `rg -n '^' src/alphapepttools/tests/pp/test_norm.py | head -160` (exit 0)
  - `rg -n -i 'assum|normaliz|differential|scaling|Plubell' src/alphapepttools/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb --max-columns 240` (exit 0)
  - `rg -n 'model|version|author' harness.log --max-columns 100` (exit 0)
  - `sed -n '415,450p;602,626p;1068,1075p;1318,1325p' src/alphapepttools/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb` (exit 0)
  - `rg -n '^(def get_matrix|    .*adata\.X|    .*adata\.layers)' src/alphapepttools/src/alphapepttools/_utils.py` (exit 0)
  - `rg -n '^' src/alphapepttools/src/alphapepttools/pp/__init__.py` (exit 0)
  - `rg -in 'quantile.normal|variance.stabili|median.polish|sample.wise.center|mean.center|median.center|total.sum.scal' src/alphapepttools -g '*.py' -g '*.md' -g '*.ipynb' --max-columns 250` (exit 0)
  - `sed -n '61,80p;110,127p' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `rg -n '^' src/alphapepttools/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb --max-columns 300 | sed -n '415,446p;602,622p;1070,1074p'` (exit 0)
  - `rg -n -i 'preprocess|normal|scal' src/alphapepttools/README.md src/alphapepttools/docs/index.md src/alphapepttools/docs/references.bib` (exit 0)
  - `nl -ba src/alphapepttools/src/alphapepttools/_utils.py` (exit 0)
  - `rg -n '^' src/alphapepttools/tests/pp/test_norm.py | sed -n '195,337p'` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

alphapepttools offers two total-intensity targets, internal reference scaling across runs, and standard and robust scaling of feature distributions. The source contains deterministic correctness tests for these methods. Method documentation is uneven, optional condition-wise grouping has no guidance for downstream tests, and keeping raw values alongside transformed values requires a separate layer.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| NRM-STD-DOC | ✗ | IRS has a primary reference and documented assumptions. Total-intensity scaling lacks method-specific primary citations, and feature scaling gives software references and formulas with little guidance on assumptions. See 1. |
| NRM-UNB-LABELS | ✗ | Default total-intensity scaling and feature scaling use no group labels. Optional group-wise scaling can use a condition column, and the effect on downstream testing is undocumented. See 2. |
| NRM-PRV-RAW | ✗ | A caller-created layer can retain raw values alongside scaled values. The default overwrites the selected matrix without storing its original values. See 3. |
| NRM-STD-TEST | ✓ | Deterministic fixtures test both total-intensity targets, both IRS reference modes, and standard and robust feature scaling against known results. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| choice among several normalisation methods | found | [`pp.normalize(strategy="total_mean" \| "total_median")`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L210-L233), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L126-L154) |
| median or mean centring | not found | |
| quantile normalisation | not found | |
| variance-stabilising normalisation | not found | |
| robust scaling (e.g. z-score with robust estimators) | found | [`pp.scale_and_center(scaler="robust")`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L902-L915), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L822-L845) |

The centring row requires a location statistic computed within each sample. The total-intensity strategies instead rescale sample sums to a common target across samples, and `pp.scale_and_center` computes location per feature across samples. The searched preprocessing API and implementation yielded no quantile alignment or mean-dependent variance-stabilising transformation. The interquartile range in robust feature scaling is used as a scale estimate. [Preprocessing API](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L12-L25), [Total-intensity formulas](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L69-L122), [Feature scaling documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L822-L845).

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| total-intensity scaling to a mean or median sample total | [`pp.normalize(strategy="total_mean" \| "total_median")`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L69-L122), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L135-L154) |
| internal reference scaling | [`pp.irs()`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L321-L357), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L248-L298) |
| feature-wise mean centring and standard-deviation scaling | [`pp.scale_and_center(scaler="standard")`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L902-L915), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L822-L845) |

# Details

## 1. NRM-STD-DOC: Method references and assumptions

The TMT tutorial states the equal-loading assumption for total-sum scaling, describes linear-scale input, and gives the formula for `total_mean`. The `normalize` docstring defines both targets. These descriptions give no primary literature citation specific to either total-intensity strategy. IRS cites Plubell et al. and explains the shared-reference assumption and the use of a virtual reference when the same conditions occur in every plex.

The feature scaling docstring defines standard and robust centring and scaling and links to the scikit-learn classes. It gives no primary literature reference or guidance on when feature-wise standardisation is appropriate.

- [Total-intensity strategy documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L135-L165)
- [Equal-loading assumption and total-mean formula](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb#L415-L433)
- [IRS primary reference](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L257-L298)
- [IRS assumptions in the TMT tutorial](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb#L602-L608)
- [Feature scaling definitions and examples](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L822-L894)

## 2. NRM-UNB-LABELS: Use of group labels

With `group_column=None`, `normalize` computes one target from all sample totals. With `group_column` set, it reads the named `adata.obs` column and computes a separate target per group. The tutorial uses technical plex labels and explains that this corrects within-plex differences while leaving between-plex variability. The API accepts a biological condition column through the same option. The documentation leaves unspecified how fitting a target separately for each condition affects tests between those conditions.

`irs` uses metadata to identify technical runs and reference channels. Its virtual reference uses all samples in each run, and the tutorial motivates this with the same set of conditions in every plex. `scale_and_center` fits to the selected matrix without reading observation labels.

- [Group-wise normalisation API and batch example](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L143-L156)
- [Group-wise normalisation implementation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L210-L233)
- [Remaining between-plex variability](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb#L1070-L1074)
- [IRS run and reference metadata](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L315-L352)
- [Virtual reference design](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb#L602-L608)
- [Feature scaling fit](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L895-L915)

## 3. NRM-PRV-RAW: Preservation of unnormalised intensities

The total-intensity, IRS and feature-scaling entry points all write back to `.X` or the selected named layer. With `inplace=False`, the original object is preserved and the selected matrix is replaced on the returned copy. An optional `normalize` metadata column records scaling factors. The documented way to retain both matrices in one object is to copy the input to a separate layer before transforming it, as the TMT tutorial demonstrates.

- [Total-intensity copy and assignment](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L210-L244)
- [IRS copy](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L311-L313)
- [IRS assignment](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L350-L359)
- [Feature scaling layer example](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L872-L877)
- [Feature scaling copy and assignment](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L895-L917)
- [TMT tutorial raw and normalised layers](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb#L443-L446)
- [TMT tutorial separate IRS layer](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb#L618-L622)

## 4. NRM-STD-TEST: Correctness tests

The total-intensity tests compare output matrices and factors against fixed expected values across both strategies, including tied totals, unequal totals, missing intensities and grouped inputs. IRS tests compare outputs with known factors for explicit reference channels and virtual per-run references. Feature scaling tests assert expected standard and robust outputs for combined centring and scaling, as well as each operation alone. These correctness fixtures are deterministic, so the fixed-seed requirement is inapplicable.

- [Total-intensity fixtures](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_norm.py#L14-L53)
- [Total-intensity and grouped assertions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_norm.py#L90-L146)
- [IRS known reference factors and assertions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_norm.py#L195-L337)
- [Feature scaling expected values and assertions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_data.py#L749-L896)

# Defects noticed

- The grouped branch of `pp.normalize` uses `np.empty_like(data)` for the result and assigns fractional scaled values to it. With an integer input matrix this can truncate results, contradicting the documented mean or median target. [Documented targets](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L139-L154), [Grouped result assignment](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L218-L233), [Input matrix conversion](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/_utils.py#L29-L32).

# Not run

- Runtime behaviour, tests, tutorial notebooks and documentation build were not checked because the skill requires source-only review.
- The Codex harness version and accountable reviewer identity were not provided in the available metadata.
