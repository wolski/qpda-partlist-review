# Part list

<!-- Rendered from config/parts.tsv, config/criteria.tsv, config/criterion_standards.tsv, config/features.tsv and config/feature_terms.tsv by `qpda sync`. -->

## IO

- id: `io`
- covers: Reading quantification tables (precursor, peptide, protein) from quantification software and writing results.

### Criteria

- **Input validation** (`IO-STD-INPUT`) (STD, agreed): Inputs are checked for length and type, with diagnostic messages, and feature or sample identifiers are checked for uniqueness. Standards: [G2.0](standards/general.md#L180), [G2.1](standards/general.md#L185), [G2.9](standards/general.md#L284), [EA2.1](standards/eda.md#L120).
- **Documented and tested output types and structure** (`IO-STD-OUTPUT`) (STD, agreed): The types and structure of returned or written results are documented and tested. Standards: [EA4.0](standards/eda.md#L217), [EA6.0](standards/eda.md#L293), [G4.0](standards/general.md#L441).
- **Recorded input provenance** (`IO-PRV-SOURCE`) (PRV, agreed): The source software, its version and the input files are recorded with the imported data. Standards: none.

### Feature rows

- reads DIA-NN output
    - Scope. Imports quantification tables produced by DIA-NN.
- reads MaxQuant output
    - Scope. Imports quantification tables produced by MaxQuant.
- reads FragPipe output
    - Scope. Imports quantification tables produced by FragPipe.
- reads Spectronaut output
    - Scope. Imports quantification tables produced by Spectronaut.
- reads AlphaDIA output
    - Scope. Imports quantification tables produced by AlphaDIA.
- reads AlphaPept output
    - Scope. Imports quantification tables produced by AlphaPept.
- reads Sage output
    - Scope. Imports label-free or isobaric quantification tables produced by Sage.
- reads Proline output
    - Scope. Imports proteomics quantification tables produced by Proline.
- reads a generic long or wide table
    - Scope. Imports a user-supplied long or wide quantification table through a documented entry point.
- writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)
    - Scope. Writes measurements and their sample and feature metadata to a container usable for downstream analysis.
- reads MSstats-format tables or objects
    - Scope. Reads quantification tables in MSstats input format, or summarised MSstats or MSstatsTMT objects.
- reads mzTab
    - Scope. Reads quantification results from mzTab files.
- reads Proteome Discoverer output
    - Scope. Reads Proteome Discoverer result tables.
- reads PEAKS output
    - Scope. Reads PEAKS result tables.
- writes result tables (CSV/TSV or Excel)
    - Scope. Writes results as delimited text files or spreadsheets.
- reads back a saved analysis container (e.g. MSnSet, MuData)
    - Scope. Reloads a dataset the tool saved earlier, with its measurements and annotations.

## Filtering

- id: `filtering`
- covers: Removing precursors, peptides, proteins or samples by score, detection count or other rules before analysis.

### Criteria

- **Filter documentation** (`FLT-STD-DOC`) (STD, agreed): The tool documents each filter’s rule and cites the primary reference when the filter implements a published method. Standards: [G1.0](standards/general.md#L60), [G1.3](standards/general.md#L110).
- **Filtering without group labels, or with their effect accounted for** (`FLT-UNB-LABELS`) (UNB, agreed): Filters do not use group labels, or where they do (e.g. detection in at least one group), the tool documents the consequence for the test and accounts for it (e.g. independent filtering). Standards: none.
- **Record of filtered data** (`FLT-PRV-RECORD`) (PRV, agreed): Every removed value, feature or sample is recorded with the rule that removed it and can be recovered. Standards: none.
- **Filter tests** (`FLT-STD-TEST`) (STD, agreed): Filters are tested against known results and edge cases (empty input, all-missing rows). Standards: [G5.4](standards/general.md#L484), [G5.8a](standards/general.md#L529), [G5.8c](standards/general.md#L532).

### Feature rows

- filter by q-value or score
    - Scope. Removes identifications or values that fail a q-value or score threshold.
- filter by number of peptides per protein
    - Scope. Drops proteins with fewer than a specified number of supporting peptides.
- filter by detection count across all samples
    - Scope. Keeps features that meet a detection count across all samples.
- filter by detection count per group
    - Scope. Keeps features according to a detection count calculated within experimental groups.
- filter by counts or proportions of selected quantification-status tags
    - Scope. Filters features by the number or fraction of entries carrying selected quantification statuses.
- filter samples by number or fraction of detected features
    - Scope. Removes samples with too few observed features or too low a fraction of observed features.
- removal of contaminants and decoys
    - Scope. Removes contaminant and decoy entries, e.g. by identifier pattern or flag.
- filter samples or features by metadata or an identifier list
    - Scope. Keeps or removes samples or features by annotation values or a supplied list of identifiers.
- exclusion of shared or non-proteotypic peptides
    - Scope. Excludes peptides or precursors that map to more than one protein or protein group.
- precursor isolation-purity filter (isobaric labelling)
    - Scope. Removes isobaric-labelling spectra whose precursor isolation purity is below a threshold.
- automatic sample-outlier detection and removal
    - Scope. Flags samples as outliers from quality metrics and removes them from the analysis.
- minimum-intensity threshold (values below set to missing)
    - Scope. Sets intensities below a threshold to missing.

## Normalisation

- id: `normalisation`
- covers: Making intensities comparable across samples.

### Criteria

- **Normalisation method documentation** (`NRM-STD-DOC`) (STD, agreed): Each method is documented with a primary reference and its assumptions. Standards: [G1.0](standards/general.md#L60), [G1.3](standards/general.md#L110).
- **Retention of unnormalised values** (`NRM-PRV-RAW`) (PRV, agreed): Unnormalised values are kept alongside normalised ones. Standards: none.
- **Normalisation tests** (`NRM-STD-TEST`) (STD, agreed): Methods are tested for correctness against known results, with a fixed seed where random. Standards: [G5.4](standards/general.md#L484), [G5.5](standards/general.md#L502).

### Feature rows

- choice among several normalisation methods
    - Scope. Lets users select among multiple intensity normalisation methods.
- median or mean centring
    - Scope. Aligns sample intensities by centring on a sample median or mean.
    - PSI draft terms. MedianNormalization (narrower, psi-quant-overlap/RBx3Oppmxn3O07v27WaAHaS)
- quantile normalisation
    - Scope. Aligns empirical intensity distributions across samples by quantile.
    - PSI draft terms. QuantileNormalization (exact, psi-quant-overlap/R7zVPf1XaKHnmRHIF9FnYL2)
- variance-stabilising normalisation
    - Scope. Applies a normalisation transformation intended to reduce the dependence of variance on mean intensity.
- robust scaling (e.g. z-score with robust estimators)
    - Scope. Scales intensities using robust estimates of location or spread.
- cyclic LOESS normalisation
    - Scope. Uses cyclic local regression to reduce intensity-dependent differences between samples.
- column-sum (total-abundance) scaling
    - Scope. Scales sample abundances using the sum of their measured intensities.
- normalisation within groups (uses group labels)
    - Scope. Normalises samples within each experimental group, using the group labels.
- normalisation to reference or spike-in features (internal standards, external calibrants)
    - Scope. Scales samples using features of known or assumed constant abundance, such as internal standards or spike-in calibrants.
- adjustment of PTM-site intensities by their parent protein
    - Scope. Corrects modified-site intensities for changes in the abundance of their parent protein.

## Missing values

- id: `missing_values`
- covers: Handling values that are not observed, by imputing a matrix or within the statistical model.

### Criteria

- **Detection of missing and undefined values** (`MIS-STD-CHECKS`) (STD, agreed): Functions check for missing and undefined values and never assume their absence. Standards: [G2.13](standards/general.md#L374), [G2.15](standards/general.md#L385), [G2.16](standards/general.md#L391).
- **Options for handling missing values** (`MIS-STD-OPTIONS`) (STD, agreed): Users can choose how missing values are handled (error, ignore with a warning, or impute). Standards: [G2.14](standards/general.md#L377), [G2.14a](standards/general.md#L380), [G2.14b](standards/general.md#L381), [G2.14c](standards/general.md#L383).
- **Imputation without group labels, or with their effect accounted for** (`MIS-UNB-LABELS`) (UNB, agreed): Imputation does not use group labels, or where it does (group-aware imputation), the tool accounts for it in the test (e.g. imputed values flagged, down-weighted or their uncertainty propagated). Standards: none.
- **Identification of imputed values** (`MIS-PRV-MARK`) (PRV, agreed): Each value in the output is marked as observed or imputed. Standards: none.
- **Imputation tests** (`MIS-STD-TEST`) (STD, agreed): Imputation is tested against known values and edge cases (all-missing rows or groups). Standards: [G5.4](standards/general.md#L484), [G5.8c](standards/general.md#L532).

### Feature rows

- matrix imputation
    - Scope. Fills missing entries in a quantification matrix.
- left-censored imputation (e.g. down-shifted normal, minimum)
    - Scope. Replaces missing values using a method for low-abundance or below-detection measurements.
    - PSI draft terms. LeftCensoredImputationMethod (exact, psi-quant-overlap/ROk3ThkTn2sxTudwOifmuw)
- kNN or random-forest imputation
    - Scope. Estimates missing intensities using nearest neighbours or random forests.
    - PSI draft terms. KNNImputation (narrower, psi-quant-overlap/RDK3cUCH5ILtKVnYj5R7H9e)
- missingness-mechanism-specific imputation, chosen per value or per protein
    - Scope. Chooses an imputation method per value or protein using its inferred missingness mechanism.
- hierarchical or within-batch imputation
    - Scope. Uses a batch hierarchy or restricts imputation to observations within the same batch.
- model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout)
    - Scope. Accounts for unobserved values within the statistical model without first filling the quantification matrix.
- constant (fixed-value) imputation
    - Scope. Fills missing intensities with a fixed value chosen by the user.
- denoising autoencoder imputation
    - Scope. Predicts missing intensities with an autoencoder trained to reconstruct inputs after corruption.
- variational autoencoder imputation
    - Scope. Predicts missing intensities by decoding a learned probabilistic representation of the data.
- collaborative filtering with sample and feature embeddings
    - Scope. Predicts missing intensities using embeddings of samples and measured features.
- feature mean or median imputation
    - Scope. Replaces a feature's missing values with the mean or median of its observed values.
- imputation within groups (uses group labels)
    - Scope. Imputes each group's missing values from that group's observed values.
- low-rank or likelihood-based matrix imputation (e.g. BPCA, SVD, EM)
    - Scope. Imputes from a low-rank or multivariate model of the whole matrix, e.g. Bayesian PCA, iterative SVD or maximum likelihood.
- multiple imputation (repeated draws, pooled)
    - Scope. Imputes several completed matrices and pools the results, so the uncertainty of the imputation enters the estimates.
- diagnostics of the missingness mechanism (e.g. MNAR vs MAR, detection limit)
    - Scope. Characterises why values are missing, e.g. by relating missingness to intensity or estimating a detection limit.
- benchmarking of imputation methods on masked values
    - Scope. Compares imputation methods by masking observed values and measuring the error of their imputation.

## Technical-effect correction

- id: `technical_effects`
- covers: Batch, run-order drift and other technical effects, as a corrected matrix or as a model term.

### Criteria

- **Correction method documentation** (`TEC-STD-DOC`) (STD, agreed): Each method is documented with a primary reference and its assumptions. Standards: [G1.0](standards/general.md#L60), [G1.3](standards/general.md#L110).
- **Preservation of biological differences** (`TEC-UNB-BIOLOGY`) (UNB, agreed): Correction protects biological differences, and where a corrected matrix feeds a test, the degrees of freedom used by the correction are accounted for (or batch is a model term instead). Standards: none.
- **Retention of uncorrected values** (`TEC-PRV-RAW`) (PRV, agreed): Uncorrected values are kept alongside corrected ones. Standards: none.
- **Technical-effect correction tests** (`TEC-STD-TEST`) (STD, agreed): Correction is tested against data with a known technical effect. Standards: [G5.4](standards/general.md#L484), [G5.6](standards/general.md#L503).

### Feature rows

- technical effects handled as a corrected matrix
    - Scope. Produces an intensity matrix with estimated technical effects removed.
    - PSI draft terms. ComBatBatchCorrection (narrower, psi-quant-overlap/RC86bS8L2IAj4U98PQobInq), RemoveBatchEffectBatchCorrection (narrower, psi-quant-overlap/RCYZfRsglQdx7L3yOalwUQO)
- technical effects handled as a model term
    - Scope. Accounts for a technical factor as a covariate or blocking term in the model used for inference.
- run-order drift correction
    - Scope. Uses acquisition order or time to estimate and correct systematic signal drift.
- assessment of technical effects (e.g. PC regression, null-split check)
    - Scope. Measures how much technical factors explain the data, before or after a correction.
- internal reference scaling across isobaric plexes (IRS)
    - Scope. Aligns isobaric-labelling plexes through a reference channel shared by all plexes.

## Summarisation

- id: `summarisation`
- covers: Rolling precursor or peptide values up to proteins.

### Criteria

- **Summarisation method documentation** (`SUM-STD-DOC`) (STD, agreed): Each method is documented with a primary reference and its assumptions. Standards: [G1.0](standards/general.md#L60), [G1.3](standards/general.md#L110).
- **Traceability of protein summaries** (`SUM-PRV-LINK`) (PRV, agreed): Each protein value keeps the link to the precursors or peptides that produced it. Standards: none.
- **Summarisation tests** (`SUM-STD-TEST`) (STD, agreed): Methods are tested against known results and edge cases (single peptide, all missing). Standards: [G5.4](standards/general.md#L484), [G5.8a](standards/general.md#L529), [G5.8c](standards/general.md#L532).

### Feature rows

- sum or top-N
    - Scope. Summarises input intensities by summing them or aggregating the N highest-intensity inputs.
    - PSI draft terms. TopNAggregation (narrower, psi-quant-overlap/R7hfEqMI8bmmgJbQqdTrBx2)
- median polish or Tukey's median polish
    - Scope. Uses Tukey’s median polish to summarise peptide-level measurements into protein abundances.
    - PSI draft terms. MedianPolishAggregation (exact, psi-quant-overlap/R52OG1mpHsIeH7tjw2Fbl5)
- MaxLFQ
    - Scope. Summarises peptide intensities into protein abundances using MaxLFQ.
    - PSI draft terms. MaxLFQ (exact, psi-quant-overlap/R8Y2pCA0SWM8tL7WuES2vzl)
- robust linear model per protein
    - Scope. Fits a robust linear model per protein to summarise its peptide measurements.
- peptide-level model without summarisation
    - Scope. Fits a model to peptide-level measurements directly, without first rolling them up to protein intensities.
- iterative proportional redistribution of shared peptide intensities
    - Scope. Iteratively apportions a shared peptide's intensity between candidate proteins in proportion to their estimated abundances.
- arithmetic mean of all eligible peptide intensities
    - Scope. Averages eligible peptide intensities within each protein and sample.
- summarisation using group labels
    - Scope. Rolls peptide values up to proteins using the group labels, e.g. separately per condition.
- median of peptide or precursor intensities
    - Scope. Takes the median of a protein's peptide or precursor intensities per sample.
- directLFQ
    - Scope. Summarises peptide intensities into protein abundances using directLFQ.
- iBAQ
    - Scope. Divides the summed protein intensity by the number of theoretically observable peptides (intensity-based absolute quantification).
- protein quantities taken from the quantification software (no roll-up)
    - Scope. Uses the protein quantities reported by the quantification software instead of summarising peptides itself.
- summarisation to PTM sites
    - Scope. Summarises peptide or precursor intensities to modification sites.

## Differential expression

- id: `differential_expression`
- covers: Testing differences between conditions and reporting effect sizes and their uncertainty.

### Criteria

- **Documented model specification and assumptions** (`DEA-STD-SPEC`) (STD, agreed): The model specification and its assumptions are documented and returned with the results. Standards: [RE1.0](standards/regression.md#L77), [RE1.4](standards/regression.md#L109), [RE4.4](standards/regression.md#L192).
- **Results with effect estimates, precision and sample counts** (`DEA-STD-OUTPUT`) (STD, agreed): Results include coefficients, their standard errors or confidence intervals, and the number of observations per feature. Standards: [RE4.2](standards/regression.md#L189), [RE4.3](standards/regression.md#L190), [RE4.5](standards/regression.md#L194).
- **Controlled multiple testing and documented influence of imputation** (`DEA-UNB-MULTIPLE`) (UNB, agreed): Multiple testing is controlled and documented, and the influence of imputed values on test statistics is documented. Standards: none.
- **Traceability of model results** (`DEA-PRV-INPUT`) (PRV, agreed): Each result links to the model, the contrast and the input values that produced it. Standards: none.
- **Model and parameter recovery tests** (`DEA-STD-TEST`) (STD, agreed): Models are tested with exact or simulated relationships and parameter recovery. Standards: [RE7.0](standards/regression.md#L299), [RE7.1](standards/regression.md#L303), [G5.6](standards/general.md#L503).
- **Calibrated and reported uncertainty** (`DEA-UNC-REPORT`) (UNC, candidate): Reported uncertainty (standard errors, degrees of freedom, confidence intervals) is calibrated and documented, not only p-values. Standards: none.

### Feature rows

- differential-expression testing
    - Scope. Tests abundance differences between experimental conditions or contrasts.
- moderated t-test (limma or equivalent)
    - Scope. Tests a contrast with a t-statistic whose residual variance estimate is moderated across features.
- linear or mixed-effects models
    - Scope. Fits a linear or mixed-effects model to estimate abundance changes.
- peptide-level models
    - Scope. Estimates differential abundance using a model of peptide-level measurements.
- Bayesian models
    - Scope. Uses a Bayesian statistical model for differential-abundance inference.
- Unmoderated two-sample t-tests (Student and Welch)
    - Scope. Offers Student or Welch two-sample t-tests using the observed variance estimates.
- Omnibus ANOVA-style test
    - Scope. Uses an omnibus F test to assess a difference across several conditions.
- p-value pushing to limit the influence of imputed values per comparison
    - Scope. Sets the p-value to 1 when too few values in the compared conditions were observed.
- permutation tests (label permutation)
    - Scope. Tests differences against a null distribution obtained by permuting the sample labels.
- empirical-null or permutation-based FDR
    - Scope. Estimates false discovery rates from an empirical null distribution, e.g. from permutations or the observed statistics.
- rank-based or robust tests (e.g. Wilcoxon, robust regression)
    - Scope. Uses rank-based tests or robust regression that down-weights outlying values.
- time-course models (e.g. splines, group × time)
    - Scope. Models changes over time, e.g. with splines or group-by-time interactions.

## Transparency

- id: `transparency`
- covers: What a user can see and trace about the processing of their data.

### Criteria

- **Recorded history of each value** (`TRN-PRV-VALUE`) (PRV, agreed): The output records each value's history (observed, filtered, imputed). Standards: none.
- **Record of processing steps** (`TRN-PRV-STEP`) (PRV, agreed): Each processing step and its parameters are recorded with the output. Standards: none.
- **Code to reproduce published results** (`TRN-STD-REPRO`) (STD, agreed): Code needed to reproduce the results claimed in the tool's publications is available. Standards: [G1.5](standards/general.md#L147).

### Feature rows

- per-value filtering and imputation provenance
    - Scope. Records which individual values were removed or imputed during processing.
- automated per-step visual QC
    - Scope. Automatically generates visual quality checks for individual processing steps.
- analysis report (HTML or PDF)
    - Scope. Produces a human-readable analysis report in HTML or PDF.
- retention of intermediate dataset versions
    - Scope. Saves intermediate datasets so users can inspect earlier processing steps.
- machine-readable processing record (steps, parameters, versions)
    - Scope. Records the steps, their parameters and the software versions in a machine-readable file kept with the results.
- stored per-sample normalisation factors
    - Scope. Keeps the factor or offset that normalisation applied to each sample.

## Workflow

- id: `workflow`
- covers: Running a full analysis from inputs to results.

### Criteria

- **Record of versions, parameters and seeds** (`WRK-REP-RECORD`) (REP, candidate): Tool version, parameters and random seeds are recorded with the results. Standards: none.
- **Reproducible workflow results** (`WRK-REP-RERUN`) (REP, candidate): Rerunning with the same inputs and parameters gives identical results, shown by a test or documented procedure. Standards: [G5.5](standards/general.md#L502).
- **End-to-end workflow tests** (`WRK-STD-EXTTEST`) (STD, agreed): End-to-end tests run the workflow on example data. Standards: [G5.10](standards/general.md#L553), [G5.12](standards/general.md#L568).

### Feature rows

- full run without interaction, from a configuration file
    - Scope. Runs the full analysis non-interactively from a configuration file.
- container image (Docker, Apptainer)
    - Scope. Provides a container image for running the analysis with Docker or Apptainer.
- pre-execution parameter validation
    - Scope. Checks analysis parameters before processing begins.
- re-entry or restart from any step
    - Scope. Restarts or re-enters the workflow from an intermediate step.
- workflow manager integration (Nextflow, Snakemake)
    - Scope. Provides integration with a workflow manager such as Nextflow or Snakemake.
- end-to-end example notebooks or vignettes
    - Scope. Provides worked analyses from input to results as notebooks or vignettes.
- replay of a recorded analysis
    - Scope. Reruns a recorded analysis from its stored record, e.g. after changing a setting.
- recorded software environment (e.g. renv lockfile)
    - Scope. Records the software environment used, e.g. as a lockfile or environment export.

## UI

- id: `ui`
- covers: Interactive use, graphical or web.

### Criteria

- **Reuse of interface settings** (`UI-REP-EXPORT`) (REP, candidate): Settings chosen in the interface are recorded with the results and can be rerun without the interface. Standards: none.

### Feature rows

- graphical configuration
    - Scope. Lets users configure analysis settings through a graphical interface.
- web application
    - Scope. Provides a browser-based interface to the analysis tool.
- interactive result exploration
    - Scope. Lets users interactively inspect analysis results.
