## QPDA Standards for Quantitative Proteomics Downstream Analysis {#standards-qp}

QPDA's own chapter, in the structure of the rOpenSci statistical software standards; it is not part of rOpenSci's book. Its sections are the steps of quantitative proteomics analysis after quantification, from reading the quantification tables to testing differences and the interface around them. A standard of a section judges how the tool does that step; a tool that does not do a step gets NA for its standards. Each standard comes with why it matters and what typically earns a Y or an N.

Two concerns run through the chapter. Unbiasedness: a step that uses the group labels before the test changes what the test sees, so its p-values and false discovery rates hold only if the tool removes that effect or accounts for it in the test. Provenance: a number in a result table is only as useful as one can trace it, where it came from, what removed or replaced it and which step produced it; reusable data carries that record with it (FAIR principle R1.2). The standards on reproducibility (QP9.0, QP10.0) and on uncertainty reporting (QP7.2) are candidates still under discussion.

References: Wilkinson et al. (2016), FAIR principles doi:10.1038/sdata.2016.18; W3C PROV, a model for provenance records https://www.w3.org/TR/prov-overview/; Sandve et al. (2013), ten simple rules for reproducible computational research doi:10.1371/journal.pcbi.1003285

### IO

Reading quantification tables (precursor, peptide, protein) from quantification software and writing results.

- [**QP1.0**]{#QP1_0} *The source software, its version and the input files are recorded with the imported data.*
  - Why: The same column name means different things in different software versions, for instance raw or already normalised intensities. Only the source and its version tell the reader which.
  - Typical Y: The imported data keeps the source software, its version and the input file names, for instance as metadata fields.
  - Typical N: The imported table keeps the numbers but drops the software name, version and file names.

### Filtering

Removing precursors, peptides, proteins or samples by score, detection count or other rules before analysis.

- [**QP2.0**]{#QP2_0} *Filters do not use group labels, or where they do (e.g. detection in at least one group), the tool documents the consequence for the test and accounts for it (e.g. independent filtering).*
  - Why: A filter such as "detected in at least one group" keeps features whose groups already differ, so the test runs on a selected sample. A filter only leaves the error rate intact when its statistic is independent of the test statistic under the null hypothesis.
  - Typical Y: Filters use criteria blind to the groups, such as the overall detection rate; or a group-wise filter is documented with its effect on the test and applied as independent filtering.
  - Typical N: A per-group detection filter, with no word on what it does to the test.
  - References: Bourgon, Gentleman and Huber (2010), independent filtering. doi:10.1073/pnas.0914005107
- [**QP2.1**]{#QP2_1} *Every removed value, feature or sample is recorded with the rule that removed it and can be recovered.*
  - Why: Rows removed without a record change the number of tests and can hide the protein a reader is looking for. A record lets them see what went and bring it back.
  - Typical Y: Removed rows are kept in a separate table or flagged in place, together with the rule that removed them, and can be restored.
  - Typical N: Rows dropped in place, with the rule visible only in the code.

### Normalisation

Making intensities comparable across samples.

- [**QP3.0**]{#QP3_0} *Unnormalised values are kept alongside normalised ones.*
  - Why: Checking a normalisation, or trying another one, needs the values before it.
  - Typical Y: The output holds the unnormalised intensities next to the normalised ones, for instance as separate columns or layers.
  - Typical N: The input matrix overwritten by the normalised one.

### Summarisation

Rolling precursor or peptide values up to proteins.

- [**QP4.0**]{#QP4_0} *Each protein value keeps the link to the precursors or peptides that produced it.*
  - Why: A protein value from one peptide is not the same evidence as one from twenty, and shared peptides tie proteins together. Without the link a reader cannot tell.
  - Typical Y: Each protein row lists the identifiers, or at least the number, of the precursors or peptides it was computed from.
  - Typical N: A protein table with no peptide identifiers or counts behind each value.

### Missing values

Handling values that are not observed, by imputing a matrix or within the statistical model.

- [**QP5.0**]{#QP5_0} *Imputation does not use group labels, or where it does (group-aware imputation), the tool accounts for it in the test (e.g. imputed values flagged, down-weighted or their uncertainty propagated).*
  - Why: Imputing from a group's own values narrows that group's spread and lets invented values pass as measurements, which inflates test statistics. Which imputation fits depends on why values are missing.
  - Typical Y: Imputation ignores the group labels; or group-wise imputation flags the imputed values, and the test down-weights them or carries their uncertainty.
  - Typical N: Group-wise imputation whose values enter the test as if observed, neither flagged, down-weighted nor carrying their uncertainty.
  - References: Lazar et al. (2016), missing-value mechanisms and imputation in label-free proteomics. doi:10.1021/acs.jproteome.5b00981
- [**QP5.1**]{#QP5_1} *Each value in the output is marked as observed or imputed.*
  - Why: In a matrix an imputed value looks like a measured one. Unmarked, it gets reported, plotted and tested as a measurement.
  - Typical Y: A mask or flag per value, returned with the output, says whether the value was observed or imputed.
  - Typical N: A completed matrix with no mask of which values were imputed.

### Technical effects

Batch, run-order drift and other technical effects, as a corrected matrix or as a model term.

- [**QP6.0**]{#QP6_0} *Correction protects biological differences, and where a corrected matrix feeds a test, the degrees of freedom used by the correction are accounted for (or batch is a model term instead).*
  - Why: Batch correction that keeps the group differences estimates them first. When groups are unevenly spread over batches, the corrected matrix then overstates the confidence of any later test, because the degrees of freedom spent on the correction are forgotten. Modelling batch as a term in the test avoids this.
  - Typical Y: Batch enters the test model as a term; or the test on a corrected matrix subtracts the degrees of freedom the correction used.
  - Typical N: A corrected matrix passed to a t-test or linear model with no adjustment of the degrees of freedom.
  - References: Nygaard, Rødland and Hovig (2016). doi:10.1093/biostatistics/kxv027
- [**QP6.1**]{#QP6_1} *Uncorrected values are kept alongside corrected ones.*
  - Why: As for normalisation, judging or redoing a correction needs the values before it.
  - Typical Y: The uncorrected values are returned next to the corrected ones.
  - Typical N: The corrected matrix replaces the input.

### Differential expression

Testing differences between conditions and reporting effect sizes and their uncertainty.

- [**QP7.0**]{#QP7_0} *Multiple testing is controlled and documented, and the influence of imputed values on test statistics is documented.*
  - Why: An experiment tests thousands of proteins, so unadjusted p-values produce false discoveries by the hundred. Imputed values add precision that was never measured.
  - Typical Y: Adjusted p-values, for instance Benjamini–Hochberg, are reported, and the documentation says how imputed values affect the test statistics.
  - Typical N: P-values without false discovery rate control, or imputed values counted as observations with no note on their effect.
  - References: Benjamini and Hochberg (1995), the false discovery rate. doi:10.1111/j.2517-6161.1995.tb02031.x
- [**QP7.1**]{#QP7_1} *Each result links to the model, the contrast and the input values that produced it.*
  - Why: A fold change can only be checked or repeated with the model, the contrast and the values that went in.
  - Typical Y: Each result row names its contrast, and the model and the input values are returned or recorded with the results.
  - Typical N: A results table without the contrast definition or the model formula.
- [**QP7.2**]{#QP7_2} *Reported uncertainty (standard errors, degrees of freedom, confidence intervals) is calibrated and documented, not only p-values.*
  - Why: A p-value says nothing about the size of an effect or how precisely it is known. Standard errors, degrees of freedom and confidence intervals do, provided they are calibrated.
  - Typical Y: Each estimate comes with its standard error, degrees of freedom or confidence interval, and the documentation says how they are computed.
  - Typical N: Results reduced to p-values or q-values and fold changes.
  - References: Wasserstein and Lazar (2016), the ASA statement on p-values. doi:10.1080/00031305.2016.1154108

### Transparency

What a user can see and trace about the processing of their data.

- [**QP8.0**]{#QP8_0} *The output records each value's history (observed, filtered, imputed).*
  - Why: Downstream users weigh or exclude values by what happened to them: observed, filtered or imputed. That needs the history per value, not per table.
  - Typical Y: Each value in the output carries a status, such as observed, filtered or imputed.
  - Typical N: Only the final matrix is returned.
- [**QP8.1**]{#QP8_1} *Each processing step and its parameters are recorded with the output.*
  - Why: A result is reviewable when the steps and parameters that produced it travel with it.
  - Typical Y: The output includes a record of each processing step and its parameters, saved with the results.
  - Typical N: Parameters printed to the console or a log that is not part of the output.

### Workflow

Running a full analysis from inputs to results.

- [**QP9.0**]{#QP9_0} *Tool version, parameters and random seeds are recorded with the results.*
  - Why: The same input gives different output under another version, parameter or random seed.
  - Typical Y: Results are saved together with the tool version, all parameters and the random seed.
  - Typical N: Results with no tool version or seed attached.

### UI

Interactive use, graphical or web.

- [**QP10.0**]{#QP10_0} *Settings chosen in the interface are recorded with the results and can be rerun without the interface.*
  - Why: Choices made by clicking are lost unless the interface writes them out in a form that reruns without it.
  - Typical Y: The interface writes its settings to a file, such as a parameter file or a script, that reruns the analysis without the interface.
  - Typical N: An interactive app whose settings exist only in the session.
