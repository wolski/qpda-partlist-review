# Quantitative Proteomics Downstream Analysis Comparison (QPDAC)

*An agentic, part-by-part comparison of analysis tools*

QPDAC compares quantitative proteomics downstream analysis (QPDA) tools. A QPDA tool takes quantification tables (precursor, peptide or protein) and returns a preprocessed matrix, differential-expression results, or both. Tool papers usually compare such tools in a feature table ticked by hand, without versions or evidence ([an example](docs/negative_example.md)). Here every cell is backed by a code review that a reader can trace.

The comparison gives no overall score or ranking. It shows what a tool offers and whether its documented design is sound. Performance on data with known truth needs a benchmark, which this project does not provide.

Site: <https://fgcz-ms.uzh.ch/public/qpda-partlist-review/>

## How a review works

- One agent run reviews one of ten [parts](config/parts.tsv) of one tool, from IO to UI, at a pinned commit
- The prompt holds everything the agent reads: the task, the review skill, the part's standards and feature rows, the text of its rOpenSci standards, the report template. It is the same for every model
- The agent reads a read-only copy of the code. It never installs or runs it, and has no network
- [Feature rows](config/features.tsv) record what the tool offers, with links to code and documentation, and carry no verdict
- Each [standard](config/standards.tsv) of the part is judged on its own, Y, N or NA, as rOpenSci's srr compliance assessment does. Standards come from the [rOpenSci statistical software standards](https://stats-devguide.ropensci.org/standards.html) and from QPDA's own on unbiasedness and provenance; [config/part_standards.tsv](config/part_standards.tsv) assigns them to parts
- Several models review each part; a different model then tries to refute each review
- Citations and repository history are measured by a script (OpenAlex and git)

The reasons behind these choices: [docs/decisions.md](docs/decisions.md).

## Tools in scope

- Open source under an OSI licence, with source and tests public
- Bottom-up mass spectrometry, label-free or isobaric, DDA or DIA
- A version a review can pin: a git tag or commit; no CRAN, Bioconductor or PyPI release needed
- Any language and interface

Out of scope: search engines, quantification from raw spectra or chromatograms, closed-source tools and affinity proteomics.

## Configuration

Each tool has one [tool entry](docs/tool-entry.md): repositories, pinned versions, papers.

- In the comparison and the review grid ([tools/](tools/)): [AlphaPeptTools](tools/alphapepttools.yaml), [DAPAR + ProStaR](tools/dapar.yaml), [DEprot](tools/deprot.yaml), [mSMU](tools/msmu.yaml), [PIMMS](tools/pimms.yaml), [prolfqua + prolfquapp](tools/prolfqua.yaml), [ProteoBridge](tools/proteobridge.yaml), [ProteoPy](tools/proteopy.yaml)
- Reviewed, outside the current grid ([tools/archived/](tools/archived/)): [AlphaPeptStats](tools/archived/alphapeptstats.yaml), [DEP](tools/archived/dep.yaml), [directLFQ](tools/archived/directlfq.yaml), [MS-DAP](tools/archived/msdap.yaml), [MSstats + MSstatsTMT](tools/archived/msstats.yaml), [NormalyzerDE](tools/archived/normalyzerde.yaml), [Pirat](tools/archived/pirat.yaml), [PrePAIReD](tools/archived/prepaired.yaml), [proBatch](tools/archived/probatch.yaml), [ProteinBatcher](tools/archived/proteinbatcher.yaml), [QFeatures](tools/archived/qfeatures.yaml)

Their reports stay in the review rounds. Moving an entry between the two folders adds it to the grid and the site or takes it out; nothing is deleted.

| File | What it sets |
| --- | --- |
| [config/review-grid.yaml](config/review-grid.yaml) | Reviewing models and the order of the adversary ring, tools to review, timeout |
| [config/parts.tsv](config/parts.tsv) | The ten parts, in display order |
| [config/schema.sql](config/schema.sql) | Declares every table below: columns, primary and foreign keys, allowed values |
| [config/standards.tsv](config/standards.tsv) | Every standard a review judges: source (rOpenSci or QPDA), label, and the line of its text, in our copy of the rOpenSci book or in config/qpda-standards.md |
| [config/qpda-standards.md](config/qpda-standards.md) | Text of QPDA's own standards, structured like the rOpenSci chapters |
| [config/part_standards.tsv](config/part_standards.tsv) | Which standards each part is judged on, in review order |
| [config/features.tsv](config/features.tsv) | Feature rows of all parts; [config/feature_terms.tsv](config/feature_terms.tsv) links them to PSI terms |
| [config/partlist.yaml](config/partlist.yaml) | Pinned rOpenSci standards source and the PSI vocabulary |
| [prompts/review.md](prompts/review.md), [prompts/adversary_review.md](prompts/adversary_review.md) | Task templates of the two prompts |
| [skills/qpda-review/](skills/qpda-review/SKILL.md), [skills/qpda-adversary-review/](skills/qpda-adversary-review/SKILL.md) | Instructions inlined into every prompt |
| [workflow.smk](workflow.smk) | Schedules reviews and adversary reviews |

Every load builds an SQLite database from [config/schema.sql](config/schema.sql) and the tables, so each key and allowed value is checked; the viewer shows the tables under **Tables**. `qpda sync` renders the skill references and the standards pages from them; `make check` fails on drift.

## Run a review round

```bash
uv sync --group dev --group workflow --group docs
make round ROUND=<round folder>                              # link reviews to the round
.venv/bin/snakemake -s workflow.smk -n                       # what would run
.venv/bin/snakemake -s workflow.smk -j 4 --resources qwen=1 deepseek=1 codex=2
.venv/bin/qpda snapshot                                      # the round as one zip, sessions included
make docs                                                    # the site, in build/site/
```

Snakemake runs the missing reviews of every tool in `tools/` with the models in [config/review-grid.yaml](config/review-grid.yaml). Reviews are not committed: each review round is a folder outside git, linked as `reviews` (`make round ROUND=<folder>`), and the site offers each round as a zip. Single runs, adversary reviews, rounds and the site: [docs/running.md](docs/running.md).

## Contribute a review

1. Add or update `tools/<tool>.yaml` ([tool entry](docs/tool-entry.md))
2. Run every part with `qpda run` ([docs/running.md](docs/running.md))
3. Add the proposed feature rows to [config/features.tsv](config/features.tsv) and open a pull request; the [template](.github/pull_request_template.md) has the checklist
4. Before merging, two people from outside the tool's team each add an adversary review

## Licences

- Skills, prompt templates and the Python package: [MIT](LICENSE)
- Documentation and reports: [CC BY 4.0](LICENSE-docs)
- The text in `standards/`: Mark Padgham, Noam Ross et al., rOpenSci Statistical Software Peer Review, v0.3 (commit 13acd72), [doi:10.5281/zenodo.5556755](https://doi.org/10.5281/zenodo.5556755), [CC0-1.0](https://github.com/ropensci/statistical-software-review-book)

## Development

```bash
uv sync --group dev --group workflow --group docs
make check
```
