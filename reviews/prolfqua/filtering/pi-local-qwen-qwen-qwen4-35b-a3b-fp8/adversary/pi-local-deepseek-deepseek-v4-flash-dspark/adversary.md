---
title: "prolfqua — Filtering: adversary review"
author: "review requester (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-08
qpda:
  schema: 1
  kind: adversary
  tool: prolfqua
  part: filtering
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: FLT-STD-DOC
      outcome: "confirmed"
      reason: "Every filter's rule is documented in roxygen/man pages and the workflow vignette, none of the offered filters implements a published method needing its own citation, and the package lists Wolski et al. (2023) as its primary reference, so G1.0 is met at package level. See 1."
    - criterion: FLT-UNB-LABELS
      outcome: "confirmed"
      reason: "None of the offered filters reads a group, factor or contrast label; group information enters only via post-test result selection in ContrastsInterface$filter_significant(), so the criterion is met without the group-aware consequence arising. See 2."
    - criterion: FLT-PRV-RECORD
      outcome: "confirmed"
      reason: "prolfqua's LFQData filters record removed ids, rule and arguments in the analysis Record, but the prolfquapp reader-level q-value and peptide-count filters that do the dropping in the documented workflow log only counts and are not recoverable from the output, so the verdict holds. See 3."
    - criterion: FLT-STD-TEST
      outcome: "confirmed"
      reason: "Correctness is tested for the peptide, q-value and FDR filters, but all-missing-rows input is untested for every filter and empty-input is exercised only as the DIA-NN 'everything filtered out' abort, not for the other filters; the report's blanket claim that no filter is called on zero-length data is slightly overstated (test-preprocess_DIANN-empty.R does do so), yet the criterion is not fully met. See 4."
  feature_checks:
    - label: "filter by q-value or score"
      outcome: "confirmed"
      reason: "preprocess_DIANN(q_value=), preprocess_APB(q_values=), tidy_FragPipe_psm(purity_threshold, PeptideProphetProb, abundance_threshold) and ContrastsInterface$filter_significant() all exist at the pinned commits and filter as the label says. See 5."
    - label: "filter by number of peptides per protein"
      outcome: "confirmed"
      reason: "LFQData$filter_proteins_by_peptide_count() and prolfquapp::filter_by_peptide_count() exist, are driven by config$min_peptides_protein / the nr_peptides option, and are documented. See 6."
    - label: "filter by intensity threshold (values below a threshold set to missing, features left without any observed value removed)"
      outcome: "confirmed"
      reason: "LFQData$remove_small_intensities() exists at LFQData.R#L255-L277, is called by the prolfquapp readers after build_lfqdata(), and is documented; no existing filtering row covers it. See 7."
    - label: "filter by decoy or contaminant identifier pattern"
      outcome: "confirmed"
      reason: "LFQData$remove_decoys()/remove_contaminants() exist and filter on config$pattern_decoys/pattern_contaminants, and build_contrast_analysis() drops decoys when pattern_decoys is set; no existing filtering row covers it. See 8."
  not_run:
    - "No tool code was executed; all checks rest on reading the source, tests and documentation at the pinned commits."
    - "The binary/large fixtures (inst/application/**, tests/testthat/testdata/apb_diann.h5ad) were not opened; APB reader behaviour was judged from code and from the assertions written against those fixtures."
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

# Method

- Components cloned: prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038, prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6 (both verified at the pinned commit by `rev-parse HEAD`).
- Session read: the reviewer ran only read-only inspection (`git clone`/`fetch`, `ls`, `grep`, `nl -ba ... | sed`, `head`, `sed -n`, `grep -A`) over the skill references and the two clones, plus `pi --version`; it never installed or executed the tool. It opened the skill's `report-template.md`, `partlist.yaml` and `standards/general.md`, and the source/tests/man/vignette files listed in the report's Method section. It closed by writing `report.md` and validating its YAML with `python3`/`ruby`.
- Prompt check: passed, quoted from input/prompt_check.txt: "passed: the session's first user message equals the rendered prompt".

# Headline

All four verdicts survive adversarial re-checking: the two ✓ verdicts (documentation, unbiasedness) are supported by the source at the pinned commits, and the two ✗ verdicts (provenance, edge-case testing) hold because the documented prolfquapp path drops rows through reader-level filters that only log counts, and because the filters are not exercised on all-missing-rows input. All four feature checks (two found features, two proposed new features) are confirmed; I found no false feature claims. One factual overstatement in the FLT-STD-TEST reason (that no filter is ever called on zero-length input) is noted but does not change the verdict.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| FLT-STD-DOC | ✓ | confirmed | Each filter's rule is documented; no published-method filter; package-level G1.0 reference present. See 1. |
| FLT-UNB-LABELS | ✓ | confirmed | No filter reads a group/factor/contrast label. See 2. |
| FLT-PRV-RECORD | ✗ | confirmed | Reader-level filters log counts only, not recoverable; prolfqua-side filters do record. See 3. |
| FLT-STD-TEST | ✗ | confirmed | Correctness tested, but all-missing-rows untested and empty-input tested only for the DIA-NN abort. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| filter by q-value or score | confirmed | Reader q-value/score filters and post-test filter_significant all exist and filter as labelled. See 5. |
| filter by number of peptides per protein | confirmed | Both the LFQData method and the prolfquapp reader filter exist and are driven by the documented options. See 6. |
| filter by intensity threshold (new) | confirmed | remove_small_intensities exists, is called after build_lfqdata, is documented, and no existing row covers it. See 7. |
| filter by decoy or contaminant identifier pattern (new) | confirmed | remove_decoys/remove_contaminants exist and filter on identifier patterns; build_contrast_analysis drops decoys when configured. See 8. |

# Details

## 1. FLT-STD-DOC: filters documented with their rule

I re-read every filter the report names. `LFQData$filter_proteins_by_peptide_count()` (LFQData.R#L278-L316) documents the rule, the default `config$min_peptides_protein` and the one-level-hierarchy error; the man page (LFQData.Rd#L382-L410) matches. `prolfquapp::filter_by_peptide_count()` (filter_by_peptide_count.R#L1-L53) documents the distinct-count rule, the no-op at `nr_peptides <= 1`, and the "annotation, logged summary and IBAQ follow the filtered quant" invariant; its man page (filter_by_peptide_count.Rd#L21-L38) matches, and the vignette (Grp2Analysis_V2_R6.qmd#L174) states the experiment-wide scope. The identification-score filters are documented at their entry points: `preprocess_APB` (preprocess_APB.Rd#L29-L31) states the per-layer threshold rule and the "absent layer not applied" behaviour; `preprocess_DIANN` (preprocess_DIANN.Rd#L29) documents `q_value`; `tidy_FragPipe_psm` (preprocess_FP_PSM.R#L149-L162) documents `purity_threshold`, `PeptideProphetProb` and `abundance_threshold`. `remove_small_intensities` (LFQData.Rd#L358-L379) documents its rule, and `filter_significant` (ContrastsInterface.Rd#L250-L262) documents the symmetric/one-sided effect rule.

None of these implements a published statistical method that would need its own primary citation — they are counts, thresholds and pattern matches over columns the quantification software supplies. G1.0 is met at package level: the DESCRIPTION lists Wolski as author, README.Rmd#L174 points to the J Proteome Res article (DOI 10.1021/acs.jproteome.2c00441), and prolfqua-package.R#L170-L171 carries the `@srrstats {G1.0}` claim. The report's one clarity gap (the default `threshold = 4` scale of `remove_small_intensities`) is a fair note, not an unmet criterion. Verdict confirmed.

- [LFQData.R#L278-L316](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L278-L316)
- [LFQData.Rd#L382-L410](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/LFQData.Rd#L382-L410)
- [filter_by_peptide_count.Rd#L21-L38](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/man/filter_by_peptide_count.Rd#L21-L38)
- [Grp2Analysis_V2_R6.qmd#L174](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L174)
- [preprocess_APB.Rd#L29-L31](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/man/preprocess_APB.Rd#L29-L31)
- [prolfqua-package.R#L167-L174](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/prolfqua-package.R#L167-L174)

## 2. FLT-UNB-LABELS: filters do not use group labels

I re-read each filter's signature and body. `LFQData$filter_proteins_by_peptide_count()` (LFQData.R#L287-L316) and the internal `filter_proteins_by_peptide_count()` (tidyMS_data_setup.R#L471-L488) count distinct children per parent over the whole table; no factor column is read. `remove_small_intensities()` (LFQData.R#L260-L277) compares the response value per row. `prolfquapp::filter_by_peptide_count()` (filter_by_peptide_count.R#L34-L53) likewise. The reader filters select rows on `Lib.PG.Q.Value`/`PG.Q.Value`, on `q_values` layers, or on `Purity`/`Probability` — row-level scores, not group membership. `remove_decoys()`/`remove_contaminants()` match identifier patterns. The only place a group enters is `ContrastsInterface$filter_significant()` (ContrastsInterface.R#L173-L189), which thresholds the contrast FDR and effect column after the test — result selection, not a pre-analysis filter. The group-counting helpers `missingness_per_group()` and friends (LFQDataSummariser.R#L100-L121) return tables and plots, not filters. No group-aware filtering claim is made. Verdict confirmed.

- [LFQData.R#L287-L316](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L287-L316)
- [tidyMS_data_setup.R#L471-L488](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_data_setup.R#L471-L488)
- [filter_by_peptide_count.R#L34-L53](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/filter_by_peptide_count.R#L34-L53)
- [ContrastsInterface.R#L173-L189](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsInterface.R#L173-L189)

## 3. FLT-PRV-RECORD: what is recorded, and what only is logged

prolfqua's side is solid. `.derive`/`.remove_rows` (LFQData.R#L61-L75) record the removed top-level ids with a reason string; `remove_small_intensities()` records both "values set to NA" and "features removed" (LFQData.R#L260-L277); `filter_proteins_by_peptide_count()` records the removed parents with the rule text (LFQData.R#L307-L313). `Record$record()` stores event, ids, reason, n and response (Record.R#L82-L112), with event types in `.RECORD_EVENTS` (Record.R#L7-L18), and `settings()`/`provenance()` expose them (record_accessors.R#L3-L39). The report generator writes the record JSON next to the workbook (R6_DEAReportGenerator.R#L181-L187), and test-Record.R#L93-L167 asserts the recording and that the original is unchanged.

The gap is on the prolfquapp side, where the documented workflow drops rows before any `LFQData`/`Record` exists. `filter_by_peptide_count()` (filter_by_peptide_count.R#L44-L52) logs only "kept X / Y proteins (dropped Z)" and returns the filtered table; `.apb_filter_q_values()` (preprocess_APB.R#L144-L157) logs only kept/dropped counts; `diann_read_output()` (preprocess_DIANN.R#L123-L137) drops rows with no count log at all. The readers call `filter_by_peptide_count` before `build_lfqdata()` (e.g. preprocess_DIANN.R#L264-L274), so the dropped ids are not in the returned `lfqdata`/`protein_annotation`. Only the parameter is traceable (config `nr_peptides`, and the report's "Minimum peptides per protein (experiment-wide)" row at R6_AppConfiguration.R#L65). Because the criterion asks that every removed value/feature/sample be recorded with the rule and be recoverable, the ✗ verdict holds. Verdict confirmed.

- [LFQData.R#L61-L75](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L61-L75)
- [Record.R#L82-L112](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/Record.R#L82-L112)
- [filter_by_peptide_count.R#L44-L52](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/filter_by_peptide_count.R#L44-L52)
- [preprocess_APB.R#L144-L157](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_APB.R#L144-L157)

## 4. FLT-STD-TEST: correctness yes, edge conditions incomplete

Correctness against known results (G5.4) is covered: test-LFQData.R#L41-L76 recomputes distinct peptides per protein and asserts every kept protein reaches the threshold; test-filter_by_peptide_count.R#L3-L34 asserts exactly which proteins survive at thresholds 1/2/3; test-preprocess_APB.R#L60-L77 asserts the exact surviving peptide set against a fixture with known q-values; test-Contrasts.R#L423-L446 tests `filter_significant()` on a hand-built contrast table. The `nr_peptides` threshold validator is tested against `0`, `-1`, `1.5`, `NA`, `"abc"`, `c(1,2)`, `Inf`, `-Inf`, `NaN` and `1e30` (test-filter_by_peptide_count.R#L44-L56).

The edge cases the criterion cites are not covered. No test feeds the filters all-`NA` rows (G5.8c): the all-NA tests that exist target the model layer (test-missing-nonfinite.R#L87-L100) and the zero-row test targets `build_contrast_analysis()` (test-missing-nonfinite.R#L59-L67), not the filters. For empty input (G5.8a), the only filter-level exercise is test-preprocess_DIANN-empty.R#L1-L39, which passes a header-only DIA-NN report and expects `preprocess_DIANN` to abort with "DIA-NN report contains no rows after filtering". This is a real zero-length-input test of the DIA-NN reader filter, so the report's YAML reason ("no test exercises the filters on zero-length input") is slightly overstated; the report itself acknowledges this test as the "everything was filtered out" abort. The peptide-count, intensity-threshold and FDR filters are not exercised on empty input, and no filter is exercised on all-`NA` rows, so the criterion is not fully met and the ✗ verdict stands. Verdict confirmed (with the noted overstatement).

- [test-LFQData.R#L41-L76](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-LFQData.R#L41-L76)
- [test-filter_by_peptide_count.R#L3-L56](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-filter_by_peptide_count.R#L3-L56)
- [test-preprocess_DIANN-empty.R#L1-L39](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-preprocess_DIANN-empty.R#L1-L39)
- [test-missing-nonfinite.R#L59-L100](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-missing-nonfinite.R#L59-L100)

## 5. filter by q-value or score

The implementation exists at the pinned commits and matches the label. `diann_read_output()` (preprocess_DIANN.R#L123-L137) filters on `Lib.PG.Q.Value` and `PG.Q.Value`, and `preprocess_DIANN()` (preprocess_DIANN.R#L225-L242) passes `q_value` to both. `preprocess_APB()` (preprocess_APB.R#L53-L76) filters via `.apb_filter_q_values()` (preprocess_APB.R#L144-L157) over the `q_values` layers. `tidy_FragPipe_psm()` (preprocess_FP_PSM.R#L158-L201) filters on `Purity`, `Probability` and `abundance_threshold`. Post-analysis, `ContrastsInterface$filter_significant()` (ContrastsInterface.R#L173-L189) is reached from `ProlfquDEAnalyse$filter_contrasts()` (R6_DEAnalyse.R#L187-L192) and `ProlfquDEAResultReader$significant()` (R6_DEAResultReader.R#L148-L153). Documentation links are correct. Feature confirmed.

- [preprocess_DIANN.R#L123-L137](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L123-L137)
- [preprocess_FP_PSM.R#L194-L201](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_FP_PSM.R#L194-L201)
- [ContrastsInterface.R#L173-L189](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsInterface.R#L173-L189)

## 6. filter by number of peptides per protein

Both implementations exist and are documented. `LFQData$filter_proteins_by_peptide_count()` (LFQData.R#L287-L316) defaults `threshold` to `config$min_peptides_protein` (AnalysisConfiguration.R#L78, default 2), and `prolfquapp::filter_by_peptide_count()` (filter_by_peptide_count.R#L34-L53) is called by the readers and driven by the `nr_peptides` option (`ProlfquAppConfig$nr_peptides` at R6_AppConfiguration.R#L24-L25, `run_make_yaml(nr_peptides=)` at cmd_helpers.R#L99-L115, `preprocess_software(nr_peptides=)` at preprocess_software.R#L154-L176). `ProteinAnnotation$filter_by_nr_children()` (R6_ProteinAnnotation.R#L293-L300) returns an id subset used only by the aggregation-plot methods (R6_ProteinDataPrep.R#L112-L121), consistent with the right-join invariant documented at filter_by_peptide_count.R#L9-L17. Feature confirmed.

- [LFQData.R#L278-L316](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L278-L316)
- [filter_by_peptide_count.R#L34-L53](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/filter_by_peptide_count.R#L34-L53)
- [R6_ProteinAnnotation.R#L293-L300](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_ProteinAnnotation.R#L293-L300)

## 7. filter by intensity threshold (new feature)

`LFQData$remove_small_intensities()` exists at LFQData.R#L255-L277 and does what the label says: it sets intensities below `threshold` to NA and drops features left without any intensity. It is called by the prolfquapp readers after `build_lfqdata()` (e.g. preprocess_DIANN.R#L273-L274; also preprocess_APB.R#L116, preprocess_FP_PSM.R#L309, preprocess_MaxQuant.R#L265). The man page (LFQData.Rd#L358-L379) documents the rule and default. No existing filtering row covers an intensity-threshold rule (the four rows are q-value/score, peptide count, detection count across samples, detection count per group), so it is not a duplicate. Feature confirmed.

- [LFQData.R#L255-L277](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L255-L277)
- [LFQData.Rd#L358-L379](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/LFQData.Rd#L358-L379)

## 8. filter by decoy or contaminant identifier pattern (new feature)

`LFQData$remove_decoys()` (LFQData.R#L324-L328) and `remove_contaminants()` (LFQData.R#L337-L341) filter rows whose top-level hierarchy id matches `config$pattern_decoys` / `config$pattern_contaminants` (unioned with built-in prefixes), and `build_contrast_analysis()` drops decoys automatically when `pattern_decoys` is set (build_contrast_analysis.R#L274-L283). The man pages document both methods (LFQData.Rd#L412-L429, L434-L448). The vignette link (Grp2Analysis_V2_R6.qmd#L180-L181) describes the decoy/contaminant pattern handling, though it states contaminants are kept-and-flagged and decoys are retained in exports but excluded from the model fit rather than removed from the output; that is consistent with the methods' use in the documented path. No existing filtering row covers decoy/contaminant pattern removal. Feature confirmed.

- [LFQData.R#L317-L341](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L317-L341)
- [build_contrast_analysis.R#L274-L283](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/build_contrast_analysis.R#L274-L283)
- [Grp2Analysis_V2_R6.qmd#L180-L181](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L180-L181)

# Not run

- No tool code was executed; all checks rest on reading the source, tests and documentation at the pinned commits, per the ground rules.
- The binary/large fixtures (`inst/application/**`, `tests/testthat/testdata/apb_diann.h5ad`) were not opened; APB reader behaviour was judged from code and from the assertions written against those fixtures.
- The report's Defects-noticed item (FragPipe/APB peptide count computed before the score/q-value filter) was not independently re-verified beyond confirming the cited line ranges show the count taken before the Purity/Probability filter; it is a defect, not a verdict, and does not affect any outcome here.
