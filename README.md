# Quantitative Proteomics Downstream Analysis Comparison (QPDAC)

*An agentic, part-by-part comparison of analysis tools*

A comparison of quantitative proteomics downstream analysis (QPDA) tools, built from reviews instead of ticks. A QPDA tool takes quantification tables (precursor, peptide or protein) and returns a preprocessed matrix, differential-expression results, or both.

Each tool is reviewed one part at a time by an AI agent that reads the code at a pinned commit. A second model then tries to refute the review. A script assembles the reports into the comparison and a website.

## Why

Comparison tables of analysis tools are usually ticked by hand. A recent example is Supplementary Table 1 of the PrePAIReD preprint ([Lemke et al., bioRxiv 2026](https://www.biorxiv.org/content/10.64898/2026.11.27.769732v1)), discussed in [docs/negative_example.md](docs/negative_example.md). Such tables tend to share four problems:

- They give no tool versions, assessment date or assessor.
- Their rows come from the authors' own tool's feature list.
- They mark specialised libraries ✗ for workflow features the libraries never claim.
- A tick records that a feature exists, and says nothing about whether it is sound.

Here each cell of the comparison is backed by a review of one part of one tool at a pinned version, with links to the code, the full agent session, and an adversary review.

## How it works

The [part-list manifest](config/partlist.yaml) lists ten parts in display order: IO, Filtering, Normalisation, Missing values, Technical-effect correction, Summarisation, Differential expression, Transparency, Workflow and UI. Each part has feature rows and criteria ([docs/partlist.md](docs/partlist.md)).

Edit the corresponding YAML file under `config/parts/` to change a criterion, and [config/features.tsv](config/features.tsv) to change a feature row; the `part` column names its part. [config/feature_terms.tsv](config/feature_terms.tsv) links feature rows to PSI terms. `qpda sync` generates the public tables and the Markdown part list bundled with each skill. `make check` detects drift between the source and any generated copy. Reports identify criteria by ID and feature rows by their exact label.

The input for a tool is only its repositories, pinned versions and paper DOIs ([docs/tool-entry.md](docs/tool-entry.md)). A review fills in one part of the form:

- Feature rows record what the tool offers: found, with a link to the code and to the tool's documentation, not found, or unclear. They carry no verdict ([docs/features.md](docs/features.md)). A method without a row is proposed as a new row.
- Criteria are judged ✓, ✗ or "not claimed" ([docs/criteria.md](docs/criteria.md)). They come from the [rOpenSci statistical software standards](https://stats-devguide.ropensci.org/standards.html) and from two general properties: unbiasedness (are group labels used before testing?) and provenance (what does the output record about each value and step?). Reproducibility and uncertainty reporting are candidate families.

Reviews read the tool's code and never install or run it. They are written by the [qpda-review](skills/qpda-review/SKILL.md) skill from a fixed [prompt](prompts/review.md).

Adversary reviews are written by the [qpda-adversary-review](skills/qpda-adversary-review/SKILL.md) skill, also from a fixed [prompt](prompts/adversary_review.md). A report is never checked by the model that wrote it.

Citations, age and commit history of each tool are measured by a script (OpenAlex and git), so no submitter reports them.

The reasons behind these choices are collected in [docs/decisions.md](docs/decisions.md).

## Tools in scope

- Open source under an OSI licence, with source and tests public
- Input is quantification tables; output is a preprocessed matrix, differential-expression results, or both
- Bottom-up mass spectrometry, label-free or isobaric, DDA or DIA
- A version a review can pin: a git tag or commit. A release on CRAN, Bioconductor or PyPI is not required
- Any language and interface

Search engines, quantification from raw spectra or chromatograms, closed-source tools and affinity proteomics are out of scope. Summarisation of already quantified features into protein abundances is in scope.

## Contribute a review

1. Add or update `tools/<tool>.yaml` with the repositories, pinned versions and DOIs ([schema](docs/tool-entry.md)).
2. Run the review for every part. `qpda run` uses a fresh empty directory with your own agent configuration switched off ([docs/running.md](docs/running.md)):

   ```bash
   uv sync --group dev --group workflow --group docs
   .venv/bin/qpda run <tool> <part> --harness claude-code --model <model>
   .venv/bin/qpda run <tool> <part> --harness pi --model <provider>/<model>
   .venv/bin/snakemake -s workflow.smk -j 4 --resources qwen=1 deepseek=1 codex=2
   ```

   The Snakemake command discovers active tool entries and fills in missing reviews from Qwen, DeepSeek, and Codex. Run `make docs` to refresh the site.

3. Commit the reports with their session files, add the proposed feature rows to [config/features.tsv](config/features.tsv), and open a pull request. The [template](.github/pull_request_template.md) has the submission checklist.
4. Before merging, two people from outside the tool's team each add an adversary review, with its report and session file.

## Licences

- Skills, prompt templates and the Python package: [MIT](LICENSE)
- Documentation and reports: [CC BY 4.0](LICENSE-docs)
- The text in `standards/`: rOpenSci statistical software review book, [CC0-1.0](https://github.com/ropensci/statistical-software-review-book), commit 13acd72

## Development

```bash
uv sync --group dev --group workflow --group docs
make check
```
