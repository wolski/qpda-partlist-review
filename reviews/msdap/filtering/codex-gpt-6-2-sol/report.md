---
title: "msdap — Filtering: AI-assisted part review"
author: "Accountable reviewer unspecified (AI-assisted, Codex build unspecified / GPT-6)"
date: 2026-12-08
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
  harness: "Codex (build unspecified)"
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: FLT-STD-DOC
      verdict: "✗"
      reason: "The main thresholds are described, but their combination and the top-N scoring rule are underspecified. See 1."
    - criterion: FLT-UNB-LABELS
      verdict: "✗"
      reason: "Selection uses condition labels, and the documented DEA workflow provides no selection-aware inference. See 2."
    - criterion: FLT-PRV-RECORD
      verdict: "✗"
      reason: "Analysis masks retain input intensities and logs report settings, but there is no complete recoverable record of removals by rule. See 3."
    - criterion: FLT-STD-TEST
      verdict: "✗"
      reason: "A pipeline comparison asserts filtered intensities, but empty-input and all-missing filter assertions were not found. See 4."
  features:
    - label: "filter by q-value or score"
      status: "found"
      implementation: "import_dataset_metamorpheus(protein_qval_threshold)"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_metamorpheus.R#L75-L82"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_metamorpheus.R#L2-L9"
    - label: "filter by number of peptides per protein"
      status: "found"
      implementation: "filter_dataset(filter_min_peptide_per_prot), analysis_quickstart(filter_min_peptide_per_prot)"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L621-L634"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L204-L212"
    - label: "filter by detection count across all samples"
      status: "not found"
    - label: "filter by detection count per group"
      status: "found"
      implementation: "filter_dataset(filter_min_detect, filter_fraction_detect), analysis_quickstart(filter_min_detect, filter_fraction_detect)"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L284-L299"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L204-L217"
  new_features:
    - label: "filter by quantification count per group"
      implementation: "filter_dataset(filter_min_quant, filter_fraction_quant), analysis_quickstart(filter_min_quant, filter_fraction_quant)"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L284-L299"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L204-L217"
    - label: "retain the highest-ranked peptides per protein"
      implementation: "filter_dataset(filter_topn_peptides), analysis_quickstart(filter_topn_peptides)"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L676-L698"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L207-L212"
    - label: "remove proteins and their peptides by FASTA header match"
      implementation: "remove_proteins_by_name()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/process_peptide_data.R#L97-L143"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/process_peptide_data.R#L62-L71"
    - label: "exclude samples by sample identifier pattern"
      implementation: "sample_metadata_custom(sample_exclude_regex)"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L452-L467"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L28-L44"
  defects:
    - summary: "The MetaMorpheus user guide reverses the q-value cutoff direction."
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.Rmd#L54-L57"
    - summary: "The top-N parameter documentation implies a default of one, while the signature defaults to zero."
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L207-L226"
    - summary: "The documented groups_min_pass threshold is validated and logged but is never applied to retention."
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L545-L612"
    - summary: "The user guide passes remove_irt_peptides, while remove_proteins_by_name accepts irt_peptides."
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.Rmd#L73-L80"
  not_run:
    - "Runtime outcomes, test results and edge-case behavior were not checked because this is a source-only review."
    - "The accountable reviewer’s name, exact Codex build and model ID, and the installed skill’s origin and revision were unavailable."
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

qpda-review, from local plugin.

# Method

- Components cloned: msdap at 8af39053b3b0df82601ee63d75eda275b7cedf6a.
- Commands run with exit status:
  - `git init -q src/msdap` (exit 0)
  - `cat .agents/skills/qpda-review/SKILL.md; ls -a` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -n -A 62 'id: filtering' .agents/skills/qpda-review/references/partlist.yaml` (exit 0)
  - `git -C src/msdap fetch -q --depth 1 https://github.com/ftwkoopmans/msdap 8af39053b3b0df82601ee63d75eda275b7cedf6a` (exit 0)
  - `rg -n -A 5 'G1\.0|G1\.3|G5\.4|G5\.8a|G5\.8c' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `head -25 harness.log` (exit 0)
  - `git -C src/msdap checkout -q --detach FETCH_HEAD` (exit 0)
  - `git -C src/msdap rev-parse HEAD` (exit 0)
  - `rg --files src/msdap -g '*test*' -g '*filter*' -g '*.Rmd' -g '!docs/**'` (exit 0)
  - `rg -n 'filter_dataset|filter_min|filter_max' src/msdap/R src/msdap/vignettes` (exit 2)
  - `git -C src/msdap status --porcelain` (exit 0)
  - `nl -ba src/msdap/R/filter_peptides.R` (exit 0)
  - `nl -ba src/msdap/tests/testthat/test_filtering.R` (exit 0)
  - `rg -n -i 'q.value|filtering|contaminant' src/msdap/doc/userguide.Rmd src/msdap/R -g '*import*' -g '*par*' -g '*.Rmd'` (exit 0)
  - `rg -n 'filter|exclude' src/msdap/doc/differential_detection.Rmd src/msdap/doc/differential_expression_analysis.Rmd` (exit 0)
  - `rg -n -A 182 'any_samples_excluded = ' src/msdap/R/filter_peptides.R` (exit 0)
  - `rg -n -A 105 'filter_proteins_by_pepcount = ' src/msdap/R/filter_peptides.R` (exit 0)
  - `rg -n -i 'filter|expect_' src/msdap/tests/testthat/test_fragpipe_parser.R src/msdap/tests/testthat/test_dea_reproducibility.R` (exit 0)
  - `rg -n -A 34 'proteins with a lower Q' src/msdap/doc/userguide.Rmd` (exit 0)
  - `rg -n 'protein_qval_threshold|dataset_filter_custom = |differential_detection_filter = ' src/msdap/R` (exit 0)
  - `rg -n -A 75 'dataset_filter_custom = ' src/msdap/R/filter_peptides.R` (exit 0)
  - `rg -n -B 24 -A 95 'differential_detection_filter = ' src/msdap/R/stats_differential_detect.R` (exit 0)
  - `rg -n -A 50 'remove_proteins_by_name = ' src/msdap/R` (exit 0)
  - `rg -n 'intensity_all_group|adjust|by_contrast' src/msdap/R/dea.R` (exit 0)
  - `rg -n -B 8 -A 12 'import_dataset_metamorpheus = |filter\(is.finite\(qvalue' src/msdap/R/parse_metamorpheus.R` (exit 0)
  - `rg -n 'filter_dataset|test_that|expect_' src/msdap/tests/testthat -g '*.R'` (exit 0)
  - `rg -n -A 19 '@param groups_min_pass' src/msdap/R/filter_peptides.R` (exit 0)
  - `rg -n -B 17 -A 24 'if\(length\(regex_filter\) > 0\)' src/msdap/R/process_peptide_data.R` (exit 0)
  - `rg -n -A 24 "#' Remove proteins" src/msdap/R/process_peptide_data.R` (exit 1)
  - `rg -n -A 33 'dataset = filter_dataset\(dataset,' src/msdap/R/quickstart.R` (exit 0)
  - `rg -n -A 13 'dataset = msdap::filter_dataset' src/msdap/tests/testthat/test_pipeline-vs-msqrob.R` (exit 0)
  - `rg -n -i 'independent filter|pooled detection|across all samples|detect.*member' src/msdap/doc src/msdap/man src/msdap/R -g '*.R' -g '*.Rmd' -g '*.Rd'` (exit 0)
  - `rg -n -A 32 'pep2prot = import_metamorpheus' src/msdap/R/parse_metamorpheus.R` (exit 0)
  - `rg -n -B 3 -A 10 'filter_min_detect = ' src/msdap/doc/userguide.Rmd` (exit 0)
  - `rg -n -B 15 '^remove_proteins_by_name = ' src/msdap/R/process_peptide_data.R` (exit 0)
  - `rg -n -B 15 '^dataset_filter_custom = ' src/msdap/R/filter_peptides.R` (exit 0)
  - `rg -n -A 25 'filter_by_contrast = ' src/msdap/doc/userguide.Rmd` (exit 0)
  - `rg -n -A 26 'get_peptide_filternorm_variants = ' src/msdap/R/dea.R` (exit 0)
  - `rg -n 'p.adjust|filter.*contrast' src/msdap/R/dea.R src/msdap/R/quickstart.R` (exit 0)
  - `rg -n 'exclude|remove' src/msdap/R/sample_metadata.R -m 25` (exit 0)
  - `rg -n '^(export\((dataset_filter_custom|differential_detection_filter|filter_dataset|remove_proteins_by_name))' src/msdap/NAMESPACE` (exit 0)
  - `rg -n -A 12 '^import_dataset_spectronaut = ' src/msdap/R/parse_longformat_generic.R` (exit 0)
  - `rg -n -A 11 'peptide abundance are the same' src/msdap/tests/testthat/test_pipeline-vs-msqrob.R` (exit 0)
  - `rg -n -A 36 'Custom filter|Custom Filter|dataset_filter_custom\(' src/msdap/R/filter_peptides.R -m 2` (exit 0)
  - `rg -n -A 24 'sample_exclude_regex != ' src/msdap/R/sample_metadata.R` (exit 0)
  - `rg -n -A 21 'ref = c\("filter by contrast"' src/msdap/R/dea.R` (exit 0)
  - `rg -n -B 7 'filter_by_contrast = TRUE' src/msdap/doc/userguide.Rmd` (exit 0)
  - `rg -n -A 10 'filter_topn_peptides = 0' src/msdap/R/filter_peptides.R -m 1` (exit 0)
  - `rg -n 'Package:|Version:|Authors@R' src/msdap/DESCRIPTION` (exit 0)
  - `ruby -ryaml -e 'p = YAML.safe_load(File.read("report.md").split(/^---\s*$\n/)[1], permitted_classes: [Date], aliases: false)["qpda"]; part = YAML.load_file(".agents/skills/qpda-review/references/partlist.yaml")["parts"].find { |x| x["id"] == "filtering" }; abort unless p["features"].map { |x| x["label"] } == part["features"].map { |x| x["label"] }; abort unless p["verdicts"].map { |x| x["criterion"] } == part["criteria"].map { |x| x["id"] }; abort unless p["verdicts"].all? { |x| ["✓", "✗", "not claimed"].include?(x["verdict"]) }; puts "YAML and row order valid"'` (exit 1)
  - `git -C src/msdap status --porcelain` (exit 0)
  - `ls -l report.md` (exit 0)
  - `ruby -ryaml -rdate -e 's = File.read("report.md"); p = YAML.safe_load(s.split(/^---\s*$\n/)[1], permitted_classes: [Date])["qpda"]; part = YAML.load_file(".agents/skills/qpda-review/references/partlist.yaml")["parts"].find { |x| x["id"] == "filtering" }; labels = p["features"].map { |x| x["label"] }; abort unless labels == part["features"].map { |x| x["label"] }; abort unless (labels & p["new_features"].map { |x| x["label"] }).empty?; abort unless p["features"].select { |x| x["status"] == "found" }.all? { |x| %w[implementation evidence documentation].all? { |k| x.fetch(k).length > 0 } }; abort unless p["verdicts"].map { |x| x["criterion"] } == part["criteria"].map { |x| x["id"] }; p["verdicts"].each_with_index { |x,i| abort unless ["✓", "✗", "not claimed"].include?(x["verdict"]) && s.include?("## #{i+1}. #{x["criterion"]}:") }; root = p["components"].first; urls = s.scan(%r{https://github.com/[^\s)\x22]+/blob/[^\s)\x22]+}); abort if urls.empty?; urls.each { |u| prefix = "#{root["repository"]}/blob/#{root["commit"]}/"; abort unless u.start_with?(prefix); path, a, b = u.delete_prefix(prefix).match(/\A(.+)#L(\d+)-L(\d+)\z/).captures; abort unless a.to_i > 0 && b.to_i >= a.to_i && b.to_i <= File.readlines("src/msdap/#{path}").size }; puts "YAML, row order, verdicts and pinned source ranges valid"'` (exit 0)
- Nothing of the tool was installed or executed. Tests were read and all evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

MS-DAP filters peptide observations by detection and quantification within groups or contrast sides, applies per-protein peptide rules, and supports confidence filtering at import. The review found gaps in rule documentation, treatment of group-dependent selection, recoverable removal records, and edge-case tests.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| FLT-STD-DOC | ✗ | The main thresholds are described, but their combination and the top-N scoring rule are underspecified. See 1. |
| FLT-UNB-LABELS | ✗ | Selection uses condition labels, and the documented DEA workflow provides no selection-aware inference. See 2. |
| FLT-PRV-RECORD | ✗ | Analysis masks retain input intensities and logs report settings, but there is no complete recoverable record of removals by rule. See 3. |
| FLT-STD-TEST | ✗ | A pipeline comparison asserts filtered intensities, but empty-input and all-missing filter assertions were not found. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| filter by q-value or score | found | [import_dataset_metamorpheus(protein_qval_threshold)](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_metamorpheus.R#L75-L82), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_metamorpheus.R#L2-L9) |
| filter by number of peptides per protein | found | [filter_dataset(filter_min_peptide_per_prot), analysis_quickstart(filter_min_peptide_per_prot)](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L621-L634), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L204-L212) |
| filter by detection count across all samples | not found |  |
| filter by detection count per group | found | [filter_dataset(filter_min_detect, filter_fraction_detect), analysis_quickstart(filter_min_detect, filter_fraction_detect)](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L284-L299), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L204-L217) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| filter by quantification count per group | [filter_dataset(filter_min_quant, filter_fraction_quant), analysis_quickstart(filter_min_quant, filter_fraction_quant)](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L284-L299), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L204-L217) |
| retain the highest-ranked peptides per protein | [filter_dataset(filter_topn_peptides), analysis_quickstart(filter_topn_peptides)](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L676-L698), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L207-L212) |
| remove proteins and their peptides by FASTA header match | [remove_proteins_by_name()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/process_peptide_data.R#L97-L143), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/process_peptide_data.R#L62-L71) |
| exclude samples by sample identifier pattern | [sample_metadata_custom(sample_exclude_regex)](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L452-L467), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L28-L44) |

# Details

## 1. FLT-STD-DOC: Filter rules and references

The help describes minimum counts and fractions for both identification and quantification, a minimum number of peptides per protein, and a ranking based on detection and variation. The user guide distinguishes identification by MS/MS from quantification. The threshold documentation leaves out how simultaneous count and fraction settings combine, including rounding up and capping at group size in the group-based paths. The contrast path uses the maximum of the count and rounded fractional requirements without that cap.

The top-N documentation names the ranking inputs. The cache adds detection fraction to one minus scaled within-group coefficient of variation, and the ranking sums these scores across qualifying peptide–group pairs. The help leaves the score construction unspecified. The q-value cutoff in the MetaMorpheus import uses a score supplied by the search engine.

- [Filter help](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L199-L217)
- [Detection and quantification settings](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.Rmd#L172-L185)
- [Group thresholds](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L284-L299)
- [Contrast thresholds](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L356-L383)
- [Score construction](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L114-L138)
- [Top-N ordering](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L676-L698)
- [Import cutoff](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_metamorpheus.R#L75-L82)

## 2. FLT-UNB-LABELS: Use of group and contrast labels

`filter_dataset()` derives peptide-group counts from sample metadata. Its `all_group` mode requires a pass in every group. I found no separate documented pooled detection-count filter. The contrast branch takes the sample IDs from each condition and requires a pass on both sides. Quickstart then passes the resulting dataset to `dea()`, whose input selection prefers the contrast-specific column when available.

The guide explains that the tested feature set can change across contrasts and that the every-group rule can omit group-specific peptides. The documented workflow gives no account of the consequences of this selection for test calibration and no selection-aware adjustment.

- [Group keys and counts](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L33-L78)
- [Every-group mask](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L333-L349)
- [Contrast-side selection](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L352-L389)
- [Selection tradeoffs](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.Rmd#L183-L195)
- [Pipeline handoff to DEA](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L243-L252)
- [DEA intensity-column precedence](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L75-L79)

## 3. FLT-PRV-RECORD: Recovery and per-rule provenance

The principal filter copies the input intensity into named working columns and applies successive masks. Protein peptide-count and top-N failures become `NA` in the same columns used for the detection filter. Original imported intensities and sample flags remain in the dataset, and Quickstart saves that dataset when output is enabled. The log reports settings and aggregate counts without a removal reason per observation or feature.

The MetaMorpheus import drops rejected records from the returned dataset. The FASTA-header filter physically removes proteins and synchronizes the peptide table. It can print the removed headers, which may be truncated, and returns the reduced dataset without the removed intensities.

- [Original and masked intensities](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L317-L345)
- [Successive protein and peptide masks](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L398-L417)
- [Filter log and returned dataset](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L444-L464)
- [Saved analysis dataset](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L259-L275)
- [Import join and returned tables](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_metamorpheus.R#L27-L56)
- [Protein removal and logging](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/process_peptide_data.R#L123-L143)

## 4. FLT-STD-TEST: Known results and edge cases

The pipeline comparison configures contrast filtering with a minimum of two detections and asserts equality of aligned peptide intensities against the comparison workflow. The dedicated filtering file contains a commented-out toy dataset and prints for manual inspection of expected top-N behavior. The inspected tests did not contain active filtering assertions for empty input or all-missing rows.

- [Contrast configuration](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msqrob.R#L68-L76)
- [Active intensity assertion](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msqrob.R#L98-L101)
- [Commented filtering example](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_filtering.R#L21-L51)

# Defects noticed

- The MetaMorpheus example says lower q-values are removed. The importer keeps finite q-values at or below the cutoff. [User guide](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.Rmd#L54-L57), [acceptance rule](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_metamorpheus.R#L75-L82).
- The top-N parameter documentation implies a default of one. The signature defaults to zero and the filter activates only for positive values. [Parameter documentation and signature](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L207-L231), [activation condition](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L411-L417).
- The custom filter documents `groups_min_pass` as a required minimum, but the implementation validates, rounds and logs it without applying it to the retained IDs. [Parameter documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L537-L544), [custom filter implementation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L545-L612).
- The protein-removal example passes `remove_irt_peptides`. The function signature accepts `irt_peptides`. [User guide](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.Rmd#L73-L80), [function signature](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/process_peptide_data.R#L62-L73).

# Not run

- Runtime outcomes, test results and edge-case behavior were not checked because this is a source-only review.
- The accountable reviewer’s name, exact Codex build and model ID, and the installed skill’s origin and revision were unavailable.
