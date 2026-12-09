---
title: "proteobridge — Differential expression: adversary review"
author: "Accountable person not specified (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteobridge
  part: differential_expression
  reviewed_report:
    harness: "Codex (version unknown)"
    model: "GPT-6"
  harness: "pi 1.8.0"
  model: "Qwen/Qwen4-35B-A3B-FP8"
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: DEA-STD-SPEC
      outcome: "confirmed"
      reason: "README L69 states APB2 only converts and leaves statistics to other packages, and the public API carries no model. See 1."
    - criterion: DEA-STD-OUTPUT
      outcome: "confirmed"
      reason: "The cited outputs are parsed levels, FASTA annotation tables and catalog lookups, with no fitted coefficients or per-feature counts. See 2."
    - criterion: DEA-UNB-MULTIPLE
      outcome: "confirmed"
      reason: "Catalog q-value and PEP fields are vendor-reported identification confidence, and no contrast step exists in the three components. See 3."
    - criterion: DEA-PRV-INPUT
      outcome: "confirmed"
      reason: "The cited tests assert parse provenance and copied sample factors only; no model or contrast link exists to trace. See 4."
    - criterion: DEA-STD-TEST
      outcome: "confirmed"
      reason: "No differential-expression model exists in the pinned sources, so no parameter-recovery test for one can be claimed. See 5."
    - criterion: DEA-UNC-REPORT
      outcome: "confirmed"
      reason: "No component reports differential-expression uncertainty; the only confidence values are vendor fields read by key. See 6."
  feature_checks: []
  not_run:
    - "The report's feature rows are all marked 'not found', which the skill does not check; only 'found' and new features are checked, and this report has none of either."
    - "Tool execution, dependency installation, builds, examples and test runs were not performed, by me or by the reviewed session."
    - "The downstream packages APB2 names (msmu, ProteoPy, alphapepttools, prolfqua, MSstats, Perseus, QFeatures) and the separate apb-export repository are outside the three pinned components."
    - "The reviewed session's harness version, model variant and skill revision could not be established from session.jsonl; only the tool calls and their outputs are recorded there."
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

- Components cloned: apb2 at `5d66eaa34d14fdcaf41c24f6d0b52debf821dd17`, apb-fasta at `2581d05ed7ca405c5a1bdfb0ea76614c36b63fca`, apb-catalog at `3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc` (HEAD verified with `git rev-parse` in each clone).
- Session read: the reviewed session is Codex JSONL. It ran, in order: `cat` of the qpda-review SKILL.md and report template and `rg -A 85` of the differential_expression part-list entry; `git init`/`fetch`/`checkout --detach`/`rev-parse HEAD` for the three components; `rg --files` and two keyword sweeps (`differential|limma|welch|p.adjust|ttest|anova|moderated|mixed.effects|bayesian|contrast|fold.change`, then `differential|t-test|benjamini|fdr correction|p-value|statsmodels|scipy.stats|msstats|proda|pydeseq|volcano|wilcoxon|mannwhitney`) over each component; numbered reads of all three READMEs, `src/apb2/docs/index.md`, `src/apb2/src/apb2/api.py`, `src/apb2/src/apb2/cli/app.py`, `src/apb-fasta/tests/test_api.py`, `src/apb-catalog/tests/test_api.py`, `sed` ranges of `src/apb2/tests/parserV2/test_software_only_api.py` (34-64), `src/apb2/tests/annotation/test_annotation.py` (790-803), `src/apb-catalog/docs/sets.md` (1218-1234), `src/apb2/README.md` (59-70), `src/apb-fasta/src/apb_fasta/api.py` (81-146); greps of the three AGENTS.md files; `git status --short` in each clone; a `ruby -ryaml` validation of its own report's YAML, link count and anchor ranges; and an `apply_patch` write of `report.md`. No install, build or test run of the tool appears.
- Prompt check: "passed: the session's first user message equals the rendered prompt" (input/prompt_check.txt).

# Headline

All six verdicts are confirmed and none is disputed: every cited anchor shows what the report says it shows at the pinned commits, the session opened every cited file, and my own independent keyword sweeps over the three components found no differential-expression model, effect estimate, uncertainty output or multiple-testing procedure. There are no found features and no new features in the report, so no feature claim could be false. Two things the report does not mention, neither of which changes a verdict: the three repositories ship `AGENTS.md` files whose developer commands (`uv sync`, `make format`, `.venv/bin/pytest`) the reviewer correctly listed as defects and did not execute, and the apb2 test fixtures contain Spectronaut experiment-setup text recording a vendor "Differential Abundance Testing: Unpaired t-test" setting that no apb2 rule document parses.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| DEA-STD-SPEC | not claimed | confirmed | The public API is parsers, annotation and result I/O, and the README assigns statistics elsewhere. See 1. |
| DEA-STD-OUTPUT | not claimed | confirmed | Outputs are parsed levels, result formats, FASTA tables and catalog fields. See 2. |
| DEA-UNB-MULTIPLE | not claimed | confirmed | Vendor q-value/PEP are identification confidence; no contrast or adjustment step exists. See 3. |
| DEA-PRV-INPUT | not claimed | confirmed | The cited assertions cover parsing and annotation provenance only. See 4. |
| DEA-STD-TEST | not claimed | confirmed | There is no model to test, and no parameter-recovery assertion in the cited tests. See 5. |
| DEA-UNC-REPORT | not claimed | confirmed | No standard errors, degrees of freedom or intervals are produced by any component. See 6. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| — | not checked | The report marks all five feature rows "not found" and lists no new features; the skill checks only "found" and new features. |

# Details

## 1. DEA-STD-SPEC: no differential-expression model specification

I opened every anchor the report cites. `src/apb2/src/apb2/api.py` lines 57-86 are the `__all__` list: rules, parse helpers, annotation types and result readers/writers, with no statistical entry point. `src/apb2/docs/index.md` lines 33-54 are the interface table and the three workflows (convert, reformat, annotate). Line 69 of the apb2 README reads "It only converts, so normalization, aggregation and statistics stay with the packages above", which is the scope statement the report quotes. As a counter-check I swept all three components for `differential|limma|ttest|anova|moderated|bayes|contrast|benjamini|fdr|p.value|statsmodels|scipy` and read every hit: the only documentation mention is apb2 `docs/index.md` line 26, where vendor readers for differential analysis are named as motivation, not as a capability. The apb2 search-parameter schema is a closed Pydantic model (`_Strict` with `extra="forbid"`), so it does not carry an arbitrary vendor DE setting into the results either. The verdict stands.

- [APB2 public API](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/api.py#L57-L86)
- [Scope of statistics](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L69-L69)
- [Workflows](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/index.md#L33-L54)
- [Closed parameter schema](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/src/apb2/parserV2/search_parameters/model.py#L44-L45)

## 2. DEA-STD-OUTPUT: outputs are measurements and annotations, not effect estimates

`docs/index.md` lines 172-182 list the supported result formats (AnnData, MuData, Parquet, DuckDB) and state that conversion performs no annotation, inference or scoring. The apb-fasta README lines 86-92 describe `varm["fasta_validation"]` coverage counts and `varm["fasta"]` member tables. The apb-catalog README lines 33-44 show a `DataCatalog` lookup returning `pep` and `q_value` layers. None of these is a fitted coefficient, standard error, confidence interval or per-feature observation count from a differential-expression model, so the "not claimed" verdict matches the documented outputs. The session shows `nl -ba` of all three READMEs and of `docs/index.md`, so the reviewer read what it cites.

- [Supported result formats](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/index.md#L172-L182)
- [FASTA result fields](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/README.md#L86-L92)
- [Catalog field lookup](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/README.md#L33-L44)

## 3. DEA-UNB-MULTIPLE: no multiple-testing procedure in scope

The apb2 CLI `annotate` command at `src/apb2/cli/app.py` lines 157-177 attaches a delimited sample table with `--unmatched` (keep/error/drop) and `--include COLUMN`; it is a join and filter, not a test. I checked the apb-catalog sets documentation that the report cites for group and subject: lines 1218-1228 are the `obs_annotation_alpha` description and the `group`/`subject` qualifier rows (the key table itself is at lines 1232-1235, a few lines below the cited range, which is a minor imprecision and not a refutation). The `confidence_alpha` set at lines 786-790 describes q-values and PEP as the smallest false-discovery rate at which a *vendor* identification is accepted, i.e. vendor-reported identification confidence, not a multiple-testing procedure applied by these tools. My keyword sweep found no Benjamini-Hochberg, FDR-correction or imputation code in any of the three components. Confirmed.

- [APB2 annotation command](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/cli/app.py#L157-L177)
- [Catalog group and subject metadata](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/docs/sets.md#L1218-L1228)
- [Catalog confidence set description](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/docs/sets.md#L786-L790)

## 4. DEA-PRV-INPUT: provenance covers parsing and annotation only

`tests/parserV2/test_software_only_api.py` lines 34-63 assert the parameter file name, the `search_parameters` absence from provenance, observation and variable counts, and frame equality of parsed obs/var/layers. `tests/annotation/test_annotation.py` lines 790-803 assert the exit code of `annotate_command`, that an SDRF factor column reaches the obs frame, and that the `sdrf` metadata block has the keys `result` and `summary`. Both ranges show what the report says. Since no component fits a model or defines a contrast, there is no result-to-contrast-to-input link that could be claimed. The session shows the exact `sed` ranges, so the reviewer read them.

- [Parsing provenance assertions](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_software_only_api.py#L34-L63)
- [Annotation metadata assertions](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/annotation/test_annotation.py#L790-L803)

## 5. DEA-STD-TEST: nothing to recover parameters for

The cited tests are the same conversion test plus the export-enumeration tests: `apb-fasta/tests/test_api.py` lines 8-15 assert the exact five names in `api.__all__`, and `apb-catalog/tests/test_api.py` lines 8-23 assert the exact nine names in `api.__all__` plus `api_pandas.__all__`. Those are 15- and 23-line files, so the cited ranges are the whole content. As a counter-check I searched for a differential-expression model under other names (`differential`, `contrast`, `moderated`, `bayes`, `statsmodels`, `scipy`) across all three repositories and found no statistical model, so a "not claimed" verdict on parameter-recovery testing is the only reading the design supports. One observation the report does not make: several apb2 test fixtures are verbatim Spectronaut experiment-setup logs containing "Differential Abundance Testing: Unpaired t-test" (for example `tests/parserV2/data/spectronaut/v21/param_0..txt` line 57); that text is a vendor setting in a fixture and no packaged rule document parses it, so it is not a claimed capability.

- [APB2 conversion assertions](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_software_only_api.py#L34-L63)
- [FASTA API assertions](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/tests/test_api.py#L8-L15)
- [Catalog API assertions](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/tests/test_api.py#L8-L23)
- [Vendor DE setting in a fixture, unparsed](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/data/spectronaut/v21/param_0..txt#L55-L63)

## 6. DEA-UNC-REPORT: no uncertainty output of its own

`README.md` line 69 of apb2 is the scope statement the report cites. The apb-fasta README lines 6-16 describe three operations: FASTA verification, protein-group annotation merge, and sequence-derived peptide properties — no test statistics. The apb-catalog README example returns vendor `pep` and `q_value` layers by key. No component computes or documents standard errors, degrees of freedom or confidence intervals for a differential-expression effect, and the keyword sweep found no calibration or uncertainty documentation in any of the three repositories. The session read all three READMEs in full and the apb2 README range 59-70 separately after a truncation warning, so the cited anchor was genuinely inspected.

- [Scope of statistics](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L69-L69)
- [FASTA operations](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/README.md#L6-L16)
- [Catalog confidence lookup](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/README.md#L33-L44)

# Not run

- The report's five feature rows are all "not found" and `new_features` is empty, so there was no feature claim to check; I still swept the repositories independently and found nothing resembling a differential-expression feature, which is consistent but not a checked outcome.
- I did not install, build, run or test any of the three tools; all findings come from reading the pinned sources, documentation and tests.
- The downstream packages APB2 names (msmu, ProteoPy, alphapepttools, prolfqua, MSstats, Perseus, QFeatures) and the separate apb-export repository are outside the three pinned components and were not examined.
- The reviewed session's Codex version, model variant and qpda-review skill revision are not recoverable from session.jsonl, so I could not compare its prompt rendering beyond the supplied prompt check.