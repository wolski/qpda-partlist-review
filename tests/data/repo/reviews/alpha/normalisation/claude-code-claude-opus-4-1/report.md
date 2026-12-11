---
title: "alpha — Normalisation: AI-assisted part review"
author: "A. Reviewer (AI-assisted, claude-code 2.1.309 / claude-opus-4-1)"
date: 2026-12-05
qpda:
  schema: 1
  kind: review
  tool: alpha
  part: normalisation
  components:
    - name: alphalib
      repository: https://example.org/alpha/alphalib
      version: v1.2.0
      commit: a1b2c3d4e5f60718293a4b5c6d7e8f9012345678
    - name: alphaapp
      repository: https://example.org/alpha/alphaapp
      version: "0123456789abcdef0123456789abcdef01234567"
      commit: "0123456789abcdef0123456789abcdef01234567"
  harness: claude-code 2.1.309
  model: claude-opus-4-1
  skill: qpda-review
  verdicts:
    - standard: G1.0
      verdict: "Y"
      reason: "Each method cites a primary reference. See 1."
    - standard: G1.3
      verdict: "Y"
      reason: "Each method cites a primary reference. See 1."
    - standard: NRM-PRV-RAW
      verdict: "N"
      reason: "Raw values are overwritten. See 2."
    - standard: NRM-UNC-REPORT
      verdict: "NA"
      reason: "Normalisation reports no uncertainty. See 3."
  features:
    - label: choice among several normalisation methods
      status: "found"
      implementation: 'normalise(method = "median" | "robscale")'
      evidence: https://example.org/alpha/alphalib/blob/a1b2c3d4e5f60718293a4b5c6d7e8f9012345678/R/normalise.R#L1-L50
      documentation: https://example.org/alpha/alphalib/blob/a1b2c3d4e5f60718293a4b5c6d7e8f9012345678/vignettes/normalise.Rmd#L5-L9
    - label: median centring
      status: "found"
      implementation: normalise(method = "median")
      evidence: https://example.org/alpha/alphalib/blob/a1b2c3d4e5f60718293a4b5c6d7e8f9012345678/R/normalise.R#L10-L20
      documentation: https://example.org/alpha/alphalib/blob/a1b2c3d4e5f60718293a4b5c6d7e8f9012345678/vignettes/normalise.Rmd#L5-L9
  new_features:
    - label: robust z-score
      implementation: normalise(method = "robscale")
      evidence: https://example.org/alpha/alphalib/blob/a1b2c3d4e5f60718293a4b5c6d7e8f9012345678/R/normalise.R#L30-L40
      documentation: https://example.org/alpha/alphalib/blob/a1b2c3d4e5f60718293a4b5c6d7e8f9012345678/vignettes/normalise.Rmd#L5-L9
  not_run:
    - "Tests: R dependencies not installable offline"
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

Synthetic report for tests.
