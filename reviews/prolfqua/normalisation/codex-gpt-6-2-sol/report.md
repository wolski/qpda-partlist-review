---
title: "prolfqua — Normalisation: AI-assisted part review"
author: "Accountable reviewer unspecified (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-08
qpda:
  schema: 1
  kind: review
  tool: prolfqua
  part: normalisation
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
  model: "GPT-6"
  skill: qpda-review
  verdicts:
    - criterion: "NRM-STD-DOC"
      verdict: "✗"
      reason: "VSN has a primary citation, and calibration guidance states key assumptions. Robust scaling lacks a primary reference and an explicit statement of when its location and spread adjustments are appropriate. See 1."
    - criterion: "NRM-UNB-LABELS"
      verdict: "✓"
      reason: "Built-in methods estimate or apply corrections by sample, and the documentation explains how supplied shifts affect group contrasts. See 2."
    - criterion: "NRM-PRV-RAW"
      verdict: "✓"
      reason: "The result adds an active response to the input measurements, and the application report carries separate raw and transformed assays. See 3."
    - criterion: "NRM-STD-TEST"
      verdict: "✗"
      reason: "Seeded fixtures and known-offset assertions exist, but the VSN success case lacks a numerical reference result. See 4."
  features:
    - label: "choice among several normalisation methods"
      status: "found"
      implementation: "transform_lfqdata(method = ...), prolfquapp make_DEA_config_R6(Normalization = ...) and DEA YAML processing_options.transform"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L54-L96"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L51-L59"
    - label: "median or mean centring"
      status: "found"
      implementation: "transform_lfqdata(method = \"center_to_reference\", reference = ...), DEA YAML processing_options.internal, and median centring within robscale"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L522-L550"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L54-L71"
    - label: "quantile normalisation"
      status: "unclear"
      implementation: "Internal LFQDataTransformer$intensity_matrix(.func = quant)"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L218-L228"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L61-L70"
      note: "A source example wraps preprocessCore::normalize.quantiles, but it calls get_Transformer(), which is absent from LFQData at this pin. The public selectors reject quantile."
    - label: "variance-stabilising normalisation"
      status: "found"
      implementation: "transform_lfqdata(method = \"vsn\"), prolfquapp Normalization = \"vsn\" and DEA YAML transform: vsn"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L103-L110"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L51-L58"
    - label: "robust scaling (e.g. z-score with robust estimators)"
      status: "found"
      implementation: "transform_lfqdata(method = \"robscale\", reference = ...), prolfquapp Normalization = \"robscale\" and DEA YAML transform: robscale"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L496-L512"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L51-L55"
  new_features:
    - label: "sample-specific offset subtraction"
      implementation: "transform_lfqdata(method = \"subtract_offsets\", offsets = ...)"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L173-L191"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L81-L98"
  defects:
    - summary: "The quantile example calls get_Transformer(), which LFQData no longer exposes. Both public selectors reject quantile."
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L47-L70"
    - summary: "When none of the configured internal-standard IDs match, the application warns and skips centring despite the documented stop for samples without finite reference intensities."
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_ProteinDataPrep.R#L125-L147"
    - summary: "Both repositories contain instructions addressed to coding agents. They were treated as repository content."
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/AGENTS.md#L1-L11"
    - summary: "The application repository also includes a skill directing agents through its CLI workflow. It was treated as repository content."
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/prolfquapp-dea/SKILL.md#L5-L12"
  not_run:
    - "Installation, tests, examples, the CLI, and report generation were not run under the skill’s source-only review rules."
    - "Numerical behaviour inside vsn and preprocessCore was not checked. Dependency source is outside the pinned components."
    - "Codex harness version, exact model variant, accountable reviewer name, and skill revision were unavailable in the session metadata."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: prolfqua
> Part: normalisation
> Components, each to be cloned at the given version:
> - prolfqua: https://github.com/fgcz/prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038
> - prolfquapp: https://github.com/prolfqua/prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin.

# Method

- Components cloned: prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038, prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6.
- Commands run, verbatim, with their exit status
  - `cat .agents/skills/qpda-review/SKILL.md && ls -a` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -n -A 65 'id: normalisation' .agents/skills/qpda-review/references/partlist.yaml` (exit 0)
  - `git init -q src/prolfqua` (exit 0)
  - `git init -q src/prolfquapp` (exit 0)
  - `head -20 harness.log` (exit 0)
  - `rg -n -A 8 'G1\.0|G1\.3|G5\.4|G5\.5' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `git -C src/prolfqua fetch -q --depth 1 https://github.com/fgcz/prolfqua 2e5aca0ad442a849670ff4ea53c08882c1c2f038` (exit 0)
  - `git -C src/prolfquapp fetch -q --depth 1 https://github.com/prolfqua/prolfquapp ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6` (exit 0)
  - `git -C src/prolfqua checkout -q --detach FETCH_HEAD` (exit 0)
  - `git -C src/prolfquapp checkout -q --detach FETCH_HEAD` (exit 0)
  - `git -C src/prolfquapp rev-parse HEAD` (exit 0)
  - `rg --files src/prolfquapp` (exit 0)
  - `git -C src/prolfqua rev-parse HEAD` (exit 0)
  - `rg -il 'normaliz|normalis|vsn|quantile|robscale|robust.scale' src/prolfquapp -g '*.R' -g '*.Rmd' -g '*.Rd' -g '*.md'` (exit 0)
  - `rg -il 'normaliz|normalis|vsn|quantile|robscale|robust.scale' src/prolfqua -g '*.R' -g '*.Rmd' -g '*.Rd' -g '*.md'` (exit 0)
  - `nl -ba src/prolfqua/tests/testthat/test-transform_lfqdata.R` (exit 0)
  - `nl -ba src/prolfqua/vignettes/TransformingLFQData.Rmd` (exit 0)
  - `nl -ba src/prolfqua/tests/testthat/test-centring.R` (exit 0)
  - `nl -ba src/prolfqua/R/LFQDataTransformer.R` (exit 0)
  - `nl -ba src/prolfqua/R/transform_lfqdata.R` (exit 0)
  - `rg -ni 'normaliz|normalis|vsn|quantile|center|centring' src/prolfquapp/R/R6_ProteinDataPrep.R src/prolfquapp/R/R6_AppConfiguration.R src/prolfquapp/inst/application/CMD_DEA_V2.R src/prolfquapp/R/R6_DEAnalyse.R src/prolfquapp/man/ProcessingOptions.Rd src/prolfquapp/README.md` (exit 0)
  - `rg -n 'response_matrix_as_tibble|tidy_to_wide_config|clone\(|intensity_matrix|robscale =|subtract_sample_offsets' src/prolfqua/R/LFQDataTransformer.R` (exit 0)
  - `rg -n 'lfq_data_transformed|assay|write_h5' src/prolfquapp/R/R6_DEAnalyse.R` (exit 1)
  - `rg -n -A 44 'transform_protein|transform_peptide|normalize|lfq_data_transformed' src/prolfquapp/R/R6_ProteinDataPrep.R` (exit 0)
  - `rg -n -i 'robust_scale|robscales|robscale\(|center_to_reference|justvsn' src/prolfqua/tests/testthat src/prolfquapp/tests/testthat` (exit 0)
  - `rg -ni 'quantile.{0,18}norm|norm.{0,18}quantile|justvsn|normalizeBetweenArrays|H[üu]ber|Huber' src/prolfqua src/prolfquapp -g '!*.svg' -g '!*.html' -g '!*.csv' -g '!*.tsv' -g '!*.xml'` (exit 0)
  - `rg -n -m 8 '.' src/prolfqua/AGENTS.md src/prolfquapp/AGENTS.md src/prolfquapp/CLAUDE.md src/prolfquapp/prolfquapp-dea/SKILL.md` (exit 0)
  - `rg -n '^' src/prolfqua/R/LFQDataTransformer.R -m 260` (exit 0)
  - `rg -n -A 12 'seed =|robscale\(' src/prolfqua/R/simulate_LFQ_data.R src/prolfqua/tests/testthat/test-LFQData.R` (exit 0)
  - `rg -n -i 'codex [0-9]|gpt-6' .agents -m 3` (exit 1)
  - `rg -n -A 35 '^\.response_matrix_as_tibble|^\.tidy_to_wide_config' src/prolfqua/R` (exit 0)
  - `rg -n -i 'lfq_data_raw|protein_abundance|write.*csv' src/prolfquapp/R/R6_DEAReportGenerator.R src/prolfquapp/R/R6_DEAnalyse.R src/prolfquapp/R/cmd_helpers.R` (exit 0)
  - `rg -n -A 32 'normalize.quantiles|intensity_matrix' src/prolfqua/man/LFQData.Rd -m 2` (exit 1)
  - `rg -n -A 10 'get_Transformer =|rename_response =' src/prolfqua/R/LFQData.R` (exit 0)
  - `rg -n -A 8 '3\|Normalization' src/prolfquapp/inst/extdata/executable_25418.xml` (exit 0)
  - `rg -n -A 12 'with_seed|set.seed' src/prolfqua/R/simulate_LFQ_data.R` (exit 0)
  - `rg -n -A 8 '^\.transform_work_intensity|^\.match_sample_offsets' src/prolfqua/R/LFQDataTransformer.R` (exit 0)
  - `rg -n -A 13 'transform_data\(|transform_peptide_data\(|lfq_data_raw' src/prolfquapp/R/cmd_helpers.R` (exit 0)
  - `rg -n -A 20 'normalize.quantiles|center_to_reference|zero MAD' src/prolfqua/tests/testthat/test-LFQData.R src/prolfqua/tests/testthat/test-utilities-float.R` (exit 0)
  - `rg -n -A 27 'raw <- dea\$lfq_data_raw|rd <- dea\$lfq_data_raw' src/prolfquapp/R/R6_DEAReportGenerator.R` (exit 0)
  - `rg -n -A 14 'name: prolfquapp-dea' src/prolfquapp/prolfquapp-dea/SKILL.md` (exit 0)
  - `rg -n -A 28 '^\.transform_work_intensity' src/prolfqua/R/LFQDataTransformer.R` (exit 0)
  - `rg -n -A 28 'sample offsets adjust' src/prolfqua/tests/testthat/test-LFQData.R` (exit 0)
  - `rg -n -A 12 'assays <- list\(rawData' src/prolfquapp/R/R6_DEAReportGenerator.R` (exit 0)
  - `rg -n -i 'get_transformer|export\(LFQDataTransformer\)|export\(transform_lfqdata\)' src/prolfqua/R src/prolfqua/NAMESPACE src/prolfqua/man` (exit 0)
  - `rg -n -A 24 'processing_options\$transform|--transform' src/prolfquapp/inst/application/CMD_MAKE_YAML.R src/prolfquapp/man/make_DEA_config_R6.Rd src/prolfquapp/man/ProcessingOptions.Rd` (exit 1)
  - `git -C src/prolfqua status --porcelain` (exit 0)
  - `git -C src/prolfquapp status --porcelain` (exit 0)
  - `rg -n -A 6 'Normalization|internal' src/prolfquapp/man/make_DEA_config_R6.Rd src/prolfquapp/man/ProcessingOptions.Rd` (exit 0)
  - `rg -n -A 10 'transform_lfqdata\(|processing_options\$transform' src/prolfquapp/R/cmd_helpers.R` (exit 0)
  - `rg -n -A 5 'input unchanged|same sample|subtract' src/prolfqua/man/transform_lfqdata.Rd` (exit 0)
  - `rg -ni 'total ion|sum.scal|global.median|loess|combat|median cent|mean cent|normaliz|normalis' src/prolfqua/R src/prolfquapp/R -g '*.R' -g '!tidyMS*' -g '!LFQDataTransformer.R' -g '!transform_lfqdata.R' -g '!R6_ProteinDataPrep.R' -g '!R6_AppConfiguration.R'` (exit 0)
  - `rg -n -A 8 'HuberVSN2002' src/prolfquapp/vignettes/bibliography.bib src/prolfquapp/vignettes/Grp2Analysis_V2_R6.qmd` (exit 0)
  - `rg -n -A 14 'run_make_yaml <-|lfqdata_normalized.parquet' src/prolfquapp/R/cmd_helpers.R` (exit 0)
  - `rg -n -A 7 'warn.*negative|zero intensity' src/prolfqua/tests/testthat/test-warnings.R` (exit 0)
  - `rg -n -i 'quantile' src/prolfqua/tests/testthat/test-transform_lfqdata.R src/prolfquapp/tests/testthat/test-R6_AppConfiguration.R` (exit 0)
  - `rg -n 'norm_value' src/prolfqua/R src/prolfquapp/R` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

prolfqua offers robust scaling, variance-stabilising normalisation, centring to internal standards, and caller-supplied sample offsets. The built-in methods use sample identifiers for the corrections, and the application retains unnormalised abundances alongside transformed values. The review found gaps in method documentation and in numerical correctness checks for VSN.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| NRM-STD-DOC | ✗ | VSN has a primary citation, and calibration guidance states key assumptions. Robust scaling lacks a primary reference and an explicit statement of when its location and spread adjustments are appropriate. See 1. |
| NRM-UNB-LABELS | ✓ | Built-in methods estimate or apply corrections by sample, and the documentation explains how supplied shifts affect group contrasts. See 2. |
| NRM-PRV-RAW | ✓ | The result adds an active response to the input measurements, and the application report carries separate raw and transformed assays. See 3. |
| NRM-STD-TEST | ✗ | Seeded fixtures and known-offset assertions exist, but the VSN success case lacks a numerical reference result. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| choice among several normalisation methods | found | [transform_lfqdata(method = ...), prolfquapp make_DEA_config_R6(Normalization = ...) and DEA YAML processing_options.transform](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L54-L96), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L51-L59) |
| median or mean centring | found | [transform_lfqdata(method = "center_to_reference", reference = ...), DEA YAML processing_options.internal, and median centring within robscale](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L522-L550), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L54-L71) |
| quantile normalisation | unclear | [Internal LFQDataTransformer$intensity_matrix(.func = quant)](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L218-L228), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L61-L70). A source example wraps preprocessCore::normalize.quantiles, but it calls get_Transformer(), which is absent from LFQData at this pin. The public selectors reject quantile. |
| variance-stabilising normalisation | found | [transform_lfqdata(method = "vsn"), prolfquapp Normalization = "vsn" and DEA YAML transform: vsn](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L103-L110), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L51-L58) |
| robust scaling (e.g. z-score with robust estimators) | found | [transform_lfqdata(method = "robscale", reference = ...), prolfquapp Normalization = "robscale" and DEA YAML transform: robscale](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L496-L512), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L51-L55) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| sample-specific offset subtraction | [transform_lfqdata(method = "subtract_offsets", offsets = ...)](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L173-L191) |

# Details

## 1. NRM-STD-DOC: References and assumptions

The transformation vignette explains median and relative MAD scaling, the need for stable internal standards, and the need for external calibrants to track a shared multiplicative sample effect. The application report cites Huber et al. (2002) for VSN. For G1.0 and G1.3, the robust-scaling description specifies the calculation but gives no primary reference or explicit account of when differences in location and spread across samples can reasonably be treated as technical effects. The VSN method entry describes the raw matrix and fallback but gives little guidance on its statistical assumptions.

- [Method descriptions and internal standard assumptions](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L49-L71)
- [External calibrant assumptions](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L81-L98)
- [Application VSN citation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L268-L275)
- [Primary reference in the bibliography](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/bibliography.bib#L373-L380)

## 2. NRM-UNB-LABELS: Use of condition labels

Robust scaling computes medians and MADs by sample. Internal centring uses a reference feature subset and subtracts its sample medians. External offsets are matched to sample IDs. VSN receives an intensity matrix whose rows are feature keys and whose columns are samples. The reshaping helper reads factor columns for sample metadata. The matrix values and column order come from the response, feature keys and sample identifiers.

The application selects internal standards by feature ID before invoking centring. For caller-supplied shifts, the documentation states that a group contrast changes by the difference of the groups’ mean offsets. The nested application path transforms the peptide response for fitting and separately prepares the protein response for reporting.

- [Per-sample scaling parameters](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L418-L423)
- [Internal standard centring](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L522-L550)
- [Sample ID matching at the offset call site](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L181-L190)
- [Matrix input to VSN](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L103-L110)
- [Response matrix construction](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_reshaping.R#L13-L47)
- [Application internal standard selection](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_ProteinDataPrep.R#L125-L143)
- [Nested model and report data paths](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/cmd_helpers.R#L230-L250)
- [Documented effect of shifts on group contrasts](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L22-L28)

## 3. NRM-PRV-RAW: Retention of unnormalised values

The package clones the input, adds a response column and switches the active response. Matrix transforms join the result back to the input measurements by feature and sample. The log path treats original zeros as non-detections and writes them as missing in the returned copy. The input object and the application's separate untransformed data object preserve access to the pre-normalisation response. The application's report constructs raw and normalised matrices as separate tables and assays. At protein level, raw denotes the input to normalisation after aggregation where aggregation applies.

- [Copy and active response in the vignette](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L18-L22)
- [Transformer clones its input](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L104-L117)
- [Log transform and zero handling](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L302-L329)
- [Matrix result joined back to input rows](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L342-L367)
- [Separate raw and transformed protein and peptide data](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_ProteinDataPrep.R#L125-L161)
- [Raw and normalised report tables](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L85-L103)
- [Raw and transformed report assays](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L314-L327)

## 4. NRM-STD-TEST: Known results and fixed seeds

A fixed fixture checks exact values for sample offsets and retention of the input columns. Robust-scaling tests check preservation of the average sample median, the zero-MAD fallback and invariance of contrasts to restoration of the common abundance level. The wrapper tests for robust scaling and reference centring reuse the underlying transformer as their expected result. The VSN test checks that multi-sample output differs from log2 and that the single-sample fallback equals log2. It does not compare the multi-sample values to expected VSN output. This leaves G5.4 unmet for VSN despite seeded simulation under G5.5.

- [Known offset values and original columns](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-LFQData.R#L203-L231)
- [Robust scaling checks the common level](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-LFQData.R#L191-L200)
- [Zero-MAD fallback](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-utilities-float.R#L30-L34)
- [Seeded contrast checks](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-centring.R#L3-L22)
- [Wrapper equivalence tests](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-transform_lfqdata.R#L6-L54)
- [VSN success and fallback assertions](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-transform_lfqdata.R#L66-L80)
- [Simulation default seed](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/simulate_LFQ_data.R#L165-L181)
- [Simulation applies the seed](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/simulate_LFQ_data.R#L261-L262)

# Defects noticed

- The quantile example calls get_Transformer(), which LFQData no longer exposes. Both public selectors reject quantile. [Source example](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L47-L70), [Package rejection test](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-transform_lfqdata.R#L56-L64), [Application rejection test](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-R6_AppConfiguration.R#L53)
- When none of the configured internal-standard IDs match, the application warns and skips centring despite the documented stop for samples without finite reference intensities. [Application branch](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_ProteinDataPrep.R#L125-L147), [Vignette](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L61-L79)
- Both repositories contain instructions addressed to coding agents. They were treated as repository content. [Package instructions](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/AGENTS.md#L1-L11), [Application instructions](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/AGENTS.md#L1-L11)
- The application repository also includes a skill directing agents through its CLI workflow. It was treated as repository content. [Bundled CLI skill](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/prolfquapp-dea/SKILL.md#L5-L12)

# Not run

- Installation, tests, examples, the CLI, and report generation were not run under the skill’s source-only review rules.
- Numerical behaviour inside vsn and preprocessCore was not checked. Dependency source is outside the pinned components.
- Codex harness version, exact model variant, accountable reviewer name, and skill revision were unavailable in the session metadata.
