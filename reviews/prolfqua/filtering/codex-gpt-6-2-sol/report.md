---
title: "prolfqua — Filtering: AI-assisted part review"
author: "Codex (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-08
qpda:
  schema: 1
  kind: "review"
  tool: "prolfqua"
  part: "filtering"
  components:
    - name: "prolfqua"
      repository: "https://github.com/fgcz/prolfqua"
      version: "2e5aca0ad442a849670ff4ea53c08882c1c2f038"
      commit: "2e5aca0ad442a849670ff4ea53c08882c1c2f038"
    - name: "prolfquapp"
      repository: "https://github.com/prolfqua/prolfquapp"
      version: "ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6"
      commit: "ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6"
  harness: "Codex (version unavailable)"
  model: "GPT-6 (exact model ID unavailable)"
  skill: "qpda-review"
  verdicts:
    - criterion: "FLT-STD-DOC"
      verdict: "✗"
      reason: "Several filter rules are explicit, but the MaxQuant proteotypic option and FragPipe score terms lack complete rule documentation. See 1."
    - criterion: "FLT-UNB-LABELS"
      verdict: "✓"
      reason: "The documented filter rules select on identification, intensity or feature metadata without using experimental groups. See 2."
    - criterion: "FLT-PRV-RECORD"
      verdict: "✗"
      reason: "Core methods record feature IDs and reasons, but altered values and reader-side removals lack a complete recoverable record. See 3."
    - criterion: "FLT-STD-TEST"
      verdict: "✗"
      reason: "Tests assert known retained features and an empty DIA-NN input, but all-missing feature coverage was not found for the preprocessing filters. See 4."
  features:
    - label: "filter by q-value or score"
      status: "found"
      implementation: "preprocess_APB(q_values); preprocess_DIANN(q_value) and diann_read_output(); preprocess_DIANN_anndata(q_value); tidy_FragPipe_psm(purity_threshold, PeptideProphetProb)"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_APB.R#L145-L157"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/man/preprocess_APB.Rd#L29-L43"
    - label: "filter by number of peptides per protein"
      status: "found"
      implementation: "LFQData$filter_proteins_by_peptide_count(); filter_by_peptide_count(); nr_peptides in supporting prolfquapp readers"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L287-L315"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/LFQData.Rd#L384-L388"
    - label: "filter by detection count across all samples"
      status: "unclear"
      implementation: "LFQData$remove_small_intensities()"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L260-L269"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/LFQData.Rd#L361-L372"
      note: "Drops features with no intensity at or above the cutoff, equivalent to requiring at least one above-cutoff observation. No explicit threshold on the number of detected samples was found."
    - label: "filter by detection count per group"
      status: "not found"
  new_features:
    - label: "filter by minimum intensity"
      implementation: "LFQData$remove_small_intensities(); tidy_FragPipe_psm(abundance_threshold)"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L260-L276"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/LFQData.Rd#L361-L372"
    - label: "remove decoy entries by identifier pattern"
      implementation: "LFQData$remove_decoys()"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L324-L329"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/LFQData.Rd#L415-L420"
    - label: "remove contaminant entries by identifier pattern"
      implementation: "LFQData$remove_contaminants()"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L337-L342"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/LFQData.Rd#L434-L439"
    - label: "keep peptides mapping to a single protein group"
      implementation: "tidyMQ_Peptides(proteotypic_only); used by preprocess_MQ_peptide()"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_MaxQuant.R#L156-L165"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/man/tidyMQ_Peptides.Rd#L4-L13"
    - label: "keep features by supplied identifiers"
      implementation: "LFQData$get_subset()"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L227-L237"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/LFQData.Rd#L303-L314"
    - label: "randomly subsample features"
      implementation: "LFQData$get_sample()"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_data_setup.R#L420-L424"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/LFQData.Rd#L283-L295"
  defects:
    - summary: "The Spectronaut preprocess_BGS help advertises q-value filtering, but the implementation never uses its q_value argument."
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_BGS_default.R#L98-L138"
    - summary: "The diann_read_output description promises two peptides per protein and a single Q.Value cutoff, while the helper only applies two protein-group q-value cutoffs with different standalone defaults."
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L123-L136"
    - summary: "preprocess_FP_PSM documents configurable purity and PeptideProphet thresholds, but calls its parser without forwarding either threshold."
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_FP_PSM.R#L237-L272"
    - summary: "The APB help description says values exceeding the threshold are dropped, while the argument help and implementation require strictly below the threshold, excluding ties."
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_APB.R#L145-L157"
    - summary: "The prolfqua checkout contains directions addressed to coding agents, treated as repository content during the review."
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/AGENTS.md#L3-L10"
    - summary: "The prolfquapp checkout contains directions addressed to coding agents, treated as repository content during the review."
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/AGENTS.md#L3-L17"
  not_run:
    - "Package installation, execution, builds, examples and tests were omitted under the skill's source-only review protocol. Runtime filtering behavior and generated outputs were not checked."
    - "An accountable human author, harness version and exact model identifier were unavailable. The header records the available agent and model-family names."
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

qpda-review, from local plugin.

# Method

- Components cloned: prolfqua at `2e5aca0ad442a849670ff4ea53c08882c1c2f038`, prolfquapp at `ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6`
- Commands run, verbatim, with their exit status

  - `cat .agents/skills/qpda-review/SKILL.md; ls -a` (exit 0)
  - `git init -q src/prolfqua` (exit 0)
  - `git init -q src/prolfquapp` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -A 55 'id: filtering' .agents/skills/qpda-review/references/partlist.yaml` (exit 0)
  - `git -C src/prolfqua fetch -q --depth 1 https://github.com/fgcz/prolfqua 2e5aca0ad442a849670ff4ea53c08882c1c2f038` (exit 0)
  - `git -C src/prolfquapp fetch -q --depth 1 https://github.com/prolfqua/prolfquapp ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6` (exit 0)
  - `rg -n -A 3 'G1\.0|G1\.3|G5\.4|G5\.8' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `head -15 harness.log` (exit 0)
  - `git -C src/prolfqua checkout -q --detach FETCH_HEAD` (exit 0)
  - `git -C src/prolfquapp checkout -q --detach FETCH_HEAD` (exit 0)
  - `git -C src/prolfqua rev-parse HEAD` (exit 0)
  - `git -C src/prolfquapp rev-parse HEAD` (exit 0)
  - `ls src/prolfquapp` (exit 0)
  - `rg -il 'filter|contaminant' src/prolfqua/R src/prolfqua/tests src/prolfqua/vignettes src/prolfqua/man` (exit 0)
  - `rg -il 'filter|contaminant' src/prolfquapp -g '!*.html' -g '!*.svg' -g '!*.lock'` (exit 0)
  - `rg -n -i 'q.?value|filter.*(group|miss|detect|sample)|min.*(obs|detect)|remove.*(decoy|contaminant)' src/prolfquapp/R src/prolfquapp/man src/prolfqua/R/LFQData*.R src/prolfqua/man/LFQData.Rd` (exit 0)
  - `nl -ba src/prolfquapp/R/filter_by_peptide_count.R` (exit 0)
  - `nl -ba src/prolfquapp/tests/testthat/test-filter_by_peptide_count.R` (exit 0)
  - `rg -n 'review|agent|instruction' src/prolfquapp/AGENTS.md src/prolfquapp/CLAUDE.md` (exit 0)
  - `rg -n -i 'completeness|minimum.*(replicate|observation|sample)|at least.*(replicate|observation|sample)|filter.*(missing|replicate|detect)|subset_(samples|features)|mask_' src/prolfqua/R src/prolfqua/man src/prolfquapp/R src/prolfquapp/man` (exit 0)
  - `rg -n -A 10 -B 4 '\.remove_rows =|subset = function|drop_na|without_.*data' src/prolfqua/R/LFQData.R` (exit 0)
  - `rg -n -A 14 -B 5 'filter\(|protein_annotation|model_lfq' src/prolfquapp/R/R6_DEAnalyse.R` (exit 0)
  - `rg -n -A 10 -B 4 'filter\(|filter_by_peptide_count|build_lfqdata|list\(' src/prolfquapp/R/preprocess_BGS_default.R` (exit 0)
  - `rg -n -A 17 -B 3 'min.n|remove_small_intensities|remove_empty|remove_missing|subset.*function' src/prolfqua/R/tidyMS_stats.R src/prolfqua/R/LFQData.R` (exit 0)
  - `rg -n -A 7 -B 2 'filter|threshold|expect_' src/prolfquapp/tests/testthat/test-preprocess_APB.R src/prolfquapp/tests/testthat/test-preprocess_DIANN-empty.R` (exit 0)
  - `rg -n -i 'filter|mask|subset' src/prolfqua/tests/testthat/test-subset-and-masking.R src/prolfqua/tests/testthat/test-decoy-contaminant-lfqdata.R src/prolfqua/tests/testthat/test-Record.R` (exit 0)
  - `rg -n 'filter\(' src/prolfquapp/R/preprocess*.R` (exit 0)
  - `rg -n -A 20 -B 2 'filter_proteins_by_peptide_count =|remove_small_intensities\(\)\}|filter_proteins_by_peptide_count\(\)\}' src/prolfqua/R/LFQData.R src/prolfqua/man/LFQData.Rd` (exit 0)
  - `rg -n -A 13 -B 4 'filter\(|purity_threshold|abundance_threshold' src/prolfquapp/R/preprocess_FP_PSM.R` (exit 0)
  - `rg -n -A 10 -B 5 'proteotypic|\.cd_n' src/prolfquapp/R/preprocess_MaxQuant.R src/prolfquapp/R/preprocess_CompoundDisc.R src/prolfquapp/man/preprocess_MQ_peptide.Rd` (exit 0)
  - `rg -n -i 'detect|missing|replicat|zero' src/prolfquapp/R/R6_ProteinDataPrep.R src/prolfquapp/man/preprocess_CompoundDisc.Rd src/prolfqua/R/tidyMS_missingness_summary.R` (exit 2)
  - `rg -n -A 10 -B 4 'filter|record|ids <-' src/prolfqua/R/Record.R src/prolfquapp/R/preprocess_APB.R` (exit 0)
  - `rg -n -i 'filter.*(observ|present|miss|complete)|min_(obs|rep|detect|sample)|nrReplicates.*[><]|[><].*nrReplicates|all\(is.na' src/prolfqua/R src/prolfquapp/R` (exit 0)
  - `rg -n -A 36 '^filter_proteins_by_peptide_count <-' src/prolfqua/R` (exit 0)
  - `rg -n -A 10 -B 2 'remove_small_intensities|filter_proteins_by_peptide_count|all.missing|zero.row|empty' src/prolfqua/tests/testthat/test-LFQData.R src/prolfqua/tests/testthat/test-decoy-contaminant-lfqdata.R` (exit 0)
  - `rg -n -i 'all.missing|all.?na|empty input|zero.row' src/prolfquapp/tests/testthat src/prolfqua/tests/testthat` (exit 0)
  - `rg -n 'proteotypic|Purity|PeptideProphetProb|abundance_threshold' src/prolfquapp/man/tidyMQ_Peptides.Rd src/prolfquapp/man/tidy_FragPipe_psm.Rd src/prolfquapp/man/preprocess_FP_PSM.Rd` (exit 0)
  - `rg -n '^(#|.*agent)' src/prolfquapp/AGENTS.md src/prolfquapp/CLAUDE.md` (exit 0)
  - `rg -n -A 14 -B 5 'empty <-|get_sample =|\.complete_cases_impl <-|^nr_B_in_A <-' src/prolfqua/R` (exit 0)
  - `rg -n -A 10 -B 4 'filter|sample.*exclu|exclu.*sample' src/prolfqua/README.md src/prolfquapp/README.md src/prolfquapp/R/R6_ProteinDataPrep.R` (exit 0)
  - `rg -n -A 15 '^diann_read_output <-|psm <- parse_fun|^  list\(lfqdata' src/prolfquapp/R/preprocess_DIANN.R src/prolfquapp/R/preprocess_FP_PSM.R` (exit 0)
  - `rg -n 'nr_peptides|q_value' src/prolfquapp/man/preprocess_DIANN.Rd src/prolfquapp/man/preprocess_BGS.Rd src/prolfquapp/man/filter_by_peptide_count.Rd` (exit 0)
  - `rg -n -A 12 '^      record <- result\$get_record\(\)' src/prolfqua/R/LFQData.R` (exit 0)
  - `nl -ba src/prolfqua/R/LFQData.R` (exit 0)
  - `nl -ba src/prolfqua/man/LFQData.Rd` (exit 0)
  - `nl -ba src/prolfqua/R/tidyMS_data_setup.R` (exit 0)
  - `nl -ba src/prolfqua/R/tidyMS_missingness_summary.R` (exit 0)
  - `nl -ba src/prolfqua/tests/testthat/test-Record.R` (exit 0)
  - `nl -ba src/prolfqua/R/Record.R` (exit 0)
  - `nl -ba src/prolfquapp/R/preprocess_APB.R` (exit 0)
  - `nl -ba src/prolfquapp/man/preprocess_APB.Rd` (exit 0)
  - `nl -ba src/prolfquapp/R/preprocess_DIANN.R` (exit 0)
  - `nl -ba src/prolfquapp/man/diann_read_output.Rd` (exit 0)
  - `nl -ba src/prolfquapp/R/preprocess_BGS_default.R` (exit 0)
  - `nl -ba src/prolfquapp/man/preprocess_BGS.Rd` (exit 0)
  - `nl -ba src/prolfquapp/R/preprocess_FP_PSM.R` (exit 0)
  - `nl -ba src/prolfquapp/man/tidy_FragPipe_psm.Rd` (exit 0)
  - `nl -ba src/prolfquapp/R/preprocess_MaxQuant.R` (exit 0)
  - `nl -ba src/prolfquapp/man/tidyMQ_Peptides.Rd` (exit 0)
  - `nl -ba src/prolfquapp/man/filter_by_peptide_count.Rd` (exit 0)
  - `nl -ba src/prolfquapp/tests/testthat/test-preprocess_APB.R` (exit 0)
  - `nl -ba src/prolfquapp/tests/testthat/test-preprocess_DIANN-empty.R` (exit 0)
  - `nl -ba src/prolfquapp/AGENTS.md` (exit 0)
  - `rg -n -A 12 -B 2 'get_subset\(\)\}|get_sample\(\)\}' src/prolfqua/man/LFQData.Rd` (exit 0)
  - `nl -ba src/prolfqua/tests/testthat/test-decoy-contaminant-lfqdata.R` (exit 0)
  - `rg -n 'filter|omit|exclude' src/prolfqua/README.md src/prolfquapp/README.md src/prolfqua/vignettes src/prolfquapp/vignettes -g '*.md' -g '*.Rmd' -g '*.qmd'` (exit 0)
  - `git --no-optional-locks -C src/prolfqua status --porcelain` (exit 0)
  - `git --no-optional-locks -C src/prolfquapp status --porcelain` (exit 0)
  - `rg -n -A 17 '^\.sample_subset <-' src/prolfqua/R` (exit 0)
  - `rg -n -A 9 -B 2 'read_BGS <-' src/prolfquapp/R/preprocess_BGS_default.R` (exit 0)
  - `rg -n 'nr_peptides|contaminant|decoy' src/prolfquapp/vignettes/Grp2Analysis_V2_R6.qmd` (exit 0)
  - `ls src/prolfqua` (exit 0)
  - `rg -n 'agent|Claude|instructions' src/prolfqua/AGENTS.md src/prolfqua/CLAUDE.md` (exit 0)
  - `rg -n 'experiment-wide' src/prolfquapp/vignettes/Grp2Analysis_V2_R6.qmd` (exit 0)
  - `rg -n -A 10 -B 3 '^  (bgs|return)' src/prolfquapp/R/preprocess_BGS_default.R` (exit 0)

- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

prolfqua and prolfquapp offer pre-analysis filters for identification confidence, peptide support, intensity and feature identifiers. Their built-in filter rules are independent of experimental groups, while documentation, recoverability and edge-case test coverage fall short of the criteria.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| FLT-STD-DOC | ✗ | Several filter rules are explicit, but the MaxQuant proteotypic option and FragPipe score terms lack complete rule documentation. See 1. |
| FLT-UNB-LABELS | ✓ | The documented filter rules select on identification, intensity or feature metadata without using experimental groups. See 2. |
| FLT-PRV-RECORD | ✗ | Core methods record feature IDs and reasons, but altered values and reader-side removals lack a complete recoverable record. See 3. |
| FLT-STD-TEST | ✗ | Tests assert known retained features and an empty DIA-NN input, but all-missing feature coverage was not found for the preprocessing filters. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| filter by q-value or score | found | [preprocess_APB(q_values)](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_APB.R#L145-L157), [documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/man/preprocess_APB.Rd#L29-L43). Also [DIA-NN q-values](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L123-L136) and [FragPipe score thresholds](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_FP_PSM.R#L194-L213). |
| filter by number of peptides per protein | found | [LFQData$filter_proteins_by_peptide_count()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L287-L315), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/LFQData.Rd#L384-L388). Also [filter_by_peptide_count()](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/filter_by_peptide_count.R#L34-L53), [reader filter documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/man/filter_by_peptide_count.Rd#L16-L26). |
| filter by detection count across all samples | unclear | Drops features with no intensity at or above the cutoff, equivalent to requiring at least one above-cutoff observation. No explicit threshold on the number of detected samples was found. [Implementation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L260-L269), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/LFQData.Rd#L361-L372). |
| filter by detection count per group | not found |  |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| filter by minimum intensity | [LFQData$remove_small_intensities(); tidy_FragPipe_psm(abundance_threshold)](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L260-L276), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/LFQData.Rd#L361-L372) |
| remove decoy entries by identifier pattern | [LFQData$remove_decoys()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L324-L329), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/LFQData.Rd#L415-L420) |
| remove contaminant entries by identifier pattern | [LFQData$remove_contaminants()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L337-L342), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/LFQData.Rd#L434-L439) |
| keep peptides mapping to a single protein group | [tidyMQ_Peptides(proteotypic_only); used by preprocess_MQ_peptide()](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_MaxQuant.R#L156-L165), [documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/man/tidyMQ_Peptides.Rd#L4-L13) |
| keep features by supplied identifiers | [LFQData$get_subset()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L227-L237), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/LFQData.Rd#L303-L314) |
| randomly subsample features | [LFQData$get_sample()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_data_setup.R#L420-L424), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/LFQData.Rd#L283-L295) |

# Details

## 1. FLT-STD-DOC: Filter rules and references

The LFQData help defines the distinct-child count and the intensity-floor rule, and describes the configured and built-in identifier patterns for decoys and contaminants. The APB documentation explains that thresholds apply per available q-value layer. The application vignette specifies that peptide support is pooled across the experiment.

The MaxQuant help lists `proteotypic_only` in its usage but leaves the option and the single-protein-group rule unexplained. FragPipe names the purity and PeptideProphet thresholds and their defaults, but the parser help does not define what the terms represent or spell out the strict joint cutoff. The reviewed code thresholds scores supplied upstream and does not reimplement the published score estimators.

- [LFQData intensity and peptide-count help](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/LFQData.Rd#L361-L388)
- [LFQData identifier-pattern help](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/LFQData.Rd#L415-L439)
- [APB threshold help](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/man/preprocess_APB.Rd#L29-L43)
- [Experiment-wide peptide filter](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L174-L174)
- [MaxQuant parser help](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/man/tidyMQ_Peptides.Rd#L4-L13)
- [FragPipe parser help](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/man/tidy_FragPipe_psm.Rd#L7-L23)
- [FragPipe comparisons](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_FP_PSM.R#L194-L213)

## 2. FLT-UNB-LABELS: Use of group labels

The DIA-NN helper compares the two protein-group identification q-values to fixed cutoffs. APB thresholds available q-value layers per observation and applies peptide support before joining sample annotation. The peptide filters count distinct parent–child pairs across the table. The LFQ intensity filter uses response values for the keep decision and uses factor metadata afterward to restore explicit missing rows. Identifier-pattern filters operate on top-level feature IDs.

The threshold in `upset_interaction_missing_stats()` uses factor levels to build a binary presence table for a plot. That helper returns the table and number of sets. No documented preprocessing filter based on detection counts per experimental group was found.

- [DIA-NN cutoff predicates](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L123-L136)
- [APB q-value predicates](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_APB.R#L145-L157)
- [APB peptide filter before sample join](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_APB.R#L109-L116)
- [Core peptide-count implementation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_data_setup.R#L439-L489)
- [Intensity filtering and completion](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L260-L269)
- [Identifier predicates](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L324-L342)
- [Group-level presence summary](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_missingness_summary.R#L141-L170)

## 3. FLT-PRV-RECORD: Recoverability of removals

LFQData records removed parent IDs, threshold and reason for the core peptide filter. Decoy and contaminant removal records top-level IDs and a reason. The intensity filter records a count and affected feature IDs, with neither sample-level keys for individual affected values nor their original intensities in the event. The caller can retain the original LFQData separately.

The application applies APB q-value filtering and reader-side peptide filtering before constructing LFQData. Those helpers log counts and return surviving rows. APB returns the processed LFQData and protein annotation without a removal table, so the dropped observations and the rule applied to each cannot be recovered from those outputs.

- [Core peptide removal record](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L302-L315)
- [Core decoy and contaminant removal record](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L67-L75)
- [Intensity removal record](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L260-L276)
- [Record event fields](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/Record.R#L88-L109)
- [Reader peptide filter](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/filter_by_peptide_count.R#L34-L53)
- [APB filtering and count logging](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_APB.R#L141-L157)
- [APB output construction](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_APB.R#L109-L116)

## 4. FLT-STD-TEST: Correctness and edge tests

The peptide-count fixture asserts exact retained proteins at two cutoffs and checks that duplicate observations of one peptide do not inflate the count. APB asserts the surviving peptide IDs under a stricter q-value threshold, covers an absent layer and checks an error when all observations fail the cutoff. The DIA-NN test supplies a header-only report and asserts the error message. Core tests also assert known decoy and contaminant removals.

The core intensity test covers missing entries and restoration of explicit missing rows. A provenance fixture makes every intensity for one feature fall below the cutoff and asserts the removal event. The reviewed filter tests did not assert the fate of a feature whose inputs were already all missing.

- [Peptide-count fixture](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-filter_by_peptide_count.R#L3-L29)
- [APB filter tests](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-preprocess_APB.R#L60-L77)
- [DIA-NN empty-input test](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-preprocess_DIANN-empty.R#L1-L39)
- [Core decoy removal test](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-decoy-contaminant-lfqdata.R#L17-L26)
- [Core contaminant removal test](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-decoy-contaminant-lfqdata.R#L67-L74)
- [Intensity filter with missing entries](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-LFQData.R#L110-L120)
- [Intensity cutoff removal fixture](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-Record.R#L93-L115)

# Defects noticed

- The Spectronaut preprocess_BGS help advertises q-value filtering, but the implementation never uses its q_value argument. [Evidence](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_BGS_default.R#L98-L138), [Help page](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/man/preprocess_BGS.Rd#L29-L39), [Reader selects columns without applying a cutoff](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_BGS_default.R#L5-L32)
- The diann_read_output description promises two peptides per protein and a single Q.Value cutoff, while the helper only applies two protein-group q-value cutoffs with different standalone defaults. [Evidence](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L123-L136), [Help page](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/man/diann_read_output.Rd#L7-L17)
- preprocess_FP_PSM documents configurable purity and PeptideProphet thresholds, but calls its parser without forwarding either threshold. [Evidence](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_FP_PSM.R#L237-L272), [Parser comparisons](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_FP_PSM.R#L194-L213)
- The APB help description says values exceeding the threshold are dropped, while the argument help and implementation require strictly below the threshold, excluding ties. [Evidence](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_APB.R#L145-L157), [Help page](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/man/preprocess_APB.Rd#L29-L43)
- The prolfqua checkout contains directions addressed to coding agents, treated as repository content during the review. [Evidence](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/AGENTS.md#L3-L10)
- The prolfquapp checkout contains directions addressed to coding agents, treated as repository content during the review. [Evidence](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/AGENTS.md#L3-L17)

# Not run

- Package installation, execution, builds, examples and tests were omitted under the skill's source-only review protocol. Runtime filtering behavior and generated outputs were not checked.
- An accountable human author, harness version and exact model identifier were unavailable. The header records the available agent and model-family names.
