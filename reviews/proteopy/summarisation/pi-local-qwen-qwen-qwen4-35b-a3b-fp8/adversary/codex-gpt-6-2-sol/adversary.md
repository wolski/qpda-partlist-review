---
title: "proteopy — Summarisation: adversary review"
author: "unattended qpda adversary run (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteopy
  part: summarisation
  reviewed_report:
    harness: "pi 1.8.0"
    model: "Qwen/Qwen4-35B-A3B-FP8"
  harness: "Codex version unavailable"
  model: "GPT-6"
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: SUM-STD-DOC
      outcome: "disputed"
      reason: "The cited bibliography range contains MaxQuant alone and does not establish the claim about Perseus. See 1."
    - criterion: SUM-UNB-LABELS
      outcome: "confirmed"
      reason: "Documented roll-ups group by feature identity and, for DIA-NN, by sample run. See 2."
    - criterion: SUM-PRV-LINK
      outcome: "confirmed"
      reason: "The documented protein roll-up removes the standard peptide identifier column. See 3."
    - criterion: SUM-STD-TEST
      outcome: "confirmed"
      reason: "Known-value and edge-case assertions cover modification collapsing, with no comparable protein roll-up tests. See 4."
  feature_checks:
    - label: "sum or top-N"
      outcome: "false claim"
      reason: "The cited code supports protein and DIA-NN summing but omits two other implementations claimed in the row. See 5."
    - label: "modification-state collapsing to the unmodified peptide sequence"
      outcome: "confirmed"
      reason: "The documented implementation strips modification annotations and aggregates by the resulting sequence. See 6."
    - label: "overlapping-peptide collapsing by sequence containment"
      outcome: "false claim"
      reason: "The cited implementation ranges stop at the docstring and helper, before the public call and intensity aggregation. See 7."
  not_run:
    - "ProteoPy, dependency installation, tests, builds, notebooks and DIA-NN import were not run because the skill requires static inspection."
    - "Live documentation and linked primary papers were not inspected. This check used documentation in the pinned clone."
    - "The installed Codex harness version and exact model variant were unavailable in the supplied metadata."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: proteopy
> Part: summarisation
> Components, each to be cloned at the given version:
> - proteopy: https://github.com/UKHD-NP/proteopy at v0.1.1
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: proteopy at 75b031b20837be74f75e3f2be47acb2148a52be7 (v0.1.1)
- Session read:
  - The pi log records reads of its review skill, part list, report template and standards, followed by a shallow tag clone, commit and tag checks, a file listing and line counts.
  - Numbered repository reads covered `proteopy/pp/quantification.py`, both relevant `__init__.py` files, `proteopy/read/diann.py`, `proteopy/utils/anndata.py`, `proteopy/pl/stats.py`, `tests/pp/test_quantification.py`, README, HISTORY, AGENTS, pyproject, Sphinx API/index/references and a Bludau tutorial excerpt. Search hits also exposed parts of the Karayel tutorial, reader and utility sources, test tree, imputation, statistical tests, annotation files and Karayel download module. Every verdict evidence file was opened. The record does not substantiate full reads of all three tutorials or a numbered Karayel tutorial read.
  - The shell calls contain clone and Git inspection, listings, counts, filtered searches, numbered excerpts, date and pi version checks, report inspection and final Git status. The Method's “verbatim” command list omits wrappers and several inspection calls. The session searched the bibliography and ran the Karayel download grep, but with the recorded output filters.
  - The session wrote, read and edited `report.md`. A Python YAML-check attempt failed at the `yaml` import. A subsequent Python text check ran, so the report's blanket “No code was executed” is too broad. No tool code execution or installation appears in the session.
- Prompt check: “passed: the session's first user message equals the rendered prompt”

# Headline

Three verdicts are confirmed and one is disputed. Two feature claims fail the cited-range check even though the omitted implementations exist at the pinned commit. The session shows no ProteoPy installation or execution, and the repository contains instructions for LLM-based assistants in `AGENTS.md`, inspected as source material.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| SUM-STD-DOC | ✗ | disputed | The cited bibliography range contains MaxQuant alone and does not establish the claim about Perseus. See 1. |
| SUM-UNB-LABELS | ✓ | confirmed | Documented roll-ups group by feature identity and, for DIA-NN, by sample run. See 2. |
| SUM-PRV-LINK | ✗ | confirmed | The documented protein roll-up removes the standard peptide identifier column. See 3. |
| SUM-STD-TEST | ✗ | confirmed | Known-value and edge-case assertions cover modification collapsing, with no comparable protein roll-up tests. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| sum or top-N | false claim | The cited code supports protein and DIA-NN summing but omits two other implementations claimed in the row. See 5. |
| modification-state collapsing to the unmodified peptide sequence | confirmed | The documented implementation strips modification annotations and aggregates by the resulting sequence. See 6. |
| overlapping-peptide collapsing by sequence containment | false claim | The cited implementation ranges stop at the docstring and helper, before the public call and intensity aggregation. See 7. |

# Details

## 1. SUM-STD-DOC: Bibliography citation

The category docstring describes grouping, supported aggregations and output. The modification and overlap docstrings also specify missing-value handling and define their grouping rules. The tutorial cites Bludau et al. for the overall proteoform inference workflow and describes summation in the preprocessing cell. The central peptide-to-protein method still lacks a method-specific primary reference and a stated intensity-scale assumption, so the negative assessment is plausible under G1.0, G1.3 and the part criterion. The report's cited bibliography range, lines 34–45, contains MaxQuant only. Perseus is at lines 112–124, which the session also opened. The references page lists DIA-NN and MaxQuant under Data Processing Software and excludes Perseus from its explicit filters. The citation mismatch disputes this verdict under the review skill's evidence rule.

- [Category aggregation docstring](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L466-L517)
- [Workflow citation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/bludau-2021_tissue-specific-proteoform-inference-across-five-mouse-organs.ipynb#L7-L14)
- [Summation in preprocessing](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/bludau-2021_tissue-specific-proteoform-inference-across-five-mouse-organs.ipynb#L670-L696)
- [Cited MaxQuant entry](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/references.bib#L34-L45)
- [Perseus entry](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/references.bib#L112-L124)
- [Bibliography filters](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/references.rst#L41-L60)

## 2. SUM-UNB-LABELS: Grouping inputs

The category path validates and groups on a .var column. The protein and proteoform wrappers supply identity columns, the modification path uses stripped sequence, and the overlap path uses sequence-derived groups. The report's YAML shorthand that every key comes from .var is too broad. Its cited DIA-NN v1 path groups raw rows by sequence, protein ID and Run. The newer reader follows the same design with a resolved aggregation and intensity column. Run supplies the output sample axis. The documented grouping does not depend on experimental conditions.

- [Category grouping and public wrappers](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L522-L564)
- [Overlap grouping](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L147-L217)
- [Modification grouping](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L872-L906)
- [DIA-NN v1 grouping](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L280-L297)
- [DIA-NN newer reader and sample axis](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L520-L555)

## 3. SUM-PRV-LINK: Protein-to-peptide provenance

The category path initially joins source .var annotations. The documented quantify_proteins wrapper selects protein output, which explicitly drops peptide_id. The output builder carries existing .uns forward without adding a contributor map. A generic category roll-up can preserve the joined identifiers when called without the protein target level. Overlap grouping records peptide_group_id and modification grouping keeps counts plus optional user-selected annotations. Neither restores the guaranteed contributor link for the standard protein output.

- [Category annotation assembly](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L418-L438)
- [Documented protein output behavior](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L494-L507)
- [Protein output transformation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L441-L463)
- [Protein wrapper](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L554-L558)
- [Output assembly](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L27-L58)
- [Overlap member list creation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L194-L228)
- [Modification output annotations](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L626-L658)

## 4. SUM-STD-TEST: Assertions and edge cases

The quantification tests check fixed outputs for four modification aggregations, including single-peptide pass-through and all-missing input. Repository test searches found no tests exercising the public protein or overlap roll-ups. The empty-variable test targets the AnnData validator. The report's phrase “G5.8a-style” is imprecise because G5.8a refers to zero-length data. The distinction leaves the negative part verdict intact. The report's cited 593–620 range includes a separate three-variant count test after the single-variant assertions.

- [Quantification test imports](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_quantification.py#L1-L8)
- [Single-peptide pass-through and known outputs](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_quantification.py#L124-L195)
- [Single-variant count](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_quantification.py#L593-L609)
- [All-missing inputs](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_quantification.py#L998-L1024)

## 5. sum or top-N: Sum exists, with two implementation citations missing

The feature row's protein and DIA-NN implementation claims are supported. The cited dispatcher and category body establish protein summation, and the DIA-NN v1 range establishes precursor summation. The API and README identify the relevant functions and the notebook demonstrates both peptide calls. The supplied code ranges omit the overlap function's call to the dispatcher and the modification function's separate sum branch and aggregation call. Those paths exist in the clone and the replacement links below substantiate them. The false-claim outcome applies to the implementation evidence as submitted.

- [Sum dispatcher](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L61-L77)
- [Protein roll-up](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L466-L558)
- [DIA-NN precursor roll-up](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L280-L297)
- [Overlap aggregation call](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L341-L346)
- [Modification sum dispatcher](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L661-L669)
- [Modification aggregation call](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L893-L900)

## 6. modification-state collapsing to the unmodified peptide sequence: Modification-state grouping

The public function removes matching modification annotations from peptide identifiers, groups by the stripped sequence and writes that sequence to the output peptide identifier. The API, changelog and tutorial support the claim. The neutral label describes the grouping rule, which is distinct from the existing sum or top-N row's choice of aggregation.

- [Public modification summarisation and docstring](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L672-L742)
- [Stripping and aggregation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L872-L912)
- [Output sequence identifier](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L626-L658)
- [Changelog](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/HISTORY.md#L12-L15)
- [Tutorial call](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/bludau-2021_tissue-specific-proteoform-inference-across-five-mouse-organs.ipynb#L670-L696)

## 7. overlapping-peptide collapsing by sequence containment: Containment helper is cited but collapse implementation is omitted

The cited L92–144 shows substring-based grouping. L241–303 shows the public summariser's signature and documentation. The API, README and Sphinx index describe the feature, and the public implementation does call the extractor and collapse intensities by group. The cited implementation evidence stops before that call and aggregation. The false-claim outcome applies to the implementation evidence as submitted. The neutral label describes a sequence grouping rule distinct from the aggregation operator covered by sum or top-N.

- [Containment helper](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L92-L144)
- [Cited public signature and docstring](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L241-L303)
- [Public extraction and aggregation calls](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L309-L346)
- [Representative and output assembly](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L354-L398)
- [Feature documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/index.rst#L33-L47)

# Not run

- ProteoPy, dependency installation, tests, builds, notebooks and DIA-NN import were not run because the skill requires static inspection.
- Live documentation and linked primary papers were not inspected. This check used documentation in the pinned clone.
- The installed Codex harness version and exact model variant were unavailable in the supplied metadata.
