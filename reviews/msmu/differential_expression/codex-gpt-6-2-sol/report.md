---
title: "msmu — Differential expression: AI-assisted part review"
author: "Codex (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: msmu
  part: differential_expression
  components:
    - name: msmu
      repository: https://github.com/bertis-informatics/msmu
      version: v0.4.5
      commit: fafd424cfe6f96e45f34524878d6983b5c4d4d82
  harness: "Codex (version unavailable)"
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: "DEA-STD-SPEC"
      verdict: "✗"
      reason: "The API documents model terms and input scale, but does not return the fitted design or fully document inferential assumptions. See 1."
    - criterion: "DEA-STD-OUTPUT"
      verdict: "✗"
      reason: "The results include contrast coefficients and group coverage percentages, but omit standard errors, confidence intervals and per-feature observation counts. See 2."
    - criterion: "DEA-UNB-MULTIPLE"
      verdict: "✗"
      reason: "Both engines document and apply multiplicity correction, but upstream imputation effects are undocumented for a user-supplied layer. See 3."
    - criterion: "DEA-PRV-INPUT"
      verdict: "✓"
      reason: "The default MuData history links the result hash to the method, contrast arguments and hashed input. See 4."
    - criterion: "DEA-STD-TEST"
      verdict: "✗"
      reason: "Tests assert reference parity and contrast weights, but do not establish parameter recovery from a known generating model. See 5."
    - criterion: "DEA-UNC-REPORT"
      verdict: "✗"
      reason: "The result documents test statistics and p-values, but exposes no effect-size standard errors, degrees of freedom or confidence intervals. See 6."
  features:
    - label: "differential-expression testing"
      status: "found"
      implementation: "mm.tl.run_de()"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L409-L445"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L1-L23"
    - label: "moderated t-test (limma or equivalent)"
      status: "found"
      implementation: "mm.tl.run_de(stat_method=\"limma\")"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L213-L250"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L32-L41"
    - label: "linear or mixed-effects models"
      status: "found"
      implementation: "mm.tl.run_de(stat_method=\"limma\", interaction=..., covariates=...)"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L213-L250"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L74-L78"
    - label: "peptide-level models"
      status: "found"
      implementation: "mm.tl.run_de() with the peptide modality and limma"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L91-L125"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L1-L11"
    - label: "Bayesian models"
      status: "not found"
  new_features:
    - label: "label-permutation Welch t-test"
      implementation: "mm.tl.run_de(stat_method=\"welch\")"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L219-L243"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L39-L43"
    - label: "label-permutation Student t-test"
      implementation: "mm.tl.run_de(stat_method=\"student\")"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L219-L243"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L40-L43"
    - label: "label-permutation Wilcoxon rank-sum test"
      implementation: "mm.tl.run_de(stat_method=\"wilcoxon\")"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L219-L243"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L41-L43"
  defects:
    - summary: "The documentation says untestable features remain in the result, but limma raises if no feature passes the coverage filter."
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L301-L311"
  not_run:
    - "Tool installation, builds, examples and tests were not run under the read-only review method. Runtime behavior, numerical calibration and provenance replay were not independently verified."
    - "The harness version and exact model identifier were unavailable from the supplied review context."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: msmu
> Part: differential_expression
> Components, each to be cloned at the given version:
> - msmu: https://github.com/bertis-informatics/msmu at v0.4.5
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin.

# Method

- Components cloned: msmu at `fafd424cfe6f96e45f34524878d6983b5c4d4d82`.
- Commands run, verbatim, with their exit status:
  - `/bin/zsh -lc 'cat .agents/skills/qpda-review/SKILL.md && ls -a'` (exit 0)
  - `/bin/zsh -lc 'cat .agents/skills/qpda-review/references/report-template.md'` (exit 0)
  - `/bin/zsh -lc "rg -n 'differential_expression|"'^##'"' .agents/skills/qpda-review/references/partlist.md"` (exit 0)
  - `/bin/zsh -lc 'git clone --depth 1 --branch v0.4.5 https://github.com/bertis-informatics/msmu src/msmu'` (exit 0)
  - `/bin/zsh -lc 'cat harness.log'` (exit 0)
  - `/bin/zsh -lc "sed -n '163,189p' .agents/skills/qpda-review/references/partlist.md"` (exit 0)
  - `/bin/zsh -lc 'rg --files src/msmu'` (exit 0)
  - `/bin/zsh -lc 'git -C src/msmu rev-parse HEAD'` (exit 0)
  - `/bin/zsh -lc 'nl -ba src/msmu/docs/how-it-works/dea.md'` (exit 0)
  - `/bin/zsh -lc "rg -in -g '*.py' -g '*.md' 'mixed.effect|peptide.level model|bayesian|differential expression' src/msmu/msmu src/msmu/docs src/msmu/README.md"` (exit 0)
  - `/bin/zsh -lc "rg -n '"'^def |''^class |@|return |imput|'"\\.uns|stderr|p_adj|design|contrast' src/msmu/msmu/_tools/_dea.py"` (exit 0)
  - `/bin/zsh -lc "rg -n '"'^def |''^class |assert '"' src/msmu/tests/test_tools_limma.py src/msmu/tests/test_statistics_statistics.py"` (exit 0)
  - `/bin/zsh -lc "rg -n 'RE1\\.[04]|RE4\\.[2345]|RE7\\.[01]|G5\\.6' .agents/skills/qpda-review/references/standards"` (exit 0)
  - `/bin/zsh -lc "sed -n '497,514p' .agents/skills/qpda-review/references/standards/general.md"` (exit 0)
  - `/bin/zsh -lc "sed -n '75,116p;182,200p;291,317p' .agents/skills/qpda-review/references/standards/regression.md"` (exit 0)
  - `/bin/zsh -lc "rg -n 'run_de|DeaResult|hash|return ' src/msmu/msmu/_provenance.py src/msmu/msmu/_tools/__init__.py src/msmu/msmu/__init__.py src/msmu/msmu/_core/_provenance.py"` (exit 0)
  - `/bin/zsh -lc "rg -n 'recovery|simulate|covariate|run_de|imputed' src/msmu/tests/test_tools_dea_p_adjust.py src/msmu/tests/test_tools_pca_umap_dea.py src/msmu/docs/tutorials/dea.ipynb src/msmu/docs/tutorials/2024_Fulcher/index.md"` (exit 0)
  - `/bin/zsh -lc "rg -n '"'^def |''^class |lmFit|eBayes|coefficients|df_residual|stdev|return '"' src/msmu/msmu/_statistics/_limma.py src/msmu/msmu/_statistics/_de_base.py src/msmu/msmu/_statistics/_permutation.py"` (exit 0)
  - `/bin/zsh -lc "sed -n '553,585p;639,670p' <(nl -ba src/msmu/msmu/_core/_provenance.py)"` (exit 0)
  - `/bin/zsh -lc "sed -n '64,127p;208,243p;319,460p' <(nl -ba src/msmu/msmu/_tools/_dea.py)"` (exit 0)
  - `/bin/zsh -lc "sed -n '110,188p;213,303p' <(nl -ba src/msmu/msmu/_statistics/_limma.py)"` (exit 0)
  - `/bin/zsh -lc "sed -n '1,122p;192,206p' <(nl -ba src/msmu/tests/test_tools_limma.py)"` (exit 0)
  - `/bin/zsh -lc "rg -n 'run_de|DeaResult' src/msmu/tests/test_provenance.py src/msmu/docs/how-it-works/provenance.md"` (exit 0)
  - `/bin/zsh -lc "sed -n '128,164p' <(nl -ba src/msmu/msmu/_statistics/_de_base.py)"` (exit 0)
  - `/bin/zsh -lc "rg -n 'run_de|float|hash' src/msmu/tests/test_provenance.py"` (exit 0)
  - `/bin/zsh -lc "rg -n 'def _attach_fold_change|result\\.ctrl|result\\.expr|result\\.features|result\\.pct|test_method|p_value=' src/msmu/msmu/_tools/_dea.py src/msmu/msmu/_statistics/_de_base.py"` (exit 0)
  - `/bin/zsh -lc "rg -n 'permute|permutation|q_value|adjust\\(|def run|random' src/msmu/msmu/_statistics/_permutation.py"` (exit 0)
  - `/bin/zsh -lc 'ls -a .agents'` (exit 0)
  - `/bin/zsh -lc "rg -n '"'^|$'"' src/msmu/tests/test_provenance.py -m 0"` (exit 1)
  - `/bin/zsh -lc "rg -n 'pep.*run_de|run_de|collinear|rank.deficien|parameter.recovery|known.effect|noiseless' src/msmu/tests -g '*.py'"` (exit 0)
  - `/bin/zsh -lc 'git -C src/msmu status --short'` (exit 0)
  - `/bin/zsh -lc "rg -n 'layer|run_de' src/msmu/tests/test_tools_sparse_layer.py"` (exit 0)
  - `/bin/zsh -lc "rg -n '"'^'"' src/msmu/msmu/_statistics/_de_base.py"` (exit 0)
  - `/bin/zsh -lc "rg -n 'rank|log_transformed|no features|No features' src/msmu/msmu/_tools/_dea.py"` (exit 0)
  - `/bin/zsh -lc "rg -n 'mdata|MuData|\\.layers|\\.X' src/msmu/msmu/_core/_hashing.py"` (exit 0)
  - `/bin/zsh -lc "rg -n 'arguments/mdata|output\\[|event\\[|def test_de' src/msmu/tests/test_provenance.py"` (exit 0)
  - `/bin/zsh -lc "rg -n '"'^.{0,}$'"' src/msmu/tests/test_provenance.py -m 0"` (exit 1)
  - `/bin/zsh -lc "rg '\"type\":\"item.started\".*\"type\":\"command_execution\"' harness.log"` (exit 0)
  - `/bin/zsh -lc "rg -n -A 12 'def test_dea_result_is_recorded' src/msmu/tests/test_provenance.py"` (exit 0)
  - `/bin/zsh -lc "rg -n -A 32 'pval_permutation = calc' src/msmu/msmu/_statistics/_permutation.py"` (exit 0)
  - `/bin/zsh -lc "rg -n -A 13 '"'^    def test'"\\(' src/msmu/msmu/_statistics/_statistics.py"` (exit 0)
  - `/bin/zsh -lc "rg -n -A 21 'def validate\\(self, inputs: DeaInputs\\).*:' src/msmu/msmu/_tools/_dea.py"` (exit 0)
  - `/bin/zsh -lc "rg -n -A 22 'elif isinstance\\(obj, \\(md.MuData' src/msmu/msmu/_core/_hashing.py"` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

`mm.tl.run_de()` compares protein or peptide abundances using a limma moderated t-test by default and offers three label-permutation tests. Both paths document multiple-testing correction, and the default provenance history links results to inputs and call arguments. The returned results omit the fitted design, per-feature observation counts and effect-size uncertainty.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| DEA-STD-SPEC | ✗ | The API documents model terms and input scale, but does not return the fitted design or fully document inferential assumptions. See 1. |
| DEA-STD-OUTPUT | ✗ | The results include contrast coefficients and group coverage percentages, but omit standard errors, confidence intervals and per-feature observation counts. See 2. |
| DEA-UNB-MULTIPLE | ✗ | Both engines document and apply multiplicity correction, but upstream imputation effects are undocumented for a user-supplied layer. See 3. |
| DEA-PRV-INPUT | ✓ | The default MuData history links the result hash to the method, contrast arguments and hashed input. See 4. |
| DEA-STD-TEST | ✗ | Tests assert reference parity and contrast weights, but do not establish parameter recovery from a known generating model. See 5. |
| DEA-UNC-REPORT | ✗ | The result documents test statistics and p-values, but exposes no effect-size standard errors, degrees of freedom or confidence intervals. See 6. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| differential-expression testing | found | [`mm.tl.run_de()`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L409-L445), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L1-L23) |
| moderated t-test (limma or equivalent) | found | [`mm.tl.run_de(stat_method="limma")`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L213-L250), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L32-L41) |
| linear or mixed-effects models | found | [`mm.tl.run_de(stat_method="limma", interaction=..., covariates=...)`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L213-L250), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L74-L78) |
| peptide-level models | found | [`mm.tl.run_de() with the peptide modality and limma`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L91-L125), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L1-L11) |
| Bayesian models | not found |  |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| label-permutation Welch t-test | [`mm.tl.run_de(stat_method="welch")`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L219-L243), [statistic dispatch](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_statistics.py#L75-L87), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L39-L43) |
| label-permutation Student t-test | [`mm.tl.run_de(stat_method="student")`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L219-L243), [statistic dispatch](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_statistics.py#L75-L87), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L40-L43) |
| label-permutation Wilcoxon rank-sum test | [`mm.tl.run_de(stat_method="wilcoxon")`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L219-L243), [statistic dispatch](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_statistics.py#L75-L87), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L41-L43) |

# Details

## 1. DEA-STD-SPEC: Model specification and assumptions

Limma takes named group, interaction and covariate arguments and documents its log2 input requirement. It builds a cell-means design and numeric contrast internally. The API supplies neither a formula interface nor a documented rationale for omitting one (RE1.0), and it does not explain model error assumptions or the implications of violating them (RE1.4). The returned object keeps the contrast label and method, while the design matrix and numeric weights stay internal (RE4.4).

- [Model arguments and input scale](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L364-L394)
- [Design and contrast construction](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L110-L187)
- [Public limma result assembly](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L319-L337)

## 2. DEA-STD-OUTPUT: Coefficients, uncertainty and observations

For limma, `log2fc` is the fitted contrast coefficient (RE4.2). The fit computes a moderated standard error internally and discards it when returning the coefficient, statistic and p-value. The documented result provides group detection percentages, with no direct per-feature count of observations used in the fit or interval accessor (RE4.3 and RE4.5).

- [Coefficient and internal standard error](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L235-L250)
- [Result columns](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_de_base.py#L128-L162)
- [Documented coverage percentages](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L110-L124)

## 3. DEA-UNB-MULTIPLE: Multiple testing and imputed inputs

The condition labels select the compared samples and enter the limma design or the permutation groups. Limma adjusts across eligible features and defaults to Benjamini–Hochberg. The permutation engine defaults to empirical FDR and can apply standard corrections to permutation p-values. `min_pct` depends on coverage in the compared groups or design cells.

The guide states that `run_de` does no imputation, and the Fulcher workflow uses the observed matrix for DE. The API also accepts an upstream-filled layer. The input code selects that layer as the abundance matrix and passes its values through without imputation flags. The DE guide does not explain how those values can affect eligibility and the statistic.

- [Sample and layer selection](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L91-L125)
- [Group or design-cell coverage](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L287-L300)
- [Missingness and adjustment documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L26-L72)
- [Limma correction](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L280-L300)
- [Permutation correction](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_permutation.py#L199-L219)
- [Observed matrix in the worked workflow](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/2024_Fulcher/index.md#L16-L18)

## 4. DEA-PRV-INPUT: Result-to-input provenance

The decorator binds and records the call arguments, including defaults, and records a hash for the input MuData. The input hash covers modalities, sample metadata, primary matrices and layers. The event records a hash of the returned `DeaResult` on the input MuData, and a test asserts this link for a Welch comparison. Traceability depends on retaining the input history and having successful hashing enabled. A detached `to_df()` export carries only the result columns.

- [Decorated DE entry point](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L340-L357)
- [Call arguments and input entities](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L553-L585)
- [Input hash coverage](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_hashing.py#L258-L276)
- [Output hash and history storage](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L646-L670)
- [DEA provenance assertion](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_provenance.py#L306-L315)
- [DataFrame columns](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_de_base.py#L149-L162)

## 5. DEA-STD-TEST: Model tests and parameter recovery

Fixed datasets exercise main-effect and interaction fits against stored R limma coefficient and p-value references with an absolute tolerance of 1e-4. Other tests assert the exact contrast weights. The covariate fit test checks feature count and the presence of a finite estimate. The reviewed tests do not demonstrate recovery of prespecified parameters under an exact or simulated response, or exercise rejection of exact dependencies between predictors (RE7.0, RE7.1 and G5.6).

- [Fixed fixtures and R reference values](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_tools_limma.py#L17-L43)
- [Reference parity and exact contrast weights](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_tools_limma.py#L74-L119)
- [Covariate fit assertions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_tools_limma.py#L192-L198)

## 6. DEA-UNC-REPORT: Reported uncertainty

Limma computes a moderated standard error and total degrees of freedom for its two-sided t p-value. The API returns the moderated t, effect size, and raw and adjusted significance. The permutation methods compare statistics with a shuffled-label null and report significance. There is no returned effect-size uncertainty measure whose calibration can be assessed.

- [Moderated t and total degrees of freedom](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L235-L250)
- [Permutation significance calculations](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_permutation.py#L199-L219)
- [Documented result fields](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L110-L124)

# Defects noticed

- The documentation says untestable features remain in the result, but limma raises if no feature passes the coverage filter. [Documented behavior](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L26-L30), [limma validation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L301-L311).

# Not run

- Tool installation, builds, examples and tests were not run under the read-only review method. Runtime behavior, numerical calibration and provenance replay were not independently verified.
- The harness version and exact model identifier were unavailable from the supplied review context.
