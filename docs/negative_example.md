# Why not a ticked table

PrePAIReD's Supplementary Table 1 puts tools with different scopes and development histories on the same checklist. It compares the authors' modular preprocessing workflow with a desktop analysis application, a normalization package, and tools built for downstream statistical analysis. The table gives neither software versions nor commit IDs, so readers cannot reconstruct which implementations earned the marks. [Lemke et al., bioRxiv v1, 30 November 2026, PDF pp. 40–41](https://www.biorxiv.org/content/10.64898/2026.11.27.769732v1.full.pdf#page=40)

## What the table contains

The table covers twelve capabilities across data processing and analysis, transparency and quality control, and workflow architecture. It gives PrePAIReD a tick and all five comparators a cross for three workflow rows: containerized non-interactive execution, pre-execution parameter validation, and arbitrary module order or restart. The container row requires a workflow manager and declarative configuration, which makes the mark specific to an architecture. PrePAIReD itself gets a cross for differential-expression testing, a downstream task outside the preprocessing suite's stated scope.

## Public source history

These are the latest commits on the listed branches on 9 December 2026. The table in the preprint leaves the assessed versions unspecified.

| Tool named in the table | Scope | Latest public commit or release |
| --- | --- | --- |
| Perseus | Interactive desktop platform for proteomics and other omics | The original paper's core source link is unavailable. Cox Lab's download page offers [Perseus 3.0.1.0](https://maxquant.org/download_asset/perseus/latest). [Perseus paper](https://doi.org/10.1038/nmeth.3901) |
| NormalyzerDE | Normalization evaluation and differential-expression utilities | 22 Apr 2026 [`172959e`, upstream `devel`](https://github.com/ComputationalProteomics/NormalyzerDE/commit/172959e0bd190b656dd78f94e7cf3799df61f06d). Bioconductor has a newer [23 Nov 2026 version bump, `ec606af`](https://github.com/bioc/NormalyzerDE/commit/ec606afeee93b4ff9cb10e28758494badfee2f33). |
| MS-DAP | Downstream pipeline for quantitative proteomics | 9 May 2026 [`8af3905`, `master`, release 1.2.4](https://github.com/ftwkoopmans/msdap/commit/8af39053b3b0df82601ee63d75eda275b7cedf6a) |
| prolfqua | R library for proteomics differential expression | 9 Dec 2026 [`ab6ac80`, `main`](https://github.com/fgcz/prolfqua/commit/ab6ac80d9152a546e5bc551a1a7ae9c408b42c4e). The companion application reached [`ed8404d` on 7 Dec 2026](https://github.com/prolfqua/prolfquapp/commit/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6). |
| AlphaPeptStats | Python package and GUI for statistical analysis of proteomics data | 12 Nov 2025 [`2ba79d2`, `main`](https://github.com/MannLabs/alphapeptstats/commit/2ba79d2dd13d8864cd4086b1ec7991027e4d8e2d). Latest release [v0.7.2, 6 Nov 2025](https://github.com/MannLabs/alphapeptstats/releases/tag/v0.7.2). |
| PrePAIReD | The authors' modular preprocessing workflow | 8 Dec 2026 [`2d3d90c`, `main`](https://github.com/Ralser-lab/PrePAIReD/commit/2d3d90c35ba3d0d63c10f4f7ac137783771a7dac) |

AlphaPeptStats had over a year of inactivity on its public default branch at the time of this check. Its README still names the Mann Group as maintainer. We retired it from the active QPDA comparison and kept its historical reviews. AlphaPeptTools is a separate package and has its own review configuration. [AlphaPeptStats README](https://github.com/MannLabs/alphapeptstats#license) · [AlphaPeptTools documentation](https://mannlabs.github.io/alphapepttools/)

## What a reader cannot check

- The table gives no tool versions and no assessment date.
- It does not say how the tools or the capabilities were chosen, or who assessed them.
- Nine of the twelve rows restate features that the preprint's introduction lists as contributions of the authors' own tool.
- Workflow crosses combine capabilities outside a tool's scope with capabilities assessed as absent. The prolfqua column names the library and leaves the status of its companion application unclear. prolfquapp documents a YAML-configured, non-interactive differential-expression workflow that runs in Docker. [prolfquapp workflow at the checked commit](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#differential-expression-analysis-workflow-with-prolfquapp)
- A tick records that a capability exists. It does not say whether the capability is sound, for example whether imputation uses group labels before testing.

## What this repository does about each point

| In the table | Here |
| --- | --- |
| No versions or date | Every report names the commit it reviewed and the date |
| Selection and assessor not stated | The tool entries are public, and every report names the model, the harness and its version |
| Rows taken from one tool's feature list | One descriptive feature table for all tools, filled by the reviews with links to the code |
| Criteria defined by one architecture | Criteria come from external standards (rOpenSci) and from general properties: unbiasedness and provenance |
| Libraries marked down for workflow features | A standard that does not apply to the tool is NA, which is different from N |
| A tick with no evidence | Each verdict has a reason, links to the code at a pinned commit, the full agent session, and an adversary review |
