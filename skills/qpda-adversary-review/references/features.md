# Features

Rendered from `partlist.yaml` by `qpda sync`; edit `partlist.yaml`, not this file.

- the form each review fills for its part: found, with the implementation and a pinned link, or "not found"; features carry no verdict
- a feature found without a row is proposed as a new row; once merged, it joins the form for every tool
- PrePAIReD row: the matching row of the PrePAIReD comparison table

## IO

- reads DIA-NN output
- reads MaxQuant output
- reads FragPipe output
- reads Spectronaut output
- reads AlphaDIA output
- reads a generic long or wide table
- writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)

## Filtering

- filter by q-value or score
- filter by number of peptides per protein
- filter by detection count across all samples
- filter by detection count per group

## Normalisation

- choice among several normalisation methods; PrePAIReD row: Normalisation method choice
- median or mean centring
- quantile normalisation
- variance-stabilising normalisation
- robust scaling (e.g. z-score with robust estimators)

## Missing values

- matrix imputation; PrePAIReD row: Imputation
- left-censored imputation (e.g. down-shifted normal, minimum)
- kNN or random-forest imputation
- missingness-mechanism-specific imputation, chosen per value or per protein; PrePAIReD row: Per-value missingness-type-specific imputation
- hierarchical or within-batch imputation; PrePAIReD row: Hierarchical / within-batch imputation
- model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout)

## Technical-effect correction

- technical effects handled as a corrected matrix; PrePAIReD row: Matrix-level technical-effect correction
- technical effects handled as a model term
- run-order drift correction

## Summarisation

- sum or top-N
- median polish or Tukey's median polish
- MaxLFQ
- robust linear model per protein
- peptide-level model without summarisation

## Differential expression

- differential-expression testing; PrePAIReD row: Differential-expression testing
- moderated t-test (limma or equivalent)
- linear or mixed-effects models
- peptide-level models
- Bayesian models

## Transparency

- per-value filtering and imputation provenance; PrePAIReD row: Per-value filtering and imputation provenance
- automated per-step visual QC; PrePAIReD row: Automated per-step visual QC
- analysis report (HTML or PDF)

## Workflow

- full run without interaction, from a configuration file; PrePAIReD row: Containerised, non-interactive workflow execution
- container image (Docker, Apptainer)
- pre-execution parameter validation; PrePAIReD row: Pre-execution parameter validation
- re-entry or restart from any step; PrePAIReD row: Arbitrary module order / restart from any step
- workflow manager integration (Nextflow, Snakemake)

## UI

- graphical configuration; PrePAIReD row: Graphical configuration
- web application
- interactive result exploration
