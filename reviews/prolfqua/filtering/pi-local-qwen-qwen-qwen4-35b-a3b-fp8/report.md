---
title: "prolfqua — Filtering: AI-assisted part review"
author: "review requester (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-08
qpda:
  schema: 1
  kind: review
  tool: prolfqua
  part: filtering
  components:
    - name: prolfqua
      repository: https://github.com/fgcz/prolfqua
      version: 2e5aca0ad442a849670ff4ea53c08882c1c2f038
      commit: 2e5aca0ad442a849670ff4ea53c08882c1c2f038
    - name: prolfquapp
      repository: https://github.com/prolfqua/prolfquapp
      version: ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
      commit: ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: FLT-STD-DOC
      verdict: "✓"
      reason: "Every offered filter states its rule in roxygen and man pages, and the peptide filter states its experiment-wide scope in a vignette; none implements a published method needing its own citation, and the package lists a primary reference. See 1."
    - criterion: FLT-UNB-LABELS
      verdict: "✓"
      reason: "No filter reads a group, factor or contrast label; group information enters only in post-test result selection. See 2."
    - criterion: FLT-PRV-RECORD
      verdict: "✗"
      reason: "prolfqua's LFQData filters record removed ids, rule and arguments in the analysis record, but the reader-level q-value and peptide-count filters in prolfquapp log only kept/dropped counts and are not recorded or recoverable. See 3."
    - criterion: FLT-STD-TEST
      verdict: "✗"
      reason: "Correctness against known results is tested for the peptide, q-value and FDR filters, but no test exercises the filters on zero-length input or all-NA rows. See 4."
  features:
    - label: filter by q-value or score
      status: found
      implementation: "prolfquapp::preprocess_DIANN(q_value = ) via diann_read_output(Lib.PG.Q.Value, PG.Q.Value); prolfquapp::preprocess_APB(q_values = ) via .apb_filter_q_values(); prolfquapp::preprocess_FP_PSM(purity_threshold = , PeptideProphetProb = ) and abundance_threshold in tidy_FragPipe_psm(); after analysis, ContrastsInterface$filter_significant(FDR_threshold = , diff_threshold = ) (reached from ProlfquDEAnalyse$filter_contrasts() and ProlfquDEAResultReader$significant())"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L225-L251; https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L123-L137; https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_APB.R#L144-L157; https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_FP_PSM.R#L194-L201; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsInterface.R#L173-L189"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/man/preprocess_APB.Rd#L29-L31; https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/man/preprocess_DIANN.Rd#L29; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/ContrastsInterface.Rd#L248-L262"
    - label: filter by number of peptides per protein
      status: found
      implementation: "LFQData$filter_proteins_by_peptide_count(threshold = , parent = , child = ) (threshold defaults to config$min_peptides_protein); prolfquapp::filter_by_peptide_count(data, protein_col, peptide_col, nr_peptides) called by the readers, driven by the processing option nr_peptides (ProlfquAppConfig$nr_peptides, run_make_yaml(nr_peptides = ), preprocess_software(nr_peptides = )); ProteinAnnotation$filter_by_nr_children() returns an id subset used for plots only, by the package's own right-join invariant"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L278-L316; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_data_setup.R#L471-L488; https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/filter_by_peptide_count.R#L34-L53; https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AppConfiguration.R#L62-L66; https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_ProteinAnnotation.R#L293-L300"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/LFQData.Rd#L382-L410; https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/man/filter_by_peptide_count.Rd#L21-L38; https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L174"
    - label: filter by detection count across all samples
      status: not found
    - label: filter by detection count per group
      status: not found
  new_features:
    - label: "filter by intensity threshold (values below a threshold set to missing, features left without any observed value removed)"
      implementation: "LFQData$remove_small_intensities(threshold = ), called by prolfquapp readers after build_lfqdata()"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L255-L277"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/LFQData.Rd#L358-L379"
    - label: "filter by decoy or contaminant identifier pattern"
      implementation: "LFQData$remove_decoys(), LFQData$remove_contaminants() (patterns from config$pattern_decoys / config$pattern_contaminants unioned with built-in prefixes); build_contrast_analysis() drops decoys automatically when config$pattern_decoys is set"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L317-L341; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/build_contrast_analysis.R#L274-L283"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/LFQData.Rd#L412-L429; https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L180-L181"
  defects:
    - summary: "The FragPipe and APB readers count peptides per protein before their own score/q-value and peptide-count filters, so the exp_nr_children column handed to ProteinAnnotation can overstate peptides per protein relative to the filtered quant, while the filter's documentation states that annotation and the logged summary follow the filtered quant automatically."
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_FP_PSM.R#L198-L201 and https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_FP_PSM.R#L267-L272 versus https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/filter_by_peptide_count.R#L9-L17"
  not_run:
    - "Nothing was installed or executed: no tests, examples, vignettes or CLI runs, so all claims rest on reading source, tests and documentation."
    - "Binary and large fixtures (inst/application/**, tests/testthat/testdata/apb_diann.h5ad) were not opened; reader filters were judged from code and the assertions written against those fixtures."
    - "The contents of the analysis record JSON written by prolfqua::write_record() were not inspected beyond the code that builds it and the tests that assert its tables."
    - "Whether the logger output of prolfquapp readers is persisted to a file in a real deployment was not established; only route_messages_to_logger() and the appender call sites in this repository were read."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: prolfqua
> Part: filtering
> Components, each to be cloned at the given version:
> - prolfqua: https://github.com/fgcz/prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038
> - prolfquapp: https://github.com/prolfqua/prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin (`<repository>/skills/qpda-review`, no commit recorded).

# Method

- Components cloned: prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038, prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
- Commands run, verbatim, with their exit status (all exit 0 unless noted):
  - `git init -q src/prolfqua && git -C src/prolfqua fetch -q --depth 1 https://github.com/fgcz/prolfqua 2e5aca0ad442a849670ff4ea53c08882c1c2f038 && git -C src/prolfqua checkout -q --detach FETCH_HEAD && git -C src/prolfqua rev-parse HEAD`
  - `git init -q src/prolfquapp && git -C src/prolfquapp fetch -q --depth 1 https://github.com/prolfqua/prolfquapp ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6 && git -C src/prolfquapp checkout -q --detach FETCH_HEAD && git -C src/prolfquapp rev-parse HEAD`
  - `ls src/prolfqua/R`, `ls src/prolfqua/tests/testthat`, `ls src/prolfquapp/R`, `ls src/prolfquapp/tests/testthat`, `ls src/prolfquapp/man`
  - `grep -rn "filter" src/prolfqua/NAMESPACE src/prolfquapp/NAMESPACE`
  - `grep -rln "filter" src/prolfqua/R src/prolfqua/vignettes src/prolfqua/man src/prolfquapp/R src/prolfquapp/vignettes src/prolfquapp/man`
  - `nl -ba src/prolfqua/R/LFQData.R` (several ranges), `nl -ba src/prolfqua/R/tidyMS_data_setup.R`, `nl -ba src/prolfqua/R/Record.R`, `nl -ba src/prolfqua/R/record_accessors.R`, `nl -ba src/prolfqua/R/ContrastsInterface.R`, `nl -ba src/prolfqua/R/build_contrast_analysis.R`, `nl -ba src/prolfqua/R/AnalysisConfiguration.R`, `nl -ba src/prolfqua/R/LFQDataSummariser.R`, `nl -ba src/prolfqua/R/prolfqua-package.R`
  - `nl -ba src/prolfqua/man/LFQData.Rd`, `grep -n "filter_significant" -A14 src/prolfqua/man/ContrastsInterface.Rd`
  - `nl -ba src/prolfqua/tests/testthat/test-LFQData.R`, `... test-Record.R`, `... test-decoy-contaminant-lfqdata.R`, `... test-missing-nonfinite.R`, `... test-Contrasts.R`, `... test-subset-and-masking.R`
  - `nl -ba src/prolfquapp/R/filter_by_peptide_count.R`, `... preprocess_DIANN.R`, `... preprocess_APB.R`, `... preprocess_FP_PSM.R`, `... R6_AppConfiguration.R`, `... R6_ProteinAnnotation.R`, `... R6_DEAnalyse.R`, `... R6_DEAReportGenerator.R`, `... cmd_helpers.R`, `... logging_setup.R`, `... aggregation_IBAQ.R`
  - `nl -ba src/prolfquapp/man/filter_by_peptide_count.Rd`, `... preprocess_DIANN.Rd`, `... preprocess_APB.Rd`
  - `nl -ba src/prolfquapp/tests/testthat/test-filter_by_peptide_count.R`, `... test-preprocess_APB.R`, `... test-preprocess_DIANN-empty.R`, `... test-single-filtering-path.R`, `... test-validate-group-coverage.R`
  - `nl -ba src/prolfquapp/vignettes/Grp2Analysis_V2_R6.qmd`
  - `grep -rniE "detected|detection count|min_valid|min_detection|valid_values|n_valid" src/prolfqua/R src/prolfquapp/R` (no detection-count filter found)
  - `grep -rn "remove_small_intensities\|filter_proteins_by_peptide_count\|filter_by_peptide_count\|filter_significant" src/prolfqua/tests src/prolfquapp/tests | grep -iE "empty|0, |0L)|all_na|NA_real_|zero"` (exit 1: no match, i.e. no edge-case test on the filters)
  - `grep -rn "Wolski\|doi" src/prolfqua/DESCRIPTION src/prolfqua/R/prolfqua-package.R src/prolfqua/README.Rmd`
  - `pi --version`
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

prolfqua filters data on two documented axes: reader-side identification q-values/scores in prolfquapp's readers, and a minimum number of distinct peptides per protein in both packages; prolfqua adds an intensity-threshold filter and decoy/contaminant-pattern removal on its `LFQData` container. Documentation and unbiasedness are sound — every offered filter states its rule, and no filter reads group labels — but the provenance criterion fails because the reader-level filters that do the actual dropping in the documented prolfquapp workflow only log kept/dropped counts instead of recording what was removed, and the edge-condition criterion fails because none of the filters is tested on zero-length or all-`NA` input.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| FLT-STD-DOC | ✓ | Each filter states its rule in roxygen and man pages; the peptide filter also states its experiment-wide scope in a vignette; no offered filter implements a published method, and the package lists Wolski et al. (2023) as its primary reference. See 1. |
| FLT-UNB-LABELS | ✓ | No filter's signature or body takes a group, factor or contrast label. See 2. |
| FLT-PRV-RECORD | ✗ | prolfqua's `LFQData` filters record removed ids, rule and arguments and leave the input unchanged; the prolfquapp reader filters (q-value, peptide count) log only counts and are not in the record. See 3. |
| FLT-STD-TEST | ✗ | Correctness against known results is tested for the peptide, q-value and FDR filters; zero-length and all-`NA` edge cases for those filters are not tested. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| filter by q-value or score | found | [`preprocess_DIANN(q_value = )` / `diann_read_output()`](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L123-L137), [`preprocess_APB(q_values = )`](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_APB.R#L144-L157), [`preprocess_FP_PSM(purity_threshold, PeptideProphetProb)`](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_FP_PSM.R#L194-L201), and after analysis [`ContrastsInterface$filter_significant()`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsInterface.R#L173-L189); [documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/man/preprocess_APB.Rd#L29-L31) |
| filter by number of peptides per protein | found | [`LFQData$filter_proteins_by_peptide_count()`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L278-L316) and [`prolfquapp::filter_by_peptide_count()` behind the `nr_peptides` option](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/filter_by_peptide_count.R#L34-L53); [documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L174) |
| filter by detection count across all samples | not found | |
| filter by detection count per group | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| filter by intensity threshold (values below a threshold set to missing, features left without any observed value removed) | [`LFQData$remove_small_intensities(threshold = )`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L255-L277) |
| filter by decoy or contaminant identifier pattern | [`LFQData$remove_decoys()`, `LFQData$remove_contaminants()`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L317-L341) |

On the two "not found" rows: I searched both repositories' `R/`, `man/`, `vignettes/`, `NEWS.md` and `AGENTS.md` for a rule keyed on the number of samples in which a feature is observed. Nothing offers one. The closest things are (a) `LFQData$remove_small_intensities()`, whose rule is an intensity threshold, with feature removal only as a side effect for features left with no observed value, and (b) `LFQDataSummariser$missingness_per_group()` and friends, which count missingness per condition but only return tables and plots. Per-group detection filtering (e.g. "detected in at least one group") appears nowhere; detection in a group is instead modelled (`firth`, `binomial_nested`, `hurdle_nested`) rather than filtered on.

# Details

## 1. FLT-STD-DOC: filters documented with their rule

The peptide-count filter is documented twice over. prolfqua's man page states the rule and its arguments ("remove parents (e.g. proteins) with fewer than `threshold` distinct children (e.g. peptides) ... a hierarchy with one level is an error") and names the default; prolfquapp's `filter_by_peptide_count` man page states the counting rule, that repeats do not inflate the count and that the call is a no-op at `nr_peptides <= 1`. The prolfquapp workflow vignette adds the scope that matters for interpretation: the filter "is experiment-wide: a protein is kept only when it is supported by that many distinct peptides across all samples taken together, not per sample."

The identification-score and q-value filters are documented at their entry points: `preprocess_APB` states per-layer thresholds and that "an observation is kept when its value is below the threshold. A threshold for a layer the file does not carry is not applied"; `preprocess_DIANN` documents `q_value` as the q-value threshold (the code applies it to both `Lib.PG.Q.Value` and `PG.Q.Value`, which `diann_read_output` documents separately); the FragPipe reader documents `purity_threshold` and `PeptideProphetProb`. `LFQData$remove_small_intensities()` documents its rule ("set intensities below `threshold` to NA (some software reports missing values as 0) and drop features left without any intensity", default 4), and the Comparing2Groups vignette explains it in words. Post-analysis, `ContrastsInterface$filter_significant()` documents its symmetric/one-sided effect rule.

None of these filters implements a published method that would need its own primary citation — they are counts, thresholds and pattern matches over columns the quantification software supplies — so G1.0 is met at package level by the prolfqua citation (Wolski et al. 2023, J Proteome Res) plus the `@srrstats {G1.0}` note in the package doc. One clarity gap I noted but did not treat as unmet: the default `threshold = 4` of `remove_small_intensities()` is given without stating on which intensity scale it applies.

- [peptide-count filter, man page](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/LFQData.Rd#L382-L410)
- [intensity-threshold filter, man page](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/LFQData.Rd#L358-L379)
- [prolfquapp peptide filter, man page](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/man/filter_by_peptide_count.Rd#L21-L38)
- [scope of the peptide filter, vignette](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L174)
- [q-value filter arguments, man page](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/man/preprocess_APB.Rd#L29-L31)
- [FDR/effect filter, man page](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/ContrastsInterface.Rd#L248-L262)
- [primary reference and srrstats G1.0/G1.3 claims](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/prolfqua-package.R#L167-L174)

## 2. FLT-UNB-LABELS: filters do not use group labels

I read each filter's signature and body. `LFQData$filter_proteins_by_peptide_count(threshold, parent, child)` and the internal `filter_proteins_by_peptide_count(pdata, config, parent, child, threshold)` count distinct children per parent over the whole table; no factor column is read. `LFQData$remove_small_intensities(threshold)` compares the response value per row. `prolfquapp::filter_by_peptide_count(data, protein_col, peptide_col, nr_peptides)` likewise. The reader filters select rows on `Lib.PG.Q.Value`/`PG.Q.Value`, on `q_values` layers, or on `Purity`/`Probability` — row-level scores, not group membership. `LFQData$remove_decoys()`/`remove_contaminants()` match identifier patterns. The one place a group enters is `ContrastsInterface$filter_significant()`, which thresholds the contrast FDR and effect column after the test; that is result selection, not a pre-analysis filter, and prolfquapp documents it as such (FDR interpretation in the workflow vignette).

Because no offered filter is group-aware, the consequence the criterion asks about (independent filtering, documentation of a group-aware rule) does not arise, and the tool makes no group-aware filtering claim.

- [`filter_proteins_by_peptide_count` method](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L287-L316)
- [internal count-and-filter, no group input](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_data_setup.R#L471-L488)
- [`remove_small_intensities` body](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L260-L277)
- [prolfquapp peptide filter body](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/filter_by_peptide_count.R#L34-L53)
- [DIA-NN q-value filter body](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L123-L137)
- [post-test FDR filter](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsInterface.R#L173-L189)

## 3. FLT-PRV-RECORD: what is recorded, and what only is logged

prolfqua's side of this is solid. Each `LFQData` filter derives a new object and records the removal into the analysis `Record`: `.remove_rows()` records the removed top-level ids with a reason string, `remove_small_intensities()` records both "values set to NA" (with counts, ids and the response column) and "features removed", and `filter_proteins_by_peptide_count()` records the removed parents with the rule text ("protein_Id with fewer than 2 peptide_Id"). Every step also stores the call and its arguments (`threshold`, `parent`, `child`), the package versions and the parent steps. `settings()` and `provenance()` expose those tables and `write_record()` writes them as JSON; prolfquapp's report generator writes that JSON next to the result workbook. The methods are functional — the input object is unchanged — so removed rows remain available from the input, and the tests assert exactly this (`provenance()` of the original is empty, the original data identical).

The gap is on the prolfquapp side, where the filters that do the dropping in the documented workflow live and where no record exists yet. `filter_by_peptide_count()` reports only aggregate counts through `logger::log_info()` ("kept 40 / 55 proteins (dropped 15)"), not the dropped identifiers, and it is called on the reader's long table before `prolfqua::build_lfqdata()`, i.e. before any `LFQData` or `Record` exists. `.apb_filter_q_values()` and `diann_read_output()` likewise only log kept/dropped counts (or drop rows silently, in DIA-NN's case) and the reader aborts with a message when everything is filtered out. The dropped rows are not stored in the returned `lfqdata`/`protein_annotation`, so which observations a q-value or peptide-count filter removed cannot be recovered from the output; only the parameter is traceable, in the YAML config and in the report's parameter table ("Minimum peptides per protein (experiment-wide)"). Since the criterion asks that every removed value, feature or sample be recorded with the rule that removed it and be recoverable, and the tool's main documented path removes rows exactly this way, the verdict is ✗ even though prolfqua's own filters satisfy it.

- [`.derive` / `.remove_rows` recording](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L61-L75)
- [`remove_small_intensities` records values and features](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L260-L277)
- [record event types](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/Record.R#L7-L18)
- [`Record$record()` stores ids, reason, n, response](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/Record.R#L82-L112)
- [`settings()` / `provenance()` documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/record_accessors.R#L3-L39)
- [record written with the results](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L181-L187)
- [peptide filter logs counts only](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/filter_by_peptide_count.R#L44-L53)
- [APB q-value filter logs counts only](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_APB.R#L144-L157)
- [tests asserting the record for prolfqua filters](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-Record.R#L93-L167)

## 4. FLT-STD-TEST: correctness yes, edge conditions no

Correctness against known results (G5.4) is covered. prolfqua's test recomputes distinct peptides per protein and asserts every kept protein reaches the threshold, checks that a stricter threshold keeps a subset, that peptide-level modelling gives the same protein set, and that a one-level hierarchy and an unknown child column raise classed errors. prolfquapp's test builds small tables with known distinct-peptide counts and asserts exactly which proteins survive at thresholds 1, 2 and 3, including the "repeats do not inflate the count" case; its threshold validator is tested against `0`, `-1`, `1.5`, `NA`, `"abc"`, `c(1,2)`, `Inf`, `-Inf`, `NaN` and `1e30`. The APB reader's q-value filter is tested against a fixture with known per-precursor and per-protein-group q-values and asserts the exact surviving peptide set, that a threshold for an absent layer is not applied, and that an empty result raises. `filter_significant()` is tested on a hand-built contrast table with known FDR and effect values, including `NA` handling and the one-sided directional backend.

The edge conditions the criterion cites are not covered for these filters. A grep over both test suites for any of `remove_small_intensities`, `filter_proteins_by_peptide_count`, `filter_by_peptide_count` or `filter_significant` combined with an empty/zero-row or all-`NA` input returns nothing: no filter is called on zero-length data (G5.8a) or on data whose response column is entirely `NA` (G5.8c). The empty-input and all-`NA`-response tests that do exist (`test-missing-nonfinite.R`) target `build_contrast_analysis()` and the model layer, not the filters, and the reader tests cover only the "everything was filtered out" abort. Half the criterion is therefore met and the verdict is ✗.

- [peptide-count filter tests](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-LFQData.R#L41-L76)
- [prolfquapp peptide filter tests, known counts](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-filter_by_peptide_count.R#L3-L34)
- [threshold validation edge cases](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-filter_by_peptide_count.R#L44-L56)
- [q-value filter against known fixture values](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-preprocess_APB.R#L60-L77)
- [FDR/effect filter tested on known values](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-Contrasts.R#L423-L446)
- [empty-input and all-NA tests exist only for the model layer](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-missing-nonfinite.R#L59-L100)

# Defects noticed

- The FragPipe reader counts distinct peptides per protein inside `tidy_FragPipe_psm()` before applying its own `Purity`/`Probability` filter, and `preprocess_FP_PSM()` then takes that count (`nrPeptides_exp`) from the parse result and hands it to `ProteinAnnotation` as `exp_nr_children` before calling `filter_by_peptide_count()`; the APB reader likewise counts `nrPEP` before `filter_by_peptide_count()`. The `filter_by_peptide_count()` documentation states that the annotation, the logged protein summary and IBAQ all follow the filtered quant automatically; for the *set* of proteins this holds (and is tested), but the carried peptide *count* column can overstate peptides per protein relative to the filtered quant. See [count before score filter](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_FP_PSM.R#L198-L201), [count taken before the peptide filter](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_FP_PSM.R#L267-L272), [the documented invariant](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/filter_by_peptide_count.R#L9-L17). This does not change any verdict.

# Not run

- Nothing was installed or executed: no tests, examples, vignette rendering or CLI runs, so all claims rest on reading source, tests and documentation.
- Binary and large fixtures (`inst/application/**`, `tests/testthat/testdata/apb_diann.h5ad`) were not opened; reader filters were judged from code and from the assertions written against those fixtures.
- The contents of the JSON written by `prolfqua::write_record()` were not inspected beyond the code that builds it and the tests asserting its tables.
- Whether prolfquapp's logger output is persisted to a file in a real deployment was not established; only `route_messages_to_logger()` and the in-repo call sites were read.
- The skill repository's commit was not identified (local plugin directory), so the Skill section names the path only.