# Features

<!-- Rendered from config/partlist.yaml, config/parts/ and config/features.tsv by `qpda sync`. -->

Feature rows record what a tool offers. They carry no verdict: a tool is not marked down for lacking a method. A review answers each row of its part:

- found, with the function or option, a link to the code and a link to the tool's own documentation of it
- not found
- unclear, with the reason, for example code that no documentation describes

A method without a row is proposed by the review as a new row. Once it is merged into the part list, it is part of the form for every tool.

Many common methods are disputed or unsafe for the test that follows. A row's class marks the method, not the tool, and its caution says why:

- standard (no mark): established, valid under its usual assumptions
- disputed: widely used, but valid only under assumptions that often fail or are debated
- unsafe: breaks the test's error control unless the tool accounts for it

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
- reads MSstats-format tables or objects
- reads mzTab
- reads Proteome Discoverer output
- reads PEAKS output
- writes result tables (CSV/TSV or Excel)
- reads back a saved analysis container (e.g. MSnSet, MuData)

## Filtering

| Feature | Class | Caution |
| --- | --- | --- |
| filter by q-value or score |  |  |
| filter by number of peptides per protein |  |  |
| filter by detection count across all samples |  |  |
| filter by detection count per group | unsafe | Selects features whose groups already differ, so the filter is not independent of the test statistic. [10.1073/pnas.0914005107](https://doi.org/10.1073/pnas.0914005107) |
| filter by counts or proportions of selected quantification-status tags |  |  |
| filter samples by number or fraction of detected features |  |  |
| removal of contaminants and decoys |  |  |
| filter samples or features by metadata or an identifier list |  |  |
| exclusion of shared or non-proteotypic peptides |  |  |
| precursor isolation-purity filter (isobaric labelling) |  |  |
| automatic sample-outlier detection and removal |  |  |
| minimum-intensity threshold (values below set to missing) | disputed | Turns low but measured values into missing values, which later steps impute or drop. |

## Normalisation

| Feature | Class | Caution | Row in the PrePAIReD table |
| --- | --- | --- | --- |
| choice among several normalisation methods |  |  | Normalisation method choice |
| median or mean centring |  |  |  |
| quantile normalisation | disputed | Assumes that global differences between samples are technical; can remove biological variation. [10.1186/s13059-015-0679-0](https://doi.org/10.1186/s13059-015-0679-0) |  |
| variance-stabilising normalisation |  |  |  |
| robust scaling (e.g. z-score with robust estimators) |  |  |  |
| cyclic LOESS normalisation |  |  |  |
| column-sum (total-abundance) scaling |  |  |  |
| normalisation within groups (uses group labels) | disputed | Removes or creates between-group differences before the test. |  |
| normalisation to reference or spike-in features (internal standards, external calibrants) |  |  |  |
| adjustment of PTM-site intensities by their parent protein |  |  |  |

## Missing values

| Feature | Class | Caution | Row in the PrePAIReD table |
| --- | --- | --- | --- |
| matrix imputation |  |  | Imputation |
| left-censored imputation (e.g. down-shifted normal, minimum) | disputed | Assumes values are missing because of low abundance; random draws change the variance. [10.1021/acs.jproteome.5b00981](https://doi.org/10.1021/acs.jproteome.5b00981) |  |
| kNN or random-forest imputation |  |  |  |
| missingness-mechanism-specific imputation, chosen per value or per protein |  |  | Per-value missingness-type-specific imputation |
| hierarchical or within-batch imputation |  |  | Hierarchical / within-batch imputation |
| model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout) |  |  |  |
| constant (fixed-value) imputation | unsafe | Identical invented values shrink the variance and inflate the test statistics. [10.1021/acs.jproteome.5b00981](https://doi.org/10.1021/acs.jproteome.5b00981) |  |
| denoising autoencoder imputation |  |  |  |
| variational autoencoder imputation |  |  |  |
| collaborative filtering with sample and feature embeddings |  |  |  |
| feature mean or median imputation | unsafe | One invented value per feature shrinks the variance and inflates the test statistics. [10.1021/acs.jproteome.5b00981](https://doi.org/10.1021/acs.jproteome.5b00981) |  |
| imputation within groups (uses group labels) | unsafe | Imputing from a group's own values narrows its spread and lets invented values pass as measurements. [10.1021/acs.jproteome.5b00981](https://doi.org/10.1021/acs.jproteome.5b00981) |  |
| low-rank or likelihood-based matrix imputation (e.g. BPCA, SVD, EM) |  |  |  |
| multiple imputation (repeated draws, pooled) |  |  |  |
| diagnostics of the missingness mechanism (e.g. MNAR vs MAR, detection limit) |  |  |  |
| benchmarking of imputation methods on masked values |  |  |  |

## Technical-effect correction

| Feature | Class | Caution | Row in the PrePAIReD table |
| --- | --- | --- | --- |
| technical effects handled as a corrected matrix | disputed | A test on the corrected matrix overstates confidence when groups are unbalanced across batches. [10.1093/biostatistics/kxv027](https://doi.org/10.1093/biostatistics/kxv027) | Matrix-level technical-effect correction |
| technical effects handled as a model term |  |  |  |
| run-order drift correction |  |  |  |
| assessment of technical effects (e.g. PC regression, null-split check) |  |  |  |
| internal reference scaling across isobaric plexes (IRS) |  |  |  |

## Summarisation

| Feature | Class | Caution |
| --- | --- | --- |
| sum or top-N |  |  |
| median polish or Tukey's median polish |  |  |
| MaxLFQ |  |  |
| robust linear model per protein |  |  |
| peptide-level model without summarisation |  |  |
| iterative proportional redistribution of shared peptide intensities |  |  |
| arithmetic mean of all eligible peptide intensities |  |  |
| summarisation using group labels | disputed | Protein values built per condition carry the group difference into the test. |
| median of peptide or precursor intensities |  |  |
| directLFQ |  |  |
| iBAQ |  |  |
| protein quantities taken from the quantification software (no roll-up) |  |  |
| summarisation to PTM sites |  |  |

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
| permutation tests (label permutation) |  |
| empirical-null or permutation-based FDR |  |
| rank-based or robust tests (e.g. Wilcoxon, robust regression) |  |
| time-course models (e.g. splines, group × time) |  |

## Transparency

| Feature | Row in the PrePAIReD table |
| --- | --- |
| per-value filtering and imputation provenance | Per-value filtering and imputation provenance |
| automated per-step visual QC | Automated per-step visual QC |
| analysis report (HTML or PDF) |  |
| retention of intermediate dataset versions |  |
| machine-readable processing record (steps, parameters, versions) |  |
| stored per-sample normalisation factors |  |

## Workflow

| Feature | Row in the PrePAIReD table |
| --- | --- |
| full run without interaction, from a configuration file | Containerised, non-interactive workflow execution |
| container image (Docker, Apptainer) |  |
| pre-execution parameter validation | Pre-execution parameter validation |
| re-entry or restart from any step | Arbitrary module order / restart from any step |
| workflow manager integration (Nextflow, Snakemake) |  |
| end-to-end example notebooks or vignettes |  |
| replay of a recorded analysis |  |
| recorded software environment (e.g. renv lockfile) |  |

## UI

| Feature | Row in the PrePAIReD table |
| --- | --- |
| graphical configuration | Graphical configuration |
| web application |  |
| interactive result exploration |  |
