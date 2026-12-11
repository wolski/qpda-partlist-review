# QPDA standards

16 of the 35 criteria cite no rOpenSci standard. The others link to the pinned copy of the rOpenSci standards that reviewers read: [general](ropensci-general.md), [exploratory data analysis](ropensci-eda.md) and [regression](ropensci-regression.md). These 16 are QPDA's own, because the rOpenSci standards are written for statistical software in general and do not cover two risks specific to proteomics processing: steps that look at the group labels before the test, and outputs that lose what happened to each value. This page gives each of them the backing a standard would give: why it matters, what typically earns a ✗, and the literature behind it. What earns a ✓ is the criterion's statement in its [part file](https://github.com/wolski/qpda-partlist-review/tree/main/config/parts).

A ✓ always marks the desirable state. Reproducibility and uncertainty reporting are candidate families, still under discussion.

## Unbiasedness (UNB)

A step that uses the group labels before the test changes what the test sees. Its p-values and false discovery rates hold only if the tool removes that effect or accounts for it in the test.

Normalisation and summarisation that use the group labels are disputed [feature rows](https://github.com/wolski/qpda-partlist-review/blob/main/config/features.tsv), not criteria: the comparison shows which tools offer them without scoring them.

### FLT-UNB-LABELS

**Filtering without group labels, or with their effect accounted for** · [Met when](https://github.com/wolski/qpda-partlist-review/blob/main/config/parts/filtering.yaml)

- Why: a filter such as "detected in at least one group" keeps features whose groups already differ, so the test runs on a selected sample. A filter only leaves the error rate intact when its statistic is independent of the test statistic under the null hypothesis.
- Typical ✗: a per-group detection filter, with no word on what it does to the test.
- Reference: Bourgon, Gentleman and Huber (2010), independent filtering. [doi:10.1073/pnas.0914005107](https://doi.org/10.1073/pnas.0914005107)

### MIS-UNB-LABELS

**Imputation without group labels, or with their effect accounted for** · [Met when](https://github.com/wolski/qpda-partlist-review/blob/main/config/parts/missing_values.yaml)

- Why: imputing from a group's own values narrows that group's spread and lets invented values pass as measurements, which inflates test statistics. Which imputation fits depends on why values are missing.
- Typical ✗: group-wise imputation whose values enter the test as if observed, neither flagged, down-weighted nor carrying their uncertainty.
- Reference: Lazar et al. (2016), missing-value mechanisms and imputation in label-free proteomics. [doi:10.1021/acs.jproteome.5b00981](https://doi.org/10.1021/acs.jproteome.5b00981)

### TEC-UNB-BIOLOGY

**Preservation of biological differences** · [Met when](https://github.com/wolski/qpda-partlist-review/blob/main/config/parts/technical_effects.yaml)

- Why: batch correction that keeps the group differences estimates them first. When groups are unevenly spread over batches, the corrected matrix then overstates the confidence of any later test, because the degrees of freedom spent on the correction are forgotten. Modelling batch as a term in the test avoids this.
- Typical ✗: a corrected matrix passed to a t-test or linear model with no adjustment of the degrees of freedom.
- Reference: Nygaard, Rødland and Hovig (2016). [doi:10.1093/biostatistics/kxv027](https://doi.org/10.1093/biostatistics/kxv027)

### DEA-UNB-MULTIPLE

**Controlled multiple testing and documented influence of imputation** · [Met when](https://github.com/wolski/qpda-partlist-review/blob/main/config/parts/differential_expression.yaml)

- Why: an experiment tests thousands of proteins, so unadjusted p-values produce false discoveries by the hundred. Imputed values add precision that was never measured.
- Typical ✗: p-values without false discovery rate control, or imputed values counted as observations with no note on their effect.
- Reference: Benjamini and Hochberg (1995), the false discovery rate. [doi:10.1111/j.2517-6161.1995.tb02031.x](https://doi.org/10.1111/j.2517-6161.1995.tb02031.x)

## Provenance (PRV)

A number in a result table is only as useful as one can trace it: where it came from, what removed or replaced it, and which step produced it. Reusable data carries that record with it (FAIR principle R1.2).

- References: Wilkinson et al. (2016), FAIR principles [doi:10.1038/sdata.2016.18](https://doi.org/10.1038/sdata.2016.18); W3C PROV, a model for provenance records [w3.org/TR/prov-overview](https://www.w3.org/TR/prov-overview/)

### IO-PRV-SOURCE

**Recorded input provenance** · [Met when](https://github.com/wolski/qpda-partlist-review/blob/main/config/parts/io.yaml)

- Why: the same column name means different things in different software versions, for instance raw or already normalised intensities. Only the source and its version tell the reader which.
- Typical ✗: the imported table keeps the numbers but drops the software name, version and file names.

### FLT-PRV-RECORD

**Record of filtered data** · [Met when](https://github.com/wolski/qpda-partlist-review/blob/main/config/parts/filtering.yaml)

- Why: rows removed without a record change the number of tests and can hide the protein a reader is looking for. A record lets them see what went and bring it back.
- Typical ✗: rows dropped in place, with the rule visible only in the code.

### NRM-PRV-RAW

**Retention of unnormalised values** · [Met when](https://github.com/wolski/qpda-partlist-review/blob/main/config/parts/normalisation.yaml)

- Why: checking a normalisation, or trying another one, needs the values before it.
- Typical ✗: the input matrix overwritten by the normalised one.

### MIS-PRV-MARK

**Identification of imputed values** · [Met when](https://github.com/wolski/qpda-partlist-review/blob/main/config/parts/missing_values.yaml)

- Why: in a matrix an imputed value looks like a measured one. Unmarked, it gets reported, plotted and tested as a measurement.
- Typical ✗: a completed matrix with no mask of which values were imputed.

### TEC-PRV-RAW

**Retention of uncorrected values** · [Met when](https://github.com/wolski/qpda-partlist-review/blob/main/config/parts/technical_effects.yaml)

- Why: as for normalisation, judging or redoing a correction needs the values before it.
- Typical ✗: the corrected matrix replaces the input.

### SUM-PRV-LINK

**Traceability of protein summaries** · [Met when](https://github.com/wolski/qpda-partlist-review/blob/main/config/parts/summarisation.yaml)

- Why: a protein value from one peptide is not the same evidence as one from twenty, and shared peptides tie proteins together. Without the link a reader cannot tell.
- Typical ✗: a protein table with no peptide identifiers or counts behind each value.

### DEA-PRV-INPUT

**Traceability of model results** · [Met when](https://github.com/wolski/qpda-partlist-review/blob/main/config/parts/differential_expression.yaml)

- Why: a fold change can only be checked or repeated with the model, the contrast and the values that went in.
- Typical ✗: a results table without the contrast definition or the model formula.

### TRN-PRV-VALUE

**Recorded history of each value** · [Met when](https://github.com/wolski/qpda-partlist-review/blob/main/config/parts/transparency.yaml)

- Why: downstream users weigh or exclude values by what happened to them: observed, filtered or imputed. That needs the history per value, not per table.
- Typical ✗: only the final matrix is returned.

### TRN-PRV-STEP

**Record of processing steps** · [Met when](https://github.com/wolski/qpda-partlist-review/blob/main/config/parts/transparency.yaml)

- Why: a result is reviewable when the steps and parameters that produced it travel with it.
- Typical ✗: parameters printed to the console or a log that is not part of the output.

## Reproducibility (REP, candidate)

A run should be repeatable from what the tool records, without the analyst's memory.

- Reference: Sandve et al. (2013), ten simple rules for reproducible computational research. [doi:10.1371/journal.pcbi.1003285](https://doi.org/10.1371/journal.pcbi.1003285)

### WRK-REP-RECORD

**Record of versions, parameters and seeds** · [Met when](https://github.com/wolski/qpda-partlist-review/blob/main/config/parts/workflow.yaml)

- Why: the same input gives different output under another version, parameter or random seed.
- Typical ✗: results with no tool version or seed attached.

### UI-REP-EXPORT

**Reuse of interface settings** · [Met when](https://github.com/wolski/qpda-partlist-review/blob/main/config/parts/ui.yaml)

- Why: choices made by clicking are lost unless the interface writes them out in a form that reruns without it.
- Typical ✗: an interactive app whose settings exist only in the session.

## Uncertainty reporting (UNC, candidate)

### DEA-UNC-REPORT

**Calibrated and reported uncertainty** · [Met when](https://github.com/wolski/qpda-partlist-review/blob/main/config/parts/differential_expression.yaml)

- Why: a p-value says nothing about the size of an effect or how precisely it is known. Standard errors, degrees of freedom and confidence intervals do, provided they are calibrated.
- Typical ✗: results reduced to p-values or q-values and fold changes.
- Reference: Wasserstein and Lazar (2016), the ASA statement on p-values. [doi:10.1080/00031305.2016.1154108](https://doi.org/10.1080/00031305.2016.1154108)
