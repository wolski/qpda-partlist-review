# QPDA review criteria

<!-- Rendered from config/partlist.yaml and config/parts/ by `qpda sync`. -->

A review gives each criterion one verdict: ✓ met, ✗ not met, or "not claimed" when the tool does not offer what the criterion is about. A criterion that is half met gets ✗, and the reason says which half.

The middle of a criterion id names its family:

| Family | What it judges |
| --- | --- |
| STD | rOpenSci statistical software standards |
| UNB | Unbiasedness: whether group labels are used before testing, and how the tool accounts for it |
| PRV | Provenance: what the output records about each value and each processing step |
| REP | Reproducibility: whether a run can be repeated from what the tool records (candidate) |
| UNC | Uncertainty reporting: whether estimates come with their uncertainty (candidate) |

QPDA defines the criteria reviewers score. Where a criterion draws on the [rOpenSci Statistical Software Standards](https://stats-devguide.ropensci.org/standards.html), the last column links to each cited standard. The other criteria are QPDA's own; the last column links to their rationale in [QPDA standards](qpda-standards.md). `G` covers general standards, `EA` covers exploratory data analysis and summary statistics, and `RE` covers regression and supervised learning. Reviewers use the copy in `standards/` of this repository. Candidate families are still under discussion.

## IO

| QPDA review criterion | Met when | Standard |
| --- | --- | --- |
| **Input validation** (`IO-STD-INPUT`) | Inputs are checked for length and type, with diagnostic messages, and feature or sample identifiers are checked for uniqueness. | [G2.0 · Input lengths](https://stats-devguide.ropensci.org/standards.html#G2_0), [G2.1 · Input types](https://stats-devguide.ropensci.org/standards.html#G2_1), [G2.9 · Diagnostics for type conversions](https://stats-devguide.ropensci.org/standards.html#G2_9), [EA2.1 · Unique index values](https://stats-devguide.ropensci.org/standards.html#EA2_1) |
| **Documented and tested output types and structure** (`IO-STD-OUTPUT`) | The types and structure of returned or written results are documented and tested. | [EA4.0 · Consistent return types](https://stats-devguide.ropensci.org/standards.html#EA4_0), [EA6.0 · Tests of return values](https://stats-devguide.ropensci.org/standards.html#EA6_0), [G4.0 · Output file suffixes](https://stats-devguide.ropensci.org/standards.html#G4_0) |
| **Recorded input provenance** (`IO-PRV-SOURCE`) | The source software, its version and the input files are recorded with the imported data. | [QPDA standard](qpda-standards.md#io-prv-source) |

## Filtering

| QPDA review criterion | Met when | Standard |
| --- | --- | --- |
| **Filter documentation** (`FLT-STD-DOC`) | The tool documents each filter’s rule and cites the primary reference when the filter implements a published method. | [G1.0 · Primary reference](https://stats-devguide.ropensci.org/standards.html#G1_0), [G1.3 · Statistical terminology](https://stats-devguide.ropensci.org/standards.html#G1_3) |
| **Filtering without group labels, or with their effect accounted for** (`FLT-UNB-LABELS`) | Filters do not use group labels, or where they do (e.g. detection in at least one group), the tool documents the consequence for the test and accounts for it (e.g. independent filtering). | [QPDA standard](qpda-standards.md#flt-unb-labels) |
| **Record of filtered data** (`FLT-PRV-RECORD`) | Every removed value, feature or sample is recorded with the rule that removed it and can be recovered. | [QPDA standard](qpda-standards.md#flt-prv-record) |
| **Filter tests** (`FLT-STD-TEST`) | Filters are tested against known results and edge cases (empty input, all-missing rows). | [G5.4 · Correctness tests](https://stats-devguide.ropensci.org/standards.html#G5_4), [G5.8a · Zero-length data](https://stats-devguide.ropensci.org/standards.html#G5_8a), [G5.8c · All-missing or constant fields](https://stats-devguide.ropensci.org/standards.html#G5_8c) |

## Normalisation

| QPDA review criterion | Met when | Standard |
| --- | --- | --- |
| **Normalisation method documentation** (`NRM-STD-DOC`) | Each method is documented with a primary reference and its assumptions. | [G1.0 · Primary reference](https://stats-devguide.ropensci.org/standards.html#G1_0), [G1.3 · Statistical terminology](https://stats-devguide.ropensci.org/standards.html#G1_3) |
| **Normalisation without group labels, or with their effect documented** (`NRM-UNB-LABELS`) | Normalisation does not use group labels, or where it does (e.g. within-group scaling), the tool documents the consequence for the test. | [QPDA standard](qpda-standards.md#nrm-unb-labels) |
| **Retention of unnormalised values** (`NRM-PRV-RAW`) | Unnormalised values are kept alongside normalised ones. | [QPDA standard](qpda-standards.md#nrm-prv-raw) |
| **Normalisation tests** (`NRM-STD-TEST`) | Methods are tested for correctness against known results, with a fixed seed where random. | [G5.4 · Correctness tests](https://stats-devguide.ropensci.org/standards.html#G5_4), [G5.5 · Fixed random seeds in tests](https://stats-devguide.ropensci.org/standards.html#G5_5) |

## Missing values

| QPDA review criterion | Met when | Standard |
| --- | --- | --- |
| **Detection of missing and undefined values** (`MIS-STD-CHECKS`) | Functions check for missing and undefined values and never assume their absence. | [G2.13 · Checks for missing data](https://stats-devguide.ropensci.org/standards.html#G2_13), [G2.15 · Missing values in calls to other routines](https://stats-devguide.ropensci.org/standards.html#G2_15), [G2.16 · Handling undefined values](https://stats-devguide.ropensci.org/standards.html#G2_16) |
| **Options for handling missing values** (`MIS-STD-OPTIONS`) | Users can choose how missing values are handled (error, ignore with a warning, or impute). | [G2.14 · Options for handling missing data](https://stats-devguide.ropensci.org/standards.html#G2_14), [G2.14a · Error on missing data](https://stats-devguide.ropensci.org/standards.html#G2_14a), [G2.14b · Ignore missing data with a warning](https://stats-devguide.ropensci.org/standards.html#G2_14b), [G2.14c · Impute missing values](https://stats-devguide.ropensci.org/standards.html#G2_14c) |
| **Imputation without group labels, or with their effect accounted for** (`MIS-UNB-LABELS`) | Imputation does not use group labels, or where it does (group-aware imputation), the tool accounts for it in the test (e.g. imputed values flagged, down-weighted or their uncertainty propagated). | [QPDA standard](qpda-standards.md#mis-unb-labels) |
| **Identification of imputed values** (`MIS-PRV-MARK`) | Each value in the output is marked as observed or imputed. | [QPDA standard](qpda-standards.md#mis-prv-mark) |
| **Imputation tests** (`MIS-STD-TEST`) | Imputation is tested against known values and edge cases (all-missing rows or groups). | [G5.4 · Correctness tests](https://stats-devguide.ropensci.org/standards.html#G5_4), [G5.8c · All-missing or constant fields](https://stats-devguide.ropensci.org/standards.html#G5_8c) |

## Technical-effect correction

| QPDA review criterion | Met when | Standard |
| --- | --- | --- |
| **Correction method documentation** (`TEC-STD-DOC`) | Each method is documented with a primary reference and its assumptions. | [G1.0 · Primary reference](https://stats-devguide.ropensci.org/standards.html#G1_0), [G1.3 · Statistical terminology](https://stats-devguide.ropensci.org/standards.html#G1_3) |
| **Preservation of biological differences** (`TEC-UNB-BIOLOGY`) | Correction protects biological differences, and where a corrected matrix feeds a test, the degrees of freedom used by the correction are accounted for (or batch is a model term instead). | [QPDA standard](qpda-standards.md#tec-unb-biology) |
| **Retention of uncorrected values** (`TEC-PRV-RAW`) | Uncorrected values are kept alongside corrected ones. | [QPDA standard](qpda-standards.md#tec-prv-raw) |
| **Technical-effect correction tests** (`TEC-STD-TEST`) | Correction is tested against data with a known technical effect. | [G5.4 · Correctness tests](https://stats-devguide.ropensci.org/standards.html#G5_4), [G5.6 · Parameter recovery tests](https://stats-devguide.ropensci.org/standards.html#G5_6) |

## Summarisation

| QPDA review criterion | Met when | Standard |
| --- | --- | --- |
| **Summarisation method documentation** (`SUM-STD-DOC`) | Each method is documented with a primary reference and its assumptions. | [G1.0 · Primary reference](https://stats-devguide.ropensci.org/standards.html#G1_0), [G1.3 · Statistical terminology](https://stats-devguide.ropensci.org/standards.html#G1_3) |
| **Summarisation without group labels** (`SUM-UNB-LABELS`) | Summarisation does not use group labels. | [QPDA standard](qpda-standards.md#sum-unb-labels) |
| **Traceability of protein summaries** (`SUM-PRV-LINK`) | Each protein value keeps the link to the precursors or peptides that produced it. | [QPDA standard](qpda-standards.md#sum-prv-link) |
| **Summarisation tests** (`SUM-STD-TEST`) | Methods are tested against known results and edge cases (single peptide, all missing). | [G5.4 · Correctness tests](https://stats-devguide.ropensci.org/standards.html#G5_4), [G5.8a · Zero-length data](https://stats-devguide.ropensci.org/standards.html#G5_8a), [G5.8c · All-missing or constant fields](https://stats-devguide.ropensci.org/standards.html#G5_8c) |

## Differential expression

| QPDA review criterion | Met when | Standard |
| --- | --- | --- |
| **Documented model specification and assumptions** (`DEA-STD-SPEC`) | The model specification and its assumptions are documented and returned with the results. | [RE1.0 · Formula interface](https://stats-devguide.ropensci.org/standards.html#RE1_0), [RE1.4 · Input assumptions and their violations](https://stats-devguide.ropensci.org/standards.html#RE1_4), [RE4.4 · Model specification](https://stats-devguide.ropensci.org/standards.html#RE4_4) |
| **Results with effect estimates, precision and sample counts** (`DEA-STD-OUTPUT`) | Results include coefficients, their standard errors or confidence intervals, and the number of observations per feature. | [RE4.2 · Model coefficients](https://stats-devguide.ropensci.org/standards.html#RE4_2), [RE4.3 · Coefficient confidence intervals](https://stats-devguide.ropensci.org/standards.html#RE4_3), [RE4.5 · Number of observations](https://stats-devguide.ropensci.org/standards.html#RE4_5) |
| **Controlled multiple testing and documented influence of imputation** (`DEA-UNB-MULTIPLE`) | Multiple testing is controlled and documented, and the influence of imputed values on test statistics is documented. | [QPDA standard](qpda-standards.md#dea-unb-multiple) |
| **Traceability of model results** (`DEA-PRV-INPUT`) | Each result links to the model, the contrast and the input values that produced it. | [QPDA standard](qpda-standards.md#dea-prv-input) |
| **Model and parameter recovery tests** (`DEA-STD-TEST`) | Models are tested with exact or simulated relationships and parameter recovery. | [RE7.0 · Exact relationships among predictors](https://stats-devguide.ropensci.org/standards.html#RE7_0), [RE7.1 · Exact predictor–response relationships](https://stats-devguide.ropensci.org/standards.html#RE7_1), [G5.6 · Parameter recovery tests](https://stats-devguide.ropensci.org/standards.html#G5_6) |
| **Calibrated and reported uncertainty** (`DEA-UNC-REPORT`) (candidate) | Reported uncertainty (standard errors, degrees of freedom, confidence intervals) is calibrated and documented, not only p-values. | [QPDA standard](qpda-standards.md#dea-unc-report) |

## Transparency

| QPDA review criterion | Met when | Standard |
| --- | --- | --- |
| **Recorded history of each value** (`TRN-PRV-VALUE`) | The output records each value's history (observed, filtered, imputed). | [QPDA standard](qpda-standards.md#trn-prv-value) |
| **Record of processing steps** (`TRN-PRV-STEP`) | Each processing step and its parameters are recorded with the output. | [QPDA standard](qpda-standards.md#trn-prv-step) |
| **Code to reproduce published results** (`TRN-STD-REPRO`) | Code needed to reproduce the results claimed in the tool's publications is available. | [G1.5 · Code for published performance claims](https://stats-devguide.ropensci.org/standards.html#G1_5) |

## Workflow

| QPDA review criterion | Met when | Standard |
| --- | --- | --- |
| **Record of versions, parameters and seeds** (`WRK-REP-RECORD`) (candidate) | Tool version, parameters and random seeds are recorded with the results. | [QPDA standard](qpda-standards.md#wrk-rep-record) |
| **Reproducible workflow results** (`WRK-REP-RERUN`) (candidate) | Rerunning with the same inputs and parameters gives identical results, shown by a test or documented procedure. | [G5.5 · Fixed random seeds in tests](https://stats-devguide.ropensci.org/standards.html#G5_5) |
| **End-to-end workflow tests** (`WRK-STD-EXTTEST`) | End-to-end tests run the workflow on example data. | [G5.10 · Running extended tests](https://stats-devguide.ropensci.org/standards.html#G5_10), [G5.12 · Requirements for extended tests](https://stats-devguide.ropensci.org/standards.html#G5_12) |

## UI

| QPDA review criterion | Met when | Standard |
| --- | --- | --- |
| **Reuse of interface settings** (`UI-REP-EXPORT`) (candidate) | Settings chosen in the interface are recorded with the results and can be rerun without the interface. | [QPDA standard](qpda-standards.md#ui-rep-export) |
