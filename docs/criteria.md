# Criteria

<!-- Rendered from partlist.yaml by `qpda sync`; edit partlist.yaml, not this file. -->

A review gives each criterion one verdict: ✓ met, ✗ not met, or "not claimed" when the tool does not offer what the criterion is about. A criterion that is half met gets ✗, and the reason says which half.

The middle of a criterion id names its family:

| Family | What it judges |
| --- | --- |
| STD | rOpenSci statistical software standards |
| UNB | Unbiasedness: whether group labels are used before testing, and how the tool accounts for it |
| PRV | Provenance: what the output records about each value and each processing step |
| REP | Reproducibility: whether a run can be repeated from what the tool records (candidate) |
| UNC | Uncertainty reporting: whether estimates come with their uncertainty (candidate) |

Standards codes such as G2.13 are defined in the [rOpenSci statistical software standards](https://stats-devguide.ropensci.org/standards.html); the reviewers read the copy in `standards/` of the repository. Candidate families are still under discussion.

## IO

| Criterion | Met when | Standards |
| --- | --- | --- |
| IO-STD-INPUT | Inputs are checked for length and type, with diagnostic messages, and feature or sample identifiers are checked for uniqueness. | G2.0, G2.1, G2.9, EA2.1 |
| IO-STD-OUTPUT | The types and structure of returned or written results are documented and tested. | EA4.0, EA6.0, G4.0 |
| IO-PRV-SOURCE | The source software, its version and the input files are recorded with the imported data. |  |

## Filtering

| Criterion | Met when | Standards |
| --- | --- | --- |
| FLT-STD-DOC | Each filter is documented with its rule and, where it implements a published method, a primary reference. | G1.0, G1.3 |
| FLT-UNB-LABELS | Filters do not use group labels, or where they do (e.g. detection in at least one group), the tool documents the consequence for the test and accounts for it (e.g. independent filtering). |  |
| FLT-PRV-RECORD | Every removed value, feature or sample is recorded with the rule that removed it and can be recovered. |  |
| FLT-STD-TEST | Filters are tested against known results and edge cases (empty input, all-missing rows). | G5.4, G5.8a, G5.8c |

## Normalisation

| Criterion | Met when | Standards |
| --- | --- | --- |
| NRM-STD-DOC | Each method is documented with a primary reference and its assumptions. | G1.0, G1.3 |
| NRM-UNB-LABELS | Normalisation does not use group labels, or where it does (e.g. within-group scaling), the tool documents the consequence for the test. |  |
| NRM-PRV-RAW | Unnormalised values are kept alongside normalised ones. |  |
| NRM-STD-TEST | Methods are tested for correctness against known results, with a fixed seed where random. | G5.4, G5.5 |

## Missing values

| Criterion | Met when | Standards |
| --- | --- | --- |
| MIS-STD-CHECKS | Functions check for missing and undefined values and never assume their absence. | G2.13, G2.15, G2.16 |
| MIS-STD-OPTIONS | Users can choose how missing values are handled (error, ignore with a warning, or impute). | G2.14, G2.14a, G2.14b, G2.14c |
| MIS-UNB-LABELS | Imputation does not use group labels, or where it does (group-aware imputation), the tool accounts for it in the test (e.g. imputed values flagged, down-weighted or their uncertainty propagated). |  |
| MIS-PRV-MARK | Each value in the output is marked as observed or imputed. |  |
| MIS-STD-TEST | Imputation is tested against known values and edge cases (all-missing rows or groups). | G5.4, G5.8c |

## Technical-effect correction

| Criterion | Met when | Standards |
| --- | --- | --- |
| TEC-STD-DOC | Each method is documented with a primary reference and its assumptions. | G1.0, G1.3 |
| TEC-UNB-BIOLOGY | Correction protects biological differences, and where a corrected matrix feeds a test, the degrees of freedom used by the correction are accounted for (or batch is a model term instead). |  |
| TEC-PRV-RAW | Uncorrected values are kept alongside corrected ones. |  |
| TEC-STD-TEST | Correction is tested against data with a known technical effect. | G5.4, G5.6 |

## Summarisation

| Criterion | Met when | Standards |
| --- | --- | --- |
| SUM-STD-DOC | Each method is documented with a primary reference and its assumptions. | G1.0, G1.3 |
| SUM-UNB-LABELS | Summarisation does not use group labels. |  |
| SUM-PRV-LINK | Each protein value keeps the link to the precursors or peptides that produced it. |  |
| SUM-STD-TEST | Methods are tested against known results and edge cases (single peptide, all missing). | G5.4, G5.8a, G5.8c |

## Differential expression

| Criterion | Met when | Standards |
| --- | --- | --- |
| DEA-STD-SPEC | The model specification and its assumptions are documented and returned with the results. | RE1.0, RE1.4, RE4.4 |
| DEA-STD-OUTPUT | Results include coefficients, their standard errors or confidence intervals, and the number of observations per feature. | RE4.2, RE4.3, RE4.5 |
| DEA-UNB-MULTIPLE | Multiple testing is controlled and documented, and the influence of imputed values on test statistics is documented. |  |
| DEA-PRV-INPUT | Each result links to the model, the contrast and the input values that produced it. |  |
| DEA-STD-TEST | Models are tested with exact or simulated relationships and parameter recovery. | RE7.0, RE7.1, G5.6 |
| DEA-UNC-REPORT (candidate) | Reported uncertainty (standard errors, degrees of freedom, confidence intervals) is calibrated and documented, not only p-values. |  |

## Transparency

| Criterion | Met when | Standards |
| --- | --- | --- |
| TRN-PRV-VALUE | The output records each value's history (observed, filtered, imputed). |  |
| TRN-PRV-STEP | Each processing step and its parameters are recorded with the output. |  |
| TRN-STD-REPRO | Code needed to reproduce the results claimed in the tool's publications is available. | G1.5 |

## Workflow

| Criterion | Met when | Standards |
| --- | --- | --- |
| WRK-REP-RECORD (candidate) | Tool version, parameters and random seeds are recorded with the results. |  |
| WRK-REP-RERUN (candidate) | Rerunning with the same inputs and parameters gives identical results, shown by a test or documented procedure. | G5.5 |
| WRK-STD-EXTTEST | End-to-end tests run the workflow on example data. | G5.10, G5.12 |

## UI

| Criterion | Met when | Standards |
| --- | --- | --- |
| UI-REP-EXPORT (candidate) | Settings chosen in the interface are recorded with the results and can be rerun without the interface. |  |
