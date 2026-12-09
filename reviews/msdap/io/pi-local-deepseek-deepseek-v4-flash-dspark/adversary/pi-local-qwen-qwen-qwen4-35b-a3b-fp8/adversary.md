---
title: "msdap — IO: adversary review"
author: "Wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: msdap
  part: io
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: IO-STD-INPUT
      outcome: "confirmed"
      reason: "Every cited range shows the claimed length/type assertions, diagnostic append_log messages, duplicate peptide_id*sample_id error and protein_id/sample_id uniqueness checks. See 1."
    - criterion: IO-STD-OUTPUT
      outcome: "confirmed"
      reason: "No \\value section exists in any import_dataset_*.Rd or in the three cited export man pages, and no active test asserts return/written structure; only downstream DEA results are asserted. See 2."
    - criterion: IO-PRV-SOURCE
      outcome: "confirmed"
      reason: "No field of the returned dataset or of the integrity check records the source software or its version; only acquisition_mode is set by the importers. See 3."
  feature_checks:
    - label: reads DIA-NN output
      outcome: "confirmed"
      reason: "import_dataset_diann() exists at the cited lines, reads the DIA-NN report (tsv or parquet) and is documented in the userguide at the cited lines. See 4."
    - label: reads MaxQuant output
      outcome: "confirmed"
      reason: "import_dataset_maxquant_evidencetxt() exists at the cited lines with input checks, and the MaxQuant userguide section documents it at the cited lines. See 4."
    - label: reads FragPipe output
      outcome: "confirmed"
      reason: "All three cited FragPipe importers exist (ionquant, psm_file, ionquant__legacy in parse_fragpipe_legacy.R) and the FragPipe userguide section documents them. See 4."
    - label: reads Spectronaut output
      outcome: "confirmed"
      reason: "import_dataset_spectronaut() spans the cited range and returns the dataset; the Spectronaut userguide section documents it at the cited lines. See 4."
    - label: reads a generic long or wide table
      outcome: "confirmed"
      reason: "import_dataset_in_long_format() and import_expressionset() exist at the cited lines and both man pages document the functions at the cited lines. See 4."
    - label: reads other vendor output formats (MetaMorpheus, Skyline, OpenSWATH, EncyclopeDIA, ProteomeDiscoverer, Peaks, OpenMS, Proteoscape)
      outcome: "confirmed"
      reason: "All eight importer functions exist at or near the cited lines with neutral labels; seven of eight have userguide sections in the cited range; Proteoscape is only in a man page, not the userguide. See 5."
  not_run:
    - "Nothing of the tool was installed or executed; all evidence was re-verified by reading the clone at the pinned commit with read-only commands."
    - "The reviewed report's 'not found' entry for AlphaDIA was not re-verified as a feature (only 'found' and new entries are checked); my own grep for 'alphadia' across the clone returned 0 matches, consistent with the report."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: msdap
> Part: io
> Components, each to be cloned at the given version:
> - msdap: https://github.com/ftwkoopmans/msdap at 8af39053b3b0df82601ee63d75eda275b7cedf6a
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: msdap at `8af39053b3b0df82601ee63d75eda275b7cedf6a` (git rev-parse HEAD = `8af39053b3b0df82601ee63d75eda275b7cedf6a`)
- Session read: the session shows only read-only inspection — `git clone`/`fetch` of the pinned commit, `ls`, `cat`, `nl -ba ... | sed -n`, `grep`/`grep -rn`/`grep -rni` over the clone, `wc`, plus `read` on the skill references, README, userguide, R/dataset.R, R/export_data_tables.R, R/parse_expressionset.R, R/parse_longformat_generic.R, R/parse_maxquant.R, R/quickstart.R, R/util_expressionset.R, R/util_files.R and the testthat files, and `write`/`edit` on ./report.md only. No tool code, tests or scripts were executed; nothing was installed. The session also grepped report.Rmd and viewed its lines 1-6 and 700-720 and 667-695, and viewed parse_fragpipe.R, parse_metamorpheus.R, parse_encyclopedia.R, parse_peaks.R, parse_openms.R and parse_proteomediscoverer_txt.R ranges cited in the report, so all cited evidence links were opened. No prompt-instruction text was found in the repository.
- Prompt check: passed — "passed: the session's first user message equals the rendered prompt"

# Headline

All three verdict checks are confirmed and all five checked features (four found, one new) are confirmed; no false claims and no duplicates were found. The session shows the reviewer opened every cited evidence link and ran nothing but read-only inspection. Two minor caveats: some non-core man pages (import_fasta, export_stats_genesummary) do carry `\value`, and MaxQuant/ProteomeDiscoverer imports fold the raw-file name into `sample_id`, but neither changes any verdict; and Proteoscape is documented only in a man page, not in the cited userguide range.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| IO-STD-INPUT | ✓ | confirmed | All cited lines show the claimed length/type checks, diagnostics, duplicate-ID error and uniqueness assertions. See 1. |
| IO-STD-OUTPUT | ✗ | confirmed | No `\value` in the import_dataset_* or cited export man pages; no active test asserts returned/written structure. See 2. |
| IO-PRV-SOURCE | ✗ | confirmed | No source-software or version field anywhere in the dataset object or its integrity check. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| reads DIA-NN output | confirmed | import_dataset_diann() at cited lines reads the DIA-NN tsv/parquet report; documented in userguide. See 4. |
| reads MaxQuant output | confirmed | import_dataset_maxquant_evidencetxt() at cited lines with input validation; documented in userguide. See 4. |
| reads FragPipe output | confirmed | ionquant, psm_file and ionquant__legacy importers all exist; documented in userguide. See 4. |
| reads Spectronaut output | confirmed | import_dataset_spectronaut() spans the cited range and returns the dataset; documented in userguide. See 4. |
| reads a generic long or wide table | confirmed | Generic long parser and ExpressionSet (wide) importer exist at cited lines; both man pages document them. See 4. |
| reads other vendor output formats (MetaMorpheus, Skyline, OpenSWATH, EncyclopeDIA, ProteomeDiscoverer, Peaks, OpenMS, Proteoscape) | confirmed | All eight functions exist; seven have userguide sections in the cited range; Proteoscape only has a man page. Not covered by any existing part row. See 5. |

# Details

## 1. IO-STD-INPUT: validation claims verified line by line

I opened every cited range at the pinned commit. `import_dataset_in_long_format()` (parse_longformat_generic.R L427-464) checks that exactly one of `filename`/`x` is supplied (L432-434, error via `append_log`), that `filename` is a character string of length ≥ 3 (L438-440), that `x` is a data.frame (L447-449), that `attributes_required`/`attributes_optional` are lists without overlap (L450-458) and that a minimal attribute set is present (L461-464) — matching the claimed G2.0/G2.1 assertions with diagnostic messages. The decimal-separator diagnostic and re-parse is at L483-495. The duplicate `peptide_id*sample_id` error with an informative message is at L594-623. `check_valid_tibble_proteins` asserts unique `protein_id` (dataset.R L184-187) and `check_valid_tibble_samples` asserts unique `sample_id` (dataset.R L226-229). The MaxQuant wrapper validates `collapse_peptide_by` and the txt directory (parse_maxquant.R L12-22) and the FragPipe wrapper validates `path`, `acquisition_mode`, `confidence_threshold` and `collapse_peptide_by` (parse_fragpipe.R L28-46). The verdict ✓ stands.

- [sanity checks](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L431-L464)
- [duplicate peptide_id*sample_id](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L594-L623)
- [protein_id uniqueness](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dataset.R#L184-L187)

## 2. IO-STD-OUTPUT: no \value on the core IO pages, no structure tests

`grep -rln '\value' man/` shows `\value` in 23 pages, but none of the `import_dataset_*.Rd` pages and none of `export_statistical_results.Rd`, `export_protein_abundance_matrix.Rd`, `export_peptide_abundance_matrix.Rd` — the pages the report cites — contain one. Caveat: `import_fasta.Rd`, `import_protein_metadata_from_fasta.Rd` and `export_stats_genesummary.Rd` do carry `\value`, so the report's blanket phrasing about "the export functions" is slightly broad, but the claimed functions and the returned dataset object are indeed undocumented as to structure. On tests: all 164 non-empty lines of test_fragpipe_parser.R and all 52 non-empty lines of test_filtering.R start with `#` (fully commented out); the active tests (test_pipeline-vs-msempire.R, test_dea_reproducibility.R, test_normalization*.R, test_pipeline-vs-msqrob.R) only assert downstream DEA/normalisation values, never the classes, dimensions, column names or types of imported or written results. The ✗ verdict stands.

- [export functions without \value](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/export_data_tables.R#L11-L12)
- [commented-out test file](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_fragpipe_parser.R#L1-L8)

## 3. IO-PRV-SOURCE: source software and version are not recorded

The importers attach only `acquisition_mode` to the returned dataset (parse_longformat_generic.R L238-239 for DIA-NN; parse_expressionset.R L83 returns `list(samples, proteins, peptides, acquisition_mode)`), and `check_dataset_integrity()` requires only `peptides`, `proteins`, `samples`, `acquisition_mode` (dataset.R L77). A grep for `software_version`, `source_software` and similar terms across R/ finds nothing that records the upstream quantification software or its version; only `msdap_version()` (util_generic.R) records the version of MS-DAP itself, and the PDF report (report.Rmd L3, L700-718) records that plus session info — in the report, not with the data. Nuance the report understates in its favour is irrelevant here: the MaxQuant importer maps the `Raw file` column onto `sample_id` (parse_maxquant.R L137), so raw input filenames survive as sample identifiers in some importers, but the criterion (source software, its version and input files recorded) is conjunctive and the software/version part fails outright. The ✗ verdict stands.

- [dataset integrity requirements](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dataset.R#L77)
- [report records versions, not upstream software](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L700-L718)

## 4. Found features: DIA-NN, MaxQuant, FragPipe, Spectronaut, generic long/wide

- DIA-NN: `import_dataset_diann()` at parse_longformat_generic.R L197-240 reads report.tsv or report.parquet (arrow) and delegates to the generic parser; userguide.md L469-473 names the function. Confirmed.
- MaxQuant: `import_dataset_maxquant_evidencetxt()` at parse_maxquant.R L8-22 validates parameters and the txt directory and maps evidence.txt columns; userguide.md L324-338 documents the required txt folder and the function. Confirmed.
- FragPipe: `import_dataset_fragpipe_ionquant()` (parse_fragpipe.R L28-46), `import_dataset_fragpipe_psm_file()` (L205-219) and `import_dataset_fragpipe_ionquant__legacy()` (parse_fragpipe_legacy.R L19) all exist and are exported (NAMESPACE L41-43); userguide.md L372-408 documents both current and legacy/psm paths. Confirmed.
- Spectronaut: `import_dataset_spectronaut()` spans parse_longformat_generic.R L260-345 and ends with `ds$acquisition_mode = "dia"; return(ds)`; userguide.md L498-535 documents the custom report schema and the function. Confirmed.
- Generic long/wide: `import_dataset_in_long_format()` (parse_longformat_generic.R L427-430) and `import_expressionset()` (parse_expressionset.R L15-18) exist; man/import_dataset_in_long_format.Rd L3-5 and man/import_expressionset.Rd L3-5 name and describe them. The "wide" variant is specifically a Biobase ExpressionSet, which the label and report both state accurately. Confirmed.

## 5. New feature: eight other vendor importers

All eight functions exist at or one line off the cited anchors: `import_dataset_metamorpheus()` (parse_metamorpheus.R L9), `import_dataset_skyline()` (parse_longformat_generic.R L151), `import_dataset_openswath()` (L116), `import_dataset_encyclopedia()` (parse_encyclopedia.R L16), `import_dataset_proteomediscoverer_txt()` (parse_proteomediscoverer_txt.R L35), `import_dataset_peaks()` (parse_peaks.R L8), `import_dataset_openms_mztab()` (parse_openms.R L22), `import_dataset_proteoscape()` (parse_longformat_generic.R L18). The label is neutral. No existing part row covers these formats (rows are DIA-NN, MaxQuant, FragPipe, Spectronaut, AlphaDIA, generic long/wide, container writing), so not a duplicate. userguide.md L340-644 contains sections for MetaMorpheus (L340), Skyline (L356), OpenSWATH (L475), EncyclopeDIA (L481), ProteomeDiscoverer (L549), Peaks (L579) and OpenMS (L602); Proteoscape has no userguide section (a repo-wide grep finds it only in R/parse_longformat_generic.R and its generated man page import_dataset_proteoscape.Rd), a minor documentation gap that does not overturn the feature. Confirmed.

The report's Defects-noticed entry also checks out: parse_expressionset.R L66-70 assigns the detected modified-sequence column to `tib$sequence_plain` (L68) while logging "found modified peptide sequences", and `sequence_modified` is never assigned from that column — a genuine contradiction of intent, recorded as a defect rather than a verdict issue.

# Not run

- Nothing of the tool was installed or executed; all evidence was re-verified by reading the clone at the pinned commit with read-only commands only.
- The reviewed report's "not found" entry for AlphaDIA was not re-checked as a feature (only "found" and new entries are checked per the skill); my own `grep -rni alphadia` across the whole clone returned 0 matches, consistent with the report's claim.
- Runtime behaviour of any importer or exporter against real vendor files was not verified, by me or by the reviewed session.