# Features

<!-- Rendered from config/partlist.yaml and config/parts/ by `qpda sync`. -->

Feature rows record what a tool offers. They carry no verdict: a tool is not marked down for lacking a method. A review answers each row of its part:

- found, with the function or option, a link to the code and a link to the tool's own documentation of it
- not found
- unclear, with the reason, for example code that no documentation describes

A method without a row is proposed by the review as a new row. Once it is merged into the part list, it is part of the form for every tool.

## IO

- reads DIA-NN output
- reads MaxQuant output
- reads FragPipe output
- reads Spectronaut output
- reads AlphaDIA output
- reads AlphaPept output
- reads Sage output
- reads Proline output
- reads a generic long or wide table
- writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)

## Filtering

- filter by q-value or score
- filter by number of peptides per protein
- filter by detection count across all samples
- filter by detection count per group
- filter by counts or proportions of selected quantification-status tags
- filter samples by number or fraction of detected features

## Normalisation

| Feature | Row in the PrePAIReD table |
| --- | --- |
| choice among several normalisation methods | Normalisation method choice |
| median or mean centring |  |
| quantile normalisation |  |
| variance-stabilising normalisation |  |
| robust scaling (e.g. z-score with robust estimators) |  |
| cyclic LOESS normalisation |  |
| column-sum (total-abundance) scaling |  |

## Missing values

| Feature | Row in the PrePAIReD table |
| --- | --- |
| matrix imputation | Imputation |
| left-censored imputation (e.g. down-shifted normal, minimum) |  |
| kNN or random-forest imputation |  |
| missingness-mechanism-specific imputation, chosen per value or per protein | Per-value missingness-type-specific imputation |
| hierarchical or within-batch imputation | Hierarchical / within-batch imputation |
| model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout) |  |
| constant (fixed-value) imputation |  |
| denoising autoencoder imputation |  |
| variational autoencoder imputation |  |
| collaborative filtering with sample and feature embeddings |  |

## Technical-effect correction

| Feature | Row in the PrePAIReD table |
| --- | --- |
| technical effects handled as a corrected matrix | Matrix-level technical-effect correction |
| technical effects handled as a model term |  |
| run-order drift correction |  |

## Summarisation

- sum or top-N
- median polish or Tukey's median polish
- MaxLFQ
- robust linear model per protein
- peptide-level model without summarisation
- iterative proportional redistribution of shared peptide intensities
- arithmetic mean of all eligible peptide intensities

## Differential expression

| Feature | Row in the PrePAIReD table |
| --- | --- |
| differential-expression testing | Differential-expression testing |
| moderated t-test (limma or equivalent) |  |
| linear or mixed-effects models |  |
| peptide-level models |  |
| Bayesian models |  |
| Unmoderated two-sample t-tests (Student and Welch) |  |
| Omnibus ANOVA-style test |  |
| p-value pushing to limit the influence of imputed values per comparison |  |

## Transparency

| Feature | Row in the PrePAIReD table |
| --- | --- |
| per-value filtering and imputation provenance | Per-value filtering and imputation provenance |
| automated per-step visual QC | Automated per-step visual QC |
| analysis report (HTML or PDF) |  |
| retention of intermediate dataset versions |  |

## Workflow

| Feature | Row in the PrePAIReD table |
| --- | --- |
| full run without interaction, from a configuration file | Containerised, non-interactive workflow execution |
| container image (Docker, Apptainer) |  |
| pre-execution parameter validation | Pre-execution parameter validation |
| re-entry or restart from any step | Arbitrary module order / restart from any step |
| workflow manager integration (Nextflow, Snakemake) |  |

## UI

| Feature | Row in the PrePAIReD table |
| --- | --- |
| graphical configuration | Graphical configuration |
| web application |  |
| interactive result exploration |  |
