# Changelog

## 0.1.0

- Add 36 feature rows merged from the reviews' proposals, e.g. removal of contaminants and decoys, exclusion of shared peptides, median roll-up, directLFQ, multiple imputation, permutation tests and a machine-readable processing record. Three are marked: feature mean or median imputation and imputation within groups (unsafe), and the minimum-intensity threshold (disputed).
- Mark feature rows whose method is disputed or unsafe for the test that follows, e.g. per-group detection filters and constant imputation, with a caution and references; the features guide, the Comparison and the Parts catalog show the mark.
- Retire the group-label criteria of normalisation and summarisation (NRM-UNB-LABELS, SUM-UNB-LABELS) into disputed feature rows. Existing reports keep their verdicts on the two, which no longer count towards any score.
- Publish the pinned copy of the rOpenSci standards that reviewers read as three guide pages, and link every cited standard there, from the criteria guide, the QPDA standards page and the Comparison, instead of the live rOpenSci site.
- Add the QPDA standards page: for each of the 18 criteria without an rOpenSci standard, why it matters, what typically earns a ✗, and references. The criteria guide and the Comparison link each such criterion to it.
- Rename seven more criteria so their titles state what a ✓ asserts, e.g. "Calibrated and reported uncertainty" and "Recorded input provenance".
- Name each group-label criterion by the property a ✓ asserts, e.g. "Filtering without group labels, or with their effect accounted for", so a green mark always means the desirable outcome.
- Comparison lists tools as rows and criteria as columns, with the part's overall share; click a column heading to order the tools by name, overall share or one criterion. Reasons open per criterion below the table.
- The comparison is now a TypeScript viewer at the site root, built like the apb-studio viewers: Overview heatmap with a model filter, Comparison per part with expandable reasons, a sortable Reviews table, Tool configurations with highlighted YAML, and the Parts catalog. Each view and selection has its own address.
- `qpda export` writes the comparison as data, `qpdac.json`, described by `schema/qpdac.schema.json`; the export carries the scores, and the viewer computes none.
- `qpda publish` writes the viewer, the export and the guides into one folder for a plain file server, and `qpda view` serves it; `qpda deploy` copies that folder. Guides and report pages move from the site root to `docs/`.
- Remove `qpda assemble` and the Markdown pages for Overview, Comparison, Tool configurations and Parts catalog. The site no longer serves raw YAML files; the viewer shows them.
- Show the Overview as a heatmap of the share of criteria met, with counts on hover, summary tiles, citation counts per tool, and part headings that link to their Comparison tabs (contributed by Jonas Grossmann).
- Limit the comparison to AlphaPeptTools, DAPAR + ProStaR, DEprot, mSMU, PIMMS, prolfqua + prolfquapp, ProteoBridge and ProteoPy for the first outreach round; DEP, directLFQ, MS-DAP, MSstats, NormalyzerDE, Pirat, PrePAIReD, proBatch, ProteinBatcher and QFeatures move to `tools/archived/`.
- Leave review pages of archived tools off the site.
- Let a tool entry exclude whole parts with `excluded_parts`; Overview and Comparison mark them out of scope, and the review grid skips them.
- The criteria page links each standard code to its definition in the rOpenSci review guide and explains the code prefixes.
- Both review skills use a single Markdown part list generated from the same source as the public tables.
- The website configuration, assembled comparison and HTML build now live under `docs/`.
- The review grid and part-list manifest now live under `config/`, with one YAML file per part.
- Validate component pins and adversary coverage before saving new reports, and show unchecked items in archived reports.
- Display containerised non-interactive workflow execution as one PrePAIReD row.
- Show verdict reasons in a collapsed section within each part tab, with reports and defects in Review details.
- Add a top-level Overview with per-model checkmark counts and an All models tab showing checkmarks out of recorded verdicts.
- Link the FGCZ logo to Bioinformatics Services in the site footer alongside the ETH Zurich, University of Zurich, and SIB logos.
- Add ProteoBridge to the tool configurations with pinned apb2, apb-fasta, and apb-catalog repositories.
- Show per-paper OpenAlex citations on Overview and count CI configuration files in Repository stats.
- Let Qwen and DeepSeek reviews run in parallel with one job per local endpoint.
- Show one tool per row in Overview, ordered by checkmark share across all models and by checkmark count in individual model tabs.
- Add PrePAIReD to the tool configurations.
- Give review runs exact feature labels and adversary runs the exact report identity and check list used by validation.
- Discover new tools automatically and run their missing Qwen, DeepSeek, and Codex reviews by default.
- Show Quantitative Proteomics Downstream Analysis Comparison (QPDAC) in the site header and browser title. Overview opens with the italic QPDAC introduction, and Comparison and Tool configurations open directly with their content.
- Show readable criterion names alongside their review IDs and label links to individual rOpenSci Statistical Software Standards.
- Tighten the spacing below the navigation on Overview, Comparison and Tool configurations.
- Link criteria in both review skills to the exact lines of their bundled rOpenSci standards.
