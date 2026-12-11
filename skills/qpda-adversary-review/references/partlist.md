# Part list

<!-- Rendered from config/parts.tsv, config/part_standards.tsv, config/standards.tsv, config/families.tsv, config/features.tsv and config/feature_terms.tsv by `qpda sync`. -->

## IO

- id: `io`
- covers: Reading quantification tables (precursor, peptide, protein) from quantification software and writing results.

### Standards

- `G2.0` Input lengths: rOpenSci, [standards/general.md#L180](standards/general.md#L180).
- `G2.1` Input types: rOpenSci, [standards/general.md#L185](standards/general.md#L185).
- `G2.9` Diagnostics for type conversions: rOpenSci, [standards/general.md#L284](standards/general.md#L284).
- `EA2.1` Unique index values: rOpenSci, [standards/eda.md#L120](standards/eda.md#L120).
- `EA4.0` Consistent return types: rOpenSci, [standards/eda.md#L217](standards/eda.md#L217).
- `EA6.0` Tests of return values: rOpenSci, [standards/eda.md#L293](standards/eda.md#L293).
- `G4.0` Output file suffixes: rOpenSci, [standards/general.md#L441](standards/general.md#L441).
- `IO-PRV-SOURCE` Recorded input provenance: QPDA, Provenance. Met when: The source software, its version and the input files are recorded with the imported data. Why: The same column name means different things in different software versions, for instance raw or already normalised intensities. Only the source and its version tell the reader which. Typical N: The imported table keeps the numbers but drops the software name, version and file names.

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

### Standards

- `G1.0` Primary reference: rOpenSci, [standards/general.md#L60](standards/general.md#L60).
- `G1.3` Statistical terminology: rOpenSci, [standards/general.md#L110](standards/general.md#L110).
- `FLT-UNB-LABELS` Filtering without group labels, or with their effect accounted for: QPDA, Unbiasedness. Met when: Filters do not use group labels, or where they do (e.g. detection in at least one group), the tool documents the consequence for the test and accounts for it (e.g. independent filtering). Why: A filter such as "detected in at least one group" keeps features whose groups already differ, so the test runs on a selected sample. A filter only leaves the error rate intact when its statistic is independent of the test statistic under the null hypothesis. Typical N: A per-group detection filter, with no word on what it does to the test. References: Bourgon, Gentleman and Huber (2010), independent filtering. doi:10.1073/pnas.0914005107.
- `FLT-PRV-RECORD` Record of filtered data: QPDA, Provenance. Met when: Every removed value, feature or sample is recorded with the rule that removed it and can be recovered. Why: Rows removed without a record change the number of tests and can hide the protein a reader is looking for. A record lets them see what went and bring it back. Typical N: Rows dropped in place, with the rule visible only in the code.
- `G5.4` Correctness tests: rOpenSci, [standards/general.md#L484](standards/general.md#L484).
- `G5.8a` Zero-length data: rOpenSci, [standards/general.md#L529](standards/general.md#L529).
- `G5.8c` All-missing or constant fields: rOpenSci, [standards/general.md#L532](standards/general.md#L532).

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

### Standards

- `G1.0` Primary reference: rOpenSci, [standards/general.md#L60](standards/general.md#L60).
- `G1.3` Statistical terminology: rOpenSci, [standards/general.md#L110](standards/general.md#L110).
- `NRM-PRV-RAW` Retention of unnormalised values: QPDA, Provenance. Met when: Unnormalised values are kept alongside normalised ones. Why: Checking a normalisation, or trying another one, needs the values before it. Typical N: The input matrix overwritten by the normalised one.
- `G5.4` Correctness tests: rOpenSci, [standards/general.md#L484](standards/general.md#L484).
- `G5.5` Fixed random seeds in tests: rOpenSci, [standards/general.md#L502](standards/general.md#L502).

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

### Standards

- `G2.13` Checks for missing data: rOpenSci, [standards/general.md#L374](standards/general.md#L374).
- `G2.15` Missing values in calls to other routines: rOpenSci, [standards/general.md#L385](standards/general.md#L385).
- `G2.16` Handling undefined values: rOpenSci, [standards/general.md#L391](standards/general.md#L391).
- `G2.14` Options for handling missing data: rOpenSci, [standards/general.md#L377](standards/general.md#L377).
- `G2.14a` Error on missing data: rOpenSci, [standards/general.md#L380](standards/general.md#L380).
- `G2.14b` Ignore missing data with a warning: rOpenSci, [standards/general.md#L381](standards/general.md#L381).
- `G2.14c` Impute missing values: rOpenSci, [standards/general.md#L383](standards/general.md#L383).
- `MIS-UNB-LABELS` Imputation without group labels, or with their effect accounted for: QPDA, Unbiasedness. Met when: Imputation does not use group labels, or where it does (group-aware imputation), the tool accounts for it in the test (e.g. imputed values flagged, down-weighted or their uncertainty propagated). Why: Imputing from a group's own values narrows that group's spread and lets invented values pass as measurements, which inflates test statistics. Which imputation fits depends on why values are missing. Typical N: Group-wise imputation whose values enter the test as if observed, neither flagged, down-weighted nor carrying their uncertainty. References: Lazar et al. (2016), missing-value mechanisms and imputation in label-free proteomics. doi:10.1021/acs.jproteome.5b00981.
- `MIS-PRV-MARK` Identification of imputed values: QPDA, Provenance. Met when: Each value in the output is marked as observed or imputed. Why: In a matrix an imputed value looks like a measured one. Unmarked, it gets reported, plotted and tested as a measurement. Typical N: A completed matrix with no mask of which values were imputed.
- `G5.4` Correctness tests: rOpenSci, [standards/general.md#L484](standards/general.md#L484).
- `G5.8c` All-missing or constant fields: rOpenSci, [standards/general.md#L532](standards/general.md#L532).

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

### Standards

- `G1.0` Primary reference: rOpenSci, [standards/general.md#L60](standards/general.md#L60).
- `G1.3` Statistical terminology: rOpenSci, [standards/general.md#L110](standards/general.md#L110).
- `TEC-UNB-BIOLOGY` Preservation of biological differences: QPDA, Unbiasedness. Met when: Correction protects biological differences, and where a corrected matrix feeds a test, the degrees of freedom used by the correction are accounted for (or batch is a model term instead). Why: Batch correction that keeps the group differences estimates them first. When groups are unevenly spread over batches, the corrected matrix then overstates the confidence of any later test, because the degrees of freedom spent on the correction are forgotten. Modelling batch as a term in the test avoids this. Typical N: A corrected matrix passed to a t-test or linear model with no adjustment of the degrees of freedom. References: Nygaard, Rødland and Hovig (2016). doi:10.1093/biostatistics/kxv027.
- `TEC-PRV-RAW` Retention of uncorrected values: QPDA, Provenance. Met when: Uncorrected values are kept alongside corrected ones. Why: As for normalisation, judging or redoing a correction needs the values before it. Typical N: The corrected matrix replaces the input.
- `G5.4` Correctness tests: rOpenSci, [standards/general.md#L484](standards/general.md#L484).
- `G5.6` Parameter recovery tests: rOpenSci, [standards/general.md#L503](standards/general.md#L503).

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

### Standards

- `G1.0` Primary reference: rOpenSci, [standards/general.md#L60](standards/general.md#L60).
- `G1.3` Statistical terminology: rOpenSci, [standards/general.md#L110](standards/general.md#L110).
- `SUM-PRV-LINK` Traceability of protein summaries: QPDA, Provenance. Met when: Each protein value keeps the link to the precursors or peptides that produced it. Why: A protein value from one peptide is not the same evidence as one from twenty, and shared peptides tie proteins together. Without the link a reader cannot tell. Typical N: A protein table with no peptide identifiers or counts behind each value.
- `G5.4` Correctness tests: rOpenSci, [standards/general.md#L484](standards/general.md#L484).
- `G5.8a` Zero-length data: rOpenSci, [standards/general.md#L529](standards/general.md#L529).
- `G5.8c` All-missing or constant fields: rOpenSci, [standards/general.md#L532](standards/general.md#L532).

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

### Standards

- `RE1.0` Formula interface: rOpenSci, [standards/regression.md#L77](standards/regression.md#L77).
- `RE1.4` Input assumptions and their violations: rOpenSci, [standards/regression.md#L109](standards/regression.md#L109).
- `RE4.4` Model specification: rOpenSci, [standards/regression.md#L192](standards/regression.md#L192).
- `RE4.2` Model coefficients: rOpenSci, [standards/regression.md#L189](standards/regression.md#L189).
- `RE4.3` Coefficient confidence intervals: rOpenSci, [standards/regression.md#L190](standards/regression.md#L190).
- `RE4.5` Number of observations: rOpenSci, [standards/regression.md#L194](standards/regression.md#L194).
- `DEA-UNB-MULTIPLE` Controlled multiple testing and documented influence of imputation: QPDA, Unbiasedness. Met when: Multiple testing is controlled and documented, and the influence of imputed values on test statistics is documented. Why: An experiment tests thousands of proteins, so unadjusted p-values produce false discoveries by the hundred. Imputed values add precision that was never measured. Typical N: P-values without false discovery rate control, or imputed values counted as observations with no note on their effect. References: Benjamini and Hochberg (1995), the false discovery rate. doi:10.1111/j.2517-6161.1995.tb02031.x.
- `DEA-PRV-INPUT` Traceability of model results: QPDA, Provenance. Met when: Each result links to the model, the contrast and the input values that produced it. Why: A fold change can only be checked or repeated with the model, the contrast and the values that went in. Typical N: A results table without the contrast definition or the model formula.
- `RE7.0` Exact relationships among predictors: rOpenSci, [standards/regression.md#L299](standards/regression.md#L299).
- `RE7.1` Exact predictor–response relationships: rOpenSci, [standards/regression.md#L303](standards/regression.md#L303).
- `G5.6` Parameter recovery tests: rOpenSci, [standards/general.md#L503](standards/general.md#L503).
- `DEA-UNC-REPORT` Calibrated and reported uncertainty: QPDA, Uncertainty reporting, candidate. Met when: Reported uncertainty (standard errors, degrees of freedom, confidence intervals) is calibrated and documented, not only p-values. Why: A p-value says nothing about the size of an effect or how precisely it is known. Standard errors, degrees of freedom and confidence intervals do, provided they are calibrated. Typical N: Results reduced to p-values or q-values and fold changes. References: Wasserstein and Lazar (2016), the ASA statement on p-values. doi:10.1080/00031305.2016.1154108.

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

### Standards

- `TRN-PRV-VALUE` Recorded history of each value: QPDA, Provenance. Met when: The output records each value's history (observed, filtered, imputed). Why: Downstream users weigh or exclude values by what happened to them: observed, filtered or imputed. That needs the history per value, not per table. Typical N: Only the final matrix is returned.
- `TRN-PRV-STEP` Record of processing steps: QPDA, Provenance. Met when: Each processing step and its parameters are recorded with the output. Why: A result is reviewable when the steps and parameters that produced it travel with it. Typical N: Parameters printed to the console or a log that is not part of the output.
- `G1.5` Code for published performance claims: rOpenSci, [standards/general.md#L147](standards/general.md#L147).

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

### Standards

- `WRK-REP-RECORD` Record of versions, parameters and seeds: QPDA, Reproducibility, candidate. Met when: Tool version, parameters and random seeds are recorded with the results. Why: The same input gives different output under another version, parameter or random seed. Typical N: Results with no tool version or seed attached.
- `G5.5` Fixed random seeds in tests: rOpenSci, [standards/general.md#L502](standards/general.md#L502).
- `G5.10` Running extended tests: rOpenSci, [standards/general.md#L553](standards/general.md#L553).
- `G5.12` Requirements for extended tests: rOpenSci, [standards/general.md#L568](standards/general.md#L568).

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

### Standards

- `UI-REP-EXPORT` Reuse of interface settings: QPDA, Reproducibility, candidate. Met when: Settings chosen in the interface are recorded with the results and can be rerun without the interface. Why: Choices made by clicking are lost unless the interface writes them out in a form that reruns without it. Typical N: An interactive app whose settings exist only in the session.

### Feature rows

- graphical configuration
    - Scope. Lets users configure analysis settings through a graphical interface.
- web application
    - Scope. Provides a browser-based interface to the analysis tool.
- interactive result exploration
    - Scope. Lets users interactively inspect analysis results.
