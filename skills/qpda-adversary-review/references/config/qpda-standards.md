# QPDA standards

QPDA's own standards, in the structure of the rOpenSci statistical software standards. They are not part of rOpenSci's book. A review judges each standard of its part on its own: Y, N or NA. config/standards.tsv lists every standard with its line here or in the pinned rOpenSci copy in standards/.

## Unbiasedness (UNB)

A step that uses the group labels before the test changes what the test sees. Its p-values and false discovery rates hold only if the tool removes that effect or accounts for it in the test.

- [**FLT-UNB-LABELS**]{#FLT-UNB-LABELS} *Filters do not use group labels, or where they do (e.g. detection in at least one group), the tool documents the consequence for the test and accounts for it (e.g. independent filtering).*
  - Why: A filter such as "detected in at least one group" keeps features whose groups already differ, so the test runs on a selected sample. A filter only leaves the error rate intact when its statistic is independent of the test statistic under the null hypothesis.
  - Typical N: A per-group detection filter, with no word on what it does to the test.
  - References: Bourgon, Gentleman and Huber (2010), independent filtering. doi:10.1073/pnas.0914005107
- [**MIS-UNB-LABELS**]{#MIS-UNB-LABELS} *Imputation does not use group labels, or where it does (group-aware imputation), the tool accounts for it in the test (e.g. imputed values flagged, down-weighted or their uncertainty propagated).*
  - Why: Imputing from a group's own values narrows that group's spread and lets invented values pass as measurements, which inflates test statistics. Which imputation fits depends on why values are missing.
  - Typical N: Group-wise imputation whose values enter the test as if observed, neither flagged, down-weighted nor carrying their uncertainty.
  - References: Lazar et al. (2016), missing-value mechanisms and imputation in label-free proteomics. doi:10.1021/acs.jproteome.5b00981
- [**TEC-UNB-BIOLOGY**]{#TEC-UNB-BIOLOGY} *Correction protects biological differences, and where a corrected matrix feeds a test, the degrees of freedom used by the correction are accounted for (or batch is a model term instead).*
  - Why: Batch correction that keeps the group differences estimates them first. When groups are unevenly spread over batches, the corrected matrix then overstates the confidence of any later test, because the degrees of freedom spent on the correction are forgotten. Modelling batch as a term in the test avoids this.
  - Typical N: A corrected matrix passed to a t-test or linear model with no adjustment of the degrees of freedom.
  - References: Nygaard, Rødland and Hovig (2016). doi:10.1093/biostatistics/kxv027
- [**DEA-UNB-MULTIPLE**]{#DEA-UNB-MULTIPLE} *Multiple testing is controlled and documented, and the influence of imputed values on test statistics is documented.*
  - Why: An experiment tests thousands of proteins, so unadjusted p-values produce false discoveries by the hundred. Imputed values add precision that was never measured.
  - Typical N: P-values without false discovery rate control, or imputed values counted as observations with no note on their effect.
  - References: Benjamini and Hochberg (1995), the false discovery rate. doi:10.1111/j.2517-6161.1995.tb02031.x

## Provenance (PRV)

A number in a result table is only as useful as one can trace it: where it came from, what removed or replaced it, and which step produced it. Reusable data carries that record with it (FAIR principle R1.2).

References: Wilkinson et al. (2016), FAIR principles doi:10.1038/sdata.2016.18; W3C PROV, a model for provenance records https://www.w3.org/TR/prov-overview/

- [**IO-PRV-SOURCE**]{#IO-PRV-SOURCE} *The source software, its version and the input files are recorded with the imported data.*
  - Why: The same column name means different things in different software versions, for instance raw or already normalised intensities. Only the source and its version tell the reader which.
  - Typical N: The imported table keeps the numbers but drops the software name, version and file names.
- [**FLT-PRV-RECORD**]{#FLT-PRV-RECORD} *Every removed value, feature or sample is recorded with the rule that removed it and can be recovered.*
  - Why: Rows removed without a record change the number of tests and can hide the protein a reader is looking for. A record lets them see what went and bring it back.
  - Typical N: Rows dropped in place, with the rule visible only in the code.
- [**NRM-PRV-RAW**]{#NRM-PRV-RAW} *Unnormalised values are kept alongside normalised ones.*
  - Why: Checking a normalisation, or trying another one, needs the values before it.
  - Typical N: The input matrix overwritten by the normalised one.
- [**MIS-PRV-MARK**]{#MIS-PRV-MARK} *Each value in the output is marked as observed or imputed.*
  - Why: In a matrix an imputed value looks like a measured one. Unmarked, it gets reported, plotted and tested as a measurement.
  - Typical N: A completed matrix with no mask of which values were imputed.
- [**TEC-PRV-RAW**]{#TEC-PRV-RAW} *Uncorrected values are kept alongside corrected ones.*
  - Why: As for normalisation, judging or redoing a correction needs the values before it.
  - Typical N: The corrected matrix replaces the input.
- [**SUM-PRV-LINK**]{#SUM-PRV-LINK} *Each protein value keeps the link to the precursors or peptides that produced it.*
  - Why: A protein value from one peptide is not the same evidence as one from twenty, and shared peptides tie proteins together. Without the link a reader cannot tell.
  - Typical N: A protein table with no peptide identifiers or counts behind each value.
- [**DEA-PRV-INPUT**]{#DEA-PRV-INPUT} *Each result links to the model, the contrast and the input values that produced it.*
  - Why: A fold change can only be checked or repeated with the model, the contrast and the values that went in.
  - Typical N: A results table without the contrast definition or the model formula.
- [**TRN-PRV-VALUE**]{#TRN-PRV-VALUE} *The output records each value's history (observed, filtered, imputed).*
  - Why: Downstream users weigh or exclude values by what happened to them: observed, filtered or imputed. That needs the history per value, not per table.
  - Typical N: Only the final matrix is returned.
- [**TRN-PRV-STEP**]{#TRN-PRV-STEP} *Each processing step and its parameters are recorded with the output.*
  - Why: A result is reviewable when the steps and parameters that produced it travel with it.
  - Typical N: Parameters printed to the console or a log that is not part of the output.

## Reproducibility (REP, candidate)

A run should be repeatable from what the tool records, without the analyst's memory.

References: Sandve et al. (2013), ten simple rules for reproducible computational research. doi:10.1371/journal.pcbi.1003285

- [**WRK-REP-RECORD**]{#WRK-REP-RECORD} *Tool version, parameters and random seeds are recorded with the results.*
  - Why: The same input gives different output under another version, parameter or random seed.
  - Typical N: Results with no tool version or seed attached.
- [**UI-REP-EXPORT**]{#UI-REP-EXPORT} *Settings chosen in the interface are recorded with the results and can be rerun without the interface.*
  - Why: Choices made by clicking are lost unless the interface writes them out in a form that reruns without it.
  - Typical N: An interactive app whose settings exist only in the session.

## Uncertainty reporting (UNC, candidate)

Whether estimates come with their uncertainty, not only p-values.

- [**DEA-UNC-REPORT**]{#DEA-UNC-REPORT} *Reported uncertainty (standard errors, degrees of freedom, confidence intervals) is calibrated and documented, not only p-values.*
  - Why: A p-value says nothing about the size of an effect or how precisely it is known. Standard errors, degrees of freedom and confidence intervals do, provided they are calibrated.
  - Typical N: Results reduced to p-values or q-values and fold changes.
  - References: Wasserstein and Lazar (2016), the ASA statement on p-values. doi:10.1080/00031305.2016.1154108
