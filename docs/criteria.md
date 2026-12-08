# Criteria

Rendered from `partlist.yaml` by `qpda sync`; edit `partlist.yaml`, not this file.

- verdict per criterion: "✓", "✗" or "not claimed"
- status: agreed, or candidate (family not yet confirmed)
- standards: rOpenSci codes, defined in standards/general.md, standards/eda.md, standards/regression.md

## IO

- IO-STD-INPUT (STD, agreed): Inputs are checked for length and type, with diagnostic messages, and feature or sample identifiers are checked for uniqueness. Standards: G2.0, G2.1, G2.9, EA2.1.
- IO-STD-OUTPUT (STD, agreed): The types and structure of returned or written results are documented and tested. Standards: EA4.0, EA6.0, G4.0.
- IO-PRV-SOURCE (PRV, agreed): The source software, its version and the input files are recorded with the imported data. Standards: none.

## Filtering

- FLT-STD-DOC (STD, agreed): Each filter is documented with its rule and, where it implements a published method, a primary reference. Standards: G1.0, G1.3.
- FLT-UNB-LABELS (UNB, agreed): Filters do not use group labels, or where they do (e.g. detection in at least one group), the tool documents the consequence for the test and accounts for it (e.g. independent filtering). Standards: none.
- FLT-PRV-RECORD (PRV, agreed): Every removed value, feature or sample is recorded with the rule that removed it and can be recovered. Standards: none.
- FLT-STD-TEST (STD, agreed): Filters are tested against known results and edge cases (empty input, all-missing rows). Standards: G5.4, G5.8a, G5.8c.

## Normalisation

- NRM-STD-DOC (STD, agreed): Each method is documented with a primary reference and its assumptions. Standards: G1.0, G1.3.
- NRM-UNB-LABELS (UNB, agreed): Normalisation does not use group labels, or where it does (e.g. within-group scaling), the tool documents the consequence for the test. Standards: none.
- NRM-PRV-RAW (PRV, agreed): Unnormalised values are kept alongside normalised ones. Standards: none.
- NRM-STD-TEST (STD, agreed): Methods are tested for correctness against known results, with a fixed seed where random. Standards: G5.4, G5.5.

## Missing values

- MIS-STD-CHECKS (STD, agreed): Functions check for missing and undefined values and never assume their absence. Standards: G2.13, G2.15, G2.16.
- MIS-STD-OPTIONS (STD, agreed): Users can choose how missing values are handled (error, ignore with a warning, or impute). Standards: G2.14, G2.14a, G2.14b, G2.14c.
- MIS-UNB-LABELS (UNB, agreed): Imputation does not use group labels, or where it does (group-aware imputation), the tool accounts for it in the test (e.g. imputed values flagged, down-weighted or their uncertainty propagated). Standards: none.
- MIS-PRV-MARK (PRV, agreed): Each value in the output is marked as observed or imputed. Standards: none.
- MIS-STD-TEST (STD, agreed): Imputation is tested against known values and edge cases (all-missing rows or groups). Standards: G5.4, G5.8c.

## Technical-effect correction

- TEC-STD-DOC (STD, agreed): Each method is documented with a primary reference and its assumptions. Standards: G1.0, G1.3.
- TEC-UNB-BIOLOGY (UNB, agreed): Correction protects biological differences, and where a corrected matrix feeds a test, the degrees of freedom used by the correction are accounted for (or batch is a model term instead). Standards: none.
- TEC-PRV-RAW (PRV, agreed): Uncorrected values are kept alongside corrected ones. Standards: none.
- TEC-STD-TEST (STD, agreed): Correction is tested against data with a known technical effect. Standards: G5.4, G5.6.

## Summarisation

- SUM-STD-DOC (STD, agreed): Each method is documented with a primary reference and its assumptions. Standards: G1.0, G1.3.
- SUM-UNB-LABELS (UNB, agreed): Summarisation does not use group labels. Standards: none.
- SUM-PRV-LINK (PRV, agreed): Each protein value keeps the link to the precursors or peptides that produced it. Standards: none.
- SUM-STD-TEST (STD, agreed): Methods are tested against known results and edge cases (single peptide, all missing). Standards: G5.4, G5.8a, G5.8c.

## Differential expression

- DEA-STD-SPEC (STD, agreed): The model specification and its assumptions are documented and returned with the results. Standards: RE1.0, RE1.4, RE4.4.
- DEA-STD-OUTPUT (STD, agreed): Results include coefficients, their standard errors or confidence intervals, and the number of observations per feature. Standards: RE4.2, RE4.3, RE4.5.
- DEA-UNB-MULTIPLE (UNB, agreed): Multiple testing is controlled and documented, and the influence of imputed values on test statistics is documented. Standards: none.
- DEA-PRV-INPUT (PRV, agreed): Each result links to the model, the contrast and the input values that produced it. Standards: none.
- DEA-STD-TEST (STD, agreed): Models are tested with exact or simulated relationships and parameter recovery. Standards: RE7.0, RE7.1, G5.6.
- DEA-UNC-REPORT (UNC, candidate): Reported uncertainty (standard errors, degrees of freedom, confidence intervals) is calibrated and documented, not only p-values. Standards: none.

## Transparency

- TRN-PRV-VALUE (PRV, agreed): The output records each value's history (observed, filtered, imputed). Standards: none.
- TRN-PRV-STEP (PRV, agreed): Each processing step and its parameters are recorded with the output. Standards: none.
- TRN-STD-REPRO (STD, agreed): Code needed to reproduce the results claimed in the tool's publications is available. Standards: G1.5.

## Workflow

- WRK-REP-RECORD (REP, candidate): Tool version, parameters and random seeds are recorded with the results. Standards: none.
- WRK-REP-RERUN (REP, candidate): Rerunning with the same inputs and parameters gives identical results, shown by a test or documented procedure. Standards: G5.5.
- WRK-STD-EXTTEST (STD, agreed): End-to-end tests run the workflow on example data. Standards: G5.10, G5.12.

## UI

- UI-REP-EXPORT (REP, candidate): Settings chosen in the interface are recorded with the results and can be rerun without the interface. Standards: none.
