---
title: "prolfqua — Filtering: AI-assisted part review"
author: "not specified (AI-assisted, claude-code (version not recorded) / claude-opus-5-5)"
date: 2026-12-09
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
  harness: claude-code (version not recorded)
  model: claude-opus-5-5
  skill: qpda-review
  verdicts:
    - criterion: FLT-STD-DOC
      verdict: "✗"
      reason: "Core prolfqua filters and the APB q-value and peptide-count filters are documented with their rule; the DIA-NN q-value rule, the reader-applied intensity floor and the TMT PSM filters are not documented with the rule actually applied. See 1."
    - criterion: FLT-UNB-LABELS
      verdict: "✓"
      reason: "No filter takes group labels; all thresholds act per protein, peptide or observation independent of condition. See 2."
    - criterion: FLT-PRV-RECORD
      verdict: "✗"
      reason: "prolfqua LFQData filters record removed IDs with the rule in the analysis record (written to JSON); prolfquapp reader filters (q-value, PSM probability/purity, peptides per protein) run before LFQData exists and are only logged or silent. See 3."
    - criterion: FLT-STD-TEST
      verdict: "✗"
      reason: "Peptide-count, APB q-value and intensity-floor filters are tested against known results with empty-result and all-below-threshold cases; the DIA-NN q-value threshold and FragPipe PSM thresholds have no correctness tests and peptide-count filters no empty-input test. See 4."
  features:
    - label: filter by q-value or score
      status: "found"
      implementation: "prolfquapp readers: preprocess_APB(q_values = ...), preprocess_DIANN(q_value = ...) via diann_read_output(Lib.PG.Q.Value, PG.Q.Value); tidy_FragPipe_psm(PeptideProphetProb = ...)"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_APB.R#L144-L157"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_APB.R#L25-L40"
    - label: filter by number of peptides per protein
      status: "found"
      implementation: "prolfquapp config processing_options$nr_peptides (YAML, run_make_yaml(nr_peptides)) -> filter_by_peptide_count() in each reader; prolfqua LFQData$filter_proteins_by_peptide_count(threshold, parent, child)"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/filter_by_peptide_count.R#L34-L53"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/filter_by_peptide_count.R#L1-L23"
    - label: filter by detection count across all samples
      status: "unclear"
      implementation: "prolfqua LFQData$remove_small_intensities() drops features left without any intensity"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L255-L277"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L255-L259"
      note: "Only a fixed, non-configurable count of one observation (features with no intensity are dropped as a side effect of the intensity floor); no user-set detection-count threshold was found in either component."
    - label: filter by detection count per group
      status: "not found"
  new_features:
    - label: "minimum intensity floor (values below a threshold set to missing)"
      implementation: "prolfqua LFQData$remove_small_intensities(threshold = 4); called by every prolfquapp reader"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L260-L277"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/Comparing2Groups.Rmd#L40-L46"
    - label: "decoy removal by accession pattern"
      implementation: "prolfqua LFQData$remove_decoys(); prolfquapp drops decoys before the model fit when pattern_decoys is set"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L317-L329"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AppConfiguration.R#L43-L49"
    - label: "contaminant removal by accession pattern"
      implementation: "prolfqua LFQData$remove_contaminants() (prolfquapp keeps and flags contaminants instead)"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L330-L342"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L330-L336"
    - label: "reporter-ion purity filter for isobaric PSMs"
      implementation: "prolfquapp tidy_FragPipe_psm(purity_threshold = 0.5)"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_FP_PSM.R#L195-L201"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_FP_PSM.R#L146-L157"
  defects:
    - summary: "diann_read_output() is documented to filter for 2 peptides per protein and Q.Value < 0.01, but it filters Lib.PG.Q.Value < 0.01 and PG.Q.Value < 0.05 by default and applies no peptide-count filter."
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L108-L128"
    - summary: "preprocess_BGS() is documented to filter by q_value and takes a q_value argument, but the argument is never used in the body."
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_BGS_default.R#L75-L138"
    - summary: "preprocess_FP_PSM() is documented to filter by purity_threshold and PeptideProphetProb, but calls parse_fun(quant_data) without them, so the parser defaults (0.5, 0.9) always apply and the arguments (and the registry extra_args) have no effect."
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_FP_PSM.R#L237-L270"
    - summary: "ProcessingOptions documents remove_cont and remove_decoys fields as 'should contaminants/decoys be removed', but its own parameters_table docs state the pipeline does not consult them."
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AppConfiguration.R#L16-L49"
  not_run:
    - "Nothing was executed: tests, examples and pipelines were read, not run, per the skill's ground rules."
    - "Whether the LFQData record of reader-applied remove_small_intensities() actually survives into the written *_analysis_record.json was not traced end to end; only the documented record continuation and the write_record() call were read."
    - "The binary test fixture apb_diann.h5ad was not inspected; the APB q-value test's expected peptides were taken from the test's comments and assertions."
    - "Harness version was not recorded (no command outside git and read-only inspection was run)."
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

qpda-review, from local plugin (`.qpda-plugin/skills/qpda-review`), commit unknown.

# Method

- Components cloned: prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038, prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
- Commands run (all exit status 0):
  - `git init -q src/prolfqua && git -C src/prolfqua fetch -q --depth 1 https://github.com/fgcz/prolfqua 2e5aca0ad442a849670ff4ea53c08882c1c2f038 && git -C src/prolfqua checkout -q --detach FETCH_HEAD && git -C src/prolfqua rev-parse HEAD`
  - the same for prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
  - `cat ./input/scope.json`; `cat`/`grep` of the skill's `references/partlist.md`, `report-template.md`, `standards/general.md`
  - `grep -rn` / `grep -rln` over `src/prolfqua/R`, `src/prolfquapp/R`, both `tests/testthat`, `vignettes`, `man`, `README.md`, `inst` for filter, q-value, peptide-count, detection, record and provenance terms
  - `ls` of R, tests and vignettes directories
  - `nl -ba <file> | sed -n <range>p` on: prolfqua `R/LFQData.R`, `R/tidyMS_data_setup.R`, `R/Record.R`, `man/prolfqua-package.Rd`, `vignettes/Comparing2Groups.Rmd`, `README.md`, `tests/testthat/test-LFQData.R`, `tests/testthat/test-Record.R`; prolfquapp `R/filter_by_peptide_count.R`, `R/preprocess_DIANN.R`, `R/preprocess_APB.R`, `R/preprocess_BGS_default.R`, `R/preprocess_FP_PSM.R`, `R/preprocess_software.R`, `R/R6_AppConfiguration.R`, `R/R6_DEAnalyse.R`, `R/R6_DEAReportGenerator.R`, `R/cmd_helpers.R`, `tests/testthat/test-filter_by_peptide_count.R`, `test-preprocess_APB.R`, `test-preprocess_DIANN-empty.R`, `test-single-filtering-path.R`, `test-tidy_FragPipe_psm.R`
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

Filtering in prolfqua is split: the prolfquapp readers apply q-value/score thresholds and a minimum-peptides-per-protein filter on the raw long table before an `LFQData` exists, and the prolfqua core offers `LFQData` methods (intensity floor, peptide-count, decoy and contaminant removal) that record every removed value or feature in an analysis record. No filter uses group labels, and no user-set detection-count filter exists. Core filters are well documented, recorded and tested. The reader-level filters are documented unevenly, recorded only in the log, and partly untested, and three readers contradict their own documentation.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| FLT-STD-DOC | ✗ | Core and APB/peptide-count filters documented with their rule; DIA-NN q-value rule, reader-applied intensity floor and TMT PSM filters are not documented as applied. See 1. |
| FLT-UNB-LABELS | ✓ | No filter takes group labels. See 2. |
| FLT-PRV-RECORD | ✗ | Core LFQData filters record removed IDs and rule; prolfquapp reader filters only log counts or nothing. See 3. |
| FLT-STD-TEST | ✗ | Peptide-count, APB q-value and intensity-floor filters tested with known results and edge cases; DIA-NN q-value and FragPipe PSM thresholds untested. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| filter by q-value or score | found | [preprocess_APB q_values / .apb_filter_q_values](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_APB.R#L144-L157), [diann_read_output](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L123-L128), [tidy_FragPipe_psm PeptideProphetProb](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_FP_PSM.R#L195-L201), [documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_APB.R#L25-L40) |
| filter by number of peptides per protein | found | [filter_by_peptide_count (config nr_peptides)](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/filter_by_peptide_count.R#L34-L53), [LFQData$filter_proteins_by_peptide_count](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L278-L316), [documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/filter_by_peptide_count.R#L1-L23) |
| filter by detection count across all samples | unclear | [remove_small_intensities](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L255-L277) drops features with no remaining intensity (fixed count of one, not configurable); no configurable detection-count filter found |
| filter by detection count per group | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| minimum intensity floor (values below a threshold set to missing) | [LFQData$remove_small_intensities](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L260-L277) |
| decoy removal by accession pattern | [LFQData$remove_decoys](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L317-L329) |
| contaminant removal by accession pattern | [LFQData$remove_contaminants](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L330-L342) |
| reporter-ion purity filter for isobaric PSMs | [tidy_FragPipe_psm purity_threshold](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_FP_PSM.R#L195-L201) |

# Details

## 1. FLT-STD-DOC: filter rules documented in the core, unevenly in the readers

None of the filters implements a published method (they are plain thresholds), so the G1.0 primary-reference requirement does not apply; the criterion turns on G1.3, a clear statement of each rule. The prolfqua `LFQData` methods state their rule: `remove_small_intensities` says values below `threshold` (default 4) are set to NA and features left without intensity are dropped; `filter_proteins_by_peptide_count` says parents with fewer than `threshold` distinct children are removed, and which hierarchy levels are counted. The package help lists which filters are recorded. In prolfquapp, `filter_by_peptide_count` documents its rule (distinct peptides per protein, no-op at ≤ 1), and `preprocess_APB` documents that an observation is kept when below each layer's threshold and that absent layers are skipped.

What is not met: `preprocess_DIANN` documents only "q-value threshold for filtering" without naming the q-value columns (`Lib.PG.Q.Value`, `PG.Q.Value`), and `diann_read_output`'s description states a different rule from the code (see Defects). The intensity floor `remove_small_intensities()` (threshold 4 on the untransformed response) is applied by every reader but is not mentioned in any reader's documentation. The q-value thresholds are fixed in the reader registry `extra_args` strings and do not appear in the report's parameters table, which lists only the peptide-count threshold. `preprocess_BGS` and `preprocess_FP_PSM` document filters that their bodies do not apply (see Defects).

- [LFQData remove_small_intensities / filter_proteins_by_peptide_count docs](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L255-L286)
- [filter_by_peptide_count docs](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/filter_by_peptide_count.R#L1-L23)
- [preprocess_APB q_values docs](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_APB.R#L25-L40)
- [preprocess_DIANN docs and body (q_value to two columns; remove_small_intensities)](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L205-L274)
- [reader registry with hard-coded q-value thresholds](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_software.R#L9-L33)
- [parameters table: only nr_peptides among filters](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AppConfiguration.R#L55-L95)

## 2. FLT-UNB-LABELS: filters do not use group labels

All filters were read for their inputs. `filter_by_peptide_count` uses only the protein and peptide columns. `.apb_filter_q_values` and `diann_read_output` compare q-value columns with constants. The FragPipe filter compares `Purity` and `Probability`. `remove_small_intensities` compares the response with a threshold; the factor keys it passes to `.complete_cases_impl` only re-establish explicit missing rows and do not select features. `filter_proteins_by_peptide_count` counts children within parents. No filter counts detections per group. The only group-aware check before the fit, `validate_group_coverage`, stops when a contrast references a group with zero samples and removes no features. Decoy removal before the fit is by accession pattern.

- [filter_by_peptide_count body](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/filter_by_peptide_count.R#L34-L53)
- [.apb_filter_q_values](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_APB.R#L144-L157)
- [remove_small_intensities body](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L260-L277)
- [filter_proteins_by_peptide_count (core)](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_data_setup.R#L471-L489)
- [decoy drop and validate_group_coverage before the fit](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAnalyse.R#L142-L160)
- [validate_group_coverage](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAnalyse.R#L212-L252)

## 3. FLT-PRV-RECORD: core filters recorded, reader filters not

prolfqua has an analysis `Record`: each `LFQData` step adds a step with its arguments, and events "values set to NA" and "features removed" store the affected IDs, the count and a reason string. `remove_small_intensities` records both the IDs of values set to NA and the IDs of removed features with reason "intensity below <threshold>". `filter_proteins_by_peptide_count`, `remove_decoys` and `remove_contaminants` record the removed parent IDs. The package help documents this, and prolfquapp writes the record of the contrast object as `<name>_analysis_record.json`. Tests assert the recorded IDs and reasons.

What is not met: the prolfquapp reader filters (q-value thresholds in `diann_read_output` and `.apb_filter_q_values`, the FragPipe probability/purity filter, `filter_by_peptide_count`) act on the raw table before `prolfqua::build_lfqdata()`, so they are outside the record. `filter_by_peptide_count` and the APB q-value filter log only kept/dropped counts. The DIA-NN q-value filter and the FragPipe PSM filter log nothing. The removed identifications cannot be recovered from the outputs.

- [Record events with ids and reason](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/Record.R#L82-L112)
- [remove_small_intensities records values set to NA and removed features](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L260-L316)
- [.remove_rows for decoys/contaminants](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L67-L75)
- [package help: Analysis record](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/prolfqua-package.Rd#L100-L116)
- [prolfquapp writes the record JSON](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L181-L187)
- [filter_by_peptide_count only logs counts](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/filter_by_peptide_count.R#L44-L52)
- [DIA-NN q-value filter, no logging](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L123-L136)
- [record tests](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-Record.R#L93-L167)

## 4. FLT-STD-TEST: tests cover some filters, not all

Met: `filter_by_peptide_count` is tested on a small table with known survivors (A, C at ≥ 2; C at ≥ 3), distinct counting, NULL/0 no-op, threshold validation, and end-to-end through `run_dea` with the SIM reader (G5.4). `LFQData$filter_proteins_by_peptide_count` is tested for the counted levels, the threshold, a one-level hierarchy error and a missing column. The APB q-value filter is tested for known surviving peptides, an absent layer, and an all-removing threshold that must error (G5.8a for the empty result). `preprocess_DIANN` is tested on a header-only report (zero-length input, G5.8a). `remove_small_intensities` is tested with one feature entirely below the threshold, which becomes all-NA and is removed (G5.8c), with known counts of values set to NA.

Not met: no test checks which rows the DIA-NN q-value thresholds keep or remove. The FragPipe `PeptideProphetProb` and `purity_threshold` filters have no test (FragPipe tests use rows that pass). Neither peptide-count filter is tested on empty input.

- [filter_by_peptide_count tests](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-filter_by_peptide_count.R#L3-L56)
- [run_dea with nr_peptides = 2](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-filter_by_peptide_count.R#L139-L175)
- [APB q-value tests](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-preprocess_APB.R#L60-L77)
- [DIA-NN empty report test](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-preprocess_DIANN-empty.R#L34-L39)
- [core filter tests](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-LFQData.R#L41-L76)
- [remove_small_intensities all-below feature test](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-Record.R#L93-L120)

# Defects noticed

- `diann_read_output()` is documented as "filter for 2 peptides per protein, and for Q.Value < 0.01 (default)", but it filters `Lib.PG.Q.Value < 0.01` and `PG.Q.Value < 0.05` by default and applies no peptide-count filter: [preprocess_DIANN.R#L108-L128](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L108-L128)
- `preprocess_BGS()` is documented to "filter by q_value" and takes `q_value = 0.01`, but the argument is never used in the body; Spectronaut input is not q-value filtered by the reader: [preprocess_BGS_default.R#L75-L138](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_BGS_default.R#L75-L138)
- `preprocess_FP_PSM()` is documented to filter by `purity_threshold` and `PeptideProphetProb`, but calls `parse_fun(quant_data)` without them. The parser defaults (0.5, 0.9) always apply, and the arguments and the registry's `extra_args` have no effect: [preprocess_FP_PSM.R#L237-L270](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_FP_PSM.R#L237-L270)
- `ProcessingOptions` fields `remove_cont` / `remove_decoys` are documented as "should contaminants/decoys be removed", while the same class's `parameters_table` documentation states the pipeline does not consult them: [R6_AppConfiguration.R#L16-L49](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AppConfiguration.R#L16-L49)

# Not run

- Nothing was executed: tests, examples and pipelines were read, not run, per the skill's ground rules.
- Whether the `LFQData` record of the reader-applied `remove_small_intensities()` actually survives into the written `*_analysis_record.json` was not traced end to end. Only the documented record continuation and the `write_record()` call were read.
- The binary test fixture `apb_diann.h5ad` was not inspected. The APB q-value test's expected peptides were taken from the test's comments and assertions.
- Harness version was not recorded (no command outside git and read-only inspection was run).
