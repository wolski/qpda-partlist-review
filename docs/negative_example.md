# Why not a ticked table

Papers that introduce an analysis tool often include a table comparing it with other tools, one tick or cross per capability. Supplementary Table 1 of the PrePAIReD preprint ([Lemke et al., bioRxiv 2026, doi 10.64898/2026.11.27.769732](https://www.biorxiv.org/content/10.64898/2026.11.27.769732v1), posted 30 Nov 2026) is a recent example.

## What the table contains

It compares six tools: Perseus, NormalyzerDE, MS-DAP, prolfqua, AlphaPeptStats and PrePAIReD. The twelve capabilities are grouped as data processing and analysis, transparency and quality control, and workflow architecture. Each cell holds ✓ or ✗, with a few footnoted partial marks. The caption reads "Comparison of a selection of software tools that incorporate preprocessing of the MS search-engine output".

## What a reader cannot check

- The table gives no tool versions and no assessment date.
- It does not say how the tools or the capabilities were chosen, or who assessed them.
- Nine of the twelve rows restate features that the preprint's introduction lists as contributions of the authors' own tool.
- Footnotes define two criteria in terms of one architecture, for example "Full analysis runs end-to-end in a container under a workflow manager, driven by declarative configuration".
- Specialised libraries are marked ✗ for workflow capabilities they do not claim. A library and the application built on it, prolfqua and prolfquapp, are assessed as one, without the application.
- A tick records that a capability exists. It does not say whether the capability is sound, for example whether imputation uses group labels before testing.

## What this repository does about each point

| In the table | Here |
| --- | --- |
| No versions or date | Every report names the commit it reviewed and the date |
| Selection and assessor not stated | The tool entries are public, and every report names the model, the harness and its version |
| Rows taken from one tool's feature list | One feature table for all tools, filled by the reviews with links to the code and not scored. Rows are meant to follow a community vocabulary, PSI-Quant-CV |
| Criteria defined by one architecture | Criteria come from external standards (rOpenSci) and from general properties: unbiasedness and provenance |
| Libraries marked down for workflow features | A part the tool does not offer is "not claimed", which is different from ✗ |
| A tick with no evidence | Each verdict has a reason, links to the code at a pinned commit, the full agent session, and an adversary review |
