---
title: "msdap — Filtering: AI-assisted part review"
author: "qpda-review operator (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: msdap
  part: filtering
  components:
    - name: msdap
      repository: https://github.com/ftwkoopmans/msdap
      version: 8af39053b3b0df82601ee63d75eda275b7cedf6a
      commit: 8af39053b3b0df82601ee63d75eda275b7cedf6a
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: FLT-STD-DOC
      verdict: "✓"
      reason: "Every filter is documented with its rule in man pages, README, userguide and intro vignette, and the package lists a primary reference; the filters are the tool's own heuristics, so no per-filter method citation applies. See 1."
    - criterion: FLT-UNB-LABELS
      verdict: "✗"
      reason: "Filters are group-based by design, but the documentation only discusses practical trade-offs, never the statistical consequence of group-aware filtering for the test, and no accounting mechanism exists. See 2."
    - criterion: FLT-PRV-RECORD
      verdict: "✗"
      reason: "Filtering masks values as NA in new columns so removed data stays recoverable, but no record links each removed value or feature to the rule that removed it; only a global console log of settings and aggregate counts exists. See 3."
    - criterion: FLT-STD-TEST
      verdict: "✗"
      reason: "The dedicated test file is fully commented out; the only active assertion covers one filter configuration against a reference implementation, and no edge-case tests (empty input, all-missing rows) exist. See 4."
  features:
    - label: filter by q-value or score
      status: "found"
      implementation: "confidence_threshold parameter of import_dataset_in_long_format() (used by import_dataset_diann, import_dataset_spectronaut, import_dataset_fragpipe_ionquant, import_dataset_fragpipe_psm_file, import_dataset_encyclopedia, import_dataset_proteomediscoverer_txt): peptides that never pass the q-value/score threshold are removed at import (remove_peptides_never_above_confidence_threshold, default TRUE); otherwise the threshold defines the per-sample 'detect' flag that drives detection-count filtering"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L539-L550 and https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L651-L658"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L418-L419 and https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/intro.md#L113-L117"
    - label: filter by number of peptides per protein
      status: "found"
      implementation: "filter_dataset(filter_min_peptide_per_prot), applied via filter_proteins_by_pepcount(); dataset_filter_custom(protein_min_peptides) offers the per-group variant"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L398-L408 and https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L621-L634"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/filter_dataset.Rd#L33 and https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/README.md#L122"
    - label: filter by detection count across all samples
      status: "found"
      implementation: "filter_dataset(all_group = TRUE) applies the detect/quant count criteria across every sample group (a peptide must pass in all groups); at import, remove_peptides_never_above_confidence_threshold removes peptides never confidently detected in any sample"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L333-L349"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/filter_dataset.Rd#L43 and https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/README.md#L123"
    - label: filter by detection count per group
      status: "found"
      implementation: "filter_dataset(filter_min_detect, filter_fraction_detect, filter_min_quant, filter_fraction_quant) with by_group = TRUE or by_contrast = TRUE; dataset_filter_custom(peptide_min_detect, peptide_frac_detect) offers the same rules with custom group/exclude definitions"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L284-L299, https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L317-L330 and https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L352-L394"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/filter_dataset.Rd#L25-L45 and https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L202-L228"
  new_features:
    - label: "top-N peptide selection per protein by detection count and within-group variation"
      implementation: "filter_dataset(filter_topn_peptides), applied via filter_proteins_by_topn() using a pre-cached score of detection fraction plus 1-minus-scaled-CoV per peptide*group"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L411-L417 and https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L676-L698"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/filter_dataset.Rd#L35 and https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/intro.md#L107-L109"
    - label: "protein removal by identifier/name (contaminants, IRT spike-ins, user regex, gene symbols)"
      implementation: "remove_proteins_by_name(irt_peptides, fasta_contaminants, regular_expression, gene_symbols)"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/process_peptide_data.R#L73-L145"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/process_peptide_data.R#L62-L71"
    - label: "sample exclusion by flag or regex"
      implementation: "exclude column of dataset$samples, set by sample_metadata_custom(sample_exclude_regex) / sample_metadata_from_filenames(); filtering code disregards excluded samples via the pass_noexclude path"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L442-L457 and https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L284-L299"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/sample_metadata_custom.Rd#L20 and https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L125"
  defects:
    - summary: "filter_min_peptide_per_prot is documented as a per-sample-group rule ('in order for a peptide to pass in a sample group, how many peptides should be available'), but filter_proteins_by_pepcount() counts peptides per protein across the whole filtered intensity column, not within each group"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L211 and https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L621-L634"
    - summary: "filter_dataset documentation says failing peptides get NA in the 'intensity_all_groups' column, but the code creates a column named 'intensity_all_group' (singular)"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L216 and https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L336"
  not_run:
    - "No tool code was installed or executed; tests were read, not run (skill rule). Whether the pipeline-comparison tests actually pass, or run in CI, was not verified; the repository contains no CI workflow configuration."
    - "The PDF report generation path (report_as_rmarkdown.R, generate_pdf_report) was only skimmed for filtering references; whether the filter-settings log is embedded in generated output reports was not fully traced, so the FLT-PRV-RECORD verdict rests on the dataset object structure and the log mechanism."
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

# Skill

qpda-review, from local plugin (skill directory `<repository>/skills/qpda-review`); commit not recorded.

# Method

- Components cloned: msdap at 8af39053b3b0df82601ee63d75eda275b7cedf6a
- Commands run, verbatim, with their exit status:
  - `git init -q src/msdap && git -C src/msdap fetch -q --depth 1 https://github.com/ftwkoopmans/msdap 8af39053b3b0df82601ee63d75eda275b7cedf6a && git -C src/msdap checkout -q --detach FETCH_HEAD && git -C src/msdap rev-parse HEAD` (exit 0; HEAD = 8af39053b3b0df82601ee63d75eda275b7cedf6a)
  - `ls`, `find`, `grep -rn`, `nl -ba` read-only inspections of R/, man/, doc/, tests/, README.md, inst/CITATION (all exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

MS-DAP filters peptides before differential expression by detection/quantification counts (per group, across all groups, or per contrast), by minimum peptides per protein, and by an internal detection+CoV quality score (top-N), with q-value/score thresholds applied at import time. The filters are well documented and their rules are transparent, and filtering is non-destructive (masking, not deletion). However, the group-aware filtering is nowhere linked to its statistical consequences for the test, removed values are not recorded with the rule that removed them, and test coverage of the filtering module is essentially absent (the dedicated test file is fully commented out).

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| FLT-STD-DOC | ✓ | Every filter is documented with its rule; primary reference listed at package level. See 1. |
| FLT-UNB-LABELS | ✗ | Group labels drive the filters; consequence for the test is not documented or accounted for. See 2. |
| FLT-PRV-RECORD | ✗ | Removed values stay recoverable (masking), but no per-value record of the removing rule. See 3. |
| FLT-STD-TEST | ✗ | One reference-comparison assertion for a single configuration; dedicated tests commented out; no edge-case tests. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| filter by q-value or score | found | [confidence_threshold / remove_peptides_never_above_confidence_threshold in import_dataset_in_long_format()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L539-L550), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/intro.md#L113-L117) |
| filter by number of peptides per protein | found | [filter_dataset(filter_min_peptide_per_prot)](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L398-L408), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/filter_dataset.Rd#L33) |
| filter by detection count across all samples | found | [filter_dataset(all_group = TRUE)](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L333-L349), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/filter_dataset.Rd#L43) |
| filter by detection count per group | found | [filter_dataset(by_group / by_contrast, filter_min_detect, filter_fraction_detect)](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L284-L299), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L202-L228) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| top-N peptide selection per protein by detection count and within-group variation | [filter_dataset(filter_topn_peptides) / filter_proteins_by_topn()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L676-L698) |
| protein removal by identifier/name (contaminants, IRT spike-ins, user regex, gene symbols) | [remove_proteins_by_name()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/process_peptide_data.R#L73-L145) |
| sample exclusion by flag or regex | [exclude column via sample_metadata_custom(sample_exclude_regex)](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L442-L457) |

# Details

## 1. FLT-STD-DOC: filters documented with their rules

The main entry point `filter_dataset()` documents every filter parameter as a rule in its roxygen block and generated man page: `filter_min_detect`, `filter_fraction_detect`, `filter_min_quant`, `filter_fraction_quant` ("in order for a peptide to 'pass' in a sample group, in how many replicates must it be detected?" etc.), `filter_min_peptide_per_prot` and `filter_topn_peptides` ([filter_peptides.R L199-L231](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L199-L231), [man/filter_dataset.Rd L22-L46](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/filter_dataset.Rd#L22-L46)). The same filters are described for users in the README quickstart with recommended settings per acquisition mode ([README.md L112-L123](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/README.md#L112-L123)), in the userguide ([doc/userguide.md L197-L228](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L197-L228)), and as a list of validity criteria in the intro vignette ([doc/intro.md L96-L117](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/intro.md#L96-L117)).

On terminology (G1.3), the intro vignette defines 'identified' and 'quantified' explicitly, including that 'identified' means a confidence q-value <= 0.01 for DIA datasets ([doc/intro.md L113-L117](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/intro.md#L113-L117)). On G1.0, the package lists the MS-DAP platform paper (Koopmans et al., J. Proteome Res. 2022, doi:10.1021/acs.jproteome.2c00513) as its primary reference in [inst/CITATION](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/CITATION#L1-L10). The filters themselves are tool-specific heuristics rather than implementations of a cited published method, so no per-filter primary reference applies. (One documentation/code inconsistency on `filter_min_peptide_per_prot` is listed under Defects noticed; it does not change this verdict, which judges the documented design.)

- [filter_dataset roxygen and signature](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L199-L231)
- [man/filter_dataset.Rd arguments](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/filter_dataset.Rd#L22-L46)
- [intro vignette: feature-selection criteria and terminology](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/intro.md#L96-L117)
- [inst/CITATION](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/CITATION#L1-L10)

## 2. FLT-UNB-LABELS: group labels in filtering

The filtering design is group-based throughout. `cache_filtering_data()` collapses the peptide table per peptide*sample-group (per-group detection and quantification counts, [filter_peptides.R L29-L100](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L29-L100)); `filter_dataset()` translates the detect/quant criteria into per-group thresholds and computes a pass flag per peptide*group ([filter_peptides.R L284-L299](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L284-L299)); and the three application modes are explicitly group-aware: `by_group` (per group), `all_group` (pass in every group), and `by_contrast` (pass in both sides of each contrast, [filter_peptides.R L352-L394](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L352-L394)). `dataset_filter_custom()` and `differential_detection_filter()` likewise take groups/contrasts as first-class inputs ([filter_peptides.R L511-L545](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L511-L545), [stats_differential_detect.R L252-L291](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_detect.R#L252-L291)).

The criterion is met only if the tool also documents the consequence of this group-awareness for the statistical test and accounts for it. The documentation discusses practical trade-offs — e.g. that `by_contrast` "optimizes available data in each contrast" but "complicates interpretation since the exact data used is different in each contrast" ([doc/userguide.md L216-L227](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L216-L227), [man/filter_dataset.Rd L45](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/filter_dataset.Rd#L45)) — but I found no statement anywhere in the repository about how group-dependent feature selection affects the downstream DEA p-values or FDR (no discussion of independent filtering, of selection bias in group-wise subsetting, or of contrast-specific peptide sets inflating type-I error), and no mechanism in the code that accounts for it. The differential-detection vignette shows awareness of false positives from weak evidence in that separate analysis ([doc/differential_detection.md L210-L223](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/differential_detection.md#L210-L223)), but that concerns the DD metric's peptide-count requirement, not the label-aware filtering feeding DEA. Verdict: ✗.

- [filter_dataset signature with by_group/all_group/by_contrast](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L222-L231)
- [userguide: trade-off discussion of filter scope](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L216-L227)

## 3. FLT-PRV-RECORD: recording removed values and rules

Filtering in MS-DAP is non-destructive masking: `filter_dataset()` copies the original `intensity` column into new `intensity_by_group` / `intensity_all_group` / `intensity_<contrast>` columns and sets NA where a peptide fails the filters, keeping the original data recoverable ([filter_peptides.R L201](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L199-L202), [L386-L389](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L386-L389)); `dataset_filter_custom()` does the same ([filter_peptides.R L594-L599](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L594-L599)). Excluded samples are recorded in the `exclude` column of `dataset$samples`. The column names encode which filter variant produced each column, and `print_available_filtering_results()` labels them ([dea.R L94-L110](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L94-L110)).

What is missing is the record itself: no object stores, per removed value, feature or sample, the rule that removed it. The filter settings and aggregate retention counts ("N/M peptides were retained after filtering within ...") go to a package-global console log (`log_`, [util_log.R L8-L28](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_log.R#L8-L28), settings logged at [filter_peptides.R L444-L457](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L444-L457)) that is not part of the dataset object, and it records neither which individual peptides failed nor which of several simultaneously applied rules removed them. Recoverability is therefore satisfied (the raw column persists), but "recorded with the rule that removed it" is not. Verdict: ✗.

- [masking instead of deletion, by_contrast branch](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L386-L389)
- [global log mechanism](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_log.R#L8-L28)
- [filter settings and aggregate counts logged](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L444-L457)

## 4. FLT-STD-TEST: tests of filters and edge cases

The dedicated test file `tests/testthat/test_filtering.R` is entirely commented out — all 52 lines are `#` comments, including a worked example that would have verified detect-based and CoV-based filtering against hand-computed expectations ([test_filtering.R L1-L52](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_filtering.R#L1-L52)). The only active test exercising `filter_dataset()` is the MSqRobSum pipeline comparison, which runs `filter_dataset(filter_min_detect = 2, by_contrast = T)` and asserts that the resulting `intensity_contrast: a vs b` column equals the peptide abundances from the reference MSqRobSum code that applies the equivalent "2+ values in each group" filter ([test_pipeline-vs-msqrob.R L35-L38](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msqrob.R#L35-L38), [L67-L73](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msqrob.R#L67-L73), [L97-L99](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msqrob.R#L97-L99)). That is a correctness test against a previous implementation (G5.4b-style) for one filter configuration (per-group minimum detection count, by-contrast scope).

No other active test covers `filter_dataset()`, `dataset_filter_custom()`, `filter_proteins_by_pepcount()` or `filter_proteins_by_topn()` (`prepare_test_datasets.R` calls `filter_dataset` to prepare fixtures, not to assert filter behaviour), and there are no edge-condition tests for empty input or all-missing rows (G5.8a, G5.8c). The criterion asks for tests against known results *and* edge cases; only the former exists, and only for one configuration. Verdict: ✗.

- [commented-out dedicated filtering tests](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_filtering.R#L1-L52)
- [reference filter in the MSqRobSum comparison](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msqrob.R#L35-L38)
- [assertion on the by_contrast-filtered intensities](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msqrob.R#L97-L99)

# Defects noticed

- `filter_min_peptide_per_prot` is documented as a per-sample-group rule ("in order for a peptide to 'pass' in a sample group, how many peptides should be available after detect filters?", [filter_peptides.R L211](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L211), echoed in [man/filter_dataset.Rd L33](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/filter_dataset.Rd#L33) and the intro vignette's per-group validity criteria at [doc/intro.md L100-L111](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/intro.md#L100-L111)), but the implementation counts peptides per protein across the entire filtered intensity column without splitting by group ([filter_proteins_by_pepcount, filter_peptides.R L621-L634](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L621-L634), applied at [L402-L408](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L402-L408)).
- The `filter_dataset` documentation says peptides failing the all-group filter get NA "in the intensity_all_groups column" ([filter_peptides.R L216](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L216), [man/filter_dataset.Rd L43](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/filter_dataset.Rd#L43)), but the code creates `intensity_all_group` (singular, [filter_peptides.R L336](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L336)).

# Not run

- No tool code was installed or executed and no tests were run (skill rule); in particular, whether the MSqRobSum/msEmpiRe pipeline-comparison tests actually execute and pass was not verified. The repository at this commit contains no CI workflow configuration (`.github/` absent), so automated test execution could not be checked.
- The PDF-report generation path (`report_as_rmarkdown.R`, `generate_pdf_report`) was only skimmed for filtering references; whether the global filter-settings log is embedded in generated output reports was not fully traced. The FLT-PRV-RECORD verdict rests on the dataset object structure and the log mechanism instead.
- Whether the q-value/score classification at import (`confidence_threshold` in the parser family) is described as "filtering" anywhere in the user-facing documentation was judged from the parameter documentation and the intro vignette's definition of 'identified'; no dedicated userguide section on import-time score thresholds was located.