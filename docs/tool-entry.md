# Tool entry

A tool entry, `tools/<tool>.yaml`, defines the comparison scope, tells `qpda clone` what to check out and lists the papers to count citations for. The reviews fill the [feature rows](https://github.com/wolski/qpda-partlist-review/blob/main/config/features.tsv) with links to the code.

```yaml
schema: 2
tool: <id, lowercase, e.g. prolfqua>
title: <display name, e.g. prolfqua + prolfquapp>
chapters: [general, regression, qp]  # the chapters the tool is reviewed in; general is required
excluded_sections: [QP10]  # optional; reviewed, but left out of the tool's scores
components:
  - name: <component name>
    repository: <public git URL>
    version: <tag or full commit SHA>
    licence: <SPDX identifier>
    language: <R | Python | ...>
    sections: [QP1]  # optional; read only in runs that cover these sections
papers:
  - doi: <DOI of a paper describing the tool>
```

`chapters` lists the chapters of standards the tool is reviewed in, from [config/chapters.tsv](https://github.com/wolski/qpda-partlist-review/blob/main/config/chapters.tsv): `general` for every tool, and `eda`, `regression`, `unsupervised` and `qp` where they fit, as an rOpenSci package chooses its categories. A chapter fits when the tool's README, documentation or exported functions at the pinned version show it does that work: summaries, QC or exploratory plots (`eda`); a model the user specifies through the API, by a formula, a design matrix or a list of covariates (`regression`; fixed group comparisons do not count, even when a linear model is fitted underneath); dimensionality reduction such as PCA, or clustering (`unsupervised`). A README that is silent is no evidence against a chapter. The tool gets every run of these chapters ([config/runs.tsv](https://github.com/wolski/qpda-partlist-review/blob/main/config/runs.tsv)).

`excluded_sections` lists sections, from [config/sections.tsv](https://github.com/wolski/qpda-partlist-review/blob/main/config/sections.tsv), that fall outside the tool's scope, for example QP10 UI for a library without an interface. The reviewing agents never see it: they judge every standard of every section. The viewer shows the verdicts of excluded sections marked as excluded and leaves them out of the tool's scores.

A tool can have several components, for example a library and the application built on it. Omit `sections` to include a repository in every review for that tool. Use `sections` to include it only in the runs that cover the listed sections. AlphaPeptTools includes AlphaBase in its data preparation run, which covers QP1 IO, so the reviewer can trace the readers called by AlphaPeptTools. Each run needs at least one repository.

Open **Tool configurations** in the comparison viewer, then select a tool to see its current setup and its YAML. Individual reports record the repositories and commits used for that run.

Entries under `tools/archived/` are reviewed tools outside the current review grid. Their reports stay in the round that reviewed them and off the site; moving the entry back to `tools/` reviews the tool again in the current round and returns it to the site.

`version` is a tag or a full commit SHA. A branch name moves, so a review of a branch could not be repeated.

Take the licence from the package metadata (DESCRIPTION, pyproject.toml or the LICENSE file). GitHub's licence detection reports NOASSERTION for most R packages.

## Repository statistics

`qpda profile` writes `tools/<tool>.profile.json` for the **Repository stats** tab. The workflow refreshes it when the tool entry or profiler changes. Each row describes one repository at its configured pin.

- **Commit dates and AI attribution** use author dates from Git history reachable at the pin. The first AI date links to the earliest recognized attribution trailer. “None found” means the scan found no such trailer in the reachable commit messages.
- **Source LOC** counts nonblank tracked source lines, excluding common test, documentation, example, data and vendored directories and full-line `#` or `//` comments.
- **CI** counts recognized tracked configuration files. **Test coverage** gives a line-coverage percentage from a tracked Cobertura report, Codecov for the pinned commit, or a successful GitHub Actions coverage job at that commit when `gh` is available. The linked job identifies the environment for that result. An unavailable report leaves the percentage unknown. The profiler inspects files and published reports without running the reviewed code.
- The Overview page shows OpenAlex citation counts for each configured paper.
