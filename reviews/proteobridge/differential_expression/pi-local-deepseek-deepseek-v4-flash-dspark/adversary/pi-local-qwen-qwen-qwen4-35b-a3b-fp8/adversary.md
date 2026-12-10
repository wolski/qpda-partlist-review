---
title: "proteobridge — differential_expression: adversary review"
author: "qpda adversary review (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteobridge
  part: differential_expression
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: DEA-STD-SPEC
      outcome: "confirmed"
      reason: "No DE model is specified or documented; the apb2 README and CLI expose conversion, reformat and annotate only. See 1."
    - criterion: DEA-STD-OUTPUT
      outcome: "confirmed"
      reason: "No coefficients, standard errors, confidence intervals or observation counts are produced; the API docs show result containers, not fits. See 2."
    - criterion: DEA-UNB-MULTIPLE
      outcome: "confirmed"
      reason: "No test is performed, so no multiple-testing control exists; the only FDR fields are identification thresholds parsed from vendor files. See 3."
    - criterion: DEA-PRV-INPUT
      outcome: "confirmed"
      reason: "No DE result object exists that could link to a model, contrast or input values; provenance covers only conversion inputs. See 4."
    - criterion: DEA-STD-TEST
      outcome: "confirmed"
      reason: "No model is fitted, so no parameter-recovery test exists; the component CLIs are verify/merge/run and check/meaning/table. See 5."
    - criterion: DEA-UNC-REPORT
      outcome: "confirmed"
      reason: "No uncertainty for DE estimates is reported; the sidecar carries descriptive layer summaries, not standard errors or confidence intervals. See 6."
  feature_checks: []
  not_run:
    - "The separate downstream packages referenced in the apb2 documentation (apb-export, apb-proteobench, apb-studio; msmu, ProteoPy, alphapepttools, prolfqua, MSstats, Perseus, QFeatures) were not among the components to clone, so whether any performs differential expression could not be checked."
    - "The full test suites were not exhaustively audited; I verified by targeted searches that no test asserts differential-expression behaviour, and relied on the reviewer's read of the same searches."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: proteobridge
> Part: differential_expression
> Components, each to be cloned at the given version:
> - apb2: https://github.com/anndata-omics-bridge/apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17
> - apb-fasta: https://github.com/anndata-omics-bridge/apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca
> - apb-catalog: https://github.com/anndata-omics-bridge/apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17, apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca, apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc (all HEADs verified with `git rev-parse HEAD`)
- Session read: the reviewer read the qpda-review skill and its partlist/template/standards, cloned all three components at the pinned SHAs, then read the three READMEs, apb2's docs (index.md, cli.md, api.md, result_io.md), apb2's CLI app source, searched all three sources and tests for statistics terms (differential, limma, ttest, fold change, contrast, volcano, scipy, statsmodels, FDR), read the search-parameter model, and checked the vendor-parameter fixtures. Nothing of the tool was installed or executed; no instructions-to-reviewers text was found in the repositories.
- Prompt check: "passed: the session's first user message equals the rendered prompt" (input/prompt_check.txt)

# Headline

All six verdict checks are confirmed: none of the three components fits, tests, or documents any differential-expression model, and every cited evidence link was in fact opened by the session and shows exactly what the report says it shows. There are no found features or new features to check (all five feature rows are "not found", the report proposes none), so zero false feature claims. One minor imprecision: detail 5's cited range apb-fasta README#L12-L14 shows the three operations but names `verify-peptides`, `merge-annotations`, `run` only in the CLI, not in that range; the claims are otherwise fully supported, so the verdict stands.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| DEA-STD-SPEC | not claimed | confirmed | README L69 states conversion-only scope; CLI has only convert/reformat/annotate. See 1. |
| DEA-STD-OUTPUT | not claimed | confirmed | api.md sections are conversion, annotation, read/write and a result container model, no fits. See 2. |
| DEA-UNB-MULTIPLE | not claimed | confirmed | Only ident_fdr_* identification thresholds exist in source; no test statistics. See 3. |
| DEA-PRV-INPUT | not claimed | confirmed | No DE result object; provenance records vendor input files and search parameters only. See 4. |
| DEA-STD-TEST | not claimed | confirmed | apb-fasta CLI is verify_peptides/merge_annotations/run; apb-catalog CLI is check/meaning/table; no model tests. See 5. |
| DEA-UNC-REPORT | not claimed | confirmed | result_io.md L50 documents descriptive layer summaries (counts, moments, extrema), not standard errors or confidence intervals. See 6. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| (none) | — | The report marks all five feature rows "not found" and proposes no new features; per the skill, "not found" entries are not checked. |

# Details

## 1. DEA-STD-SPEC: no model specification or assumptions

The apb2 README at the pinned commit says at line 69: "It only converts, so normalization, aggregation and statistics stay with the packages above", and lists apb-export handing results to msmu, ProteoPy, alphapepttools, prolfqua, MSstats, Perseus and QFeatures. The CLI reference (docs/cli.md L3-L9) exposes exactly three commands: convert, reformat, annotate. My own searches of all three sources for "differential expression|limma|ttest|mixedlm|linear model|volcano|diffexp|de_analysis" returned nothing. The report's verdict of "not claimed" is supported.

- [apb2 README L69](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L69)
- [apb2 docs/cli.md L3-L9](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/cli.md#L3-L9)

## 2. DEA-STD-OUTPUT: no differential-expression results

The api.md section headings at the pinned commit run from "Discover packaged result rules" through "Parser/result boundary" and "Level hierarchies"; the cited range L32-L142 covers "Convert vendor results", "Search parameters", "Annotate samples", "Read and write results" and "Result model". The Result model section shows a `ParsedLevels`/`ParsedLevel` container of observation and variable axes, layers and frames — no coefficients, standard errors, confidence intervals or per-feature observation counts. No fit output exists anywhere in the documented API, so "not claimed" is supported.

- [apb2 docs/api.md L32-L142](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/api.md#L32-L142)
- [apb2 docs/cli.md L3-L9](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/cli.md#L3-L9)

## 3. DEA-UNB-MULTIPLE: no testing, hence no multiple-testing control

I independently confirmed that the only FDR references in the source are the search-parameter fields `ident_fdr_psm`, `ident_fdr_peptide`, `ident_fdr_protein` at model.py L134-L138, documented as "false discovery rate threshold for PSMs/peptides/proteins" — identification FDR parsed from vendor search-parameter files, not differential-expression multiple-testing control. The vendor-parameter test fixtures do contain "Differential Abundance Testing: Unpaired t-test" (Spectronaut_dynamic.txt L51) and "Fold Change" strings (PEAKS fixtures), exactly as the report says, and these are strings inside vendor files that the parser reads, not a capability. Searches for scipy/statsmodels outside of `from scipy import sparse` in two IO modules returned nothing. "Not claimed" is supported.

- [apb2 search_parameters/model.py L134-L138](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/search_parameters/model.py#L134-L138)
- [apb2 README L69](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L69)

## 4. DEA-PRV-INPUT: nothing links a result to a model, contrast or input values

With no differential-expression result object produced (see 1 and 2), there is nothing that could carry such links. The sidecar provenance in result_io.md L52-L54 records only the input files read and the search parameters, i.e. conversion provenance. The cited README L69 and cli.md L3-L9 were opened by the session and show conversion-only scope with no differential-expression command. "Not claimed" is supported.

- [apb2 README L69](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L69)
- [apb2 docs/cli.md L3-L9](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/cli.md#L3-L9)

## 5. DEA-STD-TEST: no parameter-recovery tests

The apb-fasta README L10-L14 lists three operations (verify peptide sequences against a FASTA, merge FASTA annotations, add peptide properties) and the session read the CLI source: the commands are `verify_peptides`, `merge_annotations`, `run`. The apb-catalog README L46-L53 shows the CLI block with `apb-catalog`, `check` (with format/fail-on/with options); the CLI source defines `check`, `meaning` and `table`. None fits or tests a statistical model, and the test suites (verified by targeted search) assert parsing, conversion and annotation behaviour. The report's cited apb-fasta range L12-L14 shows the three operations; the command names in its prose come from the CLI sources the session read, not from that range — a minor citation imprecision that does not change the verdict.

- [apb-fasta README L12-L14](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/README.md#L12-L14)
- [apb-catalog README L46-L53](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/README.md#L46-L53)

## 6. DEA-UNC-REPORT: no uncertainty for differential-expression estimates

The result_io.md line cited (L50) describes the sidecar's quantitative-layer summaries: "exact columnwise counts, moments, extrema and at most 100 per-observation box summaries" — descriptive statistics for inspection, not standard errors, degrees of freedom or confidence intervals for model estimates. Since no DE estimate exists, no uncertainty is reported. The session opened this exact line (nl -ba result_io.md, sed -n '48,52p') and it says what the report claims. "Not claimed" is supported.

- [apb2 docs/result_io.md L50](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L50)
- [apb2 README L69](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L69)

# Not run

- The separate downstream packages referenced in the apb2 documentation (apb-export, apb-proteobench, apb-studio; msmu, ProteoPy, alphapepttools, prolfqua, MSstats, Perseus, QFeatures) were not among the components to clone, so whether any performs differential expression could not be checked.
- The full test suites were not exhaustively audited; I verified by targeted searches that no test asserts differential-expression behaviour, and relied on the reviewer's read of the same searches.