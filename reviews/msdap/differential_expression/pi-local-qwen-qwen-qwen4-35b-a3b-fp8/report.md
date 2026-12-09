---
title: "msdap — Differential expression: AI-assisted part review"
author: "pi user (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: msdap
  part: differential_expression
  components:
    - name: msdap
      repository: https://github.com/ftwkoopmans/msdap
      version: 8af39053b3b0df82601ee63d75eda275b7cedf6a
      commit: 8af39053b3b0df82601ee63d75eda275b7cedf6a
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: DEA-STD-SPEC
      verdict: "✗"
      reason: "Model specification is documented and retained with results, but model assumptions are neither documented nor tested. See 1."
    - criterion: DEA-STD-OUTPUT
      verdict: "✓"
      reason: "Results carry coefficients, standard errors and per-protein peptide counts (msempire SE is NA by acknowledged TODO). See 2."
    - criterion: DEA-UNB-MULTIPLE
      verdict: "✗"
      reason: "FDR control is implemented and documented, but the influence of imputed values on test statistics is not documented anywhere. See 3."
    - criterion: DEA-PRV-INPUT
      verdict: "✗"
      reason: "Results link to contrast and model via labels and dataset$contrasts, but not to the input intensity values that produced them. See 4."
    - criterion: DEA-STD-TEST
      verdict: "✗"
      reason: "No exact-relationship or simulated parameter-recovery tests; the DEA test files also call a removed API. See 5."
    - criterion: DEA-UNC-REPORT
      verdict: "✗"
      reason: "SEs/SDs/effect sizes are returned, but the uncertainty columns are not documented in the tool's documentation and msempire reports no SE. See 6."
  features:
    - label: differential-expression testing
      status: "found"
      implementation: "dea() (driven per contrast; contrast setup via setup_contrasts()/add_contrast())"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L136-L140 and https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L255-L267"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/dea.Rd#L29-L31 and https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/differential_expression_analysis.Rmd#L77-L78"
    - label: moderated t-test (limma or equivalent)
      status: "found"
      implementation: "de_ebayes(), de_deqms(), de_limpa()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L127-L156"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/dea_algorithms.Rd#L12-L19 and https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/intro.md#L208-L224"
    - label: linear or mixed-effects models
      status: "found"
      implementation: "limma_wrapper() (arbitrary model matrix, contrasts, block design); de_msqrobsum_msqrob() (random effects via msqrobsum formulas)"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L544-L554 and https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L423-L433"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/custom_limma.md#L127-L158 and https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/intro.md#L239-L252"
    - label: peptide-level models
      status: "found"
      implementation: "msqrob algorithm (use_peptide_model = TRUE in de_msqrobsum_msqrob()) and the msempire algorithm (de_msempire())"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L442-L446 and https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L260-L263"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/dea_algorithms.Rd#L21-L23"
    - label: Bayesian models
      status: "not found"
  new_features:
    - label: "permutation-based effect-size threshold estimation"
      implementation: "dea_protein_background_foldchange_limits() (triggered via dea(fc_signif = NA)), permutation engine permute_ab()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L371-L371 and https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L432-L443"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/intro.md#L289-L309"
  defects:
    - summary: "test_dea_reproducibility.R calls msdap::de_interface_ebayes and msdap::eset_from_peptides_to_proteins, which are not defined anywhere in R/, and passes an input_intensities_are_log2 argument that de_msqrobsum_msqrob()/de_msempire() do not accept at this commit"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_dea_reproducibility.R#L9-L11"
    - summary: "test_pipeline-vs-msqrob.R and test_pipeline-vs-msempire.R call dea(..., algo_de = ...), a parameter that does not exist in dea() at this commit (the parameter is dea_algorithm), so these tests cannot run against the current API"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msqrob.R#L76-L77"
    - summary: "de_limpa() is documented as taking a protein-level ExpressionSet, but dea() passes the peptide-level ExpressionSet and the function body itself calls the matrix 'log2 peptide intensity matrix'"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L260-L279"
  not_run:
    - "The test suite was read, not executed (per review rules); I therefore could not confirm at runtime that the stale test files fail, only that they call functions/parameters absent from the source at this commit."
    - "Internals of external packages wrapped by dea() (limma, DEqMS, msEmpiRe, msqrobsum, limpa) were not reviewed; only msdap's own wrappers and their use were traced."
    - "Whether the PDF/Excel QC report documents the result-table uncertainty columns beyond the vignette output echo was not exhaustively checked (report_as_rmarkdown.R not read line by line)."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: msdap
> Part: differential_expression
> Components, each to be cloned at the given version:
> - msdap: https://github.com/ftwkoopmans/msdap at 8af39053b3b0df82601ee63d75eda275b7cedf6a
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin (<repository>/skills/qpda-review).

# Method

- Components cloned: msdap at 8af39053b3b0df82601ee63d75eda275b7cedf6a
- Commands run, verbatim, with their exit status:
  - `git init -q src/msdap && git -C src/msdap fetch -q --depth 1 https://github.com/ftwkoopmans/msdap 8af39053b3b0df82601ee63d75eda275b7cedf6a && git -C src/msdap checkout -q --detach FETCH_HEAD && git -C src/msdap rev-parse HEAD` — exit 0, HEAD = 8af39053b3b0df82601ee63d75eda275b7cedf6a
  - `ls src/msdap`, `find src/msdap -type f`, `ls src/msdap/R`, `wc -l` and further `ls`/`find` on tests, doc, inst, examples — exit 0
  - `grep -rn ...` / `grep -n ...` over R/, tests/, man/, doc/, README for `dea`, `imput`, `algo_de`, `de_interface_ebayes`, `standarderror`, `model.matrix`, `makeContrasts`, `fdr`, `qvalue`, etc. — exit 0
  - `nl -ba` reads of R/dea.R, R/stats_differential_abundance.R, R/sample_metadata.R, R/filter_peptides.R, tests/testthat/test_dea_reproducibility.R, test_pipeline-vs-msqrob.R, test_pipeline-vs-msempire.R, man/dea.Rd, man/dea_algorithms.Rd, doc/differential_expression_analysis.Rmd, doc/intro.md, doc/userguide.md, doc/custom_limma.md, doc/custom_norm_dea.md, README.md — exit 0
  - `env | grep -i "^PI_"`, `date +%Y-%m-%d`, `pi --version` — exit 0
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

MS-DAP performs differential expression via a single entry point, `dea()`, which iterates user-defined contrasts and dispatches to six algorithms: limma eBayes, DEqMS, limpa (protein-level moderated t-tests), MSqRob/MSqRobSum (linear/mixed-effects at peptide or protein level) and MS-EmpiRe (peptide-level), plus a custom-function plugin interface. Model specification, FDR-controlled q-values and effect sizes with standard errors are solid features; the weaker points are provenance (results do not record the input values used), absent documentation of assumptions and uncertainty columns, no exact-relationship or parameter-recovery tests, and three test files that reference a removed API.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| DEA-STD-SPEC | ✗ | Specification documented and retained; assumptions not documented or tested. See 1. |
| DEA-STD-OUTPUT | ✓ | Coefficients, SEs and per-protein counts in results (msempire SE NA by TODO). See 2. |
| DEA-UNB-MULTIPLE | ✗ | FDR controlled and documented; imputation influence undocumented. See 3. |
| DEA-PRV-INPUT | ✗ | Contrast/model linked; input values not linked. See 4. |
| DEA-STD-TEST | ✗ | No exact/simulated parameter-recovery tests; tests stale. See 5. |
| DEA-UNC-REPORT | ✗ | SE/SD/effect size returned but undocumented; msempire lacks SE. See 6. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| differential-expression testing | found | [dea()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L136-L140), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/dea.Rd#L29-L31) |
| moderated t-test (limma or equivalent) | found | [de_ebayes(), de_deqms(), de_limpa()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L127-L156), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/dea_algorithms.Rd#L12-L19) |
| linear or mixed-effects models | found | [limma_wrapper(), de_msqrobsum_msqrob()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L544-L554), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/custom_limma.md#L127-L158) |
| peptide-level models | found | [msqrob (use_peptide_model=TRUE), de_msempire()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L442-L446), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/dea_algorithms.Rd#L21-L23) |
| Bayesian models | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| permutation-based effect-size threshold estimation | [dea_protein_background_foldchange_limits() / permute_ab()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L371-L371) |

# Details

## 1. DEA-STD-SPEC: model specification documented and returned, assumptions not

The main entry point is `dea(dataset, qval_signif, fc_signif, dea_algorithm, rollup_algorithm, output_dir_for_eset)`, which iterates the contrasts stored in `dataset$contrasts` and passes each contrast's `model_matrix` and `regression_coefficient_name` to the selected algorithm ([dea.R L255-L267](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L255-L267)). Contrasts are built by `setup_contrasts()`/`add_contrast()`, which validate the condition variable and additional regression variables, encode them into the contrast label, and store the sample table plus `stats::model.matrix(~ ., data = samples)` in `dataset$contrasts` ([sample_metadata.R L782-L799](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L782-L799)); `print_contrasts()` shows each contrast's sample table. Every result row carries the `contrast` label and `signif_threshold_*` values ([dea.R L319-L331](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L319-L331)), and the full model specification stays in the returned dataset object. For advanced designs, `limma_wrapper()` accepts arbitrary `stats::model.matrix()` designs and `limma::makeContrasts()` contrasts (formula interface, RE1.0/RE4.4), documented with worked examples in the custom-limma vignette ([custom_limma.md L127-L158](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/custom_limma.md#L127-L158)), and `de_msqrobsum_msqrob()` composes and logs its mixed-model formulas ([stats_differential_abundance.R L423-L433](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L423-L433)). Each algorithm is documented with a primary reference (PMID/DOI) in `dea_algorithms()` ([R/dea.R L7-L22](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L7-L22)).

What is missing is the assumptions half of the criterion (RE1.4): nowhere in the documentation I read are the models' distributional or design assumptions stated, nor are the implications of their violation documented or tested. The method descriptions point at the underlying packages' references but do not spell out assumptions for the input data. So the specification is documented and returned, the assumptions are not: ✗.

- [dea() signature and result docs](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L136-L140)
- [add_contrast stores model_matrix and sample table](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L782-L799)
- [limma_wrapper formula-based model interface](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L544-L554)
- [custom-limma vignette model specification](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/custom_limma.md#L127-L158)

## 2. DEA-STD-OUTPUT: coefficients, standard errors and per-feature counts

The result table assembled by `dea()` adds `peptides_used_for_dea` (count of distinct peptides per protein used in the DEA run), `signif`, `signif_threshold_qvalue`, `signif_threshold_log2fc` and `contrast` to each algorithm's output ([dea.R L319-L331](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L319-L331)). The limma-based algorithms return `foldchange.log2` (coefficient), `tstatistic`, `standarderror`, `standarddeviation` and `effectsize`; the standard errors are computed from the posterior variances following the formulas cited in code comments (e.g. [stats_differential_abundance.R L144-L156](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L144-L156) for eBayes, L224-L238 for DEqMS, L288-L300 for limpa). MSqRob/MSqRobSum return `standarderror = se` and `standarddeviation = sigma_post` ([L458-L469](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L458-L469)). Note that `limma::topTable()` is called with `confint = TRUE` but the CI columns are dropped by the subsequent `select()`; the returned standard errors carry the same information. The one exception is MS-EmpiRe, which returns `tstatistic = NA` and `standarderror = NA` with an explicit `TODO: proper standarderror computation` ([L315](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L315), [L355-L376](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L355-L376)). Five of six algorithms therefore meet RE4.2/RE4.3/RE4.5 and the criterion, which does not require every algorithm, is judged ✓, with the acknowledged msempire gap noted here.

- [eBayes result columns incl. standarderror](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L144-L156)
- [result assembly with peptides_used_for_dea](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L319-L331)
- [msempire NA standarderror with TODO](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L355-L376)

## 3. DEA-UNB-MULTIPLE: FDR controlled; imputation influence undocumented

Multiple testing is controlled and documented. All limma-based algorithms call `limma::topTable(..., adjust.method = "fdr")` ([L144](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L144), [L224](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L224), [L288](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L288)); DEqMS recomputes `qvalue = p.adjust(result$pvalue, method = "fdr")` ([L233](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L233)); MS-EmpiRe's `p.adj` is passed through. The custom-DEA plugin contract requires a `qvalue` column "adjusted for multiple testing correction (e.g. after applying FDR)" ([custom_norm_dea.md L184-L185](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/custom_norm_dea.md#L184-L185)), and the user guide documents the q-value threshold ([userguide.md L246-L247](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L246-L247)).

The second half of the criterion fails: MS-DAP offers no imputation module (imputation is a roadmap item, [README.md L274](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/README.md#L274)), yet its own code acknowledges that imputed values can be present in the input it tests on — `filter_dataset()` drops "imputed values, if any" ([filter_peptides.R L280](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L280)) and the normalization helper notes normalization functions may impute ([filter_peptides.R L808-L809](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L808-L809)). Nothing in the documentation describes how such imputed values influence the test statistics. Half met: ✗.

- [FDR adjustment in topTable calls](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L144-L144)
- [qvalue contract for custom DEA functions](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/custom_norm_dea.md#L184-L185)
- [code acknowledging possible imputed upstream values](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L280-L280)
- [imputation as roadmap item](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/README.md#L274-L274)

## 4. DEA-PRV-INPUT: contrast and model linked, input values not

Each result row carries the contrast label (which encodes the condition variable and additional regression variables) and the algorithm name ([dea.R L319-L331](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L319-L331)), and the model that produced it is retained in `dataset$contrasts` (sample table, model matrix, group membership, [sample_metadata.R L782-L799](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L782-L799)). So results link to the model and contrast.

The link to the input *values* is not recorded. `dea()` picks the intensity column via `get_column_intensity()` and records that choice only in the console log ("using data from peptide filter: ...", [dea.R L195-L196](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L195-L196)); the per-contrast ExpressionSets holding the exact input values are written to disk only if the user supplies `output_dir_for_eset` ([dea.R L235-L238](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L235-L238)). The result rows themselves contain only a peptide count, not the values or a pointer to the column they came from. Model/contrast linked, input values not: ✗.

- [intensity-column choice logged only](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L195-L196)
- [optional ExpressionSet dump](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L235-L238)
- [contrast spec retained in dataset$contrasts](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L782-L799)

## 5. DEA-STD-TEST: no exact-relationship or parameter-recovery tests

The testthat suite contains three DEA-related files. `test_dea_reproducibility.R` checks run-to-run reproducibility only, and it calls `msdap::de_interface_ebayes` and `msdap::eset_from_peptides_to_proteins`, neither of which exists in `R/` at this commit, and passes an `input_intensities_are_log2` argument that the current `de_msqrobsum_msqrob()`/`de_msempire()` signatures do not accept ([test_dea_reproducibility.R L9-L11](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_dea_reproducibility.R#L9-L11)). `test_pipeline-vs-msqrob.R` and `test_pipeline-vs-msempire.R` compare MS-DAP output against the reference MSqRobSum/MS-EmpiRe implementations on their example datasets (logFC and p-values within 10^-3/10^-2 tolerance, [test_pipeline-vs-msqrob.R L114-L117](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msqrob.R#L114-L117), [test_pipeline-vs-msempire.R L83-L86](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msempire.R#L83-L86)); both call `dea(..., algo_de = ...)`, a parameter removed in favour of `dea_algorithm` ([test_pipeline-vs-msqrob.R L76](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msqrob.R#L76)), so they too are stale relative to the current API.

None of these constitutes RE7.0/RE7.1 (tests with noiseless, exact relationships) or G5.6 (parameter recovery from simulated data with known properties): the equivalence tests compare against a reference implementation on real benchmark data, not against known ground truth, and no simulation-based recovery test exists. ✗.

- [stale reproducibility test calling missing functions](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_dea_reproducibility.R#L9-L11)
- [equivalence assertions vs MSqRobSum reference](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msqrob.R#L114-L117)
- [equivalence assertions vs MS-EmpiRe reference](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msempire.R#L83-L86)

## 6. DEA-UNC-REPORT: uncertainty returned but not documented; msempire lacks SE

Beyond p- and q-values, the result tables carry `standarderror`, `standarddeviation`, `tstatistic` and `effectsize` for the limma-based algorithms and MSqRob/MSqRobSum, computed from moderated posterior variances with the source formulas cited in code comments ([stats_differential_abundance.R L144-L156](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L144-L156), [L458-L469](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L458-L469)). So uncertainty beyond p-values is reported, and by construction (limma posterior variances) calibrated.

Two gaps keep the criterion unmet. First, documentation: the tool's own documentation does not explain these columns — the man pages document inputs only, the custom-DEA contract mentions only `protein_id/pvalue/qvalue/foldchange.log2/dea_algorithm` ([custom_norm_dea.md L178-L190](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/custom_norm_dea.md#L178-L190)), and `standarderror` appears in the docs only as an echoed column name in a vignette output ([custom_limma.md L179](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/custom_limma.md#L179)); degrees of freedom are not reported at all. Second, MS-EmpiRe returns `standarderror = NA` and an approximate `standarddeviation` flagged as approximate only in code comments, with a `TODO: proper standarderror computation` in the generated man page ([de_msempire.Rd L23](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/de_msempire.Rd#L23)). Reported-but-undocumented: ✗.

- [SE/SD computation with cited formulas](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L144-L156)
- [documented result contract without uncertainty columns](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/custom_norm_dea.md#L178-L190)
- [msempire standarderror TODO in man page](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/de_msempire.Rd#L23-L23)

# Defects noticed

- `tests/testthat/test_dea_reproducibility.R` calls `msdap::de_interface_ebayes` and `msdap::eset_from_peptides_to_proteins`, which are not defined in `R/` at this commit, and passes `input_intensities_are_log2` to `de_msqrobsum_msqrob()`/`de_msempire()`, whose current signatures do not accept it ([L9-L11](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_dea_reproducibility.R#L9-L11) vs [stats_differential_abundance.R L321, L395](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L395-L395)).
- `tests/testthat/test_pipeline-vs-msqrob.R` ([L76](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msqrob.R#L76-L76)) and `tests/testthat/test_pipeline-vs-msempire.R` ([L49](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msempire.R#L49-L49)) call `dea(..., algo_de = ...)`, but `dea()` at this commit has the parameter `dea_algorithm` ([dea.R L140](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L140-L140)).
- `de_limpa()`'s roxygen documents `eset` as a "protein-level log2 intensity matrix" ([stats_differential_abundance.R L260](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L260-L260)), while `dea()` passes the peptide-level ExpressionSet ([dea.R L267](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L267-L267)) and the body calls the matrix "log2 peptide intensity matrix" ([L279](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L279-L279)).

# Not run

- The test suite was read, not executed (per review rules); I could not confirm at runtime that the stale test files fail, only that they reference functions and parameters absent from the source at this commit.
- Internals of the wrapped external packages (limma, DEqMS, msEmpiRe, msqrobsum, limpa) were not reviewed; only msdap's own wrappers and how they use those packages were traced.
- `R/report_as_rmarkdown.R` and the PDF-report generation were not read line by line, so I cannot rule out that the generated report documents the uncertainty columns beyond the vignette echo; the search over `doc/`, `man/` and `README.md` found no such documentation.