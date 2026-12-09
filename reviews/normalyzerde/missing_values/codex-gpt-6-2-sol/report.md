---
title: "normalyzerde — Missing values: AI-assisted part review"
author: "Codex (AI-assisted, codex-cli 0.174.0 / GPT-6)"
date: 2026-12-08
qpda:
  schema: 1
  kind: review
  tool: normalyzerde
  part: missing_values
  components:
    - name: NormalyzerDE
      repository: https://github.com/ComputationalProteomics/NormalyzerDE
      version: 172959e0bd190b656dd78f94e7cf3799df61f06d
      commit: 172959e0bd190b656dd78f94e7cf3799df61f06d
  harness: codex-cli 0.174.0
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: "MIS-STD-CHECKS"
      verdict: "✗"
      reason: "Normalization validates input, but the differential expression path lacks a finite-value check and follows log transformation with NA-based filtering. See 1."
    - criterion: "MIS-STD-OPTIONS"
      verdict: "✗"
      reason: "Users can stop or request warned omission for sparse samples and adjust replicate filtering, but cannot select a general missing-value policy. See 2."
    - criterion: "MIS-UNB-LABELS"
      verdict: "not claimed"
      reason: "Condition and optional batch labels control feature eligibility, and the workflow performs no imputation. See 3."
    - criterion: "MIS-PRV-MARK"
      verdict: "not claimed"
      reason: "The normalized and differential expression tables contain values and annotations without an imputation mask because no imputed values are produced. See 4."
    - criterion: "MIS-STD-TEST"
      verdict: "not claimed"
      reason: "Tests assert replicate filtering on known rows with missing values, and there is no imputation to test. See 5."
  features:
    - label: "matrix imputation"
      status: "not found"
    - label: "left-censored imputation (e.g. down-shifted normal, minimum)"
      status: "not found"
    - label: "kNN or random-forest imputation"
      status: "not found"
    - label: "missingness-mechanism-specific imputation, chosen per value or per protein"
      status: "not found"
    - label: "hierarchical or within-batch imputation"
      status: "not found"
    - label: "model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout)"
      status: "not found"
  new_features:
    - label: "All-missing feature filtering"
      implementation: "normalyzer() via getVerifiedNormalyzerObject()"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L256-L266"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/NEWS#L176-L177"
    - label: "Sample filtering by minimum observed feature count"
      implementation: "normalyzer(omitLowAbundSamples, sampleAbundThres)"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L488-L529"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzer.Rd#L51-L56"
    - label: "Feature filtering by minimum observed replicate count"
      implementation: "normalyzerDE(leastRepCount), calculateContrasts(leastRepCount)"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L225-L248"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/calculateContrasts.Rd#L46-L47"
    - label: "Missing-value omission when averaging technical replicates"
      implementation: "normalyzerDE(techRepCol), reduceTechnicalReplicates()"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L32-L56"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/reduceTechnicalReplicates.Rd#L20-L28"
    - label: "Conversion of input placeholders to NA"
      implementation: "normalyzer() via getVerifiedNormalyzerObject()"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L443-L476"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L443-L448"
  defects:
    - summary: "The documented zeroToNA flag is unused by setupRawDataObject(), and normalization preprocessing converts zeros regardless of the flag."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L443-L460"
    - summary: "The low-count sample filter returns a reduced matrix, but the NormalyzerDataset constructor receives the original processed matrix with a reduced design."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L217-L249"
    - summary: "The sampleAbundThres help text states a default of 15 while the documented usage and function signature specify 5."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L89-L95"
    - summary: "The no-rows error describes leastRepCount as a lower limit on NA counts, although the filter counts observed replicates."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L240-L247"
  not_run:
    - "Package installation, examples, tests, build, and runtime checks (including checking dependency behavior with NA, NaN and infinities) were not run under the skill’s source-only procedure."
    - "The hosted NormalyzerDE service was not checked because the review was limited to the pinned repository."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: normalyzerde
> Part: missing_values
> Components, each to be cloned at the given version:
> - NormalyzerDE: https://github.com/ComputationalProteomics/NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin.

# Method

- Components cloned: NormalyzerDE at `172959e0bd190b656dd78f94e7cf3799df61f06d`.
- Commands run, verbatim, with their exit status:
  - `cat .agents/skills/qpda-review/SKILL.md; ls -a` (exit 0)
  - `git init -q src/NormalyzerDE` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -A 62 'id: missing_values' .agents/skills/qpda-review/references/partlist.yaml` (exit 0)
  - `git -C src/NormalyzerDE fetch -q --depth 1 https://github.com/ComputationalProteomics/NormalyzerDE 172959e0bd190b656dd78f94e7cf3799df61f06d` (exit 0)
  - `rg -n -A 5 'G2\.1[3-6]|G5\.4|G5\.8c' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `head -40 harness.log` (exit 0)
  - `git -C src/NormalyzerDE checkout -q --detach FETCH_HEAD` (exit 0)
  - `codex --version` (exit 0)
  - `git -C src/NormalyzerDE rev-parse HEAD` (exit 0)
  - `rg --files src/NormalyzerDE` (exit 0)
  - `rg -in 'imput|missing|is\.na|is\.finite|is\.infinite|na\.rm|dropout' src/NormalyzerDE -g '*.R' -g '*.Rd' -g '*.Rmd' -g '*.md'` (exit 0)
  - `rg -n 'NA|limma|ttest|welch|zero|threshold' src/NormalyzerDE/vignettes/vignette.Rmd src/NormalyzerDE/man/normalyzerDE.Rd src/NormalyzerDE/man/normalyzer.Rd src/NormalyzerDE/R/NormalyzerStatistics.R src/NormalyzerDE/R/calculateStatistics.R src/NormalyzerDE/NEWS` (exit 0)
  - `nl -ba src/NormalyzerDE/R/inputVerification.R` (exit 0)
  - `nl -ba src/NormalyzerDE/R/utils.R` (exit 0)
  - `git -C src/NormalyzerDE status --short` (exit 0)
  - `rg -n -C 4 'verifyValidNumbers|numericContrast|negative|naIndices|NaN|Inf' src/NormalyzerDE/R/inputVerification.R` (exit 0)
  - `rg -n -C 4 'leastRepCount|zeroToNA|omitLowAbundSamples|setupRawContrastObject|generateStatsReport' src/NormalyzerDE/R/NormalyzerDE.R src/NormalyzerDE/man/normalyzerDE.Rd src/NormalyzerDE/man/normalyzer.Rd` (exit 0)
  - `rg -n -C 2 'filterLowRep|RowNA|[Nn]onna|preprocess|leastRep|NA filtering' src/NormalyzerDE/tests src/NormalyzerDE/R` (exit 0)
  - `rg -n -C 3 'statMatrices|statsTable|write.table|naFilterContrast|lmFit|assay\(' src/NormalyzerDE/R/NormalyzerStatistics.R` (exit 0)
  - `grep -n -A 45 'test_that("filterLowRep"' src/NormalyzerDE/tests/testthat/test_calculateStatistics.R` (exit 0)
  - `grep -n -A 45 'verifyValidNumbers <-' src/NormalyzerDE/R/inputVerification.R` (exit 0)
  - `grep -n -A 45 'conditionCombs <-' src/NormalyzerDE/R/NormalyzerStatistics.R` (exit 0)
  - `grep -n -A 20 'generateAnnotatedMatrix' src/NormalyzerDE/R/NormalyzerStatistics.R` (exit 1)
  - `grep -n -A 14 'omitLowAbundSamples' src/NormalyzerDE/man/normalyzer.Rd` (exit 0)
  - `grep -n -A 15 'leastRepCount}' src/NormalyzerDE/man/calculateContrasts.Rd` (exit 0)
  - `grep -n -A 25 'reduceTechnicalReplicates <-' src/NormalyzerDE/R/calculateStatistics.R` (exit 0)
  - `rg -ni 'hurdle|dropout|imput|random.?forest|\bknn\b|censor|complete\.cases' src/NormalyzerDE/R src/NormalyzerDE/man src/NormalyzerDE/tests src/NormalyzerDE/vignettes src/NormalyzerDE/README.md src/NormalyzerDE/NEWS` (exit 0)
  - `rg -n -A 34 'generateAnnotatedMatrix <-' src/NormalyzerDE/R/calculateStatistics.R` (exit 0)
  - `rg -n -A 30 'writeNormalizedDatasets <-' src/NormalyzerDE/R/outputUtils.R` (exit 0)
  - `rg -n -C 3 'mean\(|median\(' src/NormalyzerDE/R/normMethods.R` (exit 0)
  - `grep -n -A 17 'setupRawDataObject <-' src/NormalyzerDE/R/inputVerification.R` (exit 0)
  - `grep -n -A 10 'filterOnlyNARows <-' src/NormalyzerDE/R/inputVerification.R` (exit 0)
  - `grep -n -A 10 'Calculate average values' src/NormalyzerDE/man/reduceTechnicalReplicates.Rd` (exit 1)
  - `head -25 src/NormalyzerDE/README.md` (exit 0)
  - `ls -l .agents/skills/qpda-review` (exit 0)
  - `grep -n -B 3 -A 3 'full rows' src/NormalyzerDE/NEWS` (exit 0)
  - `nl -ba src/NormalyzerDE/man/reduceTechnicalReplicates.Rd` (exit 0)
  - `grep -n -A 11 'NormalyzerStatistics <- function' src/NormalyzerDE/R/NormalyzerStatistics.R` (exit 0)
  - `grep -n -A 24 'calculateWelchContrast <-' src/NormalyzerDE/R/NormalyzerStatistics.R` (exit 1)
  - `grep -n -A 18 'nds <- NormalyzerDataset' src/NormalyzerDE/R/inputVerification.R` (exit 0)
  - `grep -n -A 11 'validateSampleReplication(' src/NormalyzerDE/R/inputVerification.R` (exit 0)
  - `ruby -ryaml -rdate -e 'header, body = File.read("report.md").split(/^---\s*$\n/).drop(1); q = YAML.safe_load(header, permitted_classes: [Date]).fetch("qpda"); part = YAML.load_file(".agents/skills/qpda-review/references/partlist.yaml").fetch("parts").find { |p| p["id"] == q["part"] }; abort unless q["features"].map { |f| f["label"] } == part["features"].map { |f| f["label"] }; abort unless q["verdicts"].map { |v| v["criterion"] } == part["criteria"].map { |v| v["id"] }; prefix = q["components"][0].values_at("repository", "commit").join("/blob/") + "/"; abort unless q["verdicts"].each_with_index.all? { |v, i| ["✓", "✗", "not claimed"].include?(v["verdict"]) && body.include?("## #{i+1}. #{v["criterion"]}:") }; abort unless (q["new_features"].map { |f| f["label"] } & q["features"].map { |f| f["label"] }).empty?; links = body.scan(%r{https://github\.com/[^ )]+#L\d+-L\d+}) + (q["new_features"] + q["defects"]).flat_map { |r| r.values_at("evidence", "documentation").compact }; abort unless links.all? { |url| url.start_with?(prefix) && (m = url.delete_prefix(prefix).match(/\A(.+)#L(\d+)-L(\d+)\z/)) && (1..File.readlines("src/NormalyzerDE/#{m[1]}").size).cover?(m[2].to_i) && (m[2].to_i..File.readlines("src/NormalyzerDE/#{m[1]}").size).cover?(m[3].to_i) }; puts "Validated YAML, six features, five verdicts, and #{links.uniq.size} pinned line ranges"'` (exit 0)
  - `git -C src/NormalyzerDE status --short` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repository were modified.

# Headline

NormalyzerDE converts input placeholders to NA, filters sparse features and samples, and can average available technical replicates. It uses ordinary differential expression models on retained data without imputation or a model of the missingness mechanism. Input checks and missing-value options are incomplete, and the three imputation-specific criteria do not apply.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| MIS-STD-CHECKS | ✗ | Normalization validates input, but the differential expression path lacks a finite-value check and follows log transformation with NA-based filtering. See 1. |
| MIS-STD-OPTIONS | ✗ | Users can stop or request warned omission for sparse samples and adjust replicate filtering, but cannot select a general missing-value policy. See 2. |
| MIS-UNB-LABELS | not claimed | Condition and optional batch labels control feature eligibility, and the workflow performs no imputation. See 3. |
| MIS-PRV-MARK | not claimed | The normalized and differential expression tables contain values and annotations without an imputation mask because no imputed values are produced. See 4. |
| MIS-STD-TEST | not claimed | Tests assert replicate filtering on known rows with missing values, and there is no imputation to test. See 5. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| matrix imputation | not found | |
| left-censored imputation (e.g. down-shifted normal, minimum) | not found | |
| kNN or random-forest imputation | not found | |
| missingness-mechanism-specific imputation, chosen per value or per protein | not found | |
| hierarchical or within-batch imputation | not found | |
| model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| All-missing feature filtering | [normalyzer() via getVerifiedNormalyzerObject()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L256-L266), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/NEWS#L176-L177) |
| Sample filtering by minimum observed feature count | [normalyzer(omitLowAbundSamples, sampleAbundThres)](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L488-L529), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzer.Rd#L51-L56) |
| Feature filtering by minimum observed replicate count | [normalyzerDE(leastRepCount), calculateContrasts(leastRepCount)](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L225-L248), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/calculateContrasts.Rd#L46-L47) |
| Missing-value omission when averaging technical replicates | [normalyzerDE(techRepCol), reduceTechnicalReplicates()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L32-L56), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/reduceTechnicalReplicates.Rd#L20-L28) |
| Conversion of input placeholders to NA | [normalyzer() via getVerifiedNormalyzerObject()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L443-L476), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L443-L448) |

# Details

## 1. MIS-STD-CHECKS: Missing and undefined value checks

The normalization workflow converts input placeholders to NA, drops all-missing feature rows, and validates numeric fields. Its validator excludes values detected by is.na() from the invalid-field list and rejects nonmatching non-NA fields, including infinities. Differential expression optionally log-transforms the assay and checks observed replicate counts using na.omit(). That filter does not exclude infinities, and the retained assay goes directly to limma::lmFit(). This falls short of G2.13, G2.15 and G2.16 across the reviewed entry points.

- [Normalization preprocessing](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L179-L211)
- [Numeric validation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L307-L333)
- [Statistics input and log transformation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L49-L59)
- [NA-based replicate count](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L186-L202)
- [Filtering and model fit](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L225-L261)

## 2. MIS-STD-OPTIONS: User choice of missing-value handling

The normalization interface offers a sample threshold and a choice to stop or omit sparse samples with a warning. All-missing feature rows are omitted with a message. Differential expression exposes a minimum observed replicate count per condition or condition–batch combination, and zero bypasses that filter. These are threshold-based controls. The entry points provide neither a general error-on-missing setting for individual values nor a selectable imputation option, so the full G2.14 criterion is unmet.

- [Documented normalization controls](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzer.Rd#L51-L56)
- [Error and warning branches](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L488-L529)
- [All-missing row omission](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L256-L266)
- [Documented contrast controls](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/calculateContrasts.Rd#L46-L55)
- [Replicate filter and zero threshold](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L186-L202)
- [Differential expression arguments](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L268-L271)

## 3. MIS-UNB-LABELS: Group labels in imputation

calculateContrasts() uses condition labels, optionally combined with batch labels, to count observed replicates and select rows before fitting. The filter subsets rows without filling cells. Technical replicate labels determine which columns are collapsed, with means calculated over available observations. Neither path imputes missing measurements, so the imputation-specific criterion does not apply.

- [Condition and batch filtering before fit](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L225-L261)
- [Row subsetting](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L186-L202)
- [Technical replicate collapsing](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L32-L56)

## 4. MIS-PRV-MARK: Observed and imputed value markers

The normalized table starts with feature annotations and the selected normalized matrix. The differential expression export combines annotations, contrast summaries and the assay. The reviewed paths provide no observed-versus-imputed mask, and the criterion is inapplicable because these paths do not fill in missing observations.

- [Normalized table construction](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/outputUtils.R#L26-L46)
- [Statistics table construction](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L94-L109)
- [Statistics table export](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L306-L314)

## 5. MIS-STD-TEST: Imputation correctness and edge cases

The filterLowRep test compares the returned data with known rows at a positive threshold and checks that a zero threshold preserves the input, including a row with an all-missing condition. The expected retained rows still contain NA values. Those assertions exercise exclusion and preservation for the filter, so the G5.4 and G5.8c imputation criterion is inapplicable.

- [Expected filtered data and zero-threshold assertion](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_calculateStatistics.R#L6-L44)
- [Filter implementation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L186-L202)

# Defects noticed

- The documented zeroToNA flag is unused by setupRawDataObject(), and normalization preprocessing converts zeros regardless of the flag. [Code](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L443-L460), [Documented flag](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzer.Rd#L66-L72), [Import body](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L86-L103), [Unconditional preprocessing](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L179-L191)
- The low-count sample filter returns a reduced matrix, but the NormalyzerDataset constructor receives the original processed matrix with a reduced design. [Code](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L217-L249), [Documented sample omission](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzer.Rd#L51-L56)
- The sampleAbundThres help text states a default of 15 while the documented usage and function signature specify 5. [Code](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L89-L95), [Documented usage](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzer.Rd#L14-L15), [Argument description](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzer.Rd#L51-L56)
- The no-rows error describes leastRepCount as a lower limit on NA counts, although the filter counts observed replicates. [Code](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L240-L247), [Observed-replicate filter](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L186-L202), [Documented replicate threshold](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/calculateContrasts.Rd#L46-L47)

# Not run

- Package installation, examples, tests, build, and runtime checks (including checking dependency behavior with NA, NaN and infinities) were not run under the skill’s source-only procedure.
- The hosted NormalyzerDE service was not checked because the review was limited to the pinned repository.
