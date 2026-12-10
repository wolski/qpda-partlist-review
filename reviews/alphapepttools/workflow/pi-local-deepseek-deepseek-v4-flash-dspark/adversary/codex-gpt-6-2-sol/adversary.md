---
title: "alphapepttools — Workflow: adversary review"
author: "AI-assisted review (AI-assisted, Codex / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: alphapepttools
  part: workflow
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: Codex (version unavailable)
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: WRK-REP-RECORD
      outcome: "confirmed"
      reason: "The documented workflow outputs lack a record of the tool version, analysis parameters and random seeds. See 1."
    - criterion: WRK-REP-RERUN
      outcome: "disputed"
      reason: "The cited tests compare individual steps to references or seed fixtures without demonstrating identical full workflow results. See 2."
    - criterion: WRK-STD-EXTTEST
      outcome: "confirmed"
      reason: "CI invokes the notebook test runner, which includes end-to-end studies using example data. See 3."
  feature_checks:
    - label: pre-execution parameter validation
      outcome: "false claim"
      reason: "The cited checks apply when individual analysis functions are called, after the workflow can already have processed data. See 4."
  not_run:
    - "alphapepttools, its dependencies, tests, scripts and notebooks were not installed or executed. Actual CI success and numerical results were not checked."
    - "External container registries and images were not inspected."
    - "The local Codex version and finer model identifier were unavailable in the supplied metadata."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: alphapepttools
> Part: workflow
> Components, each to be cloned at the given version:
> - alphapepttools: https://github.com/MannLabs/alphapepttools at v0.5.1
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: alphapepttools at `a72c02b051954b2bc63b8b3abf89d58c2fad7445` from tag `v0.5.1`.
- Session read:
  - The reviewer used pi `read` and shell inspection commands (`ls`, `find`, `wc`, `grep`, `sed`, `nl` and `cat`) to inspect the review skill, the repository tree, README, project configuration, documentation index, tutorials and API listing. The session shows Git clone and commit verification.
  - Source inspected includes package initialization, example-data loaders, t-test and empirical Bayes paths, shared defaults and validators, AnnData construction, imputation, PCA and feature metrics. Test files inspected include the notebook runner and CI definitions, AlphaQuant and AnnData integration tests, reader reference tests, differential expression, imputation, embeddings and principal-component regression.
  - The reviewer used `python3 -c` to parse and print notebook JSON, including the basic tutorial and study excerpts, and later used Python to validate the report YAML. One study 05 inspection exited 1 and a subsequent read succeeded, so the report's claim that every inspection exited 0 is inaccurate. The earlier report-YAML validation attempts also failed before a later attempt succeeded. The session shows no execution of alphapepttools or its tests.
- Prompt check: `passed: the session's first user message equals the rendered prompt`

# Headline

Two verdicts are confirmed and one is disputed. The single found feature is a false claim at workflow scope because its evidence shows individual function checks during an analysis.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| WRK-REP-RECORD | ✗ | confirmed | The documented workflow outputs lack a record of the tool version, analysis parameters and random seeds. See 1. |
| WRK-REP-RERUN | ✓ | disputed | The cited tests compare individual steps to references or seed fixtures without demonstrating identical full workflow results. See 2. |
| WRK-STD-EXTTEST | ✓ | confirmed | CI invokes the notebook test runner, which includes end-to-end studies using example data. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| pre-execution parameter validation | false claim | The cited checks apply when individual analysis functions are called, after the workflow can already have processed data. See 4. |

# Details

## 1. WRK-REP-RECORD: workflow provenance is incomplete

The session returned the source for all six cited ranges. The result builders retain values and labels such as method and contrast. The AnnData constructor adds input metadata, and the cited metric and PCA paths store computed quantities. Searches for provenance in source and notebooks found a multimodal study that prints session information and sets a seed for an external MOFA analysis. That study's session information and modeling parameters are notebook content. They do not establish that the workflow records its version, parameters and seeds together with the analysis results.

- [t-test result assembly](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L257-L276)
- [Shared result columns](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/defaults.py#L11-L22)
- [Empirical Bayes result assembly](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L616-L635)
- [AnnData construction](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L199-L207)
- [Metric storage](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/metrics/feature_level.py#L387-L390)
- [PCA variance storage](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/embeddings.py#L184-L187)

## 2. WRK-REP-RERUN: fixture and reference checks cover individual steps

The session opened all six cited ranges, including the oracle assertion after writing the report and before ending the session. The empirical Bayes tests compare one invocation with a fixture or an external oracle. The oracle explicitly uses tolerances just after the cited range. Reader tests cover ingestion. The embeddings and principal-component regression seeds generate fixture inputs, while the Gaussian reference fixture uses a seeded generator. G5.5 concerns fixed seeds for correctness tests. The workflow criterion calls for evidence that rerunning the full analysis with the same inputs and parameters gives identical results. The notebook test runner executes the analyses without comparing complete outputs across runs, and the reviewed documentation supplies no equivalent procedure.

- [Frozen empirical Bayes reference](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L474-L504)
- [inmoose comparison](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L707-L736)
- [Gaussian reference fixture](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_impute.py#L80-L86)
- [Embeddings fixture](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_embeddings.py#L10-L14)
- [Principal-component regression fixture](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/metrics/test_principal_component_regression.py#L10-L13)
- [Reader reference comparisons](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/integration/test_pg_reader.py#L40-L62)

## 3. WRK-STD-EXTTEST: CI executes example analyses as notebook tests

The session opened both cited files. The CI job calls the runner, which discovers eligible notebooks and executes them with pytest and nbmake. The tutorials index lists the CSF biomarker study as an end-to-end workflow. Its cells load example data, preprocess the measurements and produce differential-expression results. This supports the criterion as written. G5.10 and G5.12 cover broader extended-test practices, including how the tests are enabled and how their requirements are documented.

- [Notebook runner](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/run_notebook_tests.sh#L1-L16)
- [CI invocation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/.github/workflows/test_notebooks.yaml#L72-L75)
- [Documented end-to-end studies](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/tutorials.md#L5-L17)
- [CSF example-data loading](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_01_biomarker_csf.ipynb#L222-L231)
- [CSF differential-expression results](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_01_biomarker_csf.ipynb#L1987-L1997)

## 4. pre-execution parameter validation: validation is local to analysis steps

The t-test validates its own inputs when called. The Gaussian imputation docstring covers missing data and group labels. The median and KNN checks likewise occur within their imputation calls, and the factory requires column identifiers when constructing AnnData. In the documented CSF workflow, data loading and preprocessing precede imputation and differential expression. The evidence shows no workflow-level check of analysis parameters before processing begins. The report's separate median docstring defect is supported by the warning documented in the cited range and the `ValueError` raised by the implementation.

- [t-test validation calls](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L207-L209)
- [Gaussian imputation documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L122-L127)
- [Median imputation documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L239-L244)
- [Median imputation checks](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L277-L291)
- [KNN imputation checks](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L437-L449)
- [AnnData factory column requirements](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L177-L195)

# Not run

- alphapepttools, its dependencies, tests, scripts and notebooks were not installed or executed. Actual CI success and numerical results were not checked.
- External container registries and images were not inspected.
- The local Codex version and finer model identifier were unavailable in the supplied metadata.
