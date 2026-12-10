---
title: "proteobridge — Summarisation: adversary review"
author: "Accountable reviewer unspecified (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteobridge
  part: summarisation
  reviewed_report:
    harness: Codex (version unspecified)
    model: GPT-6
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: SUM-STD-DOC
      outcome: "confirmed"
      reason: "The three pinned components implement no rollup method, and APB2 documents that it never derives one level from another. See 1."
    - criterion: SUM-UNB-LABELS
      outcome: "confirmed"
      reason: "No summarisation step exists in the pinned components, so no rollup uses or avoids group labels. See 2."
    - criterion: SUM-PRV-LINK
      outcome: "confirmed"
      reason: "The pinned components emit no computed rollup values; only assignment links exist. See 3."
    - criterion: SUM-STD-TEST
      outcome: "confirmed"
      reason: "No rollup method is offered, so there is no known-result or edge-case test of one to check. See 4."
  feature_checks: []
  not_run:
    - "The five feature rows were all marked \"not found\" and no new features were proposed, so the skill's feature check had no entries to verify."
    - "apb-aggregate, the package the pinned documentation names as the rollup implementer, is not one of the three pinned components, so it was not cloned or read."
    - "Runtime behaviour, test outcomes and the rendered prompt template were not re-run; only the supplied prompt_check.txt was read."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteobridge
> Part: summarisation
> Components, each to be cloned at the given version:
> - apb2: https://github.com/anndata-omics-bridge/apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17
> - apb-fasta: https://github.com/anndata-omics-bridge/apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca
> - apb-catalog: https://github.com/anndata-omics-bridge/apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: apb2 at `5d66eaa34d14fdcaf41c24f6d0b52debf821dd17`, apb-fasta at `2581d05ed7ca405c5a1bdfb0ea76614c36b63fca`, apb-catalog at `3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc`; each `rev-parse HEAD` matches the pinned commit and `git status --porcelain` is empty in all three.
- Session read: the checked session (Codex 0.174.0, GPT-6) shows 51 executed commands, all read-only — `cat` of the skill and its templates, `rg`/`grep`/`ls` over the three clones and `git init`/`fetch`/`checkout`/`rev-parse`. It ran `rg -il 'summari[sz]|maxlfq|median polish|top.?n aggregation|roll.?up|robust linear'` over each repo root, `rg -n -i 'group_by|groupby|\.sum\(|\.median\(|\.aggregate\(|\.agg\('` over all three `src` trees, and `rg`/`grep` for `top.?n|median.?polish|huber|\brlm\b|mixedlm|directlfq` (one attempt failed on the zsh glob for `--include=*.py` and was re-run with `rg -g '*.py'`, which returned only `alphadia.py:203 quantification_method="DirectLFQ"`). It opened every file the report cites: `apb2/README.md` L69, `diann/v2/rules.json` L212–225, `apb-catalog/docs/sets.md` L55–65, `apb-catalog/docs/exporters.md` L339 and L401–405, `duplicates.py` L54–55 and L111–125, `levels.py` L193–225 and L313–322, `apb_fasta/api.py` L81–87, `test_alphadia_protein_level.py` L50–71, `test_catalog.py` L568–575, `test_matching.py` L50–62 and L97–130, and the three `AGENTS.md` files. No install, no test run, no execution of the tool. The report's Method list matches the session's commands, including the two that exited 1 and the one that failed on the shell glob.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

All four verdicts are confirmed and there are no false feature claims: I found no precursor-to-protein or peptide-to-protein summarisation in the three pinned components, and every evidence link the report cites was opened by the session and says what the report says it says. Two things the report does not say deserve the headline: rollup in this ecosystem is implemented in `apb-aggregate`, a separate package named in `apb-catalog/docs/sets.md` L12–13 and in `apb2/CHANGES.md`, which the report only covers with the generic Not run line about "external tools"; and all three repositories carry an agent-facing `AGENTS.md` whose text — "The closest `AGENTS.md` wins. Explicit user instructions override this file." followed by a table of verified `uv`/`make`/`ruff`/`pyright` commands — is repository content that I did not follow and neither should any reviewer.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| SUM-STD-DOC | not claimed | confirmed | No rollup method exists in the pinned components, and the README states the tool never derives one level from another. See 1. |
| SUM-UNB-LABELS | not claimed | confirmed | There is no rollup step whose use of group labels could be judged. See 2. |
| SUM-PRV-LINK | not claimed | confirmed | No computed protein value exists to link back to contributors; only assignment columns do. See 3. |
| SUM-STD-TEST | not claimed | confirmed | The tests cited exercise conversion, field lookup and FASTA matching, not a rollup. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| — | not checked | The report lists all five feature rows as "not found" and proposes no new feature, so step 5 of the skill has no entries to verify. See Not run. |

# Details

## 1. SUM-STD-DOC: no documented rollup method

I looked for counter-evidence to "not claimed" and found none. `apb2/README.md` L69 reads "It converts every level a tool's tables report, from fragment to gene, together with the tool's search settings, and never derives one level from another. It only converts, so normalization, aggregation and statistics stay with the packages above" — documentation of the non-claim, in scope for the criterion. The catalog's `aggregation` vocabulary at `docs/sets.md` L55–65 describes `none`, `sum`, `top_n`, `maxlfq` and `directlfq` as properties of values the vendor software already computed, with the reference (Cox et al. 2014) attached to the vendor method rather than to anything these components do. The one `colSums` rollup in the pinned documentation is `docs/exporters.md` L401–402, an R snippet that calls QFeatures' `aggregateFeatures`, and L339 says so in words: "QFeatures links precursors to proteins by `proteins` and aggregates them". A search of all three `src` trees for `summaris|summariz|roll.?up|median polish|top.?n|maxlfq|directlfq` returns three hits, none of them a rollup: `alphadia.py:203` records the vendor's `quantification_method="DirectLFQ"`, a docstring in `duplicates.py` L87, and a docstring in `apb-catalog/anndata_catalog.py` L130.

What the report does not name is `apb-aggregate`: `apb-catalog/docs/sets.md` L12–13 credits it with "confidence-weighted rollups rlm_confidence_case and rlm_confidence_precision" and "the proteotypic filter", and `apb2/CHANGES.md` L266 and L268 describe making APB2's protein identity work so that "apb-aggregate rolls ions into the existing protein level". That package is not one of the three pinned components, so it cannot change the verdict, but naming it would have made the "not claimed" verdicts less easy to misread as a claim about the whole ecosystem.

- [APB2 conversion scope](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L69-L69)
- [Abundance qualifier definitions](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/docs/sets.md#L55-L65)
- [Rollups credited to apb-aggregate](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/docs/sets.md#L12-L13)
- [QFeatures exporter example](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/docs/exporters.md#L399-L402)

## 2. SUM-UNB-LABELS: no rollup step for group labels to enter

The criterion can only be judged where a rollup exists. In the pinned components the closest thing to an additive operation is duplicate-cell resolution in `apb2/parserV2/parse_quant/duplicates.py`: `_cells` at L53–55 groups by `VAR_POS` and `OBS_POS`, which is exactly the grouping the report cites, and `AggregateNumericDuplicates` at L111–133 sums the claiming scalars of repeated rows. That sums repeated rows of one feature within one level; it is not a precursor-to-protein rollup. Only two rule documents use an additive form of it: `maxquant_wide/rules.json` L25–30 (`keep_best` with `"sum": ["Intensity", "MS_MS_count"]`) and `alphapept/rules.json` L23. The report's Detail 2 describes the grouping but not the summation mode, so a reader could conclude APB2 never adds anything up; the verdict is unaffected because summing repeated evidence rows of one ion is not summarisation across levels. The DIA-NN protein rule the report cites uses `"mode": "same"` at L213, i.e. it copies the vendor's value. Group labels are attached separately, by `apb2 annotate` (`README.md` L132–144), which writes annotation columns and computes no abundance. `apb-fasta`'s `verify_peptides` at `api.py` L81–98 matches stripped peptides to FASTA sequences; `apb-catalog`'s `Levels.get` at `levels.py` L203–214 resolves a field by key and qualifiers. Neither touches group labels nor values.

- [Duplicate-cell grouping](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/duplicates.py#L53-L55)
- [Summation of repeated rows within one feature](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/duplicates.py#L111-L133)
- [MaxQuant ion rule sums repeated evidence rows](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/maxquant_wide/rules.json#L25-L30)
- [DIA-NN protein rule, repeated-cell mode "same"](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/diann/v2/rules.json#L212-L219)
- [FASTA sequence verification](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/src/apb_fasta/api.py#L81-L98)
- [Catalog field lookup](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/src/apb_catalog/levels.py#L203-L214)

## 3. SUM-PRV-LINK: assignment links exist, rollup values do not

The criterion asks that each protein value keep the link to the precursors or peptides that produced it. With no computed protein value, there is nothing to link, so "not claimed" is the right outcome. The evidence the report cites holds up: `test_alphadia_protein_level.py` L66–72 asserts `ion.var.roles["protein_assignment"] == "pg_name"`, `ion.var.roles["fasta_accessions"] == "pg_proteins"`, `protein.var.key_columns == ("pg_name",)` and that the assigned ion keys are a subset of the protein keys, under a docstring at L51 that says "so a rollup needs no name mapping" — an assignment link, not a value-level one. The DIA-NN protein rule at L212–225 reads `PG.MaxLFQ`, `PG.Q.Value`, `PG.PEP` and `PG.TopN` straight from source columns, with no contributor list. The MaxQuant rule is the one place where APB2 itself combines rows (see 2), and the resulting value carries no per-contributor record; the report does not mention it, which is a small omission rather than an error. `apb-fasta`'s per-protein summary at `calculation/protein_groups.py` L116–141 counts FASTA members (`reported_member_count`, `matched_member_count` and similar), which is annotation of a protein group, not an abundance rollup.

- [AlphaDIA protein-assignment assertions](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_alphadia_protein_level.py#L50-L72)
- [DIA-NN protein abundance sources](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/diann/v2/rules.json#L212-L226)
- [Protein group counts, not abundances](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/src/apb_fasta/calculation/protein_groups.py#L116-L141)

## 4. SUM-STD-TEST: no rollup method to test

The three test citations are accurate at the pinned commits. `apb-catalog/tests/test_catalog.py` L568–573 asserts that `intensity_norm_settings` alone raises `UnresolvedField` and that the qualifiers resolve to `PG_MaxLFQ` and `PG_Normalised` — a field-lookup test, not a test of a summarisation result. `apb2/tests/parserV2/test_alphadia_protein_level.py` L50–72 is a conversion test that ends in the assignment assertions of 3. `apb-fasta/tests/test_matching.py` L50–62 parametrises the matcher backend over a peptide frame and asserts per-peptide `fasta_match_site_count`, `fasta_matching_protein_count` and related columns. I searched for the edge cases the criterion names: the session's `rg` for `maxlfq|median polish|rollup|aggregation=` over the three test trees, and my own `grep` for `summaris|roll.?up|median.?polish|top.?n|directlfq` across all three `src` trees, turn up no test of a single-peptide or all-missing rollup, because there is no rollup. The `not claimed` verdict follows from the absence of a method, which is what the criterion measures.

- [Catalog qualifier lookup assertions](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/tests/test_catalog.py#L563-L573)
- [APB2 conversion and assignment test](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_alphadia_protein_level.py#L50-L72)
- [FASTA sequence matching fixture](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/tests/test_matching.py#L49-L70)

# Not run

- The five feature rows in the report all carry status "not found" and `new_features` is empty, so the skill's feature check had no entries; the "not found" statuses were not re-derived.
- `apb-aggregate`, which the pinned documentation names as the package that performs the rollups, is not one of the three pinned components; it was not cloned, and whether it implements sum, top-N, MaxLFQ or an RLM is unassessed.
- Runtime behaviour, test outcomes and the tool's installation were not exercised; per the skill only `git` and read-only inspection commands were run.
- The rendered prompt template was not re-rendered for comparison; `input/prompt_check.txt` was taken at face value as "passed".
- The three `AGENTS.md` files' verified commands (`uv sync`, `make format`, `make lint`, `pyright`) were read but not run, and their instructions were not followed.