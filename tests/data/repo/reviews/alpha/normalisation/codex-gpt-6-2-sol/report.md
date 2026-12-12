---
title: "alpha — Normalisation: AI-assisted part review"
author: "D. Reviewer (AI-assisted, codex / gpt-6.2-sol)"
date: 2026-12-08
qpda:
  schema: 2
  kind: review
  tool: alpha
  run: normalisation
  components:
    - name: alphalib
      repository: https://example.org/alpha/alphalib
      version: v1.2.0
      commit: a1b2c3d4e5f60718293a4b5c6d7e8f9012345678
    - name: alphaapp
      repository: https://example.org/alpha/alphaapp
      version: "0123456789abcdef0123456789abcdef01234567"
      commit: "0123456789abcdef0123456789abcdef01234567"
  harness: codex
  model: gpt-6.2-sol
  skill: qpda-review
  verdicts:
    - standard: QP1.0
      verdict: "Y"
      reason: "The vignette cites a reference per method. See 1."
    - standard: QP1.1
      verdict: "Y"
      reason: "The vignette cites a reference per method. See 1."
    - standard: QP1.2
      verdict: "Y"
      reason: "normalise() returns a new layer and keeps the input. See 2."
    - standard: QP1.3
      verdict: "NA"
      reason: "No uncertainty is reported for normalisation. See 3."
  features:
    - label: choice among several normalisation methods
      status: "unclear"
      implementation: normalise(method = ...)
      note: "The method argument exists but no documentation lists its values."
    - label: median centring
      status: "not found"
  defects:
    - summary: "normalise(method = \"median\") drops samples that are all NA without a warning"
      evidence: "https://example.org/alpha/alphalib/blob/a1b2c3d4e5f60718293a4b5c6d7e8f9012345678/R/normalise.R#L12-L14"
      standard: QP1.0
    - summary: "The documented default method differs from the one in the code"
      evidence: "Rscript -e 'formals(alphalib::normalise)$method' prints \"mean\""
  not_run:
    - "none"
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: alpha
> Part: normalisation
> Components, each to be cloned at the given version:
> - alphalib: https://example.org/alpha/alphalib at v1.2.0
> - alphaapp: https://example.org/alpha/alphaapp at 0123456789abcdef0123456789abcdef01234567
>
> Write the report to ./report.md in the current directory.

# Headline

Synthetic Codex report for tests.
