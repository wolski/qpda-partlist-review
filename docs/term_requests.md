# PSI-Quant-CV term requests

Feature labels used in tool entries that are not among the working labels in [partlist.yaml](../partlist.yaml), and so have no agreed term in the Quantification controlled vocabulary, [PSI-Quant-CV](https://github.com/HUPO-PSI/PSI-Quant-CV). Collected here; sent as term requests only after review. Nothing has been submitted.

PSI-Quant-CV had no tagged release on 2026-12-08, so every label in partlist.yaml is a working label too.

| Part | Label | Used by |
| --- | --- | --- |
| differential_expression | SAM t-test with s0 and permutation-based FDR | alphapeptstats |
| filtering | filter samples by number of detected values | normalyzerde |
| filtering | remove contaminant proteins | alphapeptstats, deprot, msdap |
| filtering | remove decoy or contaminant entries | prolfqua |
| io | reads an analysis-ready container (e.g. SummarizedExperiment, AnnData) | normalyzerde, prolfqua |
| missing_values | differential detection (test on detection counts) | msdap |
| normalisation | group-aware normalisation (within- and between-group scaling) | msdap |
| normalisation | loess or regression normalisation (e.g. cyclic loess, robust linear regression) | normalyzerde |
| normalisation | normalisation performance evaluation | normalyzerde |
| normalisation | normalisation to reference features (e.g. internal standards) | prolfqua |
| normalisation | retention-time-segmented normalisation | normalyzerde |
| normalisation | total-intensity scaling | normalyzerde |
| normalisation | z-score standardisation (mean and standard deviation) | alphapeptstats |
| summarisation | detection-probability-model summarisation (e.g. limpa DPC-Quant) | prolfqua |
| summarisation | median of precursor values | deprot |
| transparency | machine-readable record of processing steps and parameters | prolfqua |
| transparency | processing steps and parameters recorded with the results | alphapeptstats, deprot, msdap |
