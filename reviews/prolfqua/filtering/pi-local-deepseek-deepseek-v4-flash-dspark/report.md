---
title: "prolfqua — Filtering: AI-assisted part review"
author: "Witold Wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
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
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: FLT-STD-DOC
      verdict: "✓"
      reason: "Each filter is documented with its rule; no filter implements a published method needing a primary reference, and terminology is clarified. See 1."
    - criterion: FLT-UNB-LABELS
      verdict: "✓"
      reason: "No filter uses group labels; all count, score, threshold and pattern filters act per-observation or per-parent across all samples. See 2."
    - criterion: FLT-PRV-RECORD
      verdict: "✗"
      reason: "prolfqua core LFQData methods record removed features/values, but the prolfquapp reader filters only log counts and do not record or recover the removed items. See 3."
    - criterion: FLT-STD-TEST
      verdict: "✗"
      reason: "Correctness tests exist for the count and q-value filters, and one empty-DIA-NN input edge case is covered, but all-missing-rows and empty/all-NA inputs for the peptide-count filters are not tested. See 4."
  features:
    - label: filter by q-value or score
      status: "found"
      implementation: "preprocess_DIANN() / diann_read_output() (q_value on Lib.PG.Q.Value and PG.Q.Value); preprocess_APB() / .apb_filter_q_values(); preprocess_FP_PSM() / tidy_FragPipe_psm() (purity_threshold and PeptideProphetProb)"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L123-L137, https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_APB.R#L144-L157, https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_FP_PSM.R#L195-L201"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L108-L114, https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_APB.R#L22-L44, https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_FP_PSM.R#L237-L249"
    - label: filter by number of peptides per protein
      status: "found"
      implementation: "LFQData$filter_proteins_by_peptide_count() and filter_proteins_by_peptide_count() (prolfqua); filter_by_peptide_count() (prolfquapp)"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L287-L316, https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_data_setup.R#L471-L489, https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/filter_by_peptide_count.R#L34-L53"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L278-L286, https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_data_setup.R#L450-L470, https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/filter_by_peptide_count.R#L1-L24"
    - label: filter by detection count across all samples
      status: "not found"
    - label: filter by detection count per group
      status: "not found"
  new_features:
    - label: filter by intensity threshold
      implementation: "LFQData$remove_small_intensities(threshold = 4)"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L260-L277"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L255-L259"
    - label: filter by decoy or contaminant pattern
      implementation: "LFQData$remove_decoys() and LFQData$remove_contaminants()"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L324-L342"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L317-L323"
  defects:
    - summary: "preprocess_BGS() documents a q_value threshold but never applies it in its body; only filter_by_peptide_count() and remove_small_intensities() run."
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_BGS_default.R#L97-L138"
  not_run:
    - "The IonstarData $filtered() method (used in examples and tests) is defined on the shipped data object, not in the package R code; its implementation could not be inspected in these repositories."
    - "No tool code was installed, built or executed; all conclusions are from reading source, documentation and tests."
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

qpda-review, from https://github.com/wolski/qpda-partlist-review.git at fb228a87c32f2963946e26f09c15f6880805a8ac.

# Method

- Components cloned:
  - prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038
  - prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
- Commands run, verbatim, with their exit status:
  - `git init -q src/prolfqua && git -C src/prolfqua fetch -q --depth 1 https://github.com/fgcz/prolfqua 2e5aca0ad442a849670ff4ea53c08882c1c2f038 && git -C src/prolfqua checkout -q --detach FETCH_HEAD && git -C src/prolfqua rev-parse HEAD` → exit 0, `2e5aca0ad442a849670ff4ea53c08882c1c2f038`
  - `git init -q src/prolfquapp && git -C src/prolfquapp fetch -q --depth 1 https://github.com/prolfqua/prolfquapp ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6 && git -C src/prolfquapp checkout -q --detach FETCH_HEAD && git -C src/prolfquapp rev-parse HEAD` → exit 0, `ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6`
  - Read-only inspection only: `ls`, `cat`, `nl -ba`, `grep -rn`, `rg`, `find`, `wc`.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

In prolfqua filtering is spread across two layers: the core package removes features/values through `LFQData` methods (`filter_proteins_by_peptide_count`, `remove_small_intensities`, `remove_decoys`, `remove_contaminants`), while prolfquapp's readers apply q-value/score and minimum-peptide-count filters to the raw long table before it becomes an `LFQData`. The q-value/score and peptide-count feature rows are found; no detection-count filter (across all samples or per group) exists. Documentation and group-label neutrality are sound, but the provenance record is only kept by the core methods (the reader filters log counts only) and the edge-case test coverage is incomplete.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| FLT-STD-DOC | ✓ | Each filter is documented with its rule; none implements a published method needing a reference; terminology is clarified. See 1. |
| FLT-UNB-LABELS | ✓ | No filter uses group labels. See 2. |
| FLT-PRV-RECORD | ✗ | Reader filters record only counts, not the removed items. See 3. |
| FLT-STD-TEST | ✗ | Correctness tested, but edge-case coverage is incomplete. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| filter by q-value or score | found | [preprocess_DIANN() / diann_read_output()](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L123-L137), [preprocess_APB() / .apb_filter_q_values()](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_APB.R#L144-L157), [preprocess_FP_PSM() / tidy_FragPipe_psm()](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_FP_PSM.R#L195-L201); [documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L108-L114) |
| filter by number of peptides per protein | found | [LFQData$filter_proteins_by_peptide_count()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L287-L316), [filter_proteins_by_peptide_count()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_data_setup.R#L471-L489), [filter_by_peptide_count()](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/filter_by_peptide_count.R#L34-L53); [documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/filter_by_peptide_count.R#L1-L24) |
| filter by detection count across all samples | not found | |
| filter by detection count per group | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| filter by intensity threshold | [LFQData$remove_small_intensities()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L260-L277) |
| filter by decoy or contaminant pattern | [LFQData$remove_decoys() / remove_contaminants()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L324-L342) |

# Details

## 1. FLT-STD-DOC: Each filter is documented with its rule, and a primary reference where a published method is implemented

The q-value/score filters document their rule and threshold: `preprocess_DIANN()` documents "filter by q_value and nr_peptides" and `diann_read_output()` documents filtering `Lib.PG.Q.Value` and `PG.Q.Value` below thresholds; `preprocess_APB()` documents dropping observations whose q-value layer exceeds a per-layer threshold; `tidy_FragPipe_psm()` documents `purity_threshold` and `PeptideProphetProb` filters. The peptide-count filters document the rule ("keeps rows of parent entries with at least `threshold` distinct child entries" / "keeps only the rows whose parent protein reaches `nr_peptides`"). None of these filters implements a published statistical method; they apply thresholds to scores or q-values already produced by the search engine (DIA-NN, FragPipe, apb-export), so no primary reference is required by the "where it implements a published method" clause.

G1.3 (terminology clarified) is met at the package level: `prolfqua-package.R` defines a Glossary clarifying FDR, p-value, confidence interval, LOD and imputation, and the `AnalysisConfiguration` field docs clarify `ident_q_value` ("identification QValues (smaller better)") and `ident_score` ("identification score (larger better)"), which the reader configs use.

- [prolfqua/R/LFQData.R#L278-L286](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L278-L286)
- [prolfqua/R/tidyMS_data_setup.R#L450-L470](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_data_setup.R#L450-L470)
- [prolfquapp/R/filter_by_peptide_count.R#L1-L24](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/filter_by_peptide_count.R#L1-L24)
- [prolfquapp/R/preprocess_DIANN.R#L108-L114](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L108-L114)
- [prolfquapp/R/preprocess_APB.R#L22-L44](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_APB.R#L22-L44)
- [prolfquapp/R/preprocess_FP_PSM.R#L237-L249](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_FP_PSM.R#L237-L249)
- [prolfqua/R/prolfqua-package.R#L91-L165](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/prolfqua-package.R#L91-L165)
- [prolfqua/R/AnalysisConfiguration.R#L34-L37](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/AnalysisConfiguration.R#L34-L37)

## 2. FLT-UNB-LABELS: Filters do not use group labels

The peptide-count filters count distinct children per parent across all rows, independent of any group factor: `filter_proteins_by_peptide_count()` calls `nr_B_in_A(pdata, parent, child)` over the whole long table, and `filter_by_peptide_count()` calls `distinct()` then `count()` by the parent column only. The q-value/score filters act on per-observation columns (`Lib.PG.Q.Value`, `PG.Q.Value`, q-value layers, `Purity`, `Probability`) without referencing group factors. `remove_small_intensities()` thresholds the response column per observation; `remove_decoys()`/`remove_contaminants()` filter on id patterns. None of these reads the group/factor columns, so no group label enters this step and no consequence-for-the-test documentation is needed.

- [prolfqua/R/tidyMS_data_setup.R#L485-L488](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_data_setup.R#L485-L488)
- [prolfquapp/R/filter_by_peptide_count.R#L44-L52](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/filter_by_peptide_count.R#L44-L52)
- [prolfquapp/R/preprocess_APB.R#L145-L157](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_APB.R#L145-L157)
- [prolfqua/R/LFQData.R#L263-L268](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L263-L268)
- [prolfqua/R/LFQData.R#L324-L342](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L324-L342)

## 3. FLT-PRV-RECORD: Every removed value, feature or sample is recorded with the rule and can be recovered

The core `LFQData` filtering methods do record what they remove. `filter_proteins_by_peptide_count()` records a "features removed" event with the removed parent ids and reason ("`parent` with fewer than `threshold` `child`"); `remove_small_intensities()` records "values set to NA" and "features removed"; `remove_decoys()` and `remove_contaminants()` record "features removed". These are written to the `Record` object and exposed through `provenance()` and `settings()`, and `write_record()` writes them as JSON, so removed items are recoverable.

The prolfquapp reader filters, however, operate on the raw long table before `build_lfqdata()` and only log counts. `filter_by_peptide_count()` logs "kept X / Y proteins (dropped Z)" but does not store which proteins were dropped; `.apb_filter_q_values()` logs "keeps n of m observations" but does not store which rows were dropped; `diann_read_output()` and `tidy_FragPipe_psm()` filter in place with no record of the dropped rows. Because this happens before the `Record`-carrying `LFQData` exists, the removed features/values from the q-value/score and peptide-count reader filters are neither recorded nor recoverable from the output. The criterion is therefore only half met: the core methods record, the reader filters do not.

- [prolfqua/R/LFQData.R#L307-L315](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L307-L315)
- [prolfqua/R/LFQData.R#L270-L276](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L270-L276)
- [prolfqua/R/Record.R#L83-L112](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/Record.R#L83-L112)
- [prolfquapp/R/filter_by_peptide_count.R#L48-L52](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/filter_by_peptide_count.R#L48-L52)
- [prolfquapp/R/preprocess_APB.R#L152-L155](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_APB.R#L152-L155)

## 4. FLT-STD-TEST: Filters are tested against known results and edge cases (empty input, all-missing rows)

Correctness tests exist. `test-filter_by_peptide_count.R` checks the threshold behaviour, distinct-peptide counting and the no-op cases for `filter_by_peptide_count()`; `test-LFQData.R` checks that `filter_proteins_by_peptide_count()` keeps proteins with at least `threshold` peptides, errors on a one-level hierarchy and on a missing child column; `test-preprocess_APB.R` checks that the APB reader drops observations above the q-value threshold, ignores an absent layer, and errors when nothing survives. One edge case is covered: `test-preprocess_DIANN-empty.R` asserts a clear error on a DIA-NN report that yields no rows after the q-value filter (zero-length/empty result).

What is not covered: there is no test feeding the filters empty input or all-`NA` rows. `filter_proteins_by_peptide_count()`, `filter_by_peptide_count()` and `remove_small_intensities()` have no zero-length or all-missing-row tests (G5.8a / G5.8c), and the q-value filter has no all-`NA`-q-value-layer test. The "empty input, all-missing rows" edge-case pair required by the criterion is therefore only partially tested.

- [prolfquapp/tests/testthat/test-filter_by_peptide_count.R#L3-L34](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-filter_by_peptide_count.R#L3-L34)
- [prolfqua/tests/testthat/test-LFQData.R#L41-L76](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-LFQData.R#L41-L76)
- [prolfquapp/tests/testthat/test-preprocess_APB.R#L60-L77](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-preprocess_APB.R#L60-L77)
- [prolfquapp/tests/testthat/test-preprocess_DIANN-empty.R#L1-L38](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-preprocess_DIANN-empty.R#L1-L38)

# Defects noticed

- `preprocess_BGS()` documents a `q_value` threshold ("preprocess DIANN ouput, filter by q_value and nr_peptides", `q_value = 0.01`) but its body never applies `q_value`; only `filter_by_peptide_count()` and `remove_small_intensities()` run. The parameter is dead relative to the documented rule. See [preprocess_BGS_default.R#L97-L138](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_BGS_default.R#L97-L138).

# Not run

- The `IonstarData $filtered()` method is defined on the shipped data object (`data_ionstar`), not in the package R code; its implementation could not be inspected in these repositories (only its existence and use in examples/tests were observed).
- Nothing of the tool was installed, built or executed; tests were read, not run. All evidence is source-traced.
