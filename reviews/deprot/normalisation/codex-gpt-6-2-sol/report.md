---
title: "deprot — Normalisation: AI-assisted part review"
author: "Codex (AI-assisted, codex-cli 0.174.0 / GPT-6)"
date: 2026-12-08
qpda:
  schema: 1
  kind: review
  tool: deprot
  part: normalisation
  components:
    - name: DEprot
      repository: https://github.com/sebastian-gregoricchio/DEprot
      version: aadef39325590ac0bb627adf658de331054ec857
      commit: aadef39325590ac0bb627adf658de331054ec857
  harness: codex-cli 0.174.0
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: NRM-STD-DOC
      verdict: "✗"
      reason: "The documentation cites MBQN and prolfqua, but leaves applicability assumptions implicit. See 1."
    - criterion: NRM-UNB-LABELS
      verdict: "✓"
      reason: "MBQN and bait scaling do not use group labels, and the prolfqua workflow documents the effect of contrast-specific scaling. See 2."
    - criterion: NRM-PRV-RAW
      verdict: "✓"
      reason: "Available source intensities are retained alongside transformed intensities. See 3."
    - criterion: NRM-STD-TEST
      verdict: "✗"
      reason: "Tests check object structure and options without comparing transformed intensities with known results. See 4."
  features:
    - label: "choice among several normalisation methods"
      status: "found"
      implementation: "normalize.counts(); run.diff.analyses.prolfqua(robust.scaling = TRUE); rescale.bait()"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/normalize.counts.R#L29-L73"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L278-L304"
    - label: "median or mean centring"
      status: "found"
      implementation: "run.diff.analyses.prolfqua(robust.scaling = TRUE), median centring as part of MAD scaling"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.prolfqua.R#L369-L408"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/run.diff.analyses.prolfqua.Rd#L71-L79"
    - label: "quantile normalisation"
      status: "found"
      implementation: "normalize.counts()"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/normalize.counts.R#L59-L73"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L278-L304"
    - label: "variance-stabilising normalisation"
      status: "not found"
    - label: "robust scaling (e.g. z-score with robust estimators)"
      status: "found"
      implementation: "run.diff.analyses.prolfqua(robust.scaling = TRUE)"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.prolfqua.R#L369-L408"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/run.diff.analyses.prolfqua.Rd#L71-L91"
  new_features:
    - label: "reference-protein scaling"
      implementation: "rescale.bait()"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/rescale.bait.R#L51-L90"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/rescale.bait.Rd#L9-L19"
  defects:
    - summary: "The NRI/RI threshold test title says it checks that the result changes, but its assertions only check the stored threshold."
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-normalizations.R#L41-L47"
    - summary: "The bait rescaling metadata uses the key rescaled.linear for both the log-scale and linear-scale reference values."
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/rescale.bait.R#L72-L82"
  not_run:
    - "Runtime behavior and test outcomes were not checked. The skill requires source inspection only."
    - "The internal algorithms of MBQN and prolfqua were outside the supplied component. The review traced DEprot's calls to those dependencies."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: deprot
> Part: normalisation
> Components, each to be cloned at the given version:
> - DEprot: https://github.com/sebastian-gregoricchio/DEprot at aadef39325590ac0bb627adf658de331054ec857
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin.

# Method

- Components cloned: DEprot at `aadef39325590ac0bb627adf658de331054ec857`.
- Commands run, verbatim, with their exit status

  - `cat .agents/skills/qpda-review/SKILL.md; ls -a` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -A 75 '^  - id: normalisation' .agents/skills/qpda-review/references/partlist.yaml` (exit 0)
  - `git init -q src/DEprot` (exit 0)
  - `git -C src/DEprot fetch -q --depth 1 https://github.com/sebastian-gregoricchio/DEprot aadef39325590ac0bb627adf658de331054ec857` (exit 0)
  - `rg -n 'G1\.0|G1\.3|G5\.4|G5\.5' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `head -30 harness.log` (exit 0)
  - `git -C src/DEprot checkout -q --detach FETCH_HEAD` (exit 0)
  - `git -C src/DEprot rev-parse HEAD` (exit 0)
  - `rg --files src/DEprot` (exit 0)
  - `rg -in 'normali[sz]|median cent|quantile|variance.stabili' src/DEprot -g '*.R' -g '*.Rmd' -g '*.md' -g '*.Rd'` (exit 0)
  - `sed -n '60,66p;110,115p;484,505p' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `codex --version` (exit 0)
  - `nl -ba src/DEprot/R/normalize.counts.R` (exit 0)
  - `nl -ba src/DEprot/man/normalize.counts.Rd` (exit 0)
  - `nl -ba src/DEprot/tests/testthat/test-normalize.counts.R` (exit 1)
  - `nl -ba src/DEprot/R/rescale.bait.R` (exit 0)
  - `rg -n 'normalize\.counts|robust\.scaling|median\.normalization|rescale\.bait|variance.stabili|normalizeBetweenArrays' src/DEprot/R src/DEprot/tests src/DEprot/vignettes src/DEprot/README.md src/DEprot/NAMESPACE` (exit 0)
  - `rg -n '^|$' src/DEprot/tests/testthat/test-normalizations.R -m 77` (exit 0)
  - `rg -n '^' src/DEprot/vignettes/articles/DEprot.overview.vignette.Rmd -m 310` (exit 0)
  - `rg -n 'sample|robust|scal|normaliz|proteome' src/DEprot/man/run.diff.analyses.prolfqua.Rd` (exit 0)
  - `rg -n 'contrast.samples|sample.config|scal|intensity|return\(' src/DEprot/R/run.diff.analyses.prolfqua.R` (exit 0)
  - `rg -in 'mbqn|quantile|normalisation|rescale.bait|median.center' src/DEprot/README.md src/DEprot/vignettes/DEprot.Rmd src/DEprot/tests/testthat/test-run.diff.analyses.R src/DEprot/man/rescale.bait.Rd` (exit 0)
  - `rg -n '^' src/DEprot/R/run.diff.analyses.prolfqua.R -m 415` (exit 0)
  - `rg -n '^' src/DEprot/man/rescale.bait.Rd` (exit 0)
  - `rg -n 'rescale.bait|robust.scaling|mbqnNRI|median_normalization' src/DEprot/tests src/DEprot/R/import* src/DEprot/NEWS.md` (exit 0)
  - `rg -n 'norm.counts|raw.counts|prolfqua.out' src/DEprot/R/run.diff.analyses.prolfqua.R` (exit 0)
  - `rg -n 'source|version|model' .agents/skills/qpda-review/SKILL.md` (exit 0)
  - `rg -n '^' src/DEprot/R/run.diff.analyses.prolfqua.R -m 725` (exit 0)
  - `rg -in 'quantile.norm|median.norm|total.ion|sum.scal|loess.norm|variance.stabili|unbalanced|normalize\.quantiles|normalize.*bait' src/DEprot/R src/DEprot/man src/DEprot/vignettes` (exit 0)
  - `rg -n 'prolfqua|rescale.bait' src/DEprot/tests/testthat/test-run.diff.analyses.R src/DEprot/tests/testthat/test-data.manipulation.R` (exit 0)
  - `git -C src/DEprot status --short` (exit 0)

- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

DEprot applies tail-robust quantile normalisation to raw intensities and offers reference-protein scaling and pre-fit median/MAD scaling in specific workflows. It retains available source intensities and documents how contrast-specific scaling affects fold changes. Method assumptions and numerical correctness tests are incomplete.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| NRM-STD-DOC | ✗ | The documentation cites MBQN and prolfqua, but leaves applicability assumptions implicit. See 1. |
| NRM-UNB-LABELS | ✓ | MBQN and bait scaling do not use group labels, and the prolfqua workflow documents the effect of contrast-specific scaling. See 2. |
| NRM-PRV-RAW | ✓ | Available source intensities are retained alongside transformed intensities. See 3. |
| NRM-STD-TEST | ✗ | Tests check object structure and options without comparing transformed intensities with known results. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| choice among several normalisation methods | found | [normalize.counts()](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/normalize.counts.R#L29-L73), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L278-L304), [run.diff.analyses.prolfqua(robust.scaling = TRUE)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.prolfqua.R#L369-L408), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/run.diff.analyses.prolfqua.Rd#L71-L91), [rescale.bait()](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/rescale.bait.R#L51-L90), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/rescale.bait.Rd#L9-L19) |
| median or mean centring | found | [run.diff.analyses.prolfqua(robust.scaling = TRUE), median centring as part of MAD scaling](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.prolfqua.R#L369-L408), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/run.diff.analyses.prolfqua.Rd#L71-L79) |
| quantile normalisation | found | [normalize.counts()](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/normalize.counts.R#L59-L73), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L278-L304) |
| variance-stabilising normalisation | not found |  |
| robust scaling (e.g. z-score with robust estimators) | found | [run.diff.analyses.prolfqua(robust.scaling = TRUE)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.prolfqua.R#L369-L408), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/run.diff.analyses.prolfqua.Rd#L71-L91) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| reference-protein scaling | [rescale.bait()](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/rescale.bait.R#L51-L90) |

# Details

## 1. NRM-STD-DOC: References and assumptions

The vignette cites Brombacher et al. for MBQN and explains how balancing rank-invariant and nearly rank-invariant features reduces overcorrection. The help gives the threshold default without explaining when aligning the sample distributions is appropriate or how to choose the threshold. The prolfqua help cites the package paper, defines the per-sample transformation, and explains its implications for imputed data. The bait help describes the RIME use case and reference-protein mean, with no primary reference or explicit assumption about the suitability of the chosen bait as a reference.

- [MBQN overview](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L278-L304)
- [MBQN parameters](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/normalize.counts.Rd#L14-L27)
- [prolfqua citation and scaling details](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/run.diff.analyses.prolfqua.Rd#L59-L91)
- [Bait help](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/rescale.bait.Rd#L9-L19)

## 2. NRM-UNB-LABELS: Use of group labels

The MBQN entry point passes the raw matrix and balancing settings to the dependency. Bait scaling uses the chosen bait row and its mean over samples. The prolfqua workflow selects the samples in each contrast before scaling and fitting. Its help describes centring by each sample's median and scaling by its MAD relative to the average MAD within the contrast. It explains the effect on fitted fold changes and how to disable scaling.

- [MBQN signature](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/normalize.counts.R#L29-L33)
- [MBQN input](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/normalize.counts.R#L59-L63)
- [Bait calculation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/rescale.bait.R#L35-L65)
- [Contrast sample selection](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.prolfqua.R#L280-L310)
- [Transformation and model fit](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.prolfqua.R#L369-L408)
- [Documented effect on fold changes](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/run.diff.analyses.prolfqua.Rd#L71-L91)

## 3. NRM-PRV-RAW: Retention of source intensities

MBQN reads raw.counts and assigns norm.counts in the returned object. A test asserts that the raw matrix is unchanged. Bait rescaling saves the original imputed matrix in imputation.method$bait.rescaling$source.matrix alongside the rescaled imputed counts. The prolfqua workflow saves the model input for each contrast and carries the original count slots into the result.

- [Raw and normalised slots](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/normalize.counts.R#L59-L73)
- [Updated object returned](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/normalize.counts.R#L147-L151)
- [Raw retention assertion](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-normalizations.R#L7-L17)
- [Bait source and transformed data](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/rescale.bait.R#L72-L90)
- [prolfqua output construction](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.prolfqua.R#L669-L711)

## 4. NRM-STD-TEST: Correctness tests

The MBQN tests check dimensions, identifiers, source retention, recorded settings, plotting and overwrite behavior. They assert that mean-balanced and unbalanced outputs differ, without checking either against a known matrix. The bait test checks that the call completes, and the prolfqua scaling option appears in a methods-text test. G5.4 is unmet. The reviewed entry points expose no stochastic normalisation step requiring a fixed seed under G5.5.

- [MBQN tests](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-normalizations.R#L7-L77)
- [Bait smoke test](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-data.manipulation.R#L100-L101)
- [Scaling option reporting](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-generate.mm.engines.R#L53-L69)
- [prolfqua transformation call](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.prolfqua.R#L374-L408)

# Defects noticed

- The NRI/RI threshold test title says it checks that the result changes, but its assertions only check the stored threshold. [Evidence](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-normalizations.R#L41-L47)
- The bait rescaling metadata uses the key rescaled.linear for both the log-scale and linear-scale reference values. [Evidence](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/rescale.bait.R#L72-L82)

# Not run

- Runtime behavior and test outcomes were not checked. The skill requires source inspection only.
- The internal algorithms of MBQN and prolfqua were outside the supplied component. The review traced DEprot's calls to those dependencies.
