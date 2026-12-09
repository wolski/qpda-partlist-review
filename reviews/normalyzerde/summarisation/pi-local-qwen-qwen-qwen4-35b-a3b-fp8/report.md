---
title: "normalyzerde — Summarisation: AI-assisted part review"
author: "QPDA part-review operator (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-08
qpda:
  schema: 1
  kind: review
  tool: normalyzerde
  part: summarisation
  components:
    - name: NormalyzerDE
      repository: https://github.com/ComputationalProteomics/NormalyzerDE
      version: 172959e0bd190b656dd78f94e7cf3799df61f06d
      commit: 172959e0bd190b656dd78f94e7cf3799df61f06d
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: SUM-STD-DOC
      verdict: "not claimed"
      reason: "The package implements no protein/peptide summarisation method, so there is nothing to document. See 1."
    - criterion: SUM-UNB-LABELS
      verdict: "not claimed"
      reason: "No summarisation step exists in the pipeline, so no group labels can enter one. See 2."
    - criterion: SUM-PRV-LINK
      verdict: "not claimed"
      reason: "No summarisation is performed, so no protein value carries precursor/peptide provenance. See 3."
    - criterion: SUM-STD-TEST
      verdict: "not claimed"
      reason: "There are no summarisation methods to test against known results or edge cases. See 4."
  features:
    - label: sum or top-N
      status: "not found"
    - label: median polish or Tukey's median polish
      status: "not found"
    - label: MaxLFQ
      status: "not found"
    - label: robust linear model per protein
      status: "not found"
    - label: peptide-level model without summarisation
      status: "unclear"
      implementation: "loadData(dataPath, inputFormat=\"maxquantpep\") / normalyzer(inputFormat=\"maxquantpep\"), which reads MaxQuant peptide.txt with peptide rows kept as features"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/preparsers.R#L14-L49"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L1-L34"
      note: "The code only partly matches the row. MaxQuant peptide-level input is documented and accepted, and every downstream step (normalisation, evaluation, limma/ANOVA statistics) treats the rows of the matrix as the features, so peptide values are analysed without any roll-up. However, the package never describes this as a peptide-level analysis: there is no peptide-aware model, no grouping of peptides to proteins and no statement about how peptide-level data relate to proteins. It is an input-format option rather than a summarisation-free peptide-level model, and the corresponding test file tests/testthat/test_preparsers.R is empty (0 lines), so the peptide path is untested."
  new_features: []
  defects:
    - summary: "The `normalyzer` entry point documents `dataPath` as \"Path to file containing design matrix\" / \"Specify an output directory for generated files\", i.e. the roxygen descriptions of `designPath`, `dataPath` and `outputDir` are mixed up."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L22-L28"
    - summary: "The error message raised when neither `experimentObj` nor `designPath`+`dataPath` are supplied names an option `summarizedExp`, which is not an argument of the function (the argument is `experimentObj`)."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L117-L119"
    - summary: "tests/testthat/test_preparsers.R exists but is empty, although the parser it is named for implements documented input formats (proteios, maxquantpep, maxquantprot)."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/preparsers.R#L2-L49"
  not_run:
    - "Nothing was installed or executed: the package, its tests and the vignette were only read, so the runtime behaviour of the input parsers and of the pipeline steps was not observed."
    - "The online server documented in README.md (https://quantitativeproteomics.org/normalyzerde) was not contacted; only the repository contents were reviewed, so a summarisation feature offered only by the web front end would not be visible here."
    - "tests/testthat/test_preparsers.R is empty, so no claim about tested peptide-input behaviour could be made from tests."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: normalyzerde
> Part: summarisation
> Components, each to be cloned at the given version:
> - NormalyzerDE: https://github.com/ComputationalProteomics/NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin at `<repository>/skills/qpda-review` (commit unknown).

# Method

- Components cloned: NormalyzerDE at `172959e0bd190b656dd78f94e7cf3799df61f06d` (`git -C src/NormalyzerDE rev-parse HEAD` returned the same SHA).
- Commands run, verbatim, with their exit status:
  - `git init -q src/NormalyzerDE && git -C src/NormalyzerDE fetch -q --depth 1 https://github.com/ComputationalProteomics/NormalyzerDE 172959e0bd190b656dd78f94e7cf3799df61f06d && git -C src/NormalyzerDE checkout -q --detach FETCH_HEAD && git -C src/NormalyzerDE rev-parse HEAD` — exit 0
  - `ls R man` — exit 0
  - `grep -rniE "summaris|summariz|peptide|precursor|LFQ|median polish|medianPolish|aggregate|protein" --include="*.R" --include="*.Rmd" --include="*.md" --include="DESCRIPTION" . | grep -viE "summarized_experiment|SummarizedExperiment"` — exit 0
  - `nl -ba R/preparsers.R` — exit 0
  - `grep -rn "protLevel\|Peptide\|peptide" R vignettes README.md man tests` — exit 0
  - `grep -rniE "roll.?up|collapse|aggregat|top ?N|polish|maxlfq|robust linear|feature[ _]?level|rowSums" R vignettes README.md man` — exit 0
  - `nl -ba README.md | head -120` — exit 0
  - `ls -R vignettes inst tests` — exit 0
  - `ls vignettes tests tests/testthat` — exit 0
  - `nl -ba vignettes/vignette.Rmd | head -140` — exit 0
  - `nl -ba R/inputVerification.R | sed -n '1,80p'` — exit 0
  - `nl -ba NAMESPACE` — exit 0
  - `nl -ba R/calculateStatistics.R | sed -n '1,60p'` — exit 0
  - `nl -ba tests/testthat/test_preparsers.R` — exit 0
  - `wc -l tests/testthat/*.R` — exit 0
  - `grep -rn "maxquantpep\|mq_peptides" tests man R` — exit 0
  - `grep -rnE "tapply|aggregate|ave\(|ddply|group_by|distinct\(|unique\(rownames" R` — exit 0 (no matches)
  - `nl -ba man/loadData.Rd` — exit 0
  - `nl -ba R/normMethods.R | sed -n '245,300p'` — exit 0
  - `nl -ba R/NormalyzerDE.R | sed -n '1,95p'` and `nl -ba R/NormalyzerDE.R | sed -n '95,165p'` — exit 0
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

NormalyzerDE is a normalisation-evaluation and differential-expression tool: it takes an already-feature-level intensity matrix (rows are whatever features the user supplies), applies a battery of normalisations, scores their performance and then runs limma/ANOVA contrasts. It contains no step that rolls precursor or peptide values up to proteins — the documented workflow goes straight from input verification to normalisation, and no exported function aggregates rows — so all four summarisation criteria are "not claimed". The only trace of peptide-level data is an input-format option (`inputFormat="maxquantpep"`) that reads MaxQuant `peptide.txt` and analyses the peptide rows as ordinary features, which partly matches the row "peptide-level model without summarisation" but is documented only as a parser, not as a peptide-level model.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| SUM-STD-DOC | not claimed | The package offers no summarisation method to document. See 1. |
| SUM-UNB-LABELS | not claimed | No summarisation step exists, so group labels cannot enter one. See 2. |
| SUM-PRV-LINK | not claimed | No roll-up is performed, so no protein value links to precursors/peptides. See 3. |
| SUM-STD-TEST | not claimed | No summarisation methods, hence nothing tested against known results or edge cases. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| sum or top-N | not found | |
| median polish or Tukey's median polish | not found | |
| MaxLFQ | not found | |
| robust linear model per protein | not found | |
| peptide-level model without summarisation | unclear | [MaxQuant peptide input parsing](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/preparsers.R#L14-L49) exists and is documented as `inputFormat="maxquantpep"` ([loadData](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L1-L34)); peptide rows are analysed as features with no roll-up, but no peptide-level model is described anywhere. |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| none | |

# Details

## 1. SUM-STD-DOC: no summarisation method exists to document

The part list defines summarisation as rolling precursor or peptide values up to proteins. I looked for that in the exported API, the pipeline entry points and the documentation. The export list (`NAMESPACE`) contains only normalisation methods, statistics/evaluation helpers, plotting and output writers; nothing that aggregates rows of the matrix. The documented pipeline in the package overview lists the steps of the workflow — preprocess to standard format, verify input, normalise, evaluate normalisations, write results — with no summarisation step, and the `normalyzer` roxygen block lists steps 1–6 (load, verify, normalise, analyse, write matrices, plots) again with no roll-up. A keyword sweep over `R/`, `vignettes/`, `README.md` and `man/` for "summaris/summariz", "peptide", "precursor", "LFQ", "polish", "aggregate", "top-N" returned only the MaxQuant format names and unrelated words (`paste(..., collapse=)`, `calculateSummarizedCorrelationVector`, `SummarizedExperiment`). With no method present, the criterion that each method carries a primary reference and stated assumptions has nothing to judge.

- [NAMESPACE — full export list, no summarisation function](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/NAMESPACE#L1-L35)
- [README.md — documented workflow of the package](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L100-L115)
- [R/NormalyzerDE.R — `normalyzer` documented steps 1–6](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L1-L21)

## 2. SUM-UNB-LABELS: no summarisation step in which group labels could be used

The criterion asks whether summarisation uses group labels. Because no summarisation exists, the question does not arise. The pipeline reads the data, verifies it against the design matrix (sample/group columns) and then goes directly to normalisation; group labels are used later, in the statistics, not in any row-aggregation. For completeness I checked the one aggregation-like exported function, `reduceTechnicalReplicates`: it collapses *columns* (technical replicate samples) into per-replicate means and never touches rows, and its documented arguments are a technical-replicate column and a sample column — no group column.

- [R/NormalyzerDE.R — Step 1 load/verify, Step 2 normalisations](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L123-L165)
- [R/calculateStatistics.R — `reduceTechnicalReplicates` documented signature and body](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L1-L60)

## 3. SUM-PRV-LINK: no protein value is produced from precursors or peptides

The criterion asks whether each summarised protein value keeps its link to the contributing precursors/peptides. Since there is no roll-up, no such link is created. The closest thing to hierarchical provenance in the package is the annotation handling: MaxQuant parsing keeps peptide-level annotation columns (`Sequence`, `Mass`, `Proteins`, `Leading.razor.protein`, `PEP`, `Charges`) or protein-level ones (`Protein.IDs`, `Majority.protein.IDs`, `Fasta.headers`) as *columns* of the matrix, i.e. annotation attached to the rows that were already present in the input — not a mapping built by the tool from precursors to a summarised protein.

- [R/preparsers.R — `maxQuantToNormalyzer` keeps input rows and annotation columns as they are](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/preparsers.R#L14-L49)
- [R/calculateStatistics.R — `reduceTechnicalReplicates` aggregates over samples, not features](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L32-L60)

## 4. SUM-STD-TEST: no summarisation method to test

The criterion asks that summarisation methods be tested against known results and edge cases (single peptide, all-missing). There is no such method, and correspondingly no test for one. The test suite covers `analyzeResults`, `calculateStatistics`, `higherOrderNormMethods`, `normMethods`, `utils` and `inputVerification`; `test_preparsers.R`, the file that would cover the input parsers, is present but empty (0 lines), so even the peptide-input parsing path is untested. I did not run any test; this is what the files contain.

- [R/normMethods.R — the only robust-linear-regression code is a per-sample normalisation, not a per-protein summarisation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L253-L297)
- [R/preparsers.R — the parsers whose test file is empty](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/preparsers.R#L2-L49)

# Defects noticed

- The roxygen parameter descriptions of the main entry point are mixed up: `dataPath` is documented as "Specify an output directory for generated files." and `outputDir` as "Directory where results folder is created.", while `designPath` says "Path to file containing design matrix". See [R/NormalyzerDE.R#L22-L28](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L22-L28).
- The validation error in `normalyzer` names an option that does not exist: `stop("Either options 'designPath' plus 'dataPath' or 'summarizedExp' need to be provided")` although the argument is `experimentObj`. See [R/NormalyzerDE.R#L117-L119](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L117-L119).
- `tests/testthat/test_preparsers.R` is an empty file, while `R/preparsers.R` implements the documented `proteios`, `maxquantpep` and `maxquantprot` parsers.

# Not run

- Nothing was installed or executed (no `R CMD check`, no `testthat`, no vignette build), so runtime behaviour was not observed; all findings are from reading source, documentation and test files.
- The web front end referenced in `README.md` (https://quantitativeproteomics.org/normalyzerde and https://normalyzerde.serve.scilifelab.se) was not contacted; only the repository at the pinned commit was reviewed.
- The `inst/extdata/mq_peptides_100.txt` example was not exercised, so the peptide-input path was assessed from source only.
- The skill's own repository URL and commit were not available locally, so they are recorded as "local plugin at unknown commit".