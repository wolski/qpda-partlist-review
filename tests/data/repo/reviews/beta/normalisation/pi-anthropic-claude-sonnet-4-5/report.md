---
title: "beta — Normalisation: AI-assisted part review"
author: "B. Reviewer (AI-assisted, pi 1.8.0 / anthropic/claude-sonnet-4-5)"
date: 2026-12-06
qpda:
  schema: 1
  kind: review
  tool: beta
  part: normalisation
  components:
    - name: betapy
      repository: https://example.org/beta/betapy
      version: "2.0"
      commit: b2c3d4e5f60718293a4b5c6d7e8f901234567890
  harness: pi 1.8.0
  model: anthropic/claude-sonnet-4-5
  skill: qpda-review
  verdicts:
    - standard: G1.0
      verdict: "N"
      reason: "No reference for the median method | other. See 1."
    - standard: G1.3
      verdict: "N"
      reason: "No reference for the median method | other. See 1."
    - standard: NRM-PRV-RAW
      verdict: "Y"
      reason: "Raw values are kept in a separate layer. See 2."
  features:
    - label: choice among several normalisation methods
      status: "found"
      implementation: normalize(method=...)
      evidence: https://example.org/beta/betapy/blob/b2c3d4e5f60718293a4b5c6d7e8f901234567890/betapy/normalize.py#L1-L50
      documentation: https://example.org/beta/betapy/blob/b2c3d4e5f60718293a4b5c6d7e8f901234567890/README.md#L3-L8
    - label: median centring
      status: "found"
      implementation: normalize(method="median")
      evidence: https://example.org/beta/betapy/blob/b2c3d4e5f60718293a4b5c6d7e8f901234567890/betapy/normalize.py#L12-L18
      documentation: https://example.org/beta/betapy/blob/b2c3d4e5f60718293a4b5c6d7e8f901234567890/README.md#L3-L8
  not_run: []
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: beta
> Part: normalisation
> Components, each to be cloned at the given version:
> - betapy: https://example.org/beta/betapy at 2.0
>
> Write the report to ./report.md in the current directory.
