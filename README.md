# qpda-partlist-review

Part-by-part, adversarially reviewed comparison of quantitative proteomics downstream analysis (QPDA) tools: software that takes quantification tables (precursor, peptide or protein) and returns a preprocessed matrix, differential-expression results, or both.

Tool authors review their own tools one part at a time with the agent skills in this repository. Reviewers from outside each tool's team check those reviews adversarially. A script assembles the merged reports into a comparison table.

## Why

Comparison tables of analysis tools are usually ticked by hand. A recent example is Supplementary Table 1 of the PrePAIReD preprint ([Lemke et al., bioRxiv 2026](https://www.biorxiv.org/content/10.64898/2026.11.27.769732v1)); see [docs/negative_example.md](docs/negative_example.md). Such tables tend to share four problems:

- No tool versions, assessment date or assessor
- Rows derived from the authors' own tool's feature list
- Specialised libraries marked ✗ for workflow features they never claim
- A tick records that a feature exists, not whether it is sound

This repository replaces the tick with a review: one part, one tool, a pinned version, evidence links, the full agent session, and an adversary review.

## How it works

- **Partlist:** ten parts (IO, Filtering, Normalisation, Missing values, Technical-effect correction, Summarisation, Differential expression, Transparency, Workflow, UI); see [docs/partlist.md](docs/partlist.md)
- **The part list is the form, the review fills it:** the input per tool is only its repositories, pinned versions and paper DOIs ([docs/tool-entry.md](docs/tool-entry.md)). Each review returns its part filled in: every feature row found or not found, linked to the code at the pinned commit, and every criterion judged
- **Features are found, not judged:** tool-agnostic rows per part ([docs/features.md](docs/features.md)), following the [PSI-Quant-CV](https://github.com/HUPO-PSI/PSI-Quant-CV) vocabulary once released. Adversary reviewers check found features for false claims. A feature without a row is proposed as a new row in the pull request; once merged it joins the form for every tool
- **Criteria are judged:** ✓, ✗ or "not claimed" per criterion, never "partial"; see [docs/criteria.md](docs/criteria.md)
  - Standards: [rOpenSci statistical standards](https://stats-devguide.ropensci.org/standards.html)
  - Unbiasedness: group labels used before testing
  - Provenance: per-value and per-step records
  - Reproducibility and uncertainty reporting: candidate families
- **Reviews read, they never run:** the tool's code is cloned and read; nothing is installed or executed
- **One review = one part of one tool**, written by the [qpda-review](skills/qpda-review/SKILL.md) skill from a fixed [prompt](prompts/review.md)
- **Adversary review** by the [qpda-adversary-review](skills/qpda-adversary-review/SKILL.md) skill, from a fixed [prompt](prompts/adversary_review.md)
- **Tool profile** measured by the script, never reported by the submitter: citations (OpenAlex), age and commit history (git)

## Tools in scope

- Open source (OSI licence), with source and tests public
- Input: quantification tables; output: a preprocessed matrix, DE results, or both
- Bottom-up MS, label-free or isobaric, DDA or DIA
- A version a review can pin: a git tag or commit (no CRAN, Bioconductor or PyPI requirement)
- Any language and interface
- Out of scope: search engines and quantifiers, closed-source tools, affinity proteomics

## Contribute a review

1. Add or update `tools/<tool>.yaml`: repositories, pinned versions, DOIs ([schema](docs/tool-entry.md))
2. Run the review for every part; `qpda run` uses a fresh empty directory with the reviewer's user context switched off ([docs/running.md](docs/running.md)):

   ```bash
   uv sync --group dev --group workflow --group docs
   .venv/bin/qpda run <tool> <part> --harness claude-code --model <model>
   .venv/bin/qpda run <tool> <part> --harness pi --model <provider>/<model>
   .venv/bin/snakemake -s workflow.smk -j 4 --resources local_gpu=1   # all tools, parts and models in config.yaml
   ```

3. Commit the reports and their session files (native format), add proposed new feature rows to `partlist.yaml`, then open a pull request; the [template](.github/pull_request_template.md) carries the submission checklist
4. Two adversary reviews by people outside the tool's team, each with its own report and session file, are required before merging

## Licences

- Skills, prompt templates and the Python package: [MIT](LICENSE)
- Documentation and reports: [CC BY 4.0](LICENSE-docs)
- `standards/` text: rOpenSci statistical software review book, [CC0-1.0](https://github.com/ropensci/statistical-software-review-book), commit 13acd72

## Development

```bash
uv sync --group dev --group workflow --group docs
make check
```
