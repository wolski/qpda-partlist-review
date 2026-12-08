---
name: qpda-review
description: Review one part (for example Missing values or Differential expression) of one quantitative proteomics downstream analysis (QPDA) tool at a pinned version, and write an evidence-backed report.qmd with a ✓, ✗ or "not claimed" verdict per criterion. Use when a prompt names a tool, its component repositories with versions, and a part to review.
---

# QPDA part review

You review **one part of one tool** and write `report.qmd`. The parts, their criteria and the standards they cite are fixed in this skill's `references/`; you apply them, you do not invent new ones. Paths below are relative to this skill's directory.

Adapted from the rOpenSci review skills (run-package-review, package-review, run-test-audit, stats-standards), generalised beyond R.

## Ground rules

- **Read-only.** Never modify the cloned repositories. Scratch files go outside them.
- **Evidence, not assertion.** Every verdict cites what proves it: a pinned GitHub URL with line anchors, or a command and its output.
- **Run things where cheap.** Run the tests that exercise the part if the tool's own test runner works within about 15 minutes; otherwise record the reason under Not run.
- **Network only for the tool.** Clone the given repositories and install their declared dependencies if needed to run tests. No other downloads, no paid services.
- **Unattended.** Ask no questions. Decide, and record what you could not check.
- **Plain commands.** Run one command per call, with literal paths and values: no shell variables, loops or command substitution. Unattended harnesses check each command before it runs and refuse what they cannot check.
- **Design, not defects.** A verdict judges the tool's documented design: its documentation, its tests, and the code of the documented entry points. Do not write probes or experiments of your own to hunt for bugs; running the tool's own tests is the only execution. A defect you notice in passing (code that contradicts the documentation, a wrong result in a test you ran) goes under "Defects noticed" and into the `defects:` list; it does not change a verdict. Verdicts must not depend on how deeply a reviewer probed.
- **Criteria, not features.** Do not count or reward methods. A tool is never penalised for lacking a method; criteria judge whether what it offers in this part is sound and transparent.
- **Neutral.** Apply the same reading to every tool. Do not compare with other tools in the report.

## Inputs

From the prompt: the tool id, the part id, and one or more components as `- <name>: <repository> at <version>`, where version is a tag or a full commit SHA.

## Steps

1. **Clone each component** into `./src/<name>`:
   - tag or branch: `git clone --depth 1 --branch <version> <repository> src/<name>`
   - commit SHA: `git init -q src/<name> && git -C src/<name> fetch -q --depth 1 <repository> <sha> && git -C src/<name> checkout -q --detach FETCH_HEAD`
   - record `git -C src/<name> rev-parse HEAD` for the report
2. **Load the part.** In `references/partlist.yaml`, find the part by id: what it `covers`, and its `criteria` (id, family, status, statement, standards). `references/criteria.md` is the same content as prose.
3. **Map the part in the tool.** Find the documentation (README, vignettes, `docs/`, `man/`, docstrings), the functions that implement the part, and the tests that exercise them. Note the user-facing entry point (exported function, CLI option, GUI action).
4. **Decide whether the tool claims the part.** If neither documentation nor code offers it, every criterion is `"not claimed"`; write a short report saying where you looked.
5. **Judge each criterion** of the part:
   - **STD** (rOpenSci standards): read each cited code in `references/standards/general.md`, `eda.md` or `regression.md`. Standards are "should, where applicable" recommendations: ✓ when the part's main functions meet the cited codes, ✗ naming the specific gap.
   - **UNB** (unbiasedness): trace whether group labels (condition, group, contrast factor) enter this step before testing. Read the signature and the body. If they do, check whether the tool accounts for it, and where.
   - **PRV** (provenance): inspect what the output object or files actually contain, from the code that builds them, the tests, or a vignette.
   - **REP**, **UNC**: candidate families; judge them the same way.
   - `"not claimed"` when the criterion concerns something the tool does not do in this part (for example marking imputed values when the tool never imputes).
   - Judge what the design provides and documents. If the code you read contradicts the documented design, keep the verdict on the design and list the contradiction under Defects noticed.
   - No "partial": if half met, give ✗ and say in the reason what is met and what is not.
6. **Run tests for the part** when feasible:
   - R: `Rscript -e 'testthat::test_dir("tests/testthat", filter = "<pattern>")'` after installing dependencies
   - Python: `pytest -q -k <pattern>`

   Record the command, its exit status and a summary. A test you did not run is not evidence that the behaviour is tested beyond its existence.
7. **Write `./report.qmd`** exactly per `references/report-template.md`. Quote the prompt verbatim. List noticed defects in the `defects:` list and the Defects noticed section, or write "none".
8. **Self-check before finishing:**
   - the YAML front matter parses
   - every criterion of the part has exactly one verdict
   - verdict values are exactly `"✓"`, `"✗"` or `"not claimed"`
   - every verdict has a numbered details section with at least one pinned link, or a command result
