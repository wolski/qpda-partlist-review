# Tool entry

A tool entry, `tools/<tool>.yaml`, defines the comparison scope, tells `qpda clone` what to check out and lists the papers to count citations for. The reviews fill the [feature rows](https://github.com/wolski/qpda-partlist-review/blob/main/config/features.tsv) with links to the code.

```yaml
schema: 1
tool: <id, lowercase, e.g. prolfqua>
title: <display name, e.g. prolfqua + prolfquapp>
excluded_parts: [normalisation]  # optional; omit these parts from the comparison and scores
components:
  - name: <component name>
    repository: <public git URL>
    version: <tag or full commit SHA>
    licence: <SPDX identifier>
    language: <R | Python | ...>
    parts: [io]  # optional; part IDs that receive this repository
papers:
  - doi: <DOI of a paper describing the tool>
```

A tool can have several components, for example a library and the application built on it. Omit `parts` to include a repository in every review for that tool. Use `parts` to include it only in the listed part reviews. AlphaPeptTools includes AlphaBase in its IO review so the reviewer can trace the readers called by AlphaPeptTools. Each part needs at least one repository.

Use `excluded_parts` with IDs from the [part list](https://github.com/wolski/qpda-partlist-review/blob/main/config/partlist.yaml) when an entire category falls outside the tool's scope. The export marks those parts out of scope and omits their findings from the comparison and scores. The review grid skips those parts; a single review can still be run by naming its report. Reports already written for them stay available at their original URLs. Omit `excluded_parts` to include every part in the comparison.

Open **Tool configurations** in the comparison viewer, then select a tool to see its current setup and its YAML. Individual reports record the repositories and commits used for that run.

Entries under `tools/archived/` are reviewed tools outside the current review grid. Their reports stay in `reviews/` and off the site; moving the entry back to `tools/` returns the tool to the grid and the site.

`version` is a tag or a full commit SHA. A branch name moves, so a review of a branch could not be repeated.

Take the licence from the package metadata (DESCRIPTION, pyproject.toml or the LICENSE file). GitHub's licence detection reports NOASSERTION for most R packages.

## Repository statistics

`qpda profile` writes `tools/<tool>.profile.json` for the **Repository stats** tab. The workflow refreshes it when the tool entry or profiler changes. Each row describes one repository at its configured pin.

- **Commit dates and AI attribution** use author dates from Git history reachable at the pin. The first AI date links to the earliest recognized attribution trailer. “None found” means the scan found no such trailer in the reachable commit messages.
- **Source LOC** counts nonblank tracked source lines, excluding common test, documentation, example, data and vendored directories and full-line `#` or `//` comments.
- **CI** counts recognized tracked configuration files. **Test coverage** gives a line-coverage percentage from a tracked Cobertura report, Codecov for the pinned commit, or a successful GitHub Actions coverage job at that commit when `gh` is available. The linked job identifies the environment for that result. An unavailable report leaves the percentage unknown. The profiler inspects files and published reports without running the reviewed code.
- The Overview page shows OpenAlex citation counts for each configured paper.
