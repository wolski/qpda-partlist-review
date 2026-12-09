---
title: "msmu — Missing values: AI-assisted part review"
author: "Codex (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: "review"
  tool: "msmu"
  part: "missing_values"
  components:
    - name: "msmu"
      repository: "https://github.com/bertis-informatics/msmu"
      version: "v0.4.5"
      commit: "fafd424cfe6f96e45f34524878d6983b5c4d4d82"
  harness: "Codex version unavailable"
  model: "GPT-6"
  skill: "qpda-review"
  verdicts:
    - criterion: "MIS-STD-CHECKS"
      verdict: "✗"
      reason: "Coverage and rollup checks handle NaN, but the public paths lack a policy for infinite inputs. See 1."
    - criterion: "MIS-STD-OPTIONS"
      verdict: "✗"
      reason: "Users can set coverage and supply an externally imputed layer, but there is no full missing-value policy. See 2."
    - criterion: "MIS-UNB-LABELS"
      verdict: "not claimed"
      reason: "No imputation by msmu was identified. See 3."
    - criterion: "MIS-PRV-MARK"
      verdict: "not claimed"
      reason: "msmu returns model results without constructing an imputed matrix. See 4."
    - criterion: "MIS-STD-TEST"
      verdict: "not claimed"
      reason: "The in-package tests exercise incomplete-data model fits and rollups rather than imputation. See 5."
  features:
    - label: "matrix imputation"
      status: "unclear"
      implementation: "Fulcher tutorial notebook 02 (external PIMMS CollaborativeFilteringTransformer)"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/2024_Fulcher/02_impute_protein_data.ipynb#L1386-L1393"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/2024_Fulcher/index.md#L9-L18"
      note: "The notebook fills a protein matrix through external PIMMS. No msmu imputation entry point was found."
    - label: "left-censored imputation (e.g. down-shifted normal, minimum)"
      status: "not found"
    - label: "kNN or random-forest imputation"
      status: "not found"
    - label: "missingness-mechanism-specific imputation, chosen per value or per protein"
      status: "not found"
    - label: "hierarchical or within-batch imputation"
      status: "not found"
    - label: "model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout)"
      status: "found"
      implementation: "mm.tl.run_de(stat_method=\"limma\"); mm.pp.to_protein / mm.pp.to_ptm (agg_method=\"median_polish\" or \"directlfq\")"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L213-L226"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L26-L34"
  new_features: []
  defects: []
  not_run:
    - "Runtime behavior, tests, examples and notebook outputs were not verified. The review used only repository source, documentation and test assertions."
    - "PIMMS and inmoose internals and their test suites were outside the pinned component. Only the calls made by msmu and the tutorial were inspected."
    - "The exact Codex harness version and skill revision were unavailable in the supplied metadata."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: msmu
> Part: missing_values
> Components, each to be cloned at the given version:
> - msmu: https://github.com/bertis-informatics/msmu at v0.4.5
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin.

# Method

- Components cloned: msmu at `fafd424cfe6f96e45f34524878d6983b5c4d4d82`.
- Commands run, with exit status:
  - `cat .agents/skills/qpda-review/SKILL.md; ls -la` (exit 0)
  - `git clone --depth 1 --branch v0.4.5 https://github.com/bertis-informatics/msmu src/msmu` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -n 'missing_values|^##' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `git -C src/msmu rev-parse HEAD` (exit 0)
  - `sed -n '83,112p' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `rg --files src/msmu` (exit 0)
  - `rg -in 'imput|missing|fillna|dropna' src/msmu` (exit 0)
  - `cat harness.log` (exit 0)
  - `sed -n '88,112p' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `rg -n 'G2\.1[3-6]|G5\.4|G5\.8c' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `rg -in 'imput|hurdle|censor' src/msmu/msmu src/msmu/tests src/msmu/docs -g '*.py' -g '*.md'` (exit 0)
  - `rg -in 'imput|missforest|knn|mice|qrilc|minprob|mechanism|mask|seed' src/msmu/docs/tutorials/2024_Fulcher/02_impute_protein_data.ipynb` (exit 0)
  - `rg --files src/msmu/tests -g '*dea*' -g '*summar*' -g '*missing*'` (exit 0)
  - `sed -n '374,397p;484,505p;523,540p' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `rg -n --max-columns 260 'pmp|collab|fit|pred|imput|isna|dropna|condition' src/msmu/docs/tutorials/2024_Fulcher/02_impute_protein_data.ipynb` (exit 0)
  - `nl -ba src/msmu/docs/tutorials/2024_Fulcher/index.md` (exit 0)
  - `rg -n -C 9 'Missing values' src/msmu/docs/how-it-works/summarization.md` (exit 0)
  - `rg -n -C 5 'Missing values' src/msmu/docs/how-it-works/dea.md` (exit 0)
  - `rg -n 'isfinite|isnan|dropna|nan_policy|eligible|log2|warn|^def ' src/msmu/msmu/_tools/_dea.py` (exit 0)
  - `rg -n 'nanmedian|median_polish|isfinite' src/msmu/msmu/_preprocessing` (exit 0)
  - `rg -n 'missing|NaN|inf|nan' src/msmu/tests/test_tools_dea_edge_cases.py src/msmu/tests/test_preprocessing_summarisation.py` (exit 0)
  - `rg -n -C 5 'cf_model =|splits =|df =|from pimmslearn|evaluate|score|metrics|random_state' src/msmu/docs/tutorials/2024_Fulcher/02_impute_protein_data.ipynb` (exit 0)
  - `rg -n -C 5 'def _directlfq_rollup|def _median_polish|observed =|matrix_rollup|_MATRIX' src/msmu/msmu/_preprocessing/_summarisation.py` (exit 0)
  - `rg -n -C 3 'def to_protein|Summar|aggregate|agg_method=agg_method' src/msmu/msmu/_preprocessing/_summarise.py` (exit 0)
  - `rg -n 'min_pct|isfinite|nan_policy' src/msmu/msmu/_statistics src/msmu/msmu/_tools` (exit 0)
  - `rg -n -C 4 'missing value|undefined|structural' src/msmu/docs/how-it-works/data.md` (exit 0)
  - `git -C src/msmu status --short` (exit 0)
  - `rg -n -C 5 'lm_fit|lmFit|isnan|isfinite|NaN|def ' src/msmu/msmu/_statistics/_limma.py` (exit 0)
  - `rg -n -C 5 'fit_limma|fit_matrix|limma_fit|evaluate_contrast' src/msmu/msmu/_tools/_dea.py` (exit 0)
  - `rg -n -C 5 'required =|isnan' src/msmu/msmu/_statistics/_de_base.py` (exit 0)
  - `rg -n 'missing|nan|inf' src/msmu/tests -g '*limma*'` (exit 0)
  - `rg -n -C 3 'MATRIX_ROLLUP_METHODS|has_observation|present|np.isnan' src/msmu/msmu/_preprocessing/_summarisation.py` (exit 0)
  - `rg -n -C 5 'stat_method|layer:|min_pct:' src/msmu/msmu/_tools/_dea.py` (exit 0)
  - `rg -n -A 20 'features = np.asarray\(fit_matrix.index\)' src/msmu/msmu/_statistics/_limma.py` (exit 0)
  - `rg -n -C 4 'isnan|nan_policy|valid_mask' src/msmu/msmu/_statistics/_de*.py` (exit 0)
  - `rg -n -C 4 'def test_limma.*|p0 = ' src/msmu/tests/test_tools_limma.py` (exit 0)
  - `rg -n -C 3 'MATRIX_ROLLUP_FUNCTIONS\[|sample_estimates\[|def _median_polish' src/msmu/msmu/_preprocessing/_summarisation.py` (exit 0)
  - `rg -n -C 3 'lmFit|limma|NaN' src/msmu/docs/how-it-works/dea.md` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

msmu handles incomplete intensities in limma differential expression and in protein and PTM rollups. Its Fulcher tutorial delegates matrix imputation to PIMMS. The native paths explicitly handle `NaN` and expose a coverage threshold for differential expression, with gaps in handling infinite values and selecting a missing-value policy.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| MIS-STD-CHECKS | ✗ | Coverage and rollup checks handle NaN, but the public paths lack a policy for infinite inputs. See 1. |
| MIS-STD-OPTIONS | ✗ | Users can set coverage and supply an externally imputed layer, but there is no full missing-value policy. See 2. |
| MIS-UNB-LABELS | not claimed | No imputation by msmu was identified. See 3. |
| MIS-PRV-MARK | not claimed | msmu returns model results without constructing an imputed matrix. See 4. |
| MIS-STD-TEST | not claimed | The in-package tests exercise incomplete-data model fits and rollups rather than imputation. See 5. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| matrix imputation | unclear | [Fulcher tutorial notebook 02](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/2024_Fulcher/02_impute_protein_data.ipynb#L1386-L1393), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/2024_Fulcher/index.md#L9-L18). The notebook fills a protein matrix through external PIMMS. No msmu imputation entry point was found. |
| left-censored imputation (e.g. down-shifted normal, minimum) | not found |  |
| kNN or random-forest imputation | not found |  |
| missingness-mechanism-specific imputation, chosen per value or per protein | not found |  |
| hierarchical or within-batch imputation | not found |  |
| model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout) | found | `mm.tl.run_de(stat_method="limma"); mm.pp.to_protein / mm.pp.to_ptm (agg_method="median_polish" or "directlfq")`. [limma input to the fit](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L213-L226), [differential-expression documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L26-L34), [median-polish and DirectLFQ dispatch](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L673-L679), [rollup documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L24-L39) |

New features (no row yet):

none

# Details

## 1. MIS-STD-CHECKS: Missing and undefined inputs

`run_de` restores sparse absences as `NaN`. The coverage check counts non-NaN observations per design cell before the limma fit and requires positive residual degrees of freedom. Median polish removes all-NaN rows and leaves noncomparable samples undefined. Coverage and rollup masks use `isnan`, which counts `Inf` and `-Inf` as present. The public inputs provide no option to reject or omit those values, leaving G2.16 unmet. The median-polish rollup fits an additive feature and sample model over available measurements. DirectLFQ aligns peptide traces and summarizes them per sample. These rollups and limma account for missing measurements without modeling the probability of missingness.

- [Sparse input handling](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L94-L104)
- [Coverage check](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_de_base.py#L35-L46)
- [Median-polish observation mask](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L384-L401)
- [Differential-expression arguments](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L342-L354)

## 2. MIS-STD-OPTIONS: User control of missing-value handling

`min_pct` controls feature eligibility. The `layer` argument permits a precomputed matrix such as the tutorial’s PIMMS layer. The design provides neither a general error-on-missing mode nor a selectable omit-with-warning policy for individual missing values. Untestable features normally yield `NaN` statistics.

- [Missing-value eligibility](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L26-L34)
- [Layer and coverage parameters](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L365-L374)
- [External imputed layer](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/2024_Fulcher/index.md#L12-L18)

## 3. MIS-UNB-LABELS: Group labels and imputation

Condition labels define the limma contrast and the design cells used for coverage checks. The fit receives the eligible intensity rows without an intervening fill step. The tutorial’s external collaborative-filtering call uses intensities, sample identifiers and protein-group identifiers as inputs. The documented tutorial uses the observed matrix for differential expression.

- [Contrast and coverage wiring](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L292-L307)
- [Handoff to the fit](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L280-L289)
- [Tutorial model inputs](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/2024_Fulcher/02_impute_protein_data.ipynb#L1386-L1393)
- [Tutorial downstream use](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/2024_Fulcher/index.md#L12-L18)

## 4. MIS-PRV-MARK: Cell-level provenance

The limma result holds per-feature statistics and adjusted p-values. The tutorial saves the external imputation in a separate layer while retaining the original matrix, so positions can be compared across matrices. The notebook distinguishes observed and filled positions for plotting and writes the imputed intensities without a separate cell-level provenance mask.

- [Limma result construction](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L280-L300)
- [Notebook position comparison](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/2024_Fulcher/02_impute_protein_data.ipynb#L1470-L1473)
- [Notebook layer assignment](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/2024_Fulcher/02_impute_protein_data.ipynb#L1552-L1552)
- [Tutorial checkpoint description](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/2024_Fulcher/index.md#L12-L18)

## 5. MIS-STD-TEST: Tests of imputation

The limma tests assert that a feature with an empty comparison group remains untestable and that a partially observed feature is tested under the default coverage rule. Median-polish tests include a completely missing sample, all-NaN feature rows and an all-NaN matrix. These cover the native available-data behavior. The external tutorial uses simulated missingness to create training and validation splits.

- [Limma coverage assertions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_tools_limma.py#L164-L184)
- [Median-polish edge assertions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_summarisation.py#L106-L132)
- [Entirely missing matrix assertion](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_summarisation.py#L154-L157)
- [Tutorial split construction](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/2024_Fulcher/02_impute_protein_data.ipynb#L140-L147)

# Defects noticed

- none

# Not run

- Runtime behavior, tests, examples and notebook outputs were not verified. The review used only repository source, documentation and test assertions.
- PIMMS and inmoose internals and their test suites were outside the pinned component. Only the calls made by msmu and the tutorial were inspected.
- The exact Codex harness version and skill revision were unavailable in the supplied metadata.
