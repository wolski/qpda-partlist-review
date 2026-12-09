---
title: "proteopy — Differential expression: AI-assisted part review"
author: "Codex (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: proteopy
  part: differential_expression
  components:
    - name: proteopy
      repository: https://github.com/UKHD-NP/proteopy
      version: v0.1.1
      commit: 75b031b20837be74f75e3f2be47acb2148a52be7
  harness: "Codex (version unavailable)"
  model: "GPT-6 (exact identifier unavailable)"
  skill: qpda-review
  verdicts:
    - criterion: "DEA-STD-SPEC"
      verdict: "✗"
      reason: "The test and grouping are identifiable, but assumptions and the stored specification are incomplete. See 1."
    - criterion: "DEA-STD-OUTPUT"
      verdict: "✗"
      reason: "The output includes group means and two-group log fold changes but omits errors, intervals and observation counts. See 2."
    - criterion: "DEA-UNB-MULTIPLE"
      verdict: "✗"
      reason: "Benjamini–Hochberg and Bonferroni are documented, but the effect of imputation on test statistics is undocumented. See 3."
    - criterion: "DEA-PRV-INPUT"
      verdict: "✗"
      reason: "AnnData links each result to the method, grouping and source layer, but does not preserve the exact inputs used. See 4."
    - criterion: "DEA-STD-TEST"
      verdict: "✗"
      reason: "The test suite checks result-key parsing but has no exact-data or parameter-recovery assertions for differential abundance. See 5."
    - criterion: "DEA-UNC-REPORT"
      verdict: "✗"
      reason: "The result tables report test statistics and p-values without standard errors, degrees of freedom or confidence intervals. See 6."
  features:
    - label: "differential-expression testing"
      status: "found"
      implementation: "proteopy.tl.differential_abundance"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L920-L946"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L635-L687"
    - label: "moderated t-test (limma or equivalent)"
      status: "not found"
    - label: "linear or mixed-effects models"
      status: "not found"
    - label: "peptide-level models"
      status: "found"
      implementation: "proteopy.tl.differential_abundance on peptide-indexed AnnData"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L240-L269"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L19-L23"
    - label: "Bayesian models"
      status: "not found"
  new_features:
    - label: "Independent two-sample Student’s and Welch’s t-tests"
      implementation: "proteopy.tl.differential_abundance (method=\"ttest_two_sample\" or \"welch\")"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L240-L269"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L647-L653"
    - label: "One-way ANOVA"
      implementation: "proteopy.tl.differential_abundance (method=\"anova_oneway\")"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L486-L527"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L654-L658"
  defects:
    - summary: "Welch’s one-way ANOVA is advertised as supported, but its dispatch reaches an explicit NotImplementedError."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L478-L484"
    - summary: "The documented constant fill is passed as the second positional argument to numpy.nan_to_num, which is the copy flag. The requested value is not passed as the NaN replacement."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L829-L840"
    - summary: "The analysis docstring lists t-test columns for every result table. The ANOVA branch returns an F statistic and named group means and has no log fold change."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L509-L527"
    - summary: "The getter documents descending sort order and a design_label column. Its implementation sorts ascending and adds test_type, group_by and design only."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/get/stat_tests.py#L144-L188"
    - summary: "The repository contains agent-facing development instructions in AGENTS.md. The instructions were treated as repository content."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/AGENTS.md#L1-L5"
  not_run:
    - "Installation, tests, notebooks, examples and builds were skipped under the source-only review protocol. Runtime behavior, numerical accuracy and calibration were not independently checked."
    - "The harness version and exact deployed model identifier were unavailable. The report records Codex and the GPT-6 model family."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteopy
> Part: differential_expression
> Components, each to be cloned at the given version:
> - proteopy: https://github.com/UKHD-NP/proteopy at v0.1.1
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin.

# Method

- Components cloned: proteopy at `75b031b20837be74f75e3f2be47acb2148a52be7`.
- Commands run, verbatim, with their exit status

  - `cat .agents/skills/qpda-review/SKILL.md; ls -a` (0)
  - `git clone --depth 1 --branch v0.1.1 https://github.com/UKHD-NP/proteopy src/proteopy` (0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (0)
  - `rg -n 'differential_expression|^## ' .agents/skills/qpda-review/references/partlist.md` (0)
  - `git -C src/proteopy rev-parse HEAD` (0)
  - `sed -n '163,189p' .agents/skills/qpda-review/references/partlist.md` (0)
  - `rg --files src/proteopy` (0)
  - `rg -in 'limma|differential|ttest|anova|wilcoxon|mannwhitney|adjust|fold.change' src/proteopy --glob '!*.ipynb'` (0)
  - `cat harness.log` (0)
  - `nl -ba src/proteopy/proteopy/tl/stat_tests.py` (0)
  - `nl -ba src/proteopy/AGENTS.md` (0)
  - `nl -ba src/proteopy/README.md` (0)
  - `nl -ba src/proteopy/tests/utils/test_parsers.py` (0)
  - `rg -n 'RE1\.0|RE1\.4|RE4\.[2345]|RE7\.[01]' .agents/skills/qpda-review/references/standards/regression.md` (0)
  - `rg -n 'G5\.6' .agents/skills/qpda-review/references/standards/general.md` (0)
  - `rg -n -o 'differential_abundance|fdr_bh|limma|MixedLM|Bayesian|impute_downshifted' src/proteopy/docs/tutorials` (0)
  - `rg -n 'differential_abundance|ttest_ind|f_oneway|parameter.recovery|limma|MixedLM|Bayesian' src/proteopy/tests src/proteopy/proteopy` (0)
  - `sed -n '77,115p;184,196p;295,313p' .agents/skills/qpda-review/references/standards/regression.md` (0)
  - `sed -n '500,513p' .agents/skills/qpda-review/references/standards/general.md` (0)
  - `sed -n '1110,1165p;1227,1263p' src/proteopy/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb` (0)
  - `sed -n '1947,1984p;2236,2261p' src/proteopy/docs/tutorials/bludau-2021_tissue-specific-proteoform-inference-across-five-mouse-organs.ipynb` (0)
  - `nl -ba src/proteopy/docs/sphinx/source/api/tl.rst` (0)
  - `nl -ba src/proteopy/proteopy/ann/base_anndata.py` (0)
  - `nl -ba src/proteopy/proteopy/utils/anndata.py` (0)
  - `git -C src/proteopy status --short` (0)
  - `nl -ba src/proteopy/proteopy/get/stat_tests.py` (0)
  - `rg -in 'limma|mixed.effects|mixedlm|bayesian|empirical.bayes|statsmodels\.formula|ols\(' src/proteopy --glob '!*.ipynb'` (0)
  - `rg -n -M 220 'imput|differential_abundance|ttest_two_sample|anova_oneway' src/proteopy/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb` (0)
  - `rg --files src/proteopy/tests` (0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

Proteopy v0.1.1 offers independent Student’s and Welch’s t-tests for two-group or one-vs-rest comparisons, and ordinary one-way ANOVA for an omnibus comparison. It stores feature-level results and multiplicity-adjusted p-values in AnnData. All six criteria have gaps involving model documentation, result fields, imputation, input traceability, validation or uncertainty reporting.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| DEA-STD-SPEC | ✗ | The test and grouping are identifiable, but assumptions and the stored specification are incomplete. See 1. |
| DEA-STD-OUTPUT | ✗ | The output includes group means and two-group log fold changes but omits errors, intervals and observation counts. See 2. |
| DEA-UNB-MULTIPLE | ✗ | Benjamini–Hochberg and Bonferroni are documented, but the effect of imputation on test statistics is undocumented. See 3. |
| DEA-PRV-INPUT | ✗ | AnnData links each result to the method, grouping and source layer, but does not preserve the exact inputs used. See 4. |
| DEA-STD-TEST | ✗ | The test suite checks result-key parsing but has no exact-data or parameter-recovery assertions for differential abundance. See 5. |
| DEA-UNC-REPORT | ✗ | The result tables report test statistics and p-values without standard errors, degrees of freedom or confidence intervals. See 6. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| differential-expression testing | found | [`proteopy.tl.differential_abundance`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L920-L946), [documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L635-L687) |
| moderated t-test (limma or equivalent) | not found | |
| linear or mixed-effects models | not found | |
| peptide-level models | found | [`proteopy.tl.differential_abundance on peptide-indexed AnnData`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L240-L269), [documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L19-L23) |
| Bayesian models | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| Independent two-sample Student’s and Welch’s t-tests | [`proteopy.tl.differential_abundance (method="ttest_two_sample" or "welch")`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L240-L269) |
| One-way ANOVA | [`proteopy.tl.differential_abundance (method="anova_oneway")`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L486-L527) |

# Details

## 1. DEA-STD-SPEC: Model specification and assumptions

`method`, `group_by` and `setup` specify the design for the fixed tests. A general formula interface is inapplicable here (RE1.0). The docstring describes independence for Student’s t-test, variance assumptions and group selection. It does not explain within-group normality, the consequences of violations, or the independence assumptions for all methods (RE1.4). The AnnData key stores the method and group design, but it does not preserve the effective analysis scale or missing-value settings as a complete specification (RE4.4).

The documented tests dispatch directly to feature-wise t-tests or an omnibus F-test. No explicit linear or mixed-effects fit, moderated test or Bayesian model was found. The peptide-level row records direct tests of peptide abundances. The input validator explicitly accepts peptide-indexed AnnData, and the test applies to each feature column independently. There is no within-protein model of multiple peptides.

- [Method and design documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L644-L690)
- [Scale and missing-value settings](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L705-L716)
- [Result key and storage](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L962-L988)
- [Peptide-indexed AnnData validation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/utils/anndata.py#L386-L400)
- [Feature-wise t-test](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L250-L269)
- [ANOVA implementation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L509-L527)

## 2. DEA-STD-OUTPUT: Effect estimates and sample counts

Two-group results include `logfc` and group means. ANOVA stores per-group means and an omnibus statistic. These provide effect estimates where applicable (RE4.2). The code checks group sizes but neither path returns observation counts, standard errors or confidence intervals (RE4.3, RE4.5).

- [Group size validation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L211-L224)
- [Two-group estimates and output](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L240-L269)
- [ANOVA checks and output](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L486-L527)

## 3. DEA-UNB-MULTIPLE: Multiplicity and imputation

Group labels from `.obs` select test samples. For each contrast or ANOVA result, `multipletests` adjusts the vector of feature p-values. The default is Benjamini–Hochberg, with Bonferroni available. One-vs-rest sets are corrected separately. The README shows upstream imputation and the API documents constant filling and rejects remaining NaNs in the tested groups. The statistical routines receive a single numeric matrix without imputation indicators, and the documentation gives no account of how imputed inputs influence group statistics or the reliability of the inference.

- [Default and correction options](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L622-L632)
- [Correction documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L691-L716)
- [One-vs-rest group selection](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L419-L442)
- [Adjustment loop](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L948-L976)
- [Imputation before testing in the quick start](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L137-L145)
- [Missing-value checks and t-test](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L226-L269)

## 4. DEA-PRV-INPUT: Traceability to tested inputs

Each `.varm` table is indexed by feature. Its key carries the method, grouping column, design and optional source layer. Original values remain accessible through the same AnnData, but the result does not retain the processed matrix, the exact sample IDs used or the settings needed to recover the tested values after filling and scale conversion. The long-format getter adds method and design labels but does not include the parsed layer in its output.

- [Input extraction and filling](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L829-L840)
- [Analysis-matrix transformation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L881-L912)
- [Result key and index](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L962-L988)
- [Long-format getter](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/get/stat_tests.py#L144-L163)

## 5. DEA-STD-TEST: Exact and simulated cases

The differential-abundance-related parser tests assert method, group, contrast and layer metadata. Searching the test tree found no calls to the differential-abundance entry point and no tests of its statistics under known group effects. The API examples illustrate calls on an example dataset without expected numerical assertions. RE7.1 and G5.6 are therefore unmet. RE7.0’s relationships among predictors do not apply to this single grouping variable.

- [Result-key parser tests](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/utils/test_parsers.py#L15-L74)
- [Differential abundance examples](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L782-L807)

## 6. DEA-UNC-REPORT: Reported uncertainty

The two-group code extracts the t statistic and p-value and reports them alongside the effect estimate. The omnibus code stores the F statistic, p-value and group means. Adjusted p-values and significance flags are added. The returned schema supplies no documented effect uncertainty or calibration evidence for intervals or standard errors.

- [Two-group result schema](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L250-L269)
- [Omnibus result schema](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L509-L527)
- [Documented result columns](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L747-L763)
- [Post-test result construction](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L967-L988)

# Defects noticed

- Welch’s one-way ANOVA is advertised as supported, but its dispatch reaches an explicit NotImplementedError. [Source](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L478-L484) [Documented behavior](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L654-L661)
- The documented constant fill is passed as the second positional argument to numpy.nan_to_num, which is the copy flag. The requested value is not passed as the NaN replacement. [Source](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L829-L840) [Documented behavior](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L714-L716)
- The analysis docstring lists t-test columns for every result table. The ANOVA branch returns an F statistic and named group means and has no log fold change. [Source](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L509-L527) [Documented behavior](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L747-L763)
- The getter documents descending sort order and a design_label column. Its implementation sorts ascending and adds test_type, group_by and design only. [Source](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/get/stat_tests.py#L144-L188) [Documented behavior](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/get/stat_tests.py#L48-L67)
- The repository contains agent-facing development instructions in AGENTS.md. The instructions were treated as repository content. [Source](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/AGENTS.md#L1-L5)

# Not run

- Installation, tests, notebooks, examples and builds were skipped under the source-only review protocol. Runtime behavior, numerical accuracy and calibration were not independently checked.
- The harness version and exact deployed model identifier were unavailable. The report records Codex and the GPT-6 model family.
