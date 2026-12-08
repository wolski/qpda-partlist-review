# Tool entry

A tool entry, `tools/<tool>.yaml`, tells a review what to clone and which papers to count citations for. It says nothing about what the tool can do. The reviews find that out and fill the [feature rows](features.md) with links to the code.

```yaml
schema: 1
tool: <id, lowercase, e.g. prolfqua>
title: <display name, e.g. prolfqua + prolfquapp>
components:
  - name: <component name>
    repository: <public git URL>
    version: <tag or full commit SHA>
    licence: <SPDX identifier>
    language: <R | Python | ...>
papers:
  - doi: <DOI of a paper describing the tool>
```

A tool can have several components, for example a library and the application built on it. Every component is cloned for every part, and the review works out which of them implement the part.

`version` is a tag or a full commit SHA. A branch name moves, so a review of a branch could not be repeated.

Take the licence from the package metadata (DESCRIPTION, pyproject.toml or the LICENSE file). GitHub's licence detection reports NOASSERTION for most R packages.

Citations, age and commit history are measured by `qpda profile` and written to `tools/<tool>.profile.json`. They are never entered by hand.
