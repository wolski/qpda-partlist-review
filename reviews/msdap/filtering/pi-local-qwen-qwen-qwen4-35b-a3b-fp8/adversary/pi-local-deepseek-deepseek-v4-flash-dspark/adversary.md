---
title: "msdap — Filtering: adversary review"
author: "qpda-adversary operator (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: msdap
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
      reason: "Every filter is documented with its rule in the roxygen block, man page, README, userguide and intro vignette, and the package lists the MS-DAP 2022 paper as its primary reference; the filters are tool heuristics so no per-filter method citation is required. See 1."
    - criterion: FLT-UNB-LABELS
      outcome: "confirmed"
      reason: "Filters are group-based (by_group/all_group/by_contrast) and a repository-wide search found no statement of the statistical consequence of group-aware filtering for the test and no accounting mechanism such as independent filtering. See 2."
    - criterion: FLT-PRV-RECORD
      outcome: "confirmed"
      reason: "Filtering masks values as NA in new intensity_* columns (recoverable from the original intensity column), but no object records per removed value/feature/sample the specific rule that removed it; the log records only settings and aggregate counts. See 3."
    - criterion: FLT-STD-TEST
      outcome: "confirmed"
      reason: "test_filtering.R is fully commented out (52/52 lines), the only active assertion is the MSqRobSum pipeline comparison for a single configuration, and no edge-case tests (empty input, all-missing rows) exist. See 4."
  feature_checks:
    - label: filter by q-value or score
      outcome: "confirmed"
      reason: "confidence_threshold / remove_peptides_never_above_confidence_threshold in import_dataset_in_long_format define the per-sample detect flag and remove peptides never above the threshold; the evidence and documentation lines show it. See 5."
    - label: filter by number of peptides per protein
      outcome: "confirmed"
      reason: "filter_dataset(filter_min_peptide_per_prot) calls filter_proteins_by_pepcount, which counts peptides per protein and masks the protein's peptides; the man page and README document it. See 6."
    - label: filter by detection count across all samples
      outcome: "confirmed"
      reason: "filter_dataset(all_group=TRUE) requires a peptide to pass the detect/quant thresholds in every group and masks the intensity_all_group column; the man page and README document it. See 7."
    - label: filter by detection count per group
      outcome: "confirmed"
      reason: "filter_dataset(by_group/by_contrast, filter_min_detect, filter_fraction_detect, filter_min_quant, filter_fraction_quant) and dataset_filter_custom implement per-group detect/quant-count filtering; the man page and userguide document it. See 8."
    - label: top-N peptide selection per protein by detection count and within-group variation
      outcome: "confirmed"
      reason: "filter_dataset(filter_topn_peptides) calls filter_proteins_by_topn, which ranks peptides per protein by score_detect_cov (detection fraction + 1-minus-scaled-CoV) and keeps the top N; no existing row covers top-N selection. See 9."
    - label: protein removal by identifier/name (contaminants, IRT spike-ins, user regex, gene symbols)
      outcome: "confirmed"
      reason: "remove_proteins_by_name(irt_peptides, fasta_contaminants, regular_expression, gene_symbols) removes matching proteins; no existing row covers protein removal by identifier/name. See 10."
    - label: sample exclusion by flag or regex
      outcome: "confirmed"
      reason: "The exclude column is set by sample_metadata_custom/sample_metadata_from_filenames(sample_exclude_regex) and the filtering code's pass_noexclude path disregards excluded samples; no existing row covers sample exclusion. See 11."
  not_run:
    - "The tool's code and tests were not installed or executed (skill rule); whether the pipeline-comparison tests actually pass could not be verified."
    - "The PDF-report generation path (report_as_rmarkdown.R, generate_pdf_report) was not traced, so whether the filter-settings log is embedded in generated reports was not independently checked."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: msdap
> Part: filtering
> Components, each to be cloned at the given version:
> - msdap: https://github.com/ftwkoopmans/msdap at 8af39053b3b0df82601ee63d75eda275b7cedf6a
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: msdap at 8af39053b3b0df82601ee63d75eda275b7cedf6a (git rev-parse HEAD = 8af39053b3b0df82601ee63d75eda275b7cedf6a)
- Session read: the reviewed session is pi JSONL (135 lines). It read the skill and references, cloned the repository, and inspected R/, man/, doc/, tests/, README.md and inst/CITATION using read, `nl -ba`, `grep`, `sed`, `cat`, `ls` and `git`. No tool code was installed or executed; the only non-read-only commands were `git clone`-equivalent setup and `git status`/`rev-parse`. All report evidence citations fall inside ranges the session opened (full-file reads of filter_peptides.R, dataset.R, process_peptide_data.R, sample_metadata.R, util_log.R, test_filtering.R and the cited slices of the others).
- Prompt check: "passed: the session's first user message equals the rendered prompt" (input/prompt_check.txt). The report's quoted prompt matches the session's first user message.

# Headline

All four verdicts in the report are supported by the code and documentation at the pinned commit, and all four found features plus all three new features are real and accurately labelled. I found no false claim and no verdict that the reviewer failed to open the cited evidence for. The two defects the report lists are both real; one is a genuine doc/code inconsistency (filter_min_peptide_per_prot documented per-group but counted across the whole column), and the second (intensity_all_group singular vs the documented "intensity_all_groups") is confirmed.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| FLT-STD-DOC | ✓ | confirmed | Documentation of each filter's rule exists in the man page, README, userguide and intro vignette; primary reference listed in inst/CITATION; no filter implements a published method. See 1. |
| FLT-UNB-LABELS | ✗ | confirmed | Group-based filtering with no documented statistical consequence for the test and no accounting mechanism. See 2. |
| FLT-PRV-RECORD | ✗ | confirmed | Masking keeps values recoverable but no per-value record of the removing rule; log records only settings and aggregate counts. See 3. |
| FLT-STD-TEST | ✗ | confirmed | Dedicated tests commented out; one reference-comparison assertion; no edge-case tests. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| filter by q-value or score | confirmed | Confidence-threshold detect flag and remove-never-above-threshold path exist and are documented. See 5. |
| filter by number of peptides per protein | confirmed | filter_min_peptide_per_prot -> filter_proteins_by_pepcount exists and is documented. See 6. |
| filter by detection count across all samples | confirmed | all_group filter requires pass in every group and is documented. See 7. |
| filter by detection count per group | confirmed | by_group/by_contrast and dataset_filter_custom implement it and are documented. See 8. |
| top-N peptide selection per protein by detection count and within-group variation | confirmed | filter_topn_peptides -> filter_proteins_by_topn using score_detect_cov; not a duplicate of any existing row. See 9. |
| protein removal by identifier/name (contaminants, IRT spike-ins, user regex, gene symbols) | confirmed | remove_proteins_by_name exists and is documented; no existing row covers it. See 10. |
| sample exclusion by flag or regex | confirmed | exclude column via sample_exclude_regex and the pass_noexclude path; no existing row covers it. See 11. |

# Details

## 1. FLT-STD-DOC: filters documented with their rules

I opened the roxygen block and generated man page: every filter parameter (filter_min_detect, filter_fraction_detect, filter_min_quant, filter_fraction_quant, filter_min_peptide_per_prot, filter_topn_peptides, by_group, all_group, by_contrast) is documented with a rule in `filter_peptides.R` L199-L231 and `man/filter_dataset.Rd` L22-L46. The README quickstart (L112-L123) gives recommended settings per acquisition mode, the userguide (L197-L228) repeats the rules, and the intro vignette (L96-L117) lists the feature-selection criteria and defines 'identified'/'quantified' (L113-L117). `inst/CITATION` lists the MS-DAP 2022 paper (doi:10.1021/acs.jproteome.2c00513) as the primary reference. The filters are the tool's own heuristics (detect/quant counts, peptides-per-protein, top-N CoV ranking), so no per-filter primary-reference citation applies. The `filter_min_peptide_per_prot` doc/code inconsistency is real but is correctly placed in the report's Defects noticed list; the verdict judges the documented design, not the defect.

- [filter_peptides.R roxygen and signature](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L199-L231)
- [man/filter_dataset.Rd arguments](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/filter_dataset.Rd#L22-L46)
- [intro vignette: criteria and terminology](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/intro.md#L96-L117)
- [inst/CITATION](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/CITATION#L1-L10)

## 2. FLT-UNB-LABELS: group labels in filtering

The filtering design is group-based throughout. `cache_filtering_data()` collapses the peptide table per peptide*sample-group (per-group detect/quant counts, filter_peptides.R L29-L100), `filter_dataset()` translates the criteria into per-group thresholds and computes a pass flag per peptide*group (L284-L299), and the application modes are explicitly group-aware (by_group L317-L330, all_group L333-L349, by_contrast L352-L394). `dataset_filter_custom()` and `differential_detection_filter()` also take groups/contrasts as first-class inputs. I searched the repository broadly for any statement of the statistical consequence or an accounting mechanism ("independent filter", "selection bias", "type-I", "multiple testing", "false positive rate", "inflate", "consequence", "account", "conservative") across doc/, R/ and README.md. The only relevant text is the practical trade-off note in the userguide (L216-L227) and the man page (L45), and the unrelated false-positive note in the differential-detection vignette (which concerns that metric's peptide-count requirement, not the group-aware filtering feeding DEA). No documentation links the group-dependent feature selection to the downstream p-values/FDR, and no code (e.g. independent filtering) accounts for it. The ✗ verdict holds.

- [userguide: trade-off discussion of filter scope](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L216-L227)

## 3. FLT-PRV-RECORD: recording removed values and rules

Filtering is non-destructive masking. `filter_dataset()` copies the original `intensity` into `intensity_by_group_<k>` / `intensity_all_group` / `intensity_<contrast>` and sets NA where a peptide fails (L320-L328, L336-L344, L386-L389), and `dataset_filter_custom()` does the same (L594-L599), so the original values remain recoverable. What is absent is the per-value rule record: the package-global log (`log_`, util_log.R L8-L28) records filter settings and aggregate retention counts (filter_peptides.R L444-L457) but never which individual peptides failed nor which of several simultaneously active rules removed them, and no per-value provenance object exists in the dataset. The column names encode the filter scope, not the specific rule per value. The ✗ verdict holds.

- [masking instead of deletion, by_contrast branch](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L386-L389)
- [global log mechanism](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_log.R#L8-L28)
- [filter settings and aggregate counts logged](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L444-L457)

## 4. FLT-STD-TEST: tests of filters and edge cases

`tests/testthat/test_filtering.R` is 52 lines long and every line starts with `#` (`grep -c "^#"` = 52), including a worked example that would have verified detect-based and CoV-based filtering. The only active `filter_dataset()` call that asserts behaviour is in `test_pipeline-vs-msqrob.R`: the reference "2+ values in each group" filter (L35-L38), the `filter_dataset(filter_min_detect=2, by_contrast=T)` call (L67-L73), and the assertion that `intensity_contrast: a vs b` equals the MSqRobSum abundances (L97-L99). `tests/prepare_test_datasets.R` calls `filter_dataset` only to build fixtures, and `tests/testthat.R` is a TODO comment block (no `test_check`). I found no edge-case tests (empty input, all-missing rows). The ✗ verdict holds.

- [commented-out dedicated filtering tests](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_filtering.R#L1-L52)
- [reference filter and assertion in the MSqRobSum comparison](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msqrob.R#L35-L38)
- [assertion on the by_contrast-filtered intensities](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msqrob.R#L97-L99)

## 5. filter by q-value or score

`import_dataset_in_long_format` (parse_longformat_generic.R L427) takes `confidence_threshold` (L418-L419) and `remove_peptides_never_above_confidence_threshold` (L419). The confidence block (L539-L550) sets `detect := is.finite(confidence) & confidence <= confidence_threshold`, and the removal path (L651-L658) marks peptides that never pass for removal. The intro vignette (L113-L117) defines 'identified' via a confidence q-value <= 0.01. One imprecision in the report: it lists fragpipe_ionquant/psm_file and proteomediscoverer_txt as users of `import_dataset_in_long_format`, but those route through `fragpipe_peptideresults_to_dataset` / their own code, which nonetheless apply the same confidence-threshold detect rule. The feature (filter by q-value/score) exists across all listed importers and the label is accurate.

- [confidence threshold documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L418-L419)
- [detect flag from confidence](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L539-L550)
- [remove peptides never above threshold](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L651-L658)

## 6. filter by number of peptides per protein

`filter_dataset` applies the min-peptide-per-protein filter for `filter_min_peptide_per_prot > 1` (filter_peptides.R L398-L408), calling `filter_proteins_by_pepcount` (L621-L634), which counts distinct peptides per protein in the given intensity column and masks peptides of proteins below the minimum. `man/filter_dataset.Rd` L33 and README L122 document the rule. Note the report's own defect: the documented rule is per-sample-group, but `filter_proteins_by_pepcount` counts across the whole filtered column. The feature itself (filter by number of peptides per protein) exists.

- [min-peptide filter application](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L398-L408)
- [filter_proteins_by_pepcount](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L621-L634)

## 7. filter by detection count across all samples

`filter_dataset(all_group=TRUE)` (filter_peptides.R L333-L349) masks `intensity_all_group` to NA unless the peptide passes in every group (`dt_filter_group_wide_noexclude$ngroup[i] == nrow(dataset$groups)`), and logs the retained count. `man/filter_dataset.Rd` L43 and README L123 document it. The report correctly notes the doc/code naming mismatch ("intensity_all_groups" in the doc vs `intensity_all_group` in the code, L336), which is a real defect.

- [all_group filter](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L333-L349)

## 8. filter by detection count per group

`filter_dataset` translates detect/quant criteria into per-group thresholds (filter_peptides.R L284-L299), applies the by-group filter (L317-L330) and the by-contrast filter (L352-L394), and `dataset_filter_custom` (L545+) offers `peptide_min_detect`/`peptide_frac_detect` with custom group/exclude definitions. `man/filter_dataset.Rd` L25-L45 and the userguide L202-L228 document the rules. Confirmed.

- [per-group thresholds and pass flags](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L284-L299)
- [by-group and by-contrast application](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L317-L330)

## 9. top-N peptide selection per protein by detection count and within-group variation

`filter_dataset(filter_topn_peptides > 0)` calls `filter_proteins_by_topn` (filter_peptides.R L411-L417, L676-L698), which merges a pre-cached `score_detect_cov` per peptide*group, sums it per peptide, and keeps the top N per protein. `score_detect_cov` (L136) is `ndetect_noexclude_fraction + (1 - cov_scale_quantiles)`, i.e. detection fraction plus one-minus-scaled-CoV. `man/filter_dataset.Rd` L35 and the intro vignette L107-L109 document the rule. No existing part row covers top-N selection, so it is a genuine new feature and the label is neutral.

- [top-N application](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L411-L417)
- [filter_proteins_by_topn](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L676-L698)
- [score_detect_cov definition](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L133-L136)

## 10. protein removal by identifier/name

`remove_proteins_by_name(dataset, irt_peptides, fasta_contaminants, regular_expression, gene_symbols)` (process_peptide_data.R L73-L145) removes proteins whose fasta headers match the IRT, contaminant, user-regex or gene-symbol patterns, and syncs the peptide table; L62-L71 documents the parameters. No existing part row covers protein removal by identifier/name, so it is a genuine new feature and the label is neutral.

- [remove_proteins_by_name](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/process_peptide_data.R#L73-L145)
- [parameter documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/process_peptide_data.R#L62-L71)

## 11. sample exclusion by flag or regex

`sample_metadata_custom` / `sample_metadata_from_filenames` (sample_metadata.R L40, L153) accept `sample_exclude_regex`, and the exclude column is set in `sample_metadata_sort_and_filter` (L442-L457); `man/sample_metadata_custom.Rd` L20 and sample_metadata.R L125 document the flag. The filtering code computes `size_noexclude`/`ndetect_noexclude_min` and uses the `pass_noexclude` path (filter_peptides.R L284-L299, L326, L338-L339), so excluded samples are disregarded. No existing part row covers sample exclusion, so it is a genuine new feature and the label is neutral.

- [exclude column from regex](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L442-L457)
- [noexclude filter path](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L284-L299)

# Not run

- The tool's code and tests were not installed or executed (skill rule); I did not verify whether the MSqRobSum/msEmpiRe pipeline-comparison tests actually run and pass. The repository contains no CI workflow configuration.
- The PDF-report generation path (report_as_rmarkdown.R, generate_pdf_report) was not traced, so whether the filter-settings log is embedded in generated output reports was not independently checked.
- The report's claim that the reviewed session never executed tool code is corroborated by the session; I did not attempt to reproduce the MS-DAP pipeline.
