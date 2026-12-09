---
title: "msdap — Differential expression: adversary review"
author: "wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: msdap
  part: differential_expression
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: DEA-STD-SPEC
      outcome: "confirmed"
      reason: "Model specification is documented and returned (RE1.0/RE4.4) and assumptions are neither documented nor tested (RE1.4); all cited evidence present and opened. See 1."
    - criterion: DEA-STD-OUTPUT
      outcome: "confirmed"
      reason: "Coefficients, standard errors and per-protein peptide counts are present in the result table; msempire SE is NA by an acknowledged TODO, and the report notes this. See 2."
    - criterion: DEA-UNB-MULTIPLE
      outcome: "confirmed"
      reason: "FDR control is implemented and documented, and no documentation of the influence of imputed values on test statistics exists; the report's ✗ stands. See 3."
    - criterion: DEA-PRV-INPUT
      outcome: "confirmed"
      reason: "Result rows link to the contrast label and the model is retained in dataset$contrasts, but no pointer to the input intensity column or values is recorded in the results. See 4."
    - criterion: DEA-STD-TEST
      outcome: "confirmed"
      reason: "No exact-relationship or simulated parameter-recovery tests exist, and the DEA test files reference a removed API; the ✗ rests on a design gap, not a defect. See 5."
    - criterion: DEA-UNC-REPORT
      outcome: "confirmed"
      reason: "Uncertainty columns are returned but not documented in the tool's documentation, and msempire reports no SE; the ✗ stands. See 6."
  feature_checks:
    - label: differential-expression testing
      outcome: "confirmed"
      reason: "dea() driven per contrast exists and is documented; the implementation and documentation links show it. See 7."
    - label: moderated t-test (limma or equivalent)
      outcome: "confirmed"
      reason: "de_ebayes(), de_deqms() and de_limpa() exist and apply moderated t-statistics; documentation links show them. See 8."
    - label: linear or mixed-effects models
      outcome: "confirmed"
      reason: "limma_wrapper() supports arbitrary model matrices/contrasts/block design and de_msqrobsum_msqrob() composes mixed-model formulas; documentation shows both. See 9."
    - label: peptide-level models
      outcome: "confirmed"
      reason: "msqrob (use_peptide_model=TRUE) and de_msempire() operate on peptide-level data; implementation and documentation links show them. See 10."
    - label: permutation-based effect-size threshold estimation
      outcome: "confirmed"
      reason: "dea_protein_background_foldchange_limits() and permute_ab() exist at the pinned commit and are triggered by dea(fc_signif = NA); documented in intro.md. Label is neutral and no existing row covers it (not a duplicate). See 11."
  not_run:
    - "Could not confirm at runtime that the stale test files fail, because the rules forbid installing or running the tool; only that they reference functions/parameters absent from the source at this commit."
    - "Internals of the wrapped external packages (limma, DEqMS, msEmpiRe, msqrobsum, limpa) were not reviewed; only msdap's own wrappers and their use were traced."
    - "R/report_as_rmarkdown.R was not read line by line, so it cannot be ruled out that the generated PDF/Excel report documents the result-table uncertainty columns beyond the vignette echo; searches over doc/, man/ and README found no such documentation."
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

# Method

- Components cloned: msdap at 8af39053b3b0df82601ee63d75eda275b7cedf6a (verified `git rev-parse HEAD` = 8af39053b3b0df82601ee63d75eda275b7cedf6a)
- Session read: the review session (pi JSONL, 90 messages) shows the reviewer read the skill and references (partlist.yaml, criteria/report template, regression.md, general.md G5.6), cloned the repo, and read/grep'd R/dea.R, R/stats_differential_abundance.R, R/sample_metadata.R, R/filter_peptides.R, tests/testthat/{test_dea_reproducibility.R, test_pipeline-vs-msqrob.R, test_pipeline-vs-msempire.R}, man/dea.Rd, man/dea_algorithms.Rd, man/de_msempire.Rd, doc/{differential_expression_analysis.Rmd, intro.md, userguide.md, custom_limma.md, custom_norm_dea.md}, README.md. It ran only `git`, `ls`/`find`, `grep`, `nl`, `sed`, `head`, `tail`, `wc`, `python3`, `ruby`, `env`, `date`, `pi --version`. No R code was installed or executed, and no cloned file was modified (`git status` empty).
- Prompt check: passed (input/prompt_check.txt: "passed: the session's first user message equals the rendered prompt"; the session's first user message matches the prompt verbatim).

# Headline

All six verdicts in the reviewed report are confirmed against the code at the pinned commit, and all four "found" features plus the one new feature are confirmed with no false claims. I found no counter-evidence that would overturn any verdict and no evidence link cited by the reviewer that the session shows was never opened. No headline-worthy issue (tool execution, instructions to the reviewer, unopened citations) was found.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| DEA-STD-SPEC | ✗ | confirmed | Specification documented/returned, assumptions not documented or tested. |
| DEA-STD-OUTPUT | ✓ | confirmed | Coefficients, SEs and per-protein peptide counts present; msempire SE NA noted. |
| DEA-UNB-MULTIPLE | ✗ | confirmed | FDR controlled/documented; imputation influence undocumented. |
| DEA-PRV-INPUT | ✗ | confirmed | Contrast/model linked, input values not linked. |
| DEA-STD-TEST | ✗ | confirmed | No exact/simulated recovery tests; test files stale. |
| DEA-UNC-REPORT | ✗ | confirmed | Uncertainty returned but undocumented; msempire lacks SE. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| differential-expression testing | confirmed | dea() per-contrast exists and is documented. |
| moderated t-test (limma or equivalent) | confirmed | de_ebayes/de_deqms/de_limpa exist and apply moderated t-statistics. |
| linear or mixed-effects models | confirmed | limma_wrapper and de_msqrobsum_msqrob exist as described. |
| peptide-level models | confirmed | msqrob (use_peptide_model=TRUE) and de_msempire operate on peptide data. |
| Bayesian models | not checked | Report status "not found"; per skill, "not found" entries are not checked. |
| permutation-based effect-size threshold estimation | confirmed | Function and permutation engine exist at pinned commit; not a duplicate. |

# Details

## 1. DEA-STD-SPEC: confirmed

The report's ✗ rests on two halves: the specification is documented/returned (satisfies RE1.0/RE4.4), but the assumptions are neither documented nor tested (fails RE1.4). I verified the positive half at the cited lines: `dea()` takes `dea_algorithm` and dispatches per contrast with `model_matrix` and `regression_coefficient_name` ([dea.R L255-L267](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L255-L267)); `add_contrast()` stores `sample_table`, `model_matrix = stats::model.matrix(~ .)` and `regression_coefficient_name = "condition"` in `dataset$contrasts` ([sample_metadata.R L784-L799](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L784-L799)); `limma_wrapper()` accepts arbitrary model matrices/contrasts ([stats_differential_abundance.R L544-L554](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L544-L554)) and the custom-limma vignette documents a formula-to-matrix workflow ([custom_limma.md L127-L158](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/custom_limma.md#L127-L158)). 

I then searched the whole tree for assumption documentation (`assum`, `normally distributed`, `homoscedastic`, `distributional`, `gaussian`, `variance assumption`, `mean zero`) and found no statement of the models' distributional or design assumptions or of the implications of violating them; the only hits are unrelated (e.g. `export_stats_genesummary.Rd` about a gene-summary statistic, and an intro note on MSqRob foldchange density). No assumption test exists either. The verdict is supported. Note the report's citation to `custom_limma.md` L127-L158 was only partly read in the session (the reviewer displayed L95-L135 via `nl` and confirmed `makeContrasts`/`limma_wrapper` via grep), but the file was opened at the cited region and the cited content was visible, so the evidence was not "never opened".

- [dea() signature and dispatch](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L136-L140)
- [add_contrast stores model_matrix and sample table](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L784-L799)

## 2. DEA-STD-OUTPUT: confirmed

The report gives ✓ and notes the msempire exception. I verified the result-table assembly adds `peptides_used_for_dea`, `signif`, `signif_threshold_qvalue`, `signif_threshold_log2fc` and `contrast` ([dea.R L319-L331](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L319-L331)). The limma-based algorithms return `foldchange.log2` (coefficient), `tstatistic`, `standarderror`, `standarddeviation`, `effectsize` computed from posterior variances ([stats_differential_abundance.R L147-L156](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L147-L156) for eBayes, L236-L245 for DEqMS, L291-L300 for limpa), and msqrob/msqrobsum return `standarderror = se` and `standarddeviation = sigma_post` ([stats_differential_abundance.R L462-L469](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L462-L469)). MS-EmpiRe returns `tstatistic = NA` and `standarderror = NA` with the `TODO: proper standarderror computation` comment ([stats_differential_abundance.R L368-L372](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L368-L372)). The report's reading that "number of observations per feature" is the per-protein peptide count (`peptides_used_for_dea`) is a defensible proteomics-specific reading. No counter-evidence: the tool does include coefficients, SEs and counts.

- [eBayes result columns incl. standarderror](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L147-L156)
- [result assembly with peptides_used_for_dea](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L319-L331)

## 3. DEA-UNB-MULTIPLE: confirmed

The report's ✗ is that FDR is controlled/documented but the influence of imputed values on test statistics is not documented. I verified `adjust.method = "fdr"` in the topTable calls for eBayes ([L144](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L144-L144)), DEqMS ([L224](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L224-L224)) and limpa ([L288](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L288-L288)), plus DEqMS's recomputed `qvalue = p.adjust(..., "fdr")` ([L233](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L233-L233)) and the q-value threshold documented in the user guide ([userguide.md L246-L247](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L246-L247)). I searched for an imputation module feeding DEA and found none (imputation is a roadmap item, [README.md L274](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/README.md#L274-L274); the only imputation code is in `plot_variance_explained.R` for QC sample-metadata columns, not for DEA input). The code does acknowledge imputed values can be present upstream ([filter_peptides.R L280](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L280-L280), [L808-L809](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L808-L809)) and there is no documentation of how such values influence test statistics. Confirmed.

- [FDR adjustment in topTable calls](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L144-L144)
- [code acknowledging possible imputed upstream values](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L280-L280)

## 4. DEA-PRV-INPUT: confirmed

The report's ✗ is that results link to the contrast and model but not to the input intensity values. I verified each result row carries `contrast` and `dea_algorithm` ([dea.R L326-L331](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L326-L331)) and the model/contrast spec is retained in `dataset$contrasts` ([sample_metadata.R L784-L799](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L784-L799)). The choice of intensity column is only logged to the console ([dea.R L195-L196](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L195-L196)) and the per-contrast ExpressionSets are written to disk only when `output_dir_for_eset` is supplied ([dea.R L235-L238](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L235-L238)). The result rows themselves carry a peptide count but no column pointer or values. Confirmed as a design/provenance gap, not a defect.

- [intensity-column choice logged only](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L195-L196)
- [optional ExpressionSet dump](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L235-L238)

## 5. DEA-STD-TEST: confirmed

The report's ✗ is that no exact-relationship or simulated parameter-recovery tests exist (RE7.0/RE7.1, G5.6), and that the DEA test files call a removed API. I confirmed there are only three DEA testthat files. `test_dea_reproducibility.R` checks run-to-run reproducibility and calls `msdap::de_interface_ebayes`, `msdap::eset_from_peptides_to_proteins` and passes `input_intensities_are_log2` to `de_msqrobsum_msqrob()`/`de_msempire()` — none of which exist in `R/` at this commit ([test_dea_reproducibility.R L9-L11](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_dea_reproducibility.R#L9-L11); verified `de_interface_ebayes`/`eset_from_peptides_to_proteins`/`input_intensities_are_log2` absent from R/). `test_pipeline-vs-msqrob.R` and `test_pipeline-vs-msempire.R` compare against the reference MSqRobSum/MS-EmpiRe implementations on real example data (peptides.txt.gz) and assert equality within 10^-3/10^-2 ([test_pipeline-vs-msqrob.R L114-L117](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msqrob.R#L114-L117), [test_pipeline-vs-msempire.R L83-L86](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msempire.R#L83-L86)); both call `dea(..., algo_de = ...)`, which is not a parameter of `dea()` at this commit ([test_pipeline-vs-msqrob.R L76](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msqrob.R#L76-L76), [test_pipeline-vs-msempire.R L49](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msempire.R#L49-L49)). A search for `simulat`/`recover`/`noiseless`/`ground truth`/`true coefficient` across the testthat suite returned no recovery or exact-relationship test. The verdict rests on the absence of recovery tests (design gap); the stale-API mention is supporting detail, not the basis. Confirmed.

- [stale reproducibility test calling missing functions](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_dea_reproducibility.R#L9-L11)
- [equivalence assertions vs MSqRobSum reference](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msqrob.R#L114-L117)

## 6. DEA-UNC-REPORT: confirmed

The report's ✗ is that uncertainty is returned but not documented, and msempire lacks SE. I verified the SE/SD/effectsize columns are computed for the limma-based algorithms and msqrob/msqrobsum ([stats_differential_abundance.R L147-L156](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L147-L156), [L462-L469](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L462-L469)). I searched the man pages and docs for `standarderror`/`standard deviation`/`standard error` and found them only as echoed column names in a vignette output ([custom_limma.md L178-L179](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/custom_limma.md#L178-L179)) and as the `TODO` in de_msempire.Rd ([L23](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/de_msempire.Rd#L23-L23)). The custom-DEA contract lists only `protein_id|pvalue|qvalue|foldchange.log2|dea_algorithm` ([custom_norm_dea.md L178-L190](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/custom_norm_dea.md#L178-L190)) and no degrees of freedom are reported. So the columns are returned but not documented; the criterion also asks for degrees of freedom, which are absent. Confirmed.

- [SE/SD computation with cited formulas](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L147-L156)
- [documented result contract without uncertainty columns](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/custom_norm_dea.md#L178-L190)

## 7. differential-expression testing: confirmed

`dea()` exists with signature `dea(dataset, qval_signif, fc_signif, dea_algorithm, rollup_algorithm, output_dir_for_eset)` ([dea.R L140](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L140-L140)), iterates `dataset$contrasts`, and dispatches to the requested algorithms per contrast ([dea.R L255-L267](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L255-L267)). It is documented in `man/dea.Rd` \value ([L29-L31](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/dea.Rd#L29-L31)) and used in the DEA vignette ([differential_expression_analysis.Rmd L77-L78](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/differential_expression_analysis.Rmd#L77-L78)). It does what the label says.

## 8. moderated t-test (limma or equivalent): confirmed

`de_ebayes()`, `de_deqms()` and `de_limpa()` all exist. `de_ebayes()` calls `limma::eBayes(lmFit(...))` and `topTable` ([stats_differential_abundance.R L142-L156](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L142-L156)); `de_deqms()` applies DEqMS's `spectraCounteBayes` ([L217-L245](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L217-L245)); `de_limpa()` uses limpa's DPC then `limma::eBayes` ([L282-L300](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L282-L300)). All are documented with primary references in `man/dea_algorithms.Rd` ([L12-L19](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/dea_algorithms.Rd#L12-L19)) and `doc/intro.md` ([L208-L224](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/intro.md#L208-L224)). They do what the label says (limma's moderated t-statistic, or an equivalent proteomics extension).

## 9. linear or mixed-effects models: confirmed

`limma_wrapper()` accepts an arbitrary `model_matrix`, `limma::makeContrasts()` contrasts and an optional block variable ([stats_differential_abundance.R L544-L554](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L544-L554)); `de_msqrobsum_msqrob()` builds mixed-model formulas `expression ~ (1|condition) + (1|sample_id) + (1|peptide_id)` and logs them ([L423-L433](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L423-L433)). Both are documented in `doc/custom_limma.md` ([L127-L158](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/custom_limma.md#L127-L158)) and `doc/intro.md` ([L239-L252](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/intro.md#L239-L252)). Confirmed.

## 10. peptide-level models: confirmed

`de_msqrobsum_msqrob()` runs in peptide model mode when `use_peptide_model = TRUE` ([stats_differential_abundance.R L443-L446](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L443-L446)), and `dea()` dispatches `msempire` to `de_msempire(eset = eset_peptides, ...)` ([dea.R L260-L263](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L260-L263)). Both are documented in `man/dea_algorithms.Rd` ([L21-L23](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/dea_algorithms.Rd#L21-L23)). Confirmed.

## 11. permutation-based effect-size threshold estimation: confirmed

`dea_protein_background_foldchange_limits()` exists ([dea.R L371](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L371-L371)) and is triggered when `dea(fc_signif = NA)` ([dea.R L241-L245](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L241-L245)); it uses the permutation engine `permute_ab()` ([dea.R L432-L443](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L432-L443)). The feature is documented in `doc/intro.md` ("estimating foldchange thresholds", [L289-L309](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/intro.md#L289-L309)). The label is neutral and no existing row of the part (differential-expression testing, moderated t-test, linear/mixed-effects models, peptide-level models, Bayesian models) covers it, so it is not a duplicate. Confirmed.

# Not run

- Could not confirm at runtime that the stale test files fail, because the rules forbid installing or running the tool; only that they reference functions/parameters absent from the source at this commit.
- Internals of the wrapped external packages (limma, DEqMS, msEmpiRe, msqrobsum, limpa) were not reviewed; only msdap's own wrappers and how they use those packages were traced.
- R/report_as_rmarkdown.R was not read line by line, so it cannot be ruled out that the generated PDF/Excel report documents the result-table uncertainty columns beyond the vignette echo; searches over doc/, man/ and README found no such documentation.
