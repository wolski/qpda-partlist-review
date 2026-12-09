---
title: "msmu — Summarisation: AI-assisted part review"
author: "Accountable person unspecified (AI-assisted, Codex version unspecified / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: msmu
  part: summarisation
  components:
    - name: "msmu"
      repository: "https://github.com/bertis-informatics/msmu"
      version: "v0.4.5"
      commit: "fafd424cfe6f96e45f34524878d6983b5c4d4d82"
  harness: Codex
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: "SUM-STD-DOC"
      verdict: "✗"
      reason: "The guide describes all methods and cites MSstats and DirectLFQ, but gives no primary method reference for Tukey’s median polish or for the top-N selection approach. See 1."
    - criterion: "SUM-UNB-LABELS"
      verdict: "✓"
      reason: "The rollup selects and groups peptides by feature metadata and uses sample intensities without experimental condition labels. See 2."
    - criterion: "SUM-PRV-LINK"
      verdict: "✗"
      reason: "The output preserves the peptide modality and protein-level counts but lacks a contributor map for each protein value. See 3."
    - criterion: "SUM-STD-TEST"
      verdict: "✗"
      reason: "Both matrix methods have known-result, single-peptide and all-missing assertions, but numerical and edge-case coverage is incomplete for the column-wise protein rollups. See 4."
  features:
    - label: "sum or top-N"
      status: "found"
      implementation: "mm.pp.to_protein(agg_method=\"sum\", top_n=N)"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L259-L290"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L129-L146"
    - label: "median polish or Tukey's median polish"
      status: "found"
      implementation: "mm.pp.to_protein(agg_method=\"median_polish\")"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L324-L411"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L24-L39"
    - label: "MaxLFQ"
      status: "not found"
    - label: "robust linear model per protein"
      status: "not found"
    - label: "peptide-level model without summarisation"
      status: "not found"
  new_features:
    - label: "per-sample median or arithmetic mean"
      implementation: "mm.pp.to_protein(agg_method=\"median\" or \"mean\")"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L661-L688"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L18-L24"
    - label: "DirectLFQ"
      implementation: "mm.pp.to_protein(agg_method=\"directlfq\")"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L138-L172"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L24-L31"
  defects:
    - summary: "Tied intensity scores receive averaged ranks, which can exclude every peptide tied at the top when top_n=1."
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L455-L472"
  not_run:
    - "Installation, tool execution, builds, examples and test execution were outside the skill’s source-only method. Test outcomes and runtime behavior were not verified."
    - "The external DirectLFQ worker was traced to its call site. Its dependency source was outside the pinned component and was not inspected."
    - "The accountable person and Codex harness version were not supplied and could not be verified from the run metadata."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: msmu
> Part: summarisation
> Components, each to be cloned at the given version:
> - msmu: https://github.com/bertis-informatics/msmu at v0.4.5
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin.

# Method

- Components cloned: msmu at fafd424cfe6f96e45f34524878d6983b5c4d4d82.
- Commands run, verbatim, with their exit status
  - `cat .agents/skills/qpda-review/SKILL.md; ls -a` (exit 0)
  - `git clone --depth 1 --branch v0.4.5 https://github.com/bertis-informatics/msmu src/msmu` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -in -A 65 'id: summarisation|^## .*summarisation' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `git -C src/msmu rev-parse HEAD` (exit 0)
  - `rg --files --hidden -g '!.git' src/msmu` (exit 0)
  - `rg -in 'summari[sz]|maxlfq|median polish|top.n|roll.?up|directlfq' src/msmu` (exit 0)
  - `rg -n -A 6 'G1\.0|G1\.3|G5\.4|G5\.8a|G5\.8c' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `ls -a .agents/skills/qpda-review` (exit 0)
  - `nl -ba src/msmu/docs/how-it-works/summarization.md` (exit 0)
  - `nl -ba src/msmu/msmu/_preprocessing/_summarise.py` (exit 0)
  - `nl -ba src/msmu/msmu/_preprocessing/_summarisation.py` (exit 0)
  - `nl -ba src/msmu/tests/test_preprocessing_summarisation.py` (exit 0)
  - `rg -n 'to_protein|_median_polish|_directlfq|agg_method=.sum' src/msmu/tests` (exit 0)
  - `rg -n 'MaxLFQ|MaxLfq|robust linear|median polish|peptide.level model' src/msmu/msmu src/msmu/docs -g '*.py' -g '*.md'` (exit 0)
  - `head -40 harness.log` (exit 0)
  - `git -C src/msmu status --short` (exit 0)
  - `head -5 harness.log` (exit 0)
  - `rg -n 'to_protein|summarise' src/msmu/msmu/_preprocessing/__init__.py src/msmu/msmu/__init__.py` (exit 0)
  - `rg -n 'agg_method|all_missing|empty' src/msmu/tests/test_preprocessing_summarisation.py src/msmu/tests/test_preprocessing_tmt.py` (exit 0)
  - `rg -n 'def add_modality|def log_provenance|hash_after|parameters' src/msmu/msmu/_utils/_mudata.py src/msmu/msmu/_core/_provenance.py` (exit 0)
  - `rg -n '.' src/msmu/msmu/_utils/_mudata.py` (exit 0)
  - `rg -n '.*' src/msmu/docs/how-it-works/provenance.md -m 40` (exit 0)
  - `rg -n 'class MaxLfqReader|evidence|proteinGroups' src/msmu/msmu/_read_write/_maxquant.py` (exit 0)
  - `git -C src/msmu status --short` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

msmu rolls unique peptides up to protein groups using per-sample median, mean or sum, Tukey’s median polish, or DirectLFQ. An optional top-N filter ranks peptides across samples. The rollup is condition-blind, with gaps in primary references, per-value contributor links, and test coverage for the column-wise methods.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| SUM-STD-DOC | ✗ | The guide describes all methods and cites MSstats and DirectLFQ, but gives no primary method reference for Tukey’s median polish or for the top-N selection approach. See 1. |
| SUM-UNB-LABELS | ✓ | The rollup selects and groups peptides by feature metadata and uses sample intensities without experimental condition labels. See 2. |
| SUM-PRV-LINK | ✗ | The output preserves the peptide modality and protein-level counts but lacks a contributor map for each protein value. See 3. |
| SUM-STD-TEST | ✗ | Both matrix methods have known-result, single-peptide and all-missing assertions, but numerical and edge-case coverage is incomplete for the column-wise protein rollups. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| sum or top-N | found | [`mm.pp.to_protein(agg_method="sum", top_n=N)`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L259-L290), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L129-L146) |
| median polish or Tukey's median polish | found | [`mm.pp.to_protein(agg_method="median_polish")`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L324-L411), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L24-L39) |
| MaxLFQ | not found |  |
| robust linear model per protein | not found |  |
| peptide-level model without summarisation | not found |  |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| per-sample median or arithmetic mean | [`mm.pp.to_protein(agg_method="median" or "mean")`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L661-L688) |
| DirectLFQ | [`mm.pp.to_protein(agg_method="directlfq")`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L138-L172) |

# Details

## 1. SUM-STD-DOC: Method references and assumptions

The guide defines the three column-wise reductions as independent per-sample operations. It describes the additive model and missingness rules for median polish, and the alignment step and log2 input requirement for DirectLFQ. It cites the primary DirectLFQ paper and the MSstats implementation of median polish. It provides no primary citation for Tukey’s method or the optional top-N selection approach. The ordinary arithmetic reductions are described directly.

- [Method definitions and log2 input](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L18-L31)
- [Median polish missingness rules](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L33-L51)
- [Top-N selection and its missingness caveat](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L121-L133)
- [Published references listed in the guide](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L253-L261)
- [DirectLFQ wrapper and its normalization assumption](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L100-L115)

## 2. SUM-UNB-LABELS: Experimental condition labels

The protein entry point selects unique peptides through feature annotations and groups by inferred protein group. Optional intensity ranking reduces each peptide’s values across all sample columns before ranking within a protein group. The dense aggregator reduces each sample column or passes the full peptide-by-sample matrix to a rollup; the sparse reducer receives feature groups and the intensity matrix. The sample names label the output columns. Experimental condition labels do not enter selection, ranking or quantification.

- [Public signature, unique-peptide filter and selected input layer](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L205-L264)
- [Ranking and protein grouping passed to the aggregator](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L266-L290)
- [All-sample intensity rankings](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L414-L491)
- [Dense and sparse quantification dispatch](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L661-L709)

## 3. SUM-PRV-LINK: Contributors to individual protein values

The result adds a protein modality to a copy that retains the original peptide modality. Peptide annotations therefore allow a protein-group membership lookup. The protein modality stores the abundance matrix, counts, identification scores and optional decoys. The top-N mask acts on the working quantification matrix, and the output contains no record of which peptides passed it or contributed to each sample’s protein estimate. The workflow log records function parameters and dataset references at the call level.

- [Original copy and working peptide filter](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L229-L257)
- [Protein-level identification fields](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L603-L626)
- [Ranking and temporary quantification mask](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L795-L826)
- [Protein output construction](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L316-L333)
- [Modality insertion](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_utils/_mudata.py#L92-L113)
- [Documented workflow log fields](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L12-L18)

## 4. SUM-STD-TEST: Fixed results and edge cases

Median polish has numerical checks against fixed R median-polish results, plus explicit single-peptide and all-missing cases. DirectLFQ has a known-shape recovery check and explicit checks for single-peptide and all-missing inputs. For the column-wise methods, the dedicated summarisation tests include a peptide-level median shape check and a ranking mask assertion. The public protein rollup test shown there checks identification q-values. The located tests do not cover expected protein abundances, single-peptide and all-missing inputs across median, mean and sum. Explicit zero-length checks for the protein estimators were not located.

- [Median example and its assertions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_summarisation.py#L34-L57)
- [Median polish all-missing and reference-output checks](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_summarisation.py#L154-L170)
- [Median polish single-peptide protein check](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_summarisation.py#L284-L312)
- [DirectLFQ fixed-profile, single-peptide and missingness checks](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_summarisation.py#L315-L361)
- [Ranking mask and public protein q-value assertions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_summarisation.py#L403-L444)

# Defects noticed

- The guide describes `top_n` as restricting the rollup to the requested number of top peptides. The rank computation leaves pandas’ tie policy at its default, which averages tied ranks. When two peptides tie for first, their ranks are 1.5 and the `rank <= 1` mask excludes both. [Documented top-N behavior](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L129-L133), [Intensity rank calculation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L455-L472), [Rank cutoff](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L795-L806).

# Not run

- Installation, tool execution, builds, examples and test execution were outside the skill’s source-only method. Test outcomes and runtime behavior were not verified.
- The external DirectLFQ worker was traced to its call site. Its dependency source was outside the pinned component and was not inspected.
- The accountable person and Codex harness version were not supplied and could not be verified from the run metadata.
