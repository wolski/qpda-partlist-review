# Report template: `report.md`

One file per tool × part. Adapted from the rOpenSci `run-package-review` report template (`Review_AI_<pass>`), as plain Markdown. The qpda package reads the YAML block. Fill the required fields, follow the omission rules for optional fields, and keep the keys and verdict values exactly as below. Fill every Markdown section and write "none" for sections without entries.

## YAML header

```yaml
---
title: "<tool> — <part title>: AI-assisted part review"
author: "<person accountable> (AI-assisted, <harness> <harness version> / <model>)"
date: <YYYY-MM-DD>
qpda:
  schema: 1
  kind: review
  tool: <tool id from the prompt>
  part: <part id from the prompt>
  components:
    - name: <component name from the prompt, including capitalisation>
      repository: <URL from the prompt>
      version: <tag or commit from the prompt>
      commit: <full commit SHA you actually checked out (git rev-parse HEAD)>
  harness: <e.g. claude-code 2.1.309 | pi 1.8.0>
  model: <model id>
  skill: qpda-review
  verdicts:
    - criterion: <criterion id, e.g. MIS-PRV-MARK>
      verdict: "✓" | "✗" | "not claimed"
      reason: "<one line>. See <N>."
  features:
    - label: <feature row label of the part, copied exactly from references/partlist.md>
      status: "found" | "not found" | "unclear"
      implementation: "<function, option or GUI action that offers it; leave out when not found>"
      evidence: "<pinned URL of the implementing code with #L anchors. Omit if unavailable for unclear or not found.>"
      documentation: "<pinned URL of the tool's documentation with #L anchors. Omit if unavailable for unclear or not found.>"
      note: "<only for unclear: why you could not decide>"
  new_features:
    - label: "<proposed neutral label for a feature no row covers>"
      implementation: "<function, option or GUI action>"
      evidence: "<pinned URL of the implementing code, with #L anchors>"
      documentation: "<pinned URL of the tool's documentation of it, with #L anchors>"
  defects:
    - summary: "<one line: what contradicts the documented design>"
      evidence: "<pinned URL with #L anchors>"
  not_run:
    - "<what could not be checked, and why>"
---
```

`features` has one entry per feature row of the part, in part-list order. `new_features` is an empty list (`new_features: []`) when every feature found has a row. `defects` is an empty list (`defects: []`) when none were noticed. Defects never change a verdict and are not part of the comparison table; they are reported to the tool's authors.

Verdict values, exactly one of:

- `"✓"`: the criterion is met; the details give the evidence
- `"✗"`: the tool claims this part but its documented design does not meet the criterion; the details give the evidence of what the design lacks
- `"not claimed"`: the tool does not claim the part, or the criterion concerns a capability the tool does not offer within the part

There is no "partial". If a criterion is half met, give ✗ and say in the reason what is met and what is not.

## Body sections

```markdown
# Prompt

> <the prompt, verbatim>

# Skill

qpda-review, from <repository URL of the skill if known, else "local plugin"> at <commit if known>.

# Method

- Components cloned: <name> at <commit>, ...
- Commands run, verbatim, with their exit status
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

<two or three sentences: what the part does in this tool and the overall picture of the verdicts>

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| <id> | ✓ | <one line>. See 1. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| <row label> | found | [<function or option>](<pinned code URL>), [documentation](<pinned URL>) |
| <row label> | not found | |
| <row label> | unclear | <what exists, and why undecided> |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| <label> | [<function or option>](<pinned URL>) |

# Details

## 1. <criterion id>: <short heading>

<one or two paragraphs: what you looked at and why it supports the verdict>

- [<label>](<GitHub blob URL at the checked-out commit, with #L line anchors>)
- [<label>](<URL>)

## 2. ...

# Defects noticed

- <code or a test that contradicts the documented design, with a pinned link; "none" if none were noticed>

# Not run

- <what was not checked, and why; "none" if everything was checked>
```

Rules for evidence links:

- Link to `https://github.com/<owner>/<repo>/blob/<commit SHA>/<path>#L<start>-L<end>`, using the full SHA you checked out, never a branch or tag name
- Take every line range from a line-numbered read of the file (`nl -ba`), never from memory
- Documentation pages count as evidence only if they are in the repository at that commit (vignettes, README, man pages, docs/)
- A test file counts as evidence that a behaviour is tested when its assertions cover that behaviour; tests are read, never run
