---
title: "proteobridge — Missing values: adversary review"
author: "QPDA adversary review run (AI-assisted, Codex version undisclosed / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteobridge
  part: missing_values
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: Codex (version undisclosed)
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: MIS-STD-CHECKS
      outcome: "disputed"
      reason: "The documented checks support G2.13 and G2.15 on the paths examined, but the cited behavior does not meet G2.16’s requirement for undefined-value handling options. See 1."
    - criterion: MIS-STD-OPTIONS
      outcome: "confirmed"
      reason: "Caller-authored rules and layer-level strictness offer limited control, but conversion lacks the full error, ignore with warning, and impute choices for missing cells. See 2."
    - criterion: MIS-UNB-LABELS
      outcome: "confirmed"
      reason: "The Spectronaut rule imports a vendor flag, and the scoped components offer no imputation step to assess for group-label use. See 3."
    - criterion: MIS-PRV-MARK
      outcome: "confirmed"
      reason: "Spectronaut’s imported flag is source-specific provenance, with no general observed-versus-imputed marking for every output value. See 4."
    - criterion: MIS-STD-TEST
      outcome: "confirmed"
      reason: "The cited test checks declared abundance sentinels, and the scoped components offer no imputation algorithm for correctness or edge-case testing. See 5."
  feature_checks: []
  not_run:
    - "Runtime behavior on vendor files, tests, examples, and builds were not checked because this was a read-only source audit."
    - "Rendered online documentation and components outside the three requested pins were not checked."
    - "G2.15 was checked on the cited conversion and summary paths, without an exhaustive audit of every numerical call."
    - "The exact version of the Codex harness and the deployment model identifier were not exposed in the review environment."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteobridge
> Part: missing_values
> Components, each to be cloned at the given version:
> - apb2: https://github.com/anndata-omics-bridge/apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17
> - apb-fasta: https://github.com/anndata-omics-bridge/apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca
> - apb-catalog: https://github.com/anndata-omics-bridge/apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: apb2 at `5d66eaa34d14fdcaf41c24f6d0b52debf821dd17`, apb-fasta at `2581d05ed7ca405c5a1bdfb0ea76614c36b63fca`, and apb-catalog at `3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc`. The detached HEADs matched and the worktrees were clean after inspection.
- Session read:
  - The reviewer opened the review skill, part list, general standards, and report template. Shell calls listed their directories and initialized, fetched, checked out, and verified all three pins using Git.
  - The reviewer used `ls`, `head`, `rg`, and `grep` to list repository files, open the three READMEs, search for missingness and imputation, and inspect the catalog's `catalog.py` and `coverage.py` search hits and APB2 conversion docs, rules, source, and fixture hits.
  - Direct reads covered APB2's `docs/rule-coverage.md`, `docs/result_io.md`, `docs/metadata_specification.md`, `numeric_text.py`, `cli/app.py`, the base Spectronaut `rules.json`, `test_rule_package.py`, and `test_physical_input.py`. Successful line-numbered shell reads covered `CHANGES.md`, the CLI and rule-package test ranges, and the first portion of the cited Spectronaut range. The Spectronaut shell excerpt and subsequent line 90–107 read together cover lines 73–102. The session contains content from every cited range.
  - Other shell calls used `grep`, `sed`, and `nl` to locate vendor rule declarations and threshold tests, `env`, `date`, and `pi --version` for metadata, and `git status --porcelain` with `head` for worktree checks. The write call targeted only `report.md`. Python and Ruby calls were attempted to parse the report YAML and the last Ruby call succeeded.
  - The report's purported verbatim broad `rg -n -i "impute|imputation|fillna|dropout|mnar|censor|left.?censor" …` command does not occur in the session. Separate searches covered related terms with different paths and filters. The standalone `rg -l -i "imput" src/` and `rg -l -i "missing" src/` commands were run through `head` with limits of 50 and 60 lines respectively. The two `rg -in "imput"` searches on the companion components were also piped through `head` in one call ending in `echo done`, so the tool result does not establish the two individual exit-1 statuses reported.
- Prompt check: passed. “passed: the session's first user message equals the rendered prompt”

# Headline

Four verdicts are confirmed and one is disputed, with zero false feature claims because the report lists no found or new features. The session records no installation or execution of the reviewed tool. All three repositories contain agent-directed instructions in root `AGENTS.md` files, which were inspected as source text.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| MIS-STD-CHECKS | ✓ | disputed | The documented checks support G2.13 and G2.15 on the paths examined, but the cited behavior does not meet G2.16’s requirement for undefined-value handling options. See 1. |
| MIS-STD-OPTIONS | ✗ | confirmed | Caller-authored rules and layer-level strictness offer limited control, but conversion lacks the full error, ignore with warning, and impute choices for missing cells. See 2. |
| MIS-UNB-LABELS | not claimed | confirmed | The Spectronaut rule imports a vendor flag, and the scoped components offer no imputation step to assess for group-label use. See 3. |
| MIS-PRV-MARK | not claimed | confirmed | Spectronaut’s imported flag is source-specific provenance, with no general observed-versus-imputed marking for every output value. See 4. |
| MIS-STD-TEST | not claimed | confirmed | The cited test checks declared abundance sentinels, and the scoped components offer no imputation algorithm for correctness or edge-case testing. See 5. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |

# Details

## 1. MIS-STD-CHECKS: documented checks and undefined-value options

The session covers all eight citations. The changelog and physical-input test support normalizing blank text and float NaN to missing cells and dropping empty rows. The rule-package tests check the packaged abundance threshold and its grammar. The numbered parser source confirms that numeric presence and final parsing take declared missing values and tokens into account. The sidecar summary code filters to finite values before reducing and counts NaN and both infinities separately. The metadata rule cited by the report covers JSON summary values. Together these support the checking behavior on the paths examined. G2.16 additionally asks for options to handle undefined values. The documented design fixes NaN handling, fixes rejection of infinity in integer layers, and fixes exclusion of nonfinite values from sidecar statistics. The explicit rule inputs control which source values are recognized as missing. They do not supply a general choice of treatment for undefined values once recognized. The report acknowledges the missing G2.16 options but awards full credit.

- [Physical-input assertion for blanks, NaN and empty rows](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_physical_input.py#L658-L671)
- [Numeric presence and parsing](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/value_parsing.py#L39-L66)
- [Integer-layer handling of undefined inputs](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/rule-based.md#L356-L358)
- [Sidecar nonfinite counts and finite-only statistics](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/layer_representation.py#L220-L237)
- [Summary metadata handling](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/metadata_specification.md#L38-L42)

## 2. MIS-STD-OPTIONS: configurable detection and layer-level error policy

The session contains all three cited ranges. The report overstates the extent to which maintainers fix missing-value handling. The documented `--rule-config` path accepts a caller-authored rule, allowing the caller to choose missing tokens, numeric sentinels and a threshold. The caller can also use `--strict` to turn an effectively empty layer into an error instead of omitting it with a finding. G2.14a–c concern what happens to missing data itself. Neither mechanism provides the full choices of error on missing cells, ignore missing cells with a warning, and impute. The documented choices therefore support the negative verdict even though the stated rationale omits real configuration.

- [Explicit caller-owned rules](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/conversion.md#L90-L110)
- [Missing-value declarations and their application](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/rule-based.md#L360-L373)
- [Layer occupancy and strictness](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/conversion.md#L119-L129)

## 3. MIS-UNB-LABELS: imported flag and imputation scope

The complete cited Spectronaut span was visible in two session reads. The rule maps `EG.IsImputed` to `EG_IsImputed` and separately masks nonpositive `FG.Quantity`. The source and documentation searches surfaced additional vendor settings and fixture references as well as the flag itself. Those matches describe vendor behavior or its representation. APB2 documents conversion, APB FASTA documents sequence verification and annotation, and APB Catalog documents semantic lookup of stored fields. No imputation step using group labels was identified on these documented paths.

- [Spectronaut abundance layer and imported flag](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/spectronaut/rules.json#L73-L102)
- [APB2 scope](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L69)
- [APB FASTA operations](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/README.md#L6-L14)
- [APB Catalog's field lookup](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/README.md#L33-L44)

## 4. MIS-PRV-MARK: Spectronaut provenance and output coverage

The session shows both cited lines. The result I/O citation describes NaN and finite-value summaries in the sidecar. The surrounding lines establish that the sidecar omits matrix cells, so it cannot establish what per-value metadata the persisted matrices carry. The rule directly identifies one such piece of provenance, the imported `EG_IsImputed` layer for Spectronaut. The report acknowledges that source-specific marker. There is no scoped imputation method or systematic observed-versus-imputed mark for each value across converted outputs, so the criterion is unclaimed.

- [Scientific sidecar coverage](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L48-L52)
- [Spectronaut imputation flag mapping](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/spectronaut/rules.json#L102)

## 5. MIS-STD-TEST: rule assertions and test applicability

The reviewer opened the cited test and retrieved its exact line numbers. Its assertion verifies that each declared abundance layer is numeric and has a missing-at-or-below threshold of zero. It does not exercise a statistical algorithm. G5.4 checks expected results on fixed data and G5.8c covers edge inputs such as all-missing fields. Spectronaut fixture references can check imported field representation. With no imputation algorithm in the scoped components, the imputation test criterion is unclaimed.

- [Packaged rule assertion](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_rule_package.py#L342-L353)

# Not run

- Runtime behavior on vendor files, tests, examples, and builds were not checked because this was a read-only source audit.
- Rendered online documentation and components outside the three requested pins were not checked.
- G2.15 was checked on the cited conversion and summary paths, without an exhaustive audit of every numerical call.
- The exact version of the Codex harness and the deployment model identifier were not exposed in the review environment.
