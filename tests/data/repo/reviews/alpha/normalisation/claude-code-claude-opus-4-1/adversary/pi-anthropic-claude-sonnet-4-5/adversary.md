---
title: "alpha — Normalisation: adversary review"
author: "C. Checker (AI-assisted, pi 1.8.0 / anthropic/claude-sonnet-4-5)"
date: 2026-12-07
qpda:
  schema: 1
  kind: adversary
  tool: alpha
  part: normalisation
  reviewed_report:
    harness: claude-code 2.1.309
    model: claude-opus-4-1
  harness: pi 1.8.0
  model: anthropic/claude-sonnet-4-5
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - standard: G1.0
      outcome: "confirmed"
      reason: "References present. See 1."
    - standard: G1.3
      outcome: "confirmed"
      reason: "References present. See 1."
    - standard: NRM-PRV-RAW
      outcome: "disputed"
      reason: "Raw values are kept in slot raw. See 2."
    - standard: NRM-UNC-REPORT
      outcome: "confirmed"
      reason: "No uncertainty in this part. See 3."
  feature_checks:
    - label: median centring
      outcome: "confirmed"
      reason: "normalise(method = 'median') exists. See 4."
    - label: robust z-score
      outcome: "false claim"
      reason: "No robscale method at v1.2.0. See 5."
  not_run:
    - "none"
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: alpha
> Part: normalisation
> Components, each to be cloned at the given version:
> - alphalib: https://example.org/alpha/alphalib at v1.2.0
> - alphaapp: https://example.org/alpha/alphaapp at 0123456789abcdef0123456789abcdef01234567
>
> Inputs in ./input/: report.md, session.jsonl, prompt_check.txt.
>
> Write your review to ./adversary.md in the current directory.
