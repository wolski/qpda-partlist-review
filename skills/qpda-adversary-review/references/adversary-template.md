# Adversary review template: `adversary.qmd`

One file per checked report. The YAML block is machine-read by the qpda package: keep the keys and values exactly as below.

## YAML header

```yaml
---
title: "<tool> — <part title>: adversary review"
author: "<person accountable> (AI-assisted, <harness> <harness version> / <model>)"
date: <YYYY-MM-DD>
format:
  html:
    toc: true
    embed-resources: true
execute:
  eval: false
qpda:
  schema: 1
  kind: adversary
  tool: <tool id>
  part: <part id>
  reviewed_report:
    harness: <harness of the checked report>
    model: <model of the checked report>
  harness: <your harness and version>
  model: <your model id>
  skill: qpda-adversary-review
  prompt_check: "passed" | "failed"
  verdict_checks:
    - criterion: <criterion id from the report>
      outcome: "confirmed" | "disputed"
      reason: "<one line>. See <N>."
  feature_checks:
    - label: <label of a found feature or a new feature in the report>
      outcome: "confirmed" | "false claim" | "duplicate" | "not checked"
      reason: "<one line>. See <N>."
  not_run:
    - "<what could not be checked, and why>"
---
```

Outcome values:

- verdict checks: `"confirmed"` when the evidence at the pinned commit supports the report's verdict; `"disputed"` when it does not, or when the session shows the reviewer never looked at the cited evidence
- feature checks: `"confirmed"` when the method exists at the pinned commit and does what the label says; `"false claim"` when it does not; `"duplicate"` when a proposed new feature is covered by an existing row; `"not checked"` only with a reason in Not run

## Body sections

```markdown
# Prompt

> <the prompt, verbatim>

# Method

- Components cloned: <name> at <commit>
- Session read: <what the session shows was read or run, in one list>
- Prompt check: <passed/failed, quoted from input/prompt_check.txt>

# Headline

<two or three sentences: how many verdicts confirmed and disputed, how many false feature claims>

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |

# Details

## 1. <criterion id or feature label>: <short heading>

<what you checked, what you found, why it confirms or disputes>

- [<label>](<GitHub blob URL at the pinned commit with #L anchors>)

# Not run

- <...>
```
