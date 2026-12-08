# Tool entry: `tools/<tool>.yaml`

The tool entry is the submitter's declaration: which components make up the tool, which parts each claims, and which features (methods) it offers per part. Features are given, not judged: they carry no ✓/✗ verdict. Adversary reviewers check them for false claims, and a declared method that does not exist at the pinned version blocks the merge.

```yaml
schema: 1
tool: <id, lowercase, e.g. prolfqua>
title: <display name, e.g. prolfqua + prolfquapp>
declared_by: <name (relation to the tool: author | contributor | user | competitor)>
date: <YYYY-MM-DD>
components:
  - name: <component name>
    repository: <public git URL>
    version: <tag or full commit SHA>
    licence: <SPDX, read from DESCRIPTION / pyproject / LICENSE, not from GitHub's detection>
    language: <R | Python | ...>
papers:
  - doi: <DOI of a paper describing the tool>
parts:
  <part id from partlist.yaml>:
    claimed: true | false
    components: [<component names that implement this part>]
    documentation:
      - <URL of the documentation for this part, at the pinned version>
    features:
      - label: <a feature label from partlist.yaml, or a new label>
        implementation: <function, option or module name in the tool>
        evidence: <URL at the pinned version, with #L anchors where possible>
```

Rules:

- Every part id in `partlist.yaml` appears, with `claimed: false` and no features when the tool does not offer it
- Prefer the feature labels in `partlist.yaml`; a new label is allowed and is collected in `docs/term_requests.md`
- Evidence URLs point at the pinned version (`blob/<tag or SHA>/...`), never at a branch
- Licence comes from the package metadata, because GitHub's detection reports NOASSERTION for most R packages
