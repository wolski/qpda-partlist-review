# Negative example: a hand-ticked comparison table

Supplementary Table 1 of the PrePAIReD preprint ([Lemke et al., bioRxiv 2026, doi 10.64898/2026.11.27.769732](https://www.biorxiv.org/content/10.64898/2026.11.27.769732v1), posted 30 Nov 2026) compares six tools on twelve capabilities with ✓, ✗ and a few footnoted partial marks. It is a typical example of the format this repository replaces.

## What the table does

- Six tools: Perseus, NormalyzerDE, MS-DAP, prolfqua, AlphaPeptStats, PrePAIReD
- Twelve capabilities in three groups: data processing and analysis, transparency and quality control, workflow architecture
- Caption: "Comparison of a selection of software tools that incorporate preprocessing of the MS search-engine output"

## What a reader cannot check

- No tool versions and no assessment date
- No statement of how the tools or the capabilities were chosen, or who assessed them
- Nine of the twelve rows restate features listed in the preprint's introduction as contributions of the authors' own tool
- Footnotes define two criteria in terms of one architecture, e.g. "Full analysis runs end-to-end in a container under a workflow manager, driven by declarative configuration"
- Specialised libraries are marked ✗ for workflow capabilities they do not claim; a library and the application built on it (prolfqua and prolfquapp) are assessed as one without the application
- A tick records that a capability exists, not whether it is sound (for example whether imputation uses group labels before testing)

## How this repository answers each point

| Problem | Here |
| --- | --- |
| No versions or date | Every report pins a commit and carries a date |
| Unstated selection and assessor | Tool entries are in the open; the author line names person, harness and model |
| Rows from one tool's feature list | One tool-agnostic feature table for all tools, filled by the reviews with links to the code, not scored; rows follow a community vocabulary (PSI-Quant-CV) |
| Criteria defined by one architecture | Criteria come from external standards (rOpenSci) and generic properties (unbiasedness, provenance) |
| Libraries penalised for workflow features | Each part is judged only where the tool claims it; otherwise "not claimed", never ✗ |
| Tick instead of evidence | Each verdict has a reason, pinned evidence links, the session file, and an adversary review |
