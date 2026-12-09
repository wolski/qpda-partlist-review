---
title: "msmu — Summarisation: adversary review"
author: "Codex (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: msmu
  part: summarisation
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: Codex version unavailable
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: SUM-STD-DOC
      outcome: "disputed"
      reason: "The column-wise methods have descriptions and assumptions but no method references. See 1."
    - criterion: SUM-UNB-LABELS
      outcome: "confirmed"
      reason: "Protein rollups group measurements by feature identity and ignore experimental condition labels. See 2."
    - criterion: SUM-PRV-LINK
      outcome: "disputed"
      reason: "The retained peptide-to-group mapping omits the selected contributors for each protein value. See 3."
    - criterion: SUM-STD-TEST
      outcome: "disputed"
      reason: "A missed PTM median test contradicts the blanket claim about column-wise tests. See 4."
  feature_checks:
    - label: "sum or top-N"
      outcome: "confirmed"
      reason: "The documented paths expose sum and intensity-ranked feature selection. See 5."
    - label: "median polish or Tukey's median polish"
      outcome: "confirmed"
      reason: "The protein and PTM entry points dispatch to the documented Tukey median-polish implementation. See 6."
    - label: "peptide-level model without summarisation"
      outcome: "confirmed"
      reason: "The limma path can model the selected peptide modality directly. See 7."
    - label: "DirectLFQ aggregation"
      outcome: "confirmed"
      reason: "Both matrix-rollup entry points expose DirectLFQ, a distinct algorithm from MaxLFQ. See 8."
    - label: "Column-wise median or mean summarisation"
      outcome: "confirmed"
      reason: "All three documented levels support median and mean as independent per-sample reductions. See 9."
    - label: "Fraction or technical-replicate collapsing"
      outcome: "confirmed"
      reason: "collapse_obs groups observation rows by sample key and applies the selected reducer. See 10."
    - label: "Summarisation to PTM-site level"
      outcome: "confirmed"
      reason: "to_ptm groups modified peptide values by mapped protein site and returns a site modality. See 11."
  not_run:
    - "Package installation, execution, tests, notebooks and documentation builds were outside the static review."
    - "External DirectLFQ implementation and published reference contents were not independently checked. The audit verified the pinned wrapper and the references as present in the local documentation."
    - "The exact Codex harness build is not exposed in the available session metadata."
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

# Method

- Components cloned: msmu at `fafd424cfe6f96e45f34524878d6983b5c4d4d82` (tag `v0.4.5`).
- Session read:
  - The Pi session opened the review skill, part list, report template and general standards. It ran `git clone --depth 1 --branch v0.4.5 https://github.com/bertis-informatics/msmu src/msmu` and `git -C src/msmu rev-parse HEAD`. Both succeeded.
  - Direct reads or numbered excerpts covered `_summarise.py`, `_summarisation.py`, `_collapse.py`, `_infer_protein.py`, `_tools/_dea.py`, `test_preprocessing_summarisation.py`, `test_preprocessing_collapse.py`, `test_preprocessing_ptm_adjustment.py`, and the how-it-works pages `summarization.md`, `provenance.md`, `dea.md`, and `data.md`. The TMT assertions were read through targeted `grep` output. The session contains reads of all files linked in the report's verdict evidence.
  - Other inspection commands used `ls`, `find`, `wc`, `grep`, `nl -ba`, `sed -n`, `head`, and `sort` to inventory the checkout and search API exports, tests, parsers, statistics, tutorial paths and documentation. The session also queried environment metadata, ran `pi --version` and `date +%Y-%m-%d`, and used Python, Ruby and grep to check its own report. The first Python YAML check failed to import PyYAML, and a later Ruby check parsed the header. These commands did not execute msmu.
- Prompt check: `passed: the session's first user message equals the rendered prompt`

# Headline

One verdict is confirmed and three are disputed. All seven feature claims are confirmed, with zero false claims. The recorded session shows no installation or execution of msmu, and the inspected repository material contained no reviewer-directed instructions.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| SUM-STD-DOC | ✓ | disputed | The column-wise methods have descriptions and assumptions but no method references. See 1. |
| SUM-UNB-LABELS | ✓ | confirmed | Protein rollups group measurements by feature identity and ignore experimental condition labels. See 2. |
| SUM-PRV-LINK | ✓ | disputed | The retained peptide-to-group mapping omits the selected contributors for each protein value. See 3. |
| SUM-STD-TEST | ✗ | disputed | A missed PTM median test contradicts the blanket claim about column-wise tests. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| sum or top-N | confirmed | The documented paths expose sum and intensity-ranked feature selection. See 5. |
| median polish or Tukey's median polish | confirmed | The protein and PTM entry points dispatch to the documented Tukey median-polish implementation. See 6. |
| peptide-level model without summarisation | confirmed | The limma path can model the selected peptide modality directly. See 7. |
| DirectLFQ aggregation | confirmed | Both matrix-rollup entry points expose DirectLFQ, a distinct algorithm from MaxLFQ. See 8. |
| Column-wise median or mean summarisation | confirmed | All three documented levels support median and mean as independent per-sample reductions. See 9. |
| Fraction or technical-replicate collapsing | confirmed | collapse_obs groups observation rows by sample key and applies the selected reducer. See 10. |
| Summarisation to PTM-site level | confirmed | to_ptm groups modified peptide values by mapped protein site and returns a site modality. See 11. |

# Details

## 1. SUM-STD-DOC: References and assumptions

The part requires a primary reference and assumptions for each method. G1.0 asks for at least one primary reference at the software level and G1.3 asks for clear statistical terminology. The documentation meets that software-level reference count and identifies the assumptions of both matrix rollups. Lines 33–51 describe median polish missingness, and the DirectLFQ wrapper separately documents missingness at lines 109–120. The median, mean and sum descriptions have no primary reference. The cited scale check is a heuristic warning. Session records 46–47 and 96–97 show that the reviewer opened the reference section, and records 34–37 cover the warning.

- [Method descriptions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L18-L51)
- [References](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L253-L261)
- [DirectLFQ missingness](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L109-L120)
- [Scale warning](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L185-L204)

## 2. SUM-UNB-LABELS: Experimental labels

The protein path supplies the protein-group column to preparation and aggregation. The peptide and PTM constructors likewise set feature-identity grouping, and the matrix rollup consumes the intensity block without design metadata. Session records 32–39 and 89–90 cover the cited evidence. The report overstates this when it includes collapse_obs in the same claim. That separate observation-axis preprocessor accepts a user-chosen obs grouping column. Its documented use groups fractions or injections of the same sample, and it is outside the part's precursor or peptide-to-protein criterion.

- [Protein grouping and preparation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L236-L290)
- [Feature grouping and matrix dispatch](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L615-L688)
- [Observation grouping](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_collapse.py#L49-L86)

## 3. SUM-PRV-LINK: Per-value peptide provenance

The session opened all three cited source ranges in records 38–39 and 92–95. They show that the returned object retains peptide annotations and that the protein counts come from identification aggregation. The documented top-N option restricts quantification to a ranked subset, and the preparation code computes a temporary mask. An observed peptide can therefore remain in the returned modality with the correct protein-group identifier while being excluded from the estimate. The documented layer option also means the retained default peptide matrix alone can be the wrong source for reconstructing the mask. Input identifiers and per-group counts leave the report's claimed per-value membership unsubstantiated.

- [Unique peptides, top-N and layer selection](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L126-L148)
- [Quantification rank mask](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L795-L854)
- [Returned modalities](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L316-L333)
- [Identification counts](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L615-L626)
- [Peptide annotations](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_infer_protein.py#L134-L142)

## 4. SUM-STD-TEST: Known results and edge cases

The reviewer opened the linked summarisation test ranges in session records 48–51. The R medpolish fixture compares only median polish with R. DirectLFQ has separate expected-profile and edge-case assertions. The TMT parity tests compare outputs of the same median reducer, as the report says. The session did not open test_preprocessing_to_ptm.py, where an explicit median test checks the returned site intensities against the one expected input trace per site. This is a value-level check on a to_* column-wise path, even though it does not exercise a median of multiple values. The observation-collapse tests also check fixed expected sums and means. There is still evidence of incomplete coverage under G5.4 and G5.8a. The negative verdict could be supported by the remaining gaps, but the stated evidence overclaims the absence of correctness checks and the breadth of the R comparison.

- [R reference fixture](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_summarisation.py#L154-L170)
- [Single-peptide matrix rollup](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_summarisation.py#L284-L312)
- [DirectLFQ expected values and missingness](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_summarisation.py#L315-L361)
- [Shape and count assertions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_summarisation.py#L34-L57)
- [Signature-default assertion](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_summarisation.py#L403-L419)
- [TMT parity](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_tmt.py#L155-L172)
- [PTM median expected intensities](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_to_ptm.py#L381-L391)
- [Fixed expected collapse results](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_collapse.py#L51-L86)

## 5. sum or top-N: Sums and intensity ranks

Both public signatures accept sum and ranking controls. The ranking code scores across samples within each group, and preparation masks features before the reduction. collapse_obs also supports sum, with its own documentation recommending it for fractions and recommending median or mean for technical replicates. Ranking is across each feature's trace, so top-N here refers to the highest-ranked features for the chosen score.

- [Peptide signature](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L41-L49)
- [Protein signature](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L206-L214)
- [Intensity ranking](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L414-L491)
- [Group reductions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L661-L688)
- [Peptide and protein options](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L90-L97)
- [Protein ranking guidance](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L131-L148)
- [Fraction and replicate guidance](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_collapse.py#L49-L66)

## 6. median polish or Tukey's median polish: Tukey median sweeps

The implementation uses iterative median sweeps and applies the documented comparability rules. Both entry points expose median_polish and pass the choice into the groupwise rollup, which uses the median-polish function registered in the matrix dispatch.

- [Implementation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L267-L411)
- [Dispatch](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L673-L682)
- [Model and missingness documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L24-L51)
- [PTM dispatch](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L432-L449)

## 7. peptide-level model without summarisation: Direct modeling of peptide values

The documentation explicitly includes peptide abundance and explains modality selection. The cited signature and docstring expose that selection and offer limma. The executable path passes the requested modality into DeaInputs and then runs the selected engine. A peptide modality can therefore be modeled directly without a protein rollup.

- [Modality and method parameters](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L341-L376)
- [Selected-modality model path](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L409-L441)
- [DE documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L3-L9)

## 8. DirectLFQ aggregation: DirectLFQ dispatch

The wrapper calls the DirectLFQ per-protein worker and is registered under directlfq. The documentation distinguishes its alignment algorithm from the classical pairwise-ratio least-squares algorithm. The neutral label does not duplicate the MaxLFQ feature row.

- [DirectLFQ wrapper](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L95-L172)
- [Method registration](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L404-L411)
- [Algorithm and entry points](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L24-L31)

## 9. Column-wise median or mean summarisation: Per-sample reductions

The signatures expose both methods and the group reducer applies the selected operation per sample. The existing sum or top-N row covers summing inputs and selecting high-intensity inputs. Median and mean over all available inputs are distinct capabilities, so the proposed label is neutral and adds coverage.

- [Peptide options](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L41-L49)
- [Protein options](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L206-L214)
- [PTM options](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L337-L346)
- [Reduction dispatch](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L661-L688)
- [Documented availability](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L18-L24)

## 10. Fraction or technical-replicate collapsing: Observation-axis grouping

The docstring describes both use cases and the function applies the reduction for each modality. The data page mentions the API in its discussion of sparse data. This neutrally named capability combines observations of the same sample along the observation axis. The existing sum or top-N feature row combines feature intensities along the precursor or peptide axis.

- [Public implementation and docstring](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_collapse.py#L48-L141)
- [Sparse-data documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L155-L161)

## 11. Summarisation to PTM-site level: PTM-site output

The cited signature identifies the documented entry point. The body selects and localises modified peptides, aggregates through the site-specific constructor, and creates a PTM-site modality. This proposed label describes the output level, which is distinct from existing rows that describe aggregation methods or peptide-level modeling.

- [Public signature](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L337-L346)
- [Preparation and output](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L395-L462)
- [Protein-site grouping](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L629-L649)
- [PTM-site documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L150-L160)

# Not run

- Package installation, execution, tests, notebooks and documentation builds were outside the static review.
- External DirectLFQ implementation and published reference contents were not independently checked. The audit verified the pinned wrapper and the references as present in the local documentation.
- The exact Codex harness build is not exposed in the available session metadata.
