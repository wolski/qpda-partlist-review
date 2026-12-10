---
title: "proteobridge — Filtering: adversary review"
author: "Accountable reviewer unspecified (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteobridge
  part: filtering
  reviewed_report:
    harness: "Codex (version unavailable)"
    model: GPT-6
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: FLT-STD-DOC
      outcome: "confirmed"
      reason: "All four cited documentation ranges state each rule and none is a published method needing a primary reference. See 1."
    - criterion: FLT-UNB-LABELS
      outcome: "confirmed"
      reason: "No cited predicate or ranking reads an experimental group; the report discloses the user-supplied Boolean caveat. See 2."
    - criterion: FLT-PRV-RECORD
      outcome: "confirmed"
      reason: "Nothing at the pinned commit records each removal with its rule; only counts, bounded examples and input provenance. See 3."
    - criterion: FLT-STD-TEST
      outcome: "confirmed"
      reason: "The two named coverage gaps are real, though the verdict's wording is broader than the detail. See 4."
  feature_checks:
    - label: "sample allowlist and Boolean inclusion"
      outcome: "confirmed"
      reason: "Selection policies, compiler flags and CLI options all exist as labelled. See 5."
    - label: "exclusion of ambiguously mapped peaks"
      outcome: "confirmed"
      reason: "The cited hook filters on the mapped-sequence count and both guides describe it. See 6."
    - label: "exclusion of random-retention-time match-between-runs peaks"
      outcome: "confirmed"
      reason: "The same cited line filters the Random RT column and the guide names the peaks. See 7."
    - label: "exclusion of incomplete feature or sample identifiers"
      outcome: "confirmed"
      reason: "Axis placement drops rows with a null final key component, as documented. See 8."
    - label: "selection of the best-scoring assignment per feature"
      outcome: "confirmed"
      reason: "The cited class ranks a feature's rows and keeps the winner; MSAngel and ProlineStudio use it. See 9."
    - label: "selection of the best-ranked row per repeated measurement"
      outcome: "confirmed"
      reason: "The cited resolve method takes one row per cell by rank, declared by the MetaMorpheus rule. See 10."
  not_run:
    - "No tool code, tests, scripts, examples or builds were run; every check is read-only inspection of the clones, so runtime behaviour and actual test results remain unchecked."
    - "The four feature entries with status \"not found\" were not checked, because the adversary skill checks only \"found\" entries and new features."
    - "The report's own Ruby self-check of its YAML, labels and URL anchors was not re-run; the same properties were checked by reading the files."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: proteobridge
> Part: filtering
> Components, each to be cloned at the given version:
> - apb2: https://github.com/anndata-omics-bridge/apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17
> - apb-fasta: https://github.com/anndata-omics-bridge/apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca
> - apb-catalog: https://github.com/anndata-omics-bridge/apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: apb2 at `5d66eaa34d14fdcaf41c24f6d0b52debf821dd17`, apb-fasta at `2581d05ed7ca405c5a1bdfb0ea76614c36b63fca`, apb-catalog at `3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc` (`git rev-parse HEAD` matches each pin).
- Session read: the session is Codex JSONL. It shows the reviewer read the qpda-review skill and its part list, cloned and checked out the three pins, then inspected sources only with `rg`, `nl`, `sed` and `cat` — the part list, general standards, `apb2` docs (`sample_annotation.md`, `rule-based.md`, `rule-coverage.md`, `result_io.md`, `architecture_annotation.md`, `cli.md`, `api.md`, `conversion.md`, `metadata_specification.md`), `apb2` sources (`annotation/application/policies.py` in full, `annotation/compiler.py`, `cli/annotation.py`, `parserV2/joins/{metamorpheus,wombat,alphadia,maxquant}.py`, `parse_quant/{parser,decomposition,duplicates}.py`, `vendor_parse_rules/documents/metamorpheus/rules.json`), `apb2` tests (`test_annotation.py`, `test_joins.py`, `test_parser.py`, `test_facade.py`, `test_duplicates.py`), `apb-catalog` docs and `api.py`, `apb-fasta/src/apb_fasta/integration.py`, and the three `AGENTS.md`. No install, no test run, no build; the only non-`rg`/`git` execution was a Ruby script that re-parsed the report's own YAML.
- Prompt check: "passed: the session's first user message equals the rendered prompt".

# Headline

All four verdicts are confirmed and all six proposed features are confirmed; no false claim was found. The report's evidence ranges all show the code and documentation it cites, and every cited file was opened by the review session. One qualification: the FLT-STD-TEST reason says zero-length coverage is missing "across the filters", while `test_duplicates.py` does parameterise an empty layer across every resolving policy — the gaps the report's detail actually names are nonetheless real. Note also that all three repositories carry agent-directed instructions in `AGENTS.md` telling an agent to read an external local style file under `<home>/.claude/`; those instructions were not followed.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| FLT-STD-DOC | ✓ | confirmed | Every cited rule is documented as a predicate or a ranking, and none is a published method. See 1. |
| FLT-UNB-LABELS | ✓ | confirmed | No cited filter reads a condition or contrast; the report states the Boolean-column caveat itself. See 2. |
| FLT-PRV-RECORD | ✗ | confirmed | Only counts, bounded examples and input-file provenance are recorded, never a per-removal rule. See 3. |
| FLT-STD-TEST | ✗ | confirmed | The two named gaps hold; the reason's "across the filters" overstates what the detail shows. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| sample allowlist and Boolean inclusion | confirmed | Policies, compiler arguments and CLI flags all exist and are documented. See 5. |
| exclusion of ambiguously mapped peaks | confirmed | The cited filter keeps rows mapped to one peptidoform. See 6. |
| exclusion of random-retention-time match-between-runs peaks | confirmed | The cited filter drops `Random RT` peaks. See 7. |
| exclusion of incomplete feature or sample identifiers | confirmed | Axis placement filters on complete final keys. See 8. |
| selection of the best-scoring assignment per feature | confirmed | `BestRankedRows` ranks and semi-joins the winning row. See 9. |
| selection of the best-ranked row per repeated measurement | confirmed | `RankedDuplicates.resolve` takes one row per cell by rank. See 10. |

# Details

## 1. FLT-STD-DOC: documented selection rules

I opened each cited range with line numbers. `sample_annotation.md` L23–L35 gives the allowlist command with `--unmatched drop` and the `--include include` variant. `rule-based.md` L22–L30 covers `join_evidence`'s `keep_best` repeated cells, the MetaMorpheus exclusions, the WOMBAT-P exclusion and MSAngel's `rank_rows`. `rule-coverage.md` L30–L43 contains L31, "Rows with a missing or empty-text final key component are dropped", and L42, the `keep_best` repeated-cell mode. `rule-based.md` L227–L229 states `best_row` and how to declare `rank_rows`. Each rule is expressed as a direct predicate on input columns or as a ranking of inputs; none implements a published statistical filtering method, so G1.0's primary-reference requirement has no trigger here, and G1.3 is met by the plain statements. The session shows every one of these ranges was printed with line numbers before the verdict was written, so nothing rests on an unopened link. Confirms ✓.

- [Sample allowlist and Boolean gate](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/sample_annotation.md#L23-L35)
- [Vendor-specific exclusions and selection](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/rule-based.md#L22-L30)
- [Key and repeated-measurement rules](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/rule-coverage.md#L30-L43)

## 2. FLT-UNB-LABELS: inputs to selection

I read all six cited code ranges. `policies.py` L58–L110 defines `MatchedAnnotationSelection` (returns `match.matched_rows`), `BooleanAnnotationSelection` (returns a named Boolean column, rejecting an absent column, a non-Boolean dtype and null matched values) and `AllAnnotationSelections` (intersects). `metamorpheus.py` L21–L29 filters `Full Sequences Mapped == "1"` and `Random RT == "False"`. `wombat.py` L24–L41 tests `modified_peptide` for a literal `|`. `parser.py` L459–L464 requires every final key component to be non-null. `decomposition.py` L173–L206 groups by feature keys and sorts by one numeric column; `duplicates.py` L186–L203 sorts one measurement cell's rows by its rank. None of these reads an experimental group, condition or contrast. I also searched `src/apb2/src/apb2/annotation/` for any group-aware selection and found none beyond the user-supplied Boolean column, which the report explicitly flags as unrestricted — so the caveat that could weaken the verdict is disclosed rather than hidden. Confirms ✓.

- [Annotation criteria](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/annotation/application/policies.py#L58-L110)
- [MetaMorpheus predicates](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/joins/metamorpheus.py#L21-L29)
- [Final key completeness](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/parser.py#L459-L464)

## 3. FLT-PRV-RECORD: recovery and removal records

I looked for counter-evidence first. `policies.py` L209–L240 builds each `LevelAnnotationReport` from `coverage`, `corrections` and `columns_added` only; L256–L283 filters `obs` by the selection and renumbers kept rows through `_subset_layer` and `_subset_pairwise` without writing down what was excluded; L331–L355 serialises counts plus `quant_only_examples`, `annotation_only_examples`, `near_misses`, `corrections` and `columns_added`. The example lists are capped: `matching/core.py` L328–L330 sets `quant_only_examples=quant_only[:_EXAMPLE_LIMIT]`. A search of `src/apb2/src/apb2/annotation/` for anything recording a dropped observation returns only the `unmatched` policy plumbing, and `LevelAnnotationReport` (`annotation/data/model.py` L117–L122) has no such field. On the conversion side, `result_io.md` L75 records `provenance.input_files` with `sha256` and `nrows` "before any filter" — input-level provenance, not a per-row removal record — and `wombat.py` L31–L41 logs a count and at most three examples through `logger.warning`. `cli/annotation.py` L39–L51 does read `source` and write `target` separately, as the report says, which preserves the input file but means the output alone cannot be traced back. The MetaMorpheus hook logs nothing at all. No mechanism records each removal with its rule, so the ✗ stands. Confirms ✗.

- [Annotation report construction](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/annotation/application/policies.py#L209-L240)
- [Serialized annotation diagnostics](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/annotation/application/policies.py#L331-L355)
- [Conversion provenance](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L75-L75)
- [WOMBAT-P diagnostics](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/joins/wombat.py#L31-L41)

## 4. FLT-STD-TEST: known outputs and edge cases

I re-read all seven cited test ranges. `test_annotation.py` L228–L253 asserts that `drop` with `include` keeps `run_A`/`run_C`, renumbers layer cells and asserts the aligned values `[3.0, 13.0]`, and that a null `include` column raises `must be Boolean`; L173–L177 asserts zero matches raise `matched no observations`. `test_joins.py` L149–L201 asserts the MetaMorpheus rejections (keeping `PEPTIDEK` and `KEDITPEP`, dropping the `SEQA|SEQB` and `Random RT` rows) and the WOMBAT-P rejection together with the log text. `test_parser.py` L573–L600 asserts an incomplete final key removes its axis row and its layer cells; L1140–L1158 asserts empty layers when every observation or feature key is null. `test_facade.py` L1193–L1212 asserts the winning assignment and its quantity. `test_duplicates.py` L559–L567 asserts a null rank loses to a ranked row and that ties keep file order. I then tested the two absence claims. `grep -rn 'metamorpheus.join\|wombat.join' src/apb2/tests` returns exactly two call sites, `test_joins.py:164` and `test_joins.py:197`, both on non-empty fixtures, so no zero-length assertion exists for either hook. `grep -rn 'rank_rows' src/apb2/tests` returns three feature-level uses (`test_facade.py:1137`, `:1186`, `:1226`) and every one supplies non-null scores; `BestRankedRows` is also constructed directly at `test_decomposition.py:292` and `test_duplicates.py:634`, again with non-null ranks. So neither G5.8a nor G5.8c is covered for those filters. One qualification against the report: `test_duplicates.py` L420–L440 parameterises `empty=True` over every resolving policy, so zero-length input *is* asserted for the measurement-level policies, and the verdict's phrase "gaps in zero-length … coverage across the filters" is wider than the report's own detail, which correctly limits the gap to the two hooks. Since the criterion asks for both edge-case classes across the filters and the named gaps are genuine, the ✗ verdict is supported. Confirms ✗.

- [Sample subsetting and null-only input](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/annotation/test_annotation.py#L228-L253)
- [Vendor selection expectations](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_joins.py#L149-L201)
- [Empty axes](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_parser.py#L1140-L1158)
- [Missing rank among ranked rows and ties](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_duplicates.py#L559-L567)

## 5. sample allowlist and Boolean inclusion

The cited `policies.py` L58–L110 holds the three selection classes named above. I checked the two ends of the path the label claims. `AnnotationCompiler.__init__` (`annotation/compiler.py` L56–L80) accepts `unmatched: Literal["keep","error","drop"]` and `include: str | None`, and `_application` (L122–L132) appends `BooleanAnnotationSelection(include)` only in drop mode and raises otherwise. The command line is wired at `cli/app.py` L158–L176, whose docstring reads "`--unmatched` selects keep, error, or drop behavior; `--include` COLUMN further filters", and `cli/annotation.py` L30–L51 passes both through to the compiler. The documentation link L23–L35 shows both commands. The label is neutral and describes the behaviour; none of the four filtering feature rows ("filter by q-value or score", "filter by number of peptides per protein", "filter by detection count across all samples", "filter by detection count per group") covers a sample allowlist, so it is not a duplicate. Confirms.

- [Selection policies](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/annotation/application/policies.py#L58-L110)
- [Documented commands](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/sample_annotation.md#L23-L35)

## 6. exclusion of ambiguously mapped peaks

`metamorpheus.py` L21–L29 returns `tables["peaks"].filter(pl.col("Full Sequences Mapped") == "1", pl.col("Random RT") == "False")`, and the docstring explains that FlashLFQ writes an ambiguous peak as `SEQA|SEQB`. `rule-based.md` L26 states the hook "keeps FlashLFQ peaks mapped to exactly one peptidoform", and L28 states the WOMBAT-P hook "drops and counts ambiguous FlashLFQ peaks whose `modified_peptide` names several peptides", which is the second implementation the label names. `test_joins.py` L149–L167 asserts the row is dropped. Confirms.

- [MetaMorpheus hook](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/joins/metamorpheus.py#L21-L29)
- [Documented exclusions](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/rule-based.md#L26-L28)

## 7. exclusion of random-retention-time match-between-runs peaks

The second conjunct of the same cited filter, `pl.col("Random RT") == "False"`, is what removes random-RT match-between-runs peaks, and `rule-based.md` L26 says so in as many words: the hook "drops random-RT match-between-runs peaks, which carry their target's identity". `test_joins.py` L160–L165 supplies a `Random RT: "True"` row (`PEPTIDER`) and asserts it is absent from the result. The label matches, and no filtering feature row covers it. Confirms.

- [Random RT predicate](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/joins/metamorpheus.py#L21-L29)
- [Documented behaviour](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/rule-based.md#L26-L26)

## 8. exclusion of incomplete feature or sample identifiers

`parser.py` L390–L403 selects the raw and final key columns, computes `valid = ParseStrategy._valid_final_key_rows(final_keys)` and then filters `working`, `raw` and `raw_keys` by it, so a row whose key is incomplete leaves the axis and its layer cells. `_valid_final_key_rows` (L459–L464) is `all_horizontal(all().is_not_null())` over the declared final key columns, which span feature and observation keys, matching the label's "feature or sample identifiers". `rule-coverage.md` L31, inside the cited L27–L32, states "Rows with a missing or empty-text final key component are dropped". `test_parser.py` L573–L600 asserts the removal. Confirms.

- [Axis placement](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/parser.py#L390-L403)
- [Documented rule](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/rule-coverage.md#L27-L32)

## 9. selection of the best-scoring assignment per feature

`decomposition.py` L173–L206 is `BestRankedRows`: it converts the `by` column to numbers, groups by the feature `keys`, sorts the `ranked` column by the rank (`descending=highest`, `nulls_last=True`, `maintain_order=True`) and semi-joins the winners back, so the feature table and every layer come from the winning row. `rule-based.md` L227–L229 documents `best_row` and how `rank_rows` is declared. The label's "including MSAngel and ProlineStudio" is supported by `rule-based.md` L30, which gives MSAngel's `"rank_rows": {"by": "protein_set_score", "best": "highest"}` with `"per_feature": "best_row"` and adds "ProlineStudio's ion rule does the same." This selects the best row rather than applying a score threshold, so it is not the "filter by q-value or score" row. Confirms.

- [BestRankedRows](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/decomposition.py#L173-L206)
- [rank_rows documentation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/rule-based.md#L227-L229)
- [MSAngel and ProlineStudio](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/rule-based.md#L30-L30)

## 10. selection of the best-ranked row per repeated measurement

`duplicates.py` L186–L203 is `RankedDuplicates.resolve` (class at L170–L178), which sorts one cell's rows by `[rank.is_null(), rank]` and takes the first, with summed layers reduced instead. The mode is declared in the rule document: `vendor_parse_rules/documents/metamorpheus/rules.json` L24 sets `"repeated_cells": {"mode": "keep_best", "by": "Peak_intensity", "best": "highest"}`, matching the label's `measurements.repeated_cells.mode = keep_best`. `rule-coverage.md` L42, inside the cited L38–L43, describes `keep_best` as "one row per cell by a ranking layer, with optional summed layers". `test_duplicates.py` L559–L567 asserts the winner. Confirms.

- [RankedDuplicates.resolve](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/duplicates.py#L186-L203)
- [Repeated-cell modes](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/rule-coverage.md#L38-L43)
- [MetaMorpheus rule](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/metamorpheus/rules.json#L24-L24)

# Not run

- No tool code, tests, scripts, examples or builds were run, so runtime behaviour and actual test outcomes stay unchecked; every verification here is read-only inspection of the clones at the pinned commits.
- The report's four feature entries with status "not found" (q-value or score, peptides per protein, detection count across samples, detection count per group) were not checked, since the adversary skill checks only "found" entries and new features. Their absence was not independently re-established beyond the reviewer's own searches.
- The report's Ruby self-check (YAML parse, feature labels against the part list, criterion ids, URL anchor format) was not re-run; I checked the same properties by reading the report, the part list and the cited files.
- Whether the user-supplied Boolean annotation column could be built from experimental group labels in practice was not assessed; only the built-in rules were traced.