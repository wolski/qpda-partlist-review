---
title: "alphapepttools — Differential expression: AI-assisted part review"
author: "Accountable person unspecified (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: alphapepttools
  part: differential_expression
  components:
    - name: alphapepttools
      repository: https://github.com/MannLabs/alphapepttools
      version: v0.5.1
      commit: a72c02b051954b2bc63b8b3abf89d58c2fad7445
  harness: "Codex (version unavailable)"
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: DEA-STD-SPEC
      verdict: "✗"
      reason: "The APIs describe group and covariate inputs, but assumptions are incompletely documented and results omit the fitted specification. See 1."
    - criterion: DEA-STD-OUTPUT
      verdict: "✗"
      reason: "Results report fold changes and group sample totals, but omit coefficient uncertainty and feature-specific observation counts. See 2."
    - criterion: DEA-UNB-MULTIPLE
      verdict: "✗"
      reason: "The native tests apply Benjamini–Hochberg per comparison, but the AlphaQuant wrapper does not specify its correction procedure or testing family. See 3."
    - criterion: DEA-PRV-INPUT
      verdict: "✗"
      reason: "Each row identifies its method and contrast, but omits a durable link to the fitted specification and exact input values. See 4."
    - criterion: DEA-STD-TEST
      verdict: "✗"
      reason: "The moderated model has coefficient recovery tests, but the suite does not cover the applicable recovery and exact-predictor cases across the offered methods. See 5."
    - criterion: DEA-UNC-REPORT
      verdict: "✗"
      reason: "Results expose p-values and, for empirical Bayes, a moderated t-statistic, but do not expose calibrated standard errors, degrees of freedom or intervals. See 6."
  features:
    - label: differential-expression testing
      status: "found"
      implementation: "tl.diff_exp_ttest, tl.diff_exp_ebayes, tl.diff_exp_alphaquant"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L207-L276"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L35-L44"
    - label: moderated t-test (limma or equivalent)
      status: "found"
      implementation: "tl.diff_exp_ebayes"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L437-L462"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L647-L659"
    - label: linear or mixed-effects models
      status: "found"
      implementation: "tl.diff_exp_ebayes (linear model with optional categorical covariate)"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L168-L230"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L661-L693"
    - label: peptide-level models
      status: "found"
      implementation: "tl.diff_exp_ttest, tl.diff_exp_ebayes, tl.diff_exp_alphaquant"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L212-L251"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_02_peptidomics_pelsa.ipynb#L523-L578"
    - label: Bayesian models
      status: "not found"
  new_features:
    - label: "unmoderated two-sample t-test"
      implementation: "tl.diff_exp_ttest"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L238-L254"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L138-L165"
    - label: "tree-based differential quantification"
      implementation: "tl.diff_exp_alphaquant"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L279-L326"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_02_peptidomics_pelsa.ipynb#L585-L615"
  defects:
    - summary: "The t-test return docstring lists ratios and t-statistics, but standardization drops those columns."
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L115-L135"
  not_run:
    - "Runtime behavior, example results and test outcomes were not checked because the review is source-only."
    - "Internal algorithms of AlphaQuant and inmoose were not checked because those dependencies are outside the requested component. The review traces the calls and returned fields in alphapepttools."
    - "The Codex harness version, exact model deployment identifier and accountable person were not available in the review context."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: alphapepttools
> Part: differential_expression
> Components, each to be cloned at the given version:
> - alphapepttools: https://github.com/MannLabs/alphapepttools at v0.5.1
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin.

# Method

- Components cloned: alphapepttools at `a72c02b051954b2bc63b8b3abf89d58c2fad7445`.
- Commands run, verbatim, with their exit status
  - `cat .agents/skills/qpda-review/SKILL.md` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -n 'differential_expression|^##' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `git clone --depth 1 --branch v0.5.1 https://github.com/MannLabs/alphapepttools src/alphapepttools` (exit 0)
  - `git -C src/alphapepttools rev-parse HEAD` (exit 0)
  - `sed -n '163,189p' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `rg --files src/alphapepttools` (exit 0)
  - `rg -n 'RE1\.0|RE1\.4|RE4\.[2345]|RE7\.[01]|G5\.6' .agents/skills/qpda-review/references/standards` (exit 0)
  - `nl -ba src/alphapepttools/src/alphapepttools/tl/diff_exp/__init__.py` (exit 0)
  - `nl -ba src/alphapepttools/src/alphapepttools/tl/diff_exp/ttest.py` (exit 0)
  - `nl -ba src/alphapepttools/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py` (exit 0)
  - `rg -n 'def |assert |imput|alphaquant|diff_exp' src/alphapepttools/tests/tl/test_diff_exp.py src/alphapepttools/tests/integration/test_alphaquant_pipeline.py src/alphapepttools/docs/api.md src/alphapepttools/README.md` (exit 0)
  - `sed -n '77,113p;183,199p;295,312p' .agents/skills/qpda-review/references/standards/regression.md` (exit 0)
  - `sed -n '503,515p' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `rg -n 'def |imput|[Bb]enjamini|[Bb]ayes|FDR' src/alphapepttools/src/alphapepttools/tl/diff_exp/ebayes.py` (exit 0)
  - `nl -ba src/alphapepttools/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py | sed -n '152,365p'` (exit 0)
  - `nl -ba src/alphapepttools/src/alphapepttools/tl/defaults.py` (exit 0)
  - `rg -ni -m 5 'diff_exp_(ttest|alphaquant|ebayes)|imput.*(test|statistic)' src/alphapepttools/docs src/alphapepttools/README.md -g '!*.ipynb'` (exit 0)
  - `nl -ba src/alphapepttools/src/alphapepttools/tl/diff_exp/ebayes.py | sed -n '63,231p;405,462p;576,696p;760,855p'` (exit 0)
  - `nl -ba src/alphapepttools/tests/tl/test_diff_exp.py | sed -n '165,255p;931,966p;1290,1352p'` (exit 0)
  - `nl -ba src/alphapepttools/tests/integration/test_alphaquant_pipeline.py | sed -n '60,110p'` (exit 0)
  - `rg -n 'def nan_safe_bh|multipletests' src/alphapepttools/src/alphapepttools/tl/stats.py` (exit 0)
  - `rg -n -o -i -m 10 'alphaquant.{0,130}|imput.{0,110}|benjamini.{0,90}' src/alphapepttools/docs/notebooks/tutorials/tutorial_04_volcanoplot.ipynb` (exit 1)
  - `nl -ba src/alphapepttools/src/alphapepttools/tl/stats.py | head -85` (exit 0)
  - `nl -ba src/alphapepttools/docs/api.md | sed -n '31,48p'` (exit 0)
  - `nl -ba src/alphapepttools/src/alphapepttools/tl/__init__.py` (exit 0)
  - `rg -n -o -i -m 8 'diff_exp_(ttest|ebayes|alphaquant)|imput.{0,75}|benjamini.{0,75}' src/alphapepttools/docs/notebooks -g '*.ipynb'` (exit 0)
  - `nl -ba src/alphapepttools/tests/tl/test_diff_exp.py | sed -n '461,502p;707,742p'` (exit 0)
  - `ls -a` (exit 0)
  - `nl -ba src/alphapepttools/docs/notebooks/studies/study_02_peptidomics_pelsa.ipynb | sed -n '494,617p'` (exit 0)
  - `nl -ba src/alphapepttools/docs/notebooks/studies/study_01_biomarker_csf.ipynb | sed -n '1968,2006p'` (exit 0)
  - `head -12 harness.log` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

alphapepttools exposes feature-wise two-sample t-tests, linear contrasts with empirical Bayes moderation, and tree-based differential quantification through its AlphaQuant wrapper. The native tests implement Benjamini–Hochberg correction, and the moderated model has coefficient recovery tests. None of the six criteria is fully met, with gaps in the returned model specification, observation counts, uncertainty and input provenance, as well as in documentation and test coverage.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| DEA-STD-SPEC | ✗ | The APIs describe group and covariate inputs, but assumptions are incompletely documented and results omit the fitted specification. See 1. |
| DEA-STD-OUTPUT | ✗ | Results report fold changes and group sample totals, but omit coefficient uncertainty and feature-specific observation counts. See 2. |
| DEA-UNB-MULTIPLE | ✗ | The native tests apply Benjamini–Hochberg per comparison, but the AlphaQuant wrapper does not specify its correction procedure or testing family. See 3. |
| DEA-PRV-INPUT | ✗ | Each row identifies its method and contrast, but omits a durable link to the fitted specification and exact input values. See 4. |
| DEA-STD-TEST | ✗ | The moderated model has coefficient recovery tests, but the suite does not cover the applicable recovery and exact-predictor cases across the offered methods. See 5. |
| DEA-UNC-REPORT | ✗ | Results expose p-values and, for empirical Bayes, a moderated t-statistic, but do not expose calibrated standard errors, degrees of freedom or intervals. See 6. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| differential-expression testing | found | [tl.diff_exp_ttest](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L207-L276), [tl.diff_exp_ebayes](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L768-L804), [tl.diff_exp_alphaquant](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L279-L326), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L35-L44) |
| moderated t-test (limma or equivalent) | found | [tl.diff_exp_ebayes](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L437-L462), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L647-L659) |
| linear or mixed-effects models | found | [tl.diff_exp_ebayes (linear model with optional categorical covariate)](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L168-L230), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L661-L693) |
| peptide-level models | found | [tl.diff_exp_ttest](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L212-L251), [tl.diff_exp_ebayes](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L768-L804), [tl.diff_exp_alphaquant](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L279-L326), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_02_peptidomics_pelsa.ipynb#L523-L578) |
| Bayesian models | not found |  |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| unmoderated two-sample t-test | [tl.diff_exp_ttest](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L238-L254) |
| tree-based differential quantification | [tl.diff_exp_alphaquant](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L279-L326) |

# Details

## 1. DEA-STD-SPEC: Model specification and assumptions

The empirical Bayes interface specifies condition levels, a shared reference, an optional categorical covariate and an input layer. Its design helper documents indicator coding. The regression interface uses fixed arguments and provides neither a formula interface nor a documented rationale for its omission (RE1.0). The t-test documentation explains the equal-variance option, but the empirical Bayes interface does not explain its residual or variance-prior assumptions and the consequences of violations (RE1.4).

The empirical Bayes fit constructs design and contrast matrices internally and returns a table without those matrices, the covariate specification or an equivalent formula (RE4.4). The AlphaQuant wrapper documents inputs and filters and delegates the model fit.

- [Empirical Bayes public specification](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L638-L693)
- [Design matrix encoding](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L63-L116)
- [Contrast and fit assembly](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L768-L804)
- [Returned regression columns](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L614-L635)
- [t-test variance option](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L138-L165)
- [AlphaQuant wrapper interface](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L152-L188)
- [Public differential expression API](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L35-L44)

## 2. DEA-STD-OUTPUT: Effect estimates and observation counts

All three entry points use a shared schema that includes a fold-change estimate (RE4.2) and group-level sample maxima. Those maxima repeat per contrast and cannot identify how many observed measurements contributed to a feature's fit (RE4.5). The schema provides neither standard errors nor confidence intervals (RE4.3). The empirical Bayes result adds a moderated t-statistic, and AlphaQuant adds modality-specific fields including a peptide count for proteoforms. A peptide count is distinct from the sample observation count.

- [Shared result columns](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/defaults.py#L11-L22)
- [t-test standardization](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L115-L135)
- [Empirical Bayes result columns](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L614-L635)
- [Empirical Bayes group totals](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L834-L851)
- [AlphaQuant standardization](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L72-L119)

## 3. DEA-UNB-MULTIPLE: Multiple testing and imputation

The t-test uses group labels to select samples and applies Benjamini–Hochberg to the resulting valid feature p-values. The empirical Bayes path uses condition labels in its design matrix, omits missing responses per feature, and applies Benjamini–Hochberg within each contrast after the replicate gate. Neither implementation imputes during testing. The peptidomics study discusses false positives and missed hits from upstream choices, but the result interfaces accept matrix values without identifying which were imputed or quantifying their effects on the test statistics.

The AlphaQuant wrapper constructs a condition-labelled sample map before calling the external pipeline and forwards its FDR fields. Its public interface does not describe the adjustment algorithm, the family of tests it covers or how any imputed inputs affect the statistics. The delegated implementation is outside the reviewed component.

- [t-test sample selection](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L207-L224)
- [t-test inference and correction](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L238-L254)
- [Benjamini–Hochberg helper](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/stats.py#L11-L58)
- [Observed response selection](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L158-L180)
- [Moderated test gating](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L811-L849)
- [Per-contrast correction](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L576-L635)
- [Study discussion of imputation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_02_peptidomics_pelsa.ipynb#L503-L507)
- [AlphaQuant sample map and pipeline](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L267-L318)
- [AlphaQuant FDR fields](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L72-L119)

## 4. DEA-PRV-INPUT: Result provenance

The tables carry method and contrast labels plus a feature identifier. Empirical Bayes retains the feature index but does not attach the fitted design, input layer, sample identifiers or feature values. The t-test likewise reports a comparison key and feature identifier without recording the layer or selected samples.

The AlphaQuant wrapper passes the quantification report and sample map via temporary files, then returns a standardized table with per-row modality and feature ID. The returned table contains no reference to those inputs that would let a reader reconstruct the run from the result alone.

- [t-test method and contrast fields](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L115-L135)
- [t-test input selection](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L207-L224)
- [Empirical Bayes output assembly](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L614-L635)
- [AlphaQuant temporary input files](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L267-L299)
- [AlphaQuant feature identifiers and output schema](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L122-L149)

## 5. DEA-STD-TEST: Exact relationships and parameter recovery

The linear fit test checks known group means, residual variance, degrees of freedom and covariance against hand-calculated values. The public empirical Bayes test recovers a simulated condition effect with a confounded batch within specified tolerances (G5.6). That simulation uses one fixed seed. Frozen-output and direct inmoose reference tests add regression coverage, but the identified tests do not establish coverage of exact dependence between predictors (RE7.0) or the noiseless predictor–response case (RE7.1).

The t-test compares sample mean differences and SciPy results on fixed data. The AlphaQuant integration test checks shape, modalities, identifiers and labels, without asserting parameter recovery for the delegated method.

- [Linear fit checks against known quantities](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L931-L962)
- [Generated batch-confounded data and recovery assertions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L1293-L1351)
- [Empirical Bayes numerical reference comparison](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L707-L742)
- [t-test reference calculations and assertions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L183-L253)
- [AlphaQuant integration assertions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/integration/test_alphaquant_pipeline.py#L77-L100)

## 6. DEA-UNC-REPORT: Reported uncertainty

The empirical Bayes fit computes residual degrees of freedom and unscaled covariance, and the moderation step supplies degrees of freedom and unscaled standard deviations to inmoose. It extracts p-values and moderated t-statistics for reporting. The complete-data reference test checks numerical agreement with a direct inmoose chain. It does not assess interval coverage or establish calibration of reported coefficient uncertainty.

The shared result columns for the t-test and AlphaQuant also omit standard errors, degrees of freedom and confidence intervals.

- [Internal residual uncertainty](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L193-L230)
- [Moderation inputs and extracted outputs](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L405-L462)
- [Empirical Bayes returned columns](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L607-L635)
- [Empirical Bayes reference assertions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L707-L742)
- [Shared result columns](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/defaults.py#L11-L22)

# Defects noticed

- The t-test return docstring lists ratios and t-statistics, but standardization drops those columns. [Documented return values](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L167-L171), [Intermediate t-test columns](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L256-L276), [Returned columns](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L115-L135), [Expected table in tests](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L226-L253).

# Not run

- Runtime behavior, example results and test outcomes were not checked because the review is source-only.
- Internal algorithms of AlphaQuant and inmoose were not checked because those dependencies are outside the requested component. The review traces the calls and returned fields in alphapepttools.
- The Codex harness version, exact model deployment identifier and accountable person were not available in the review context.
