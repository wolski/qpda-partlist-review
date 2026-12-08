# Tool entry: `tools/<tool>.yaml`

The tool entry is the input of a review: what to clone, and which papers to count citations of. Nothing else. What the tool offers is found by the reviews, which fill the part list's feature table with links to the code; see [features.md](features.md).

```yaml
schema: 1
tool: <id, lowercase, e.g. prolfqua>
title: <display name, e.g. prolfqua + prolfquapp>
components:
  - name: <component name>
    repository: <public git URL>
    version: <tag or full commit SHA>
    licence: <SPDX, read from DESCRIPTION / pyproject / LICENSE, not from GitHub's detection>
    language: <R | Python | ...>
papers:
  - doi: <DOI of a paper describing the tool>
```

Rules:

- Every component is cloned for every part; the review finds which implement it
- `version` is a tag or a full commit SHA, never a branch
- Licence comes from the package metadata, because GitHub's detection reports NOASSERTION for most R packages
- Tool profile (citations, age, commit history) is measured by `qpda profile`, never written here
