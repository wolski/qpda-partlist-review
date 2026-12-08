# Parts

Rendered from `partlist.yaml` by `qpda sync`; edit `partlist.yaml`, not this file.

- criteria per part: criteria.md
- feature rows per part: features.md
- standards: rOpenSci statistical standards, https://github.com/ropensci/statistical-software-review-book at `13acd72dde7d7c020c8f8e40f4f58b51c410405d`, CC0-1.0

## IO

- id: `io`
- covers: Reading quantification tables (precursor, peptide, protein) from quantification software and writing results.
- criteria: IO-STD-INPUT, IO-STD-OUTPUT, IO-PRV-SOURCE
- features: 7

## Filtering

- id: `filtering`
- covers: Removing precursors, peptides, proteins or samples by score, detection count or other rules before analysis.
- criteria: FLT-STD-DOC, FLT-UNB-LABELS, FLT-PRV-RECORD, FLT-STD-TEST
- features: 4

## Normalisation

- id: `normalisation`
- covers: Making intensities comparable across samples.
- criteria: NRM-STD-DOC, NRM-UNB-LABELS, NRM-PRV-RAW, NRM-STD-TEST
- features: 5
- PrePAIReD rows: Normalisation method choice

## Missing values

- id: `missing_values`
- covers: Handling values that are not observed, by imputing a matrix or within the statistical model.
- criteria: MIS-STD-CHECKS, MIS-STD-OPTIONS, MIS-UNB-LABELS, MIS-PRV-MARK, MIS-STD-TEST
- features: 6
- PrePAIReD rows: Imputation; Per-value missingness-type-specific imputation; Hierarchical / within-batch imputation

## Technical-effect correction

- id: `technical_effects`
- covers: Batch, run-order drift and other technical effects, as a corrected matrix or as a model term.
- criteria: TEC-STD-DOC, TEC-UNB-BIOLOGY, TEC-PRV-RAW, TEC-STD-TEST
- features: 3
- PrePAIReD rows: Matrix-level technical-effect correction

## Summarisation

- id: `summarisation`
- covers: Rolling precursor or peptide values up to proteins.
- criteria: SUM-STD-DOC, SUM-UNB-LABELS, SUM-PRV-LINK, SUM-STD-TEST
- features: 5

## Differential expression

- id: `differential_expression`
- covers: Testing differences between conditions and reporting effect sizes and their uncertainty.
- criteria: DEA-STD-SPEC, DEA-STD-OUTPUT, DEA-UNB-MULTIPLE, DEA-PRV-INPUT, DEA-STD-TEST, DEA-UNC-REPORT
- features: 5
- PrePAIReD rows: Differential-expression testing

## Transparency

- id: `transparency`
- covers: What a user can see and trace about the processing of their data.
- criteria: TRN-PRV-VALUE, TRN-PRV-STEP, TRN-STD-REPRO
- features: 3
- PrePAIReD rows: Per-value filtering and imputation provenance; Automated per-step visual QC

## Workflow

- id: `workflow`
- covers: Running a full analysis from inputs to results.
- criteria: WRK-REP-RECORD, WRK-REP-RERUN, WRK-STD-EXTTEST
- features: 5
- PrePAIReD rows: Containerised; non-interactive workflow execution; Pre-execution parameter validation; Arbitrary module order / restart from any step

## UI

- id: `ui`
- covers: Interactive use, graphical or web.
- criteria: UI-REP-EXPORT
- features: 3
- PrePAIReD rows: Graphical configuration
