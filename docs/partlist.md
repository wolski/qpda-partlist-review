# Parts

<!-- Rendered from config/partlist.yaml, config/parts/ and config/features.tsv by `qpda sync`. -->

A tool is reviewed one part at a time. Each part has its own criteria and feature rows. A [tool entry](tool-entry.md) can exclude an entire part from the comparison. Within a reviewed part, a criterion can receive a "not claimed" verdict.

| Part | What it covers | Criteria | Feature rows |
| --- | --- | --- | --- |
| IO (`io`) | Reading quantification tables (precursor, peptide, protein) from quantification software and writing results. | [3](criteria.md#io) | [16](features.md#io) |
| Filtering (`filtering`) | Removing precursors, peptides, proteins or samples by score, detection count or other rules before analysis. | [4](criteria.md#filtering) | [12](features.md#filtering) |
| Normalisation (`normalisation`) | Making intensities comparable across samples. | [3](criteria.md#normalisation) | [10](features.md#normalisation) |
| Missing values (`missing_values`) | Handling values that are not observed, by imputing a matrix or within the statistical model. | [5](criteria.md#missing-values) | [16](features.md#missing-values) |
| Technical-effect correction (`technical_effects`) | Batch, run-order drift and other technical effects, as a corrected matrix or as a model term. | [4](criteria.md#technical-effect-correction) | [5](features.md#technical-effect-correction) |
| Summarisation (`summarisation`) | Rolling precursor or peptide values up to proteins. | [3](criteria.md#summarisation) | [13](features.md#summarisation) |
| Differential expression (`differential_expression`) | Testing differences between conditions and reporting effect sizes and their uncertainty. | [6](criteria.md#differential-expression) | [12](features.md#differential-expression) |
| Transparency (`transparency`) | What a user can see and trace about the processing of their data. | [3](criteria.md#transparency) | [6](features.md#transparency) |
| Workflow (`workflow`) | Running a full analysis from inputs to results. | [3](criteria.md#workflow) | [8](features.md#workflow) |
| UI (`ui`) | Interactive use, graphical or web. | [1](criteria.md#ui) | [3](features.md#ui) |

The criteria cite the rOpenSci statistical software standards by Mark Padgham, Noam Ross et al. ([doi:10.5281/zenodo.5556755](https://doi.org/10.5281/zenodo.5556755)), copied from [ropensci/statistical-software-review-book](https://github.com/ropensci/statistical-software-review-book) at commit `13acd72` (CC0-1.0).

## Rows of the PrePAIReD table

Where the rows of the hand-ticked table discussed in the [negative example](negative_example.md) fall in this part list.

| Part | PrePAIReD rows |
| --- | --- |
| Normalisation | Normalisation method choice |
| Missing values | Imputation; Per-value missingness-type-specific imputation; Hierarchical / within-batch imputation |
| Technical-effect correction | Matrix-level technical-effect correction |
| Differential expression | Differential-expression testing |
| Transparency | Per-value filtering and imputation provenance; Automated per-step visual QC |
| Workflow | Containerised, non-interactive workflow execution; Pre-execution parameter validation; Arbitrary module order / restart from any step |
| UI | Graphical configuration |
