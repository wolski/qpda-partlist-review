---
title: "prolfqua — Filtering: adversary review"
author: "Witold Wolski (AI-assisted, pi 1.8.0 / Qwen4-35B-A3B-FP8)"
date: 2026-12-08
qpda:
  schema: 1
  kind: adversary
  tool: prolfqua
  part: filtering
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: FLT-STD-DOC
      outcome: "confirmed"
      reason: "Every cited documentation range shows the filter rule at the pinned commit; no filter implements a published method. See 1."
    - criterion: FLT-UNB-LABELS
      outcome: "confirmed"
      reason: "All cited filter implementations act per-observation or per-parent and read no group or factor column. See 2."
    - criterion: FLT-PRV-RECORD
      outcome: "confirmed"
      reason: "Core LFQData methods record removed ids in the Record; the prolfquapp reader filters log only counts and touch no Record. See 3."
    - criterion: FLT-STD-TEST
      outcome: "confirmed"
      reason: "Cited tests exist as described and no empty/all-NA test exists for the peptide-count or intensity filters. See 4."
  feature_checks:
    - label: filter by q-value or score
      outcome: "confirmed"
      reason: "diann_read_output(), .apb_filter_q_values() and tidy_FragPipe_psm() filter on q-values, purity and probability at the pinned commit, all documented. See 5."
    - label: filter by number of peptides per protein
      outcome: "confirmed"
      reason: "Both the prolfqua LFQData method and the prolfquapp reader filter exist at the cited lines and do what the label says. See 6."
    - label: filter by intensity threshold
      outcome: "confirmed"
      reason: "remove_small_intensities() exists at the cited lines with documented rule; no existing filtering row covers intensity thresholds. See 7."
    - label: filter by decoy or contaminant pattern
      outcome: "confirmed"
      reason: "remove_decoys() and remove_contaminants() exist at the cited lines with documented rules; no existing filtering row covers pattern removal. See 8."
  not_run:
    - "The two feature rows with status 'not found' (detection count across all samples / per group) were not checked; the skill excludes 'not found' entries from feature checks."
    - "The tool was never installed, built or executed by me or by the reviewed session; all conclusions are from reading source at the pinned commits."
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

- Components cloned: prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038, prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6 (both `git fetch --depth 1` + detached checkout, `rev-parse HEAD` verified)
- Session read: the session (pi JSONL, 120 assistant turns) shows only read-only inspection: reads of the qpda-review skill and its references; the two pinned clones via git; `ls`, `cat`, `nl -ba`, `sed -n`, `grep -rn`, `rg`, `find`, `wc` over both repos' R/, tests/, man/, vignettes/, README; one `write` of report.md; YAML sanity checks of report.md with python3/ruby; `env`/`pi --version`/`date`. Every file and range the report cites was opened by the reviewer. No tool code was installed, built or executed by the reviewer, and no repo file was modified. No instructions addressed to reviewers or AI agents were found in the repositories.
- Prompt check: passed, quoted from input/prompt_check.txt: "passed: the session's first user message equals the rendered prompt"

# Headline

All four verdicts are confirmed and all four feature checks (two found features, two new features) are confirmed; there are no false feature claims. The session was fully read-only, opened every cited evidence link, and its verdicts rest on the documented design rather than on the reviewer's own probes. I found no counter-evidence against any verdict, including the two ✗ verdicts, whose absence claims I re-checked by searching the test suites myself.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| FLT-STD-DOC | ✓ | confirmed | All cited ranges show the documented rules; no published method implemented. See 1. |
| FLT-UNB-LABELS | ✓ | confirmed | Cited filters read no group/factor columns. See 2. |
| FLT-PRV-RECORD | ✗ | confirmed | Core methods record removed ids; reader filters log counts only. See 3. |
| FLT-STD-TEST | ✗ | confirmed | Cited tests exist; no empty/all-NA tests for the peptide-count and intensity filters. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| filter by q-value or score | confirmed | All three cited implementations filter on q-values/scores at the pinned commit. See 5. |
| filter by number of peptides per protein | confirmed | LFQData method and reader filter exist and match the label. See 6. |
| filter by intensity threshold (new) | confirmed | remove_small_intensities() exists, documented, label neutral, not covered by an existing row. See 7. |
| filter by decoy or contaminant pattern (new) | confirmed | remove_decoys()/remove_contaminants() exist, documented, label neutral, not covered by an existing row. See 8. |

# Details

## 1. FLT-STD-DOC: filter rules documented, no primary reference needed

I opened every cited range at the pinned commits. `filter_proteins_by_peptide_count()` is documented at [LFQData.R#L278-L286](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L278-L286) ("remove parents ... with fewer than `threshold` distinct children") and the internal helper at [tidyMS_data_setup.R#L450-L470](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_data_setup.R#L450-L470); `diann_read_output()` documents its q-value thresholds at [preprocess_DIANN.R#L108-L114](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L108-L114); `preprocess_APB()` documents per-layer q-value dropping at [preprocess_APB.R#L22-L44](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_APB.R#L22-L44); `preprocess_FP_PSM()` documents `purity_threshold`/`PeptideProphetProb` at [preprocess_FP_PSM.R#L237-L249](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_FP_PSM.R#L237-L249); `filter_by_peptide_count()` is documented at [filter_by_peptide_count.R#L1-L24](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/filter_by_peptide_count.R#L1-L24). The Glossary and `ident_q_value`/`ident_score` field docs the report cites for G1.3 exist as claimed. None of these filters implements a published statistical method — they apply thresholds to scores/q-values produced by the search engine — so the "primary reference" clause does not bite, and the ✓ is supported.

## 2. FLT-UNB-LABELS: no filter uses group labels

I re-read each cited implementation. `filter_proteins_by_peptide_count()` counts via `nr_B_in_A(pdata, parent, child)` over the whole table ([tidyMS_data_setup.R#L485-L488](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_data_setup.R#L485-L488)); `filter_by_peptide_count()` does `distinct()` + `count()` by the protein column only ([filter_by_peptide_count.R#L44-L52](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/filter_by_peptide_count.R#L44-L52)); `.apb_filter_q_values()` subsets rows by q-value layer ([preprocess_APB.R#L145-L157](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_APB.R#L145-L157)); `remove_small_intensities()` thresholds the response column per observation ([LFQData.R#L263-L268](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L263-L268)); `remove_decoys()`/`remove_contaminants()` filter on id patterns ([LFQData.R#L324-L342](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L324-L342)). I also checked `filter_by_nr_children()` in prolfquapp (R6_ProteinAnnotation.R#L296-L300), which the reviewer read; it likewise uses no group column. No group label enters any filter, so the ✓ is supported.

## 3. FLT-PRV-RECORD: core records, reader filters log counts only

The report's ✗ rests on a design fact I could reproduce. The core methods do record: `filter_proteins_by_peptide_count()` records a "features removed" event with removed parent ids and reason ([LFQData.R#L307-L315](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L307-L315)), `remove_small_intensities()` records "values set to NA" and "features removed" ([LFQData.R#L270-L276](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L270-L276)), and `Record$record()` stores ids, reason and step id ([Record.R#L83-L112](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/Record.R#L83-L112)); `provenance()` and `write_record()` exist (record_accessors.R#L37, #L259), and test-Record.R asserts the recorded events. The prolfquapp reader filters do not: `filter_by_peptide_count()` only `logger::log_info()`s kept/dropped counts ([filter_by_peptide_count.R#L48-L52](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/filter_by_peptide_count.R#L48-L52)) and `.apb_filter_q_values()` only logs "keeps n of m" ([preprocess_APB.R#L152-L155](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_APB.R#L152-L155)). I grepped the four cited reader files for `Record|provenance|write_record|get_record` and found no hits, so the reviewer missed no recording mechanism. The ✗ verdict is supported.

## 4. FLT-STD-TEST: correctness tested, edge cases incomplete

The cited test ranges exist as described: threshold/distinct/no-op cases in [test-filter_by_peptide_count.R#L3-L34](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-filter_by_peptide_count.R#L3-L34), threshold + one-level-hierarchy + missing-column errors in [test-LFQData.R#L41-L76](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-LFQData.R#L41-L76), the APB q-value drop/absent-layer/error cases in [test-preprocess_APB.R#L60-L77](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-preprocess_APB.R#L60-L77), and the DIA-NN empty-output error in [test-preprocess_DIANN-empty.R#L1-L38](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-preprocess_DIANN-empty.R#L1-L38). For the absence claim I grepped both test trees myself: the only mentions of `filter_proteins_by_peptide_count` and `remove_small_intensities` outside test-LFQData.R are in test-Record.R (recording), test-subset-and-masking.R and test-conditions.R — none feeds empty or all-NA input; the only empty-input test among the cited files is the DIA-NN one. The ✗ verdict is supported.

## 5. filter by q-value or score: found, confirmed

`diann_read_output()` filters `Lib.PG.Q.Value`/`PG.Q.Value` below thresholds ([preprocess_DIANN.R#L123-L137](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L123-L137)); `.apb_filter_q_values()` drops observations per q-value layer ([preprocess_APB.R#L144-L157](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_APB.R#L144-L157)); `tidy_FragPipe_psm()` (function starts at line 158) filters `Purity > purity_threshold & Probability > PeptideProphetProb` at line 201, inside the cited range ([preprocess_FP_PSM.R#L195-L201](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_FP_PSM.R#L195-L201)). All documentation links describe these filters. The feature does what the label says.

## 6. filter by number of peptides per protein: found, confirmed

`LFQData$filter_proteins_by_peptide_count()` exists at [LFQData.R#L287-L316](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L287-L316), the internal `filter_proteins_by_peptide_count()` at [tidyMS_data_setup.R#L471-L489](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_data_setup.R#L471-L489), and `filter_by_peptide_count()` at [filter_by_peptide_count.R#L34-L53](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/filter_by_peptide_count.R#L34-L53); all count distinct children (peptides) per parent (protein) and drop parents below the threshold. Documentation links check out. The feature does what the label says.

## 7. filter by intensity threshold (new feature): confirmed

`remove_small_intensities(threshold = 4)` sets sub-threshold intensities to NA and drops features left without intensity, at [LFQData.R#L260-L277](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L260-L277), with the rule documented at [LFQData.R#L255-L259](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L255-L259). The label is neutral, and none of the four existing filtering rows (q-value/score, peptides per protein, detection count all-samples, detection count per group) covers an intensity threshold, so it is not a duplicate.

## 8. filter by decoy or contaminant pattern (new feature): confirmed

`remove_decoys()` and `remove_contaminants()` filter rows whose top-level hierarchy id matches the configured (or built-in) patterns, at [LFQData.R#L324-L342](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L324-L342), documented at [LFQData.R#L317-L323](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L317-L323). The label is neutral and no existing filtering row covers pattern-based removal, so it is not a duplicate.

# Not run

- The two feature rows with status "not found" (detection count across all samples / per group) were not checked; the skill excludes "not found" entries from feature checks.
- The tool was never installed, built or executed by me or by the reviewed session; all conclusions are from reading source at the pinned commits.
- The report's single "Defects noticed" entry (preprocess_BGS() documenting a `q_value` threshold it never applies) was spot-checked for consistency with the code (`q_value` appears only in the signature and is assigned to `config$ident_q_value`, never used to filter rows) but is not a verdict or feature, so it has no check row per the skill.