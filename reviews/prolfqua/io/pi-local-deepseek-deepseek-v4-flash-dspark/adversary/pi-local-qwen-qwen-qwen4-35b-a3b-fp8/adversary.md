---
title: "prolfqua — IO: adversary review"
author: "Witold Wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: prolfqua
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
      reason: "Classed input checks and duplicate-key rejection are present at the cited lines and tested. See 1."
    - criterion: IO-STD-OUTPUT
      outcome: "confirmed"
      reason: "EA4.0/EA6.0 are met by cited tests; the container writers write to the exact path with no suffix generation, so the G4.0 gap stands. See 2."
    - criterion: IO-PRV-SOURCE
      outcome: "confirmed"
      reason: "Only the source software name is recorded; no source software version and no input file paths are stored with the imported data. See 3."
  feature_checks:
    - label: reads DIA-NN output
      outcome: "confirmed"
      reason: "preprocess_DIANN() exists at the cited range with its helpers, exported and documented in the vignette. See 4."
    - label: reads MaxQuant output
      outcome: "confirmed"
      reason: "preprocess_MQ_peptide() exists at the cited range; tidyMQ_Peptides() and get_MQ_peptide_files() exist and are exported. See 4."
    - label: reads FragPipe output
      outcome: "confirmed"
      reason: "preprocess_FP_PSM() exists at the cited range; its helpers exist and are exported. See 4."
    - label: reads Spectronaut output
      outcome: "confirmed"
      reason: "preprocess_BGS() exists at the cited range; read_BGS() and get_BGS_files() exist and are exported. See 4."
    - label: reads a generic long or wide table
      outcome: "confirmed"
      reason: "build_lfqdata() exists at the cited range; the vignette documents long format and pivot_longer() conversion of wide tables. See 4."
    - label: writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)
      outcome: "confirmed"
      reason: "lfqdata_to_summarized_experiment(), write_summarized_experiment_h5ad() and preprocess_anndata_from_lfq() exist at the cited ranges and are exported and documented. See 4."
    - label: reads MzMine output
      outcome: "confirmed"
      reason: "preprocess_mzMine() exists at the cited range with tidy_mzMineFeatures() and get_mzMine_files(); label is neutral and no part row covers it. See 5."
    - label: reads Compound Discoverer output
      outcome: "confirmed"
      reason: "preprocess_CD() exists at the cited range with get_CD_export_files(); label is neutral and no part row covers it. See 5."
  not_run:
    - "Nothing could not be checked: every cited evidence file and line range was opened in the local clones at the pinned commits. Readers were not executed against real quantification files, matching the review's own Not run entry."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: prolfqua
> Part: io
> Components, each to be cloned at the given version:
> - prolfqua: https://github.com/fgcz/prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038
> - prolfquapp: https://github.com/prolfqua/prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038; prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6 (verified with `git rev-parse HEAD`).
- Session read: the session (pi JSONL, 231 messages, 114 tool calls) shows the reviewer loading the qpda-review skill and its references, cloning both components at the pinned SHAs, then running about 100 read-only inspection commands (`ls`, `grep`, `nl -ba`/`sed -n`, `find`, `wc`) over the clones: R/ source, man pages, vignettes, READMEs, AGENTS.md and the testthat files cited in the report. It also wrote report.md and validated its YAML with `ruby -ryaml` and `python3` (two attempts failed, retried successfully), and ran `pi --version` and `date`. Nothing of the tool was installed or executed; the two `isError: true` results were the failed YAML-parse attempts on the report itself, not the tool's code.
- Prompt check: "passed: the session's first user message equals the rendered prompt" (from input/prompt_check.txt).
- Every file cited in the report was opened by the reviewer within the session (checked tool-call by tool-call against the command list above); every cited range was re-opened here with line numbers at the pinned commits.

# Headline

All three verdicts are confirmed (IO-STD-INPUT ✓, IO-STD-OUTPUT ✗, IO-PRV-SOURCE ✗) and all eight feature checks (six found rows plus two proposed new rows) are confirmed; there are no false feature claims and no disputed verdicts. The session shows no execution of the tool's code and no instruction text from the repositories was followed; the two agent-directed instruction files the report lists under Defects noticed do exist at the cited lines and were correctly treated as untrusted material.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| IO-STD-INPUT | ✓ | confirmed | `.assert_response_data()`, `setup_analysis()` and the duplicate-key abort are at the cited lines with classed errors, and the cited tests assert them. See 1. |
| IO-STD-OUTPUT | ✗ | confirmed | The EA4.0/EA6.0 tests exist and assert what the report says; `write_h5ad_atomic()` and `write_summarized_experiment_h5ad()` write to the exact path with no suffix parsing anywhere in the writers. See 2. |
| IO-PRV-SOURCE | ✗ | confirmed | `source_software` is stored in the AnnData `uns` and SummarizedExperiment metadata, but no source software version and no input file paths are recorded with the imported data. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| reads DIA-NN output | confirmed | `preprocess_DIANN()` at preprocess_DIANN.R L225-286 uses `diann_read_output()`, `read_diann_report()` and `diann_output_to_peptide()`; the vignette lists it. See 4. |
| reads MaxQuant output | confirmed | `preprocess_MQ_peptide()` at preprocess_MaxQuant.R L213-267; `tidyMQ_Peptides()` (L121) and `get_MQ_peptide_files()` (L171) exist and are exported. See 4. |
| reads FragPipe output | confirmed | `preprocess_FP_PSM()` at preprocess_FP_PSM.R L250-311; `tidy_FragPipe_psm()` (L158), `tidy_FragPipe_combined_protein()` (L77), `get_FP_PSM_files()` (L233) exist and are exported. See 4. |
| reads Spectronaut output | confirmed | `preprocess_BGS()` at preprocess_BGS_default.R L97-150 uses `read_BGS()` (L5) and `get_BGS_files()` (L44), both exported. See 4. |
| reads a generic long or wide table | confirmed | `build_lfqdata()` at tidyMS_data_setup.R L310-314; the vignette documents long format and the `tidyr::pivot_longer()` conversion (L20, L53). See 4. |
| writes an analysis-ready container (e.g. SummarizedExperiment, AnnData) | confirmed | `lfqdata_to_summarized_experiment()` (LFQData.R L624-639), `write_summarized_experiment_h5ad()` (L46-51), `preprocess_anndata_from_lfq()` (L83-172) all exist, are exported, and the man page documents the h5ad writer. See 4. |
| reads MzMine output (new) | confirmed | `preprocess_mzMine()` at preprocess_MzMine.R L107-158 with `tidy_mzMineFeatures()` (L11) and `get_mzMine_files()` (L82); man page present; label neutral; no part row covers MzMine. See 5. |
| reads Compound Discoverer output (new) | confirmed | `preprocess_CD()` at preprocess_CompoundDisc.R L89-124 with `get_CD_export_files()` (L130); man page present; label neutral; no part row covers Compound Discoverer. See 5. |

# Details

## 1. IO-STD-INPUT: input checks and identifier uniqueness are present and tested

I re-opened every cited range. `.assert_response_data()` (conditions.R L224-251) checks data-frame class, `AnalysisConfiguration` class, a single configured response column present and numeric, and refuses list columns in configured roles, all via classed aborts. `setup_analysis()` (tidyMS_data_setup.R L326-374) validates missing configured columns with `abort_missing_columns()` and announces dropped columns and added NA rows (G2.9 messages). `.setup_duplicate_counts()` / `.handle_setup_duplicates()` (L179-233) abort with class `prolfqua_error_duplicate_keys` and a diagnostic listing offending keys. The cited tests exist and assert this: test-input-types.R L15-43 (classed bad-argument errors), test-input-validation.R L50-95 (wrong data class, wrong config class, missing response, non-numeric response, missing configured columns), test-tidyMS_data_setup.R L17-47 (duplicate observations rejected, debug mode returns count table). No counter-evidence found; the reviewer opened all of these files in the session. Verdict ✓ confirmed.

## 2. IO-STD-OUTPUT: EA4.0/EA6.0 met, G4.0 gap real

The EA4.0/EA6.0 evidence holds: test-eda-output.R L111-125 asserts data frames in, data frames and double responses out; `expect_reader_result()` (test-preprocess-reader-contracts.R L24-35) asserts LFQData/ProteinAnnotation classes, hierarchy depth and non-empty rows; test-summarized-experiment-anndata.R L1-50 and test-anndata_roundtrip.R L1-66 assert classes, dimensions, axis/slot names and round-trip value equality. The G4.0 gap is real: `write_h5ad_atomic()` (write_h5ad_atomic.R L15-33) renames the validated temp file to the exact `path` given, and `write_summarized_experiment_h5ad()` (summarized_experiment_anndata.R L46-51) passes that path through unchanged. I searched both repositories for suffix parsing in the writers (`fileext`, `file_path_sans_ext`, extension handling): only internal temp files use extensions, and the report helper hard-codes `"AnnData.h5ad"` (quarto_report_helpers.R L191). No writer parses the caller's path to add a suffix, so G4.0 is not met and the ✗ verdict stands.

## 3. IO-PRV-SOURCE: name recorded, version and input files not

`preprocess_anndata_from_lfq()` stores `source_software` in `uns$prolfquapp` (preprocess_DIANN_anndata.R L139-142), and `DEAReportGenerator$make_SummarizedExperiment()` stores `source_software` and `provenance$software` in the SummarizedExperiment metadata (R6_DEAReportGenerator.R L344-362). For counter-evidence I searched both repositories for a source software version (`software_version`, version strings tied to the quantification software): none exists; the only recorded versions are R and package versions (Record.R `.step_versions()`, L184-191) and `prolfquapp_version` in the HTML report provenance (report_provenance.R L91). The input file paths (`quant_data`, `fasta_file`) are function arguments that are read and discarded; `build_lfqdata()`'s record stores only the configuration and prefix (tidyMS_data_setup.R L310-314). The `input_URL` in the SummarizedExperiment provenance is the bfabric base URL from the app configuration (R6_AppConfiguration.R L144), not the imported quantification files. So the criterion's software, version and input-files are only partly recorded and the ✗ verdict is correct.

## 4. Found reader and container features

All four software readers exist at the cited ranges in prolfquapp at the pinned commit, are exported in NAMESPACE, and are listed in the prolfqua vignette CreatingConfigurations.Rmd L24-32: `preprocess_DIANN()` (L225-286), `preprocess_MQ_peptide()` (L213-267), `preprocess_FP_PSM()` (L250-311), `preprocess_BGS()` (L97-150). The named helpers (`diann_read_output()`, `diann_output_to_peptide()`, `read_diann_report()`, `tidyMQ_Peptides()`, `get_MQ_peptide_files()`, `tidy_FragPipe_psm()`, `tidy_FragPipe_combined_protein()`, `get_FP_PSM_files()`, `read_BGS()`, `get_BGS_files()`) all exist. The generic-table feature is `build_lfqdata()` (tidyMS_data_setup.R L310-314), documented in the vignette (long format at L20, wide-to-long via `tidyr::pivot_longer()` at L53, wide-format section from L34). The container-writing feature holds for all three cited entry points: `lfqdata_to_summarized_experiment()` (LFQData.R L624-639, exported), `write_summarized_experiment_h5ad()` (summarized_experiment_anndata.R L46-51, exported, man page at the cited range) and `preprocess_anndata_from_lfq()` (preprocess_DIANN_anndata.R L83-172, exported), tested by the round-trip and mapping tests. The "reads AlphaDIA output — not found" row is consistent with my own search: `grep -ril alphadia` over both clones returns nothing (not checked further, since "not found" rows are outside the adversary scope).

## 5. New features: MzMine and Compound Discoverer

`preprocess_mzMine()` exists at preprocess_MzMine.R L107-158 with `tidy_mzMineFeatures()` (L11) and `get_mzMine_files()` (L82, exported); the man page preprocess_mzMine.Rd L5-15 documents it ("preprocess mzMine input", usage at the cited range). `preprocess_CD()` exists at preprocess_CompoundDisc.R L89-124 with `get_CD_export_files()` (L130, exported); the man page preprocess_CD.Rd L5-20 documents it ("load compound discoverer (CD) files"). Both labels name the method neutrally, neither repeats an existing part-list row (the io part covers DIA-NN, MaxQuant, FragPipe, Spectronaut, AlphaDIA, generic tables and containers only), and both implementations return the documented `list(lfqdata, protein_annotation)` shape used by the other readers. Confirmed.

# Not run

- Nothing could not be checked: every cited evidence file and line range was opened in the local clones at the pinned commits, and the session was read in full.
- Readers were not executed against real quantification software files, so feature behaviour was judged from source, tests and documentation, matching the review's own Not run entry.