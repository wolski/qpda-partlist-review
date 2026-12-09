---
title: "proteinbatcher — Normalisation: AI-assisted part review"
author: "Accountable reviewer unspecified (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: proteinbatcher
  part: normalisation
  components:
    - name: ProteinBatcher
      repository: https://github.com/bioc/ProteinBatcher
      version: ffbf19397bf870f036fd6920889c236a320c6e35
      commit: ffbf19397bf870f036fd6920889c236a320c6e35
  harness: "Codex (version unavailable)"
  model: "GPT-6 (exact model ID unavailable)"
  skill: qpda-review
  verdicts:
    - criterion: NRM-STD-DOC
      verdict: "not claimed"
      reason: "The package offers no between-sample normalisation method to document. See 1."
    - criterion: NRM-UNB-LABELS
      verdict: "not claimed"
      reason: "The workflow has no between-sample normalisation step to assess for label use. See 2."
    - criterion: NRM-PRV-RAW
      verdict: "not claimed"
      reason: "The workflow returns imported, filtered and imputed objects and has no normalised assay output. See 3."
    - criterion: NRM-STD-TEST
      verdict: "not claimed"
      reason: "There is no between-sample normalisation method for the correctness and fixed-seed requirements to assess. See 4."
  features:
    - label: "choice among several normalisation methods"
      status: "not found"
    - label: "median or mean centring"
      status: "not found"
    - label: "quantile normalisation"
      status: "not found"
    - label: "variance-stabilising normalisation"
      status: "not found"
    - label: "robust scaling (e.g. z-score with robust estimators)"
      status: "not found"
  new_features: []
  defects: []
  not_run:
    - "Package execution, tests, examples and builds were excluded by the source-only review."
    - "Normalisation performed upstream of the imported matrix and upstream dependency internals were outside the pinned component scope."
    - "The harness version, exact model ID and accountable reviewer name were unavailable in the review metadata."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteinbatcher
> Part: normalisation
> Components, each to be cloned at the given version:
> - ProteinBatcher: https://github.com/bioc/ProteinBatcher at ffbf19397bf870f036fd6920889c236a320c6e35
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin.

# Method

- Components cloned: ProteinBatcher at `ffbf19397bf870f036fd6920889c236a320c6e35`.
- Commands run, verbatim, with their exit status:
  - `cat .agents/skills/qpda-review/SKILL.md; ls -a` — exit 0
  - `cat .agents/skills/qpda-review/references/report-template.md` — exit 0
  - `rg -n -i 'normalisation|^#' .agents/skills/qpda-review/references/partlist.md` — exit 0
  - `git init -q src/ProteinBatcher` — exit 0
  - `head -30 harness.log` — exit 0
  - `sed -n '56,82p' .agents/skills/qpda-review/references/partlist.md` — exit 0
  - `git -C src/ProteinBatcher fetch -q --depth 1 https://github.com/bioc/ProteinBatcher ffbf19397bf870f036fd6920889c236a320c6e35` — exit 0
  - `git -C src/ProteinBatcher checkout -q --detach FETCH_HEAD` — exit 0
  - `rg -n 'G1\.0|G1\.3|G5\.4|G5\.5' .agents/skills/qpda-review/references/standards/general.md` — exit 0
  - `git -C src/ProteinBatcher rev-parse HEAD` — exit 0
  - `rg --files src/ProteinBatcher` — exit 0
  - `rg -in 'normali[sz]|quantile|centr[ei]|scaling|scale\(|median\(' src/ProteinBatcher -g '!*.svg' -g '!*.html' -g '!*.csv'` — exit 0
  - `sed -n '60,68p;110,120p;484,510p' .agents/skills/qpda-review/references/standards/general.md` — exit 0
  - `nl -ba src/ProteinBatcher/README.md` — exit 0
  - `nl -ba src/ProteinBatcher/NAMESPACE` — exit 0
  - `nl -ba src/ProteinBatcher/man/run_proteomics_pipeline.Rd` — exit 0
  - `rg -n -i 'assay|log2|filter|imput|limma|^#' src/ProteinBatcher/R/Step6_Wrapper_Workflow.R src/ProteinBatcher/R/Step1_Filter_Imputation.R src/ProteinBatcher/R/Step2_DE_limma.R src/ProteinBatcher/vignettes/Vignette.Rmd src/ProteinBatcher/tests/testthat/test-run_proteomics_pipeline.R` — exit 0
  - `rg -n -i 'log2|log10|as\.matrix|assays?\(|assays\s*=|normalizebetween|rowsums|colsums|colmeans|\.pp_read|lmfit' src/ProteinBatcher/R` — exit 0
  - `sed -n '274,320p;356,381p' src/ProteinBatcher/R/Step6_Wrapper_Workflow.R` — exit 0
  - `nl -ba src/ProteinBatcher/tests/testthat/test-run_proteomics_pipeline.R` — exit 0
  - `rg -n -i 'workflow|log2|^##' src/ProteinBatcher/vignettes/Vignette.Rmd` — exit 0
  - `rg -n -i 'normali[sz]|quantile|\bvsn\b|scale\s*\(|colmedians|colmeans|sweep\s*\(|log2transform|\.pp_import_se' src/ProteinBatcher -g '*.R' -g '*.Rd' -g '*.Rmd' -g '*.md'` — exit 0
  - `rg -n '^.{0,}' src/ProteinBatcher/R/Step6_Wrapper_Workflow.R -m 1` — exit 0
  - `git -C src/ProteinBatcher status --short` — exit 0
  - `rg -n '^' src/ProteinBatcher/R/Step6_Wrapper_Workflow.R` — exit 0
  - `rg -n '^' src/ProteinBatcher/R/Wrapper_Imputation_helpers.R` — exit 0
  - `rg -n '^' src/ProteinBatcher/vignettes/Vignette.Rmd` — exit 0
  - `rg -n 'median|rowMeans|condition|X_imputed|is.na' src/ProteinBatcher/R/Wrapper_Imputation_helpers.R -m 22` — exit 0
  - `rg -n 'raw|design|\.tl_fit' src/ProteinBatcher/R/Step2_DE_limma.R` — exit 0
  - `rg -n '^(Package|Version|Authors)' src/ProteinBatcher/DESCRIPTION` — exit 0
  - `ruby -ryaml -rdate -e 'report = File.read("report.md"); q = YAML.safe_load(report.split(/^---[ \t]*$/, 3)[1], permitted_classes: [Date]).fetch("qpda"); part = File.read(".agents/skills/qpda-review/references/partlist.md")[/^## Normalisation\n.*?(?=^## Missing values)/m]; labels = part.split("### Feature rows").last.scan(/^- (.+)$/).flatten; ids = part.scan(/^- (NRM-[A-Z-]+) \(/).flatten; abort unless q["features"].map { |f| f["label"] } == labels && q["features"].all? { |f| f["status"] == "not found" } && q["verdicts"].map { |v| v["criterion"] } == ids && q["verdicts"].each_with_index.all? { |v, i| v["verdict"] == "not claimed" && report.include?("## #{i+1}. #{v["criterion"]}:") }; c = q["components"].first; refs = report.scan(%r{https://github.com/[^ )]+/blob/[^ )]+}); abort if refs.empty?; refs.each { |url| prefix = "#{c["repository"]}/blob/#{c["commit"]}/"; abort url unless url.start_with?(prefix); path, a, b = url.delete_prefix(prefix).match(/\A(.+)#L(\d+)-L(\d+)\z/).captures; abort url unless a.to_i <= b.to_i && b.to_i <= File.readlines("src/ProteinBatcher/#{path}").size }; puts "Validated YAML, feature rows, verdicts and #{refs.size} pinned citations."'` — exit 0
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

ProteinBatcher applies an elementwise log₂ transform on DIA import and proceeds through missingness filtering, imputation and limma testing. The source and documentation offer no adjustment that aligns intensities across samples, so all five feature rows are “not found” and all four criteria are “not claimed”.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| NRM-STD-DOC | not claimed | The package offers no between-sample normalisation method to document. See 1. |
| NRM-UNB-LABELS | not claimed | The workflow has no between-sample normalisation step to assess for label use. See 2. |
| NRM-PRV-RAW | not claimed | The workflow returns imported, filtered and imputed objects and has no normalised assay output. See 3. |
| NRM-STD-TEST | not claimed | There is no between-sample normalisation method for the correctness and fixed-seed requirements to assess. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| choice among several normalisation methods | not found | |
| median or mean centring | not found | |
| quantile normalisation | not found | |
| variance-stabilising normalisation | not found | |
| robust scaling (e.g. z-score with robust estimators) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| none | |

# Details

## 1. NRM-STD-DOC: Method references and assumptions

The README and workflow help describe import, missingness filtering, imputation, limma testing and reporting. The exported API has no normalisation entry point. Internally, the DIA import defaults to an elementwise log₂ transform after converting zeros to missing values. That transform changes the intensity scale without estimating any sample-specific adjustment.

- [README workflow](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/README.md#L24-L34)
- [Exported functions](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/NAMESPACE#L3-L9)
- [DIA transformation default](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L493-L506)
- [Elementwise transformation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L458-L463)

## 2. NRM-UNB-LABELS: Use of group labels

The wrapper passes the imported assay through missingness filtering and imputation, then hands the imputed object to differential testing. The imputation helper uses condition labels to fill missing entries with within-condition means. The limma entry point takes the assay and constructs a design for fitting. These uses of condition labels occur in imputation and modelling.

- [Workflow call sequence](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L274-L311)
- [Within-condition mean imputation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L35-L53)
- [Assay and design passed to limma](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L159-L163)

## 3. NRM-PRV-RAW: Retention of unnormalised values

The wrapper returns `se_raw`, `se_filt`, `removed`, `se_imp` and `effects`. Its `se_raw` is the object returned by import. On the default DIA path, import applies log₂ before building the single intensity assay, so the name `se_raw` refers to the imported stage.

- [Wrapper import assignment](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L283-L290)
- [Returned objects](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L361-L371)
- [Import forwarding](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L227-L240)
- [DIA assay construction call](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L539-L544)
- [Transformation and assay construction](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L458-L484)

## 4. NRM-STD-TEST: Correctness tests

The end-to-end test checks the returned objects, filtering, absence of missing values after imputation and imputation metadata. The documented workflow stages contain no normalisation result for comparison with known values.

- [Assertions in the end-to-end test](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-run_proteomics_pipeline.R#L56-L82)
- [Documented workflow](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/run_proteomics_pipeline.Rd#L128-L136)

# Defects noticed

- none

# Not run

- Package execution, tests, examples and builds were excluded by the source-only review.
- Normalisation performed upstream of the imported matrix and upstream dependency internals were outside the pinned component scope.
- The harness version, exact model ID and accountable reviewer name were unavailable in the review metadata.
