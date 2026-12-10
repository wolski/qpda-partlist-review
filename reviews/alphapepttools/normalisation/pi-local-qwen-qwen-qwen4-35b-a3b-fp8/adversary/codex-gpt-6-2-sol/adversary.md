---
title: "alphapepttools — Normalisation: adversary review"
author: "QPDA review harness (AI-assisted, Codex version unavailable / gpt-6.2-sol)"
date: 2026-10-16
qpda:
  schema: 1
  kind: adversary
  tool: alphapepttools
  part: normalisation
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: Codex (version unavailable)
  model: gpt-6.2-sol
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: NRM-STD-DOC
      outcome: "confirmed"
      reason: "The tutorial states the total-sum assumption, but the method lacks a primary citation. See 1."
    - criterion: NRM-UNB-LABELS
      outcome: "confirmed"
      reason: "The docs explain grouping by plex but omit its consequence for downstream tests. See 2."
    - criterion: NRM-PRV-RAW
      outcome: "confirmed"
      reason: "The documented TMT workflow explicitly preserves raw values in a layer. See 3."
    - criterion: NRM-STD-TEST
      outcome: "confirmed"
      reason: "The cited tests compare both total-intensity strategies, IRS and both scalers against known results. See 4."
  feature_checks:
    - label: "choice among several normalisation methods"
      outcome: "confirmed"
      reason: "The cited signature offers two strategies and the API index lists all three public entry points. See 5."
    - label: "median or mean centring"
      outcome: "false claim"
      reason: "The reported strategies multiply intensities to align sample totals. See 6."
    - label: "robust scaling (e.g. z-score with robust estimators)"
      outcome: "confirmed"
      reason: "The public scaler uses median centring and interquartile-range scaling per feature. See 7."
    - label: "internal reference scaling (IRS)"
      outcome: "confirmed"
      reason: "The exported IRS method aligns run reference profiles to their geometric mean. See 8."
  not_run:
    - "Tool installation, examples, test execution and rendered HTML documentation were outside the source-only audit."
    - "The fixture values were checked as assertions in source and their independent derivation was not audited."
    - "Study notebooks were searched for relevant methods and guidance. A full notebook-by-notebook reading was outside the source checks performed."
    - "The Codex harness version was unavailable in the supplied run metadata."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: alphapepttools
> Part: normalisation
> Components, each to be cloned at the given version:
> - alphapepttools: https://github.com/MannLabs/alphapepttools at v0.5.1
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: alphapepttools at a72c02b051954b2bc63b8b3abf89d58c2fad7445
- Session read: pi tool calls and results show the clone, HEAD and worktree checks, and reads of the review skill, part list, report template and general standards. Repository reads and returned excerpts covered `README.md`, `CHANGELOG.md`, `docs/api.md`, `docs/references.bib`, the basic-workflow and TMT notebook excerpts, `pp/__init__.py`, `pp/norm.py`, `pp/transform.py`, `pp/data.py`, `_decorator.py`, `tests/pp/test_norm.py`, `tests/pp/test_data.py` and `tests/docs/test_docs.py`. The session also shows directory and file listings, source and notebook grep searches, harness metadata checks, report writes and edits, and Python and Ruby YAML checks with a Node fallback. The report describes its commands as verbatim and all exit 0, but several searches were piped or combined differently, several files were opened with pi's `read` or grep, and some YAML-check attempts failed before the successful Ruby check. The session does not show the reported wildcard grep of all tutorial notebooks as written.
- Prompt check: “passed: the session's first user message equals the rendered prompt”

# Headline

Four verdicts were confirmed and zero were disputed. One of four checked feature claims was false. The session shows no installation or execution of alphapepttools, and the inspected repository evidence contained no reviewer-directed instructions.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| NRM-STD-DOC | ✗ | confirmed | The tutorial states the total-sum assumption, but the method lacks a primary citation. See 1. |
| NRM-UNB-LABELS | ✗ | confirmed | The docs explain grouping by plex but omit its consequence for downstream tests. See 2. |
| NRM-PRV-RAW | ✓ | confirmed | The documented TMT workflow explicitly preserves raw values in a layer. See 3. |
| NRM-STD-TEST | ✓ | confirmed | The cited tests compare both total-intensity strategies, IRS and both scalers against known results. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| choice among several normalisation methods | confirmed | The cited signature offers two strategies and the API index lists all three public entry points. See 5. |
| median or mean centring | false claim | The reported strategies multiply intensities to align sample totals. See 6. |
| robust scaling (e.g. z-score with robust estimators) | confirmed | The public scaler uses median centring and interquartile-range scaling per feature. See 7. |
| internal reference scaling (IRS) | confirmed | The exported IRS method aligns run reference profiles to their geometric mean. See 8. |

# Details

## 1. NRM-STD-DOC: References and assumptions

The two `normalize` strategies are documented with formulas or descriptions, and the tutorial explicitly states the equal-total-protein assumption at line 417. That corrects the report's description of the assumption as implicit. The tutorial introduces Huang et al. in its overview of TMT methods, and the IRS docstring directly cites Plubell et al. The total-sum section gives no primary citation for its method. The scaler docstring links to scikit-learn classes, which document the implementation. The criterion requires a primary reference and assumptions for each method. The session exposed all four linked ranges.

- [Total-sum tutorial and assumption](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb#L415-L433)
- [Tutorial references](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb#L20-L36)
- [Total-intensity strategy docs](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/norm.py#L135-L165)
- [IRS references](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/norm.py#L257-L299)
- [Scaler documentation and class references](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/data.py#L822-L892)

## 2. NRM-UNB-LABELS: Group labels and downstream testing

`normalize` calculates factors independently for each group when supplied a metadata column. The tutorial uses plex as a technical factor, shows that between-plex distribution differences persist, and explains when a virtual IRS reference can be used. Its PCA discussion checks whether biological structure is retained. Those passages describe the workflow and its quality checks. The checked documentation gives no guidance on how using experimental group labels to compute the factors affects a downstream hypothesis test. The session exposed the four linked ranges.

- [Grouping options and implementation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/norm.py#L150-L154)
- [Per-group scaling](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/norm.py#L218-L233)
- [IRS group and reference parameters](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/norm.py#L247-L282)
- [Plex rationale and observed differences](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb#L429-L458)
- [IRS virtual-reference rationale](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb#L602-L608)
- [PCA quality check](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb#L954-L960)

## 3. NRM-PRV-RAW: Preservation of raw values

The TMT tutorial copies the raw layer before total-intensity scaling and then copies that normalised layer before IRS. The implementation assigns the result to the selected layer. The default in-place call with no layer replaces `X`. The docstring also offers an alternative layer workflow, although a literal sequential run of its examples would copy the already-normalised `X` from the preceding example. The tutorial independently demonstrates preservation. The session exposed the four formal evidence links. Its notebook output did not expose the report's additional line 1103 reference, which this audit verified locally.

- [Default and layer examples](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/norm.py#L179-L208)
- [Assignment and recorded factors](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/norm.py#L235-L242)
- [Copy before total-intensity scaling](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb#L436-L452)
- [Copy before IRS](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb#L611-L628)
- [Raw layer retained for comparison](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb#L1102-L1107)

## 4. NRM-STD-TEST: Known-result assertions

The total-intensity tests assert expected values and factors for fixed matrices, with both strategies exercised in the grouped path. The IRS tests assert outputs for explicit and virtual references using fixed factors. Both scalers have numeric expected results and the cited in-place test asserts them. Those correctness cases use deterministic inputs. The session exposed all formal links. Its scaler excerpt ends at line 830, so the report's centre-only and scale-only assertions are an extension beyond the returned excerpt. Both are present in the checkout. The origin of the fixtures as hand calculations is unverified.

- [Fixed normalisation fixtures and assertions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_norm.py#L13-L119)
- [Grouped results](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_norm.py#L121-L146)
- [IRS fixtures and assertions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_norm.py#L195-L345)
- [Scaler fixtures and assertions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_data.py#L749-L897)

## 5. choice among several normalisation methods: Method choice

The linked signature provides both total-intensity strategies and the implementation dispatches between them. That establishes the feature row on its own. The API index lists IRS and `scale_and_center` as well, and the public exports and separate definitions corroborate their inclusion. The report's single code range directly covers only `normalize`.

- [API index](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L12-L19)
- [Public preprocessing exports](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/__init__.py#L1-L5)
- [Total-intensity method choice](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/norm.py#L125-L149)
- [Strategy dispatch](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/norm.py#L210-L219)
- [IRS entry point](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/norm.py#L247-L268)
- [Scaler options](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/data.py#L812-L831)

## 6. median or mean centring: Total-intensity scaling

Both strategies compute a target from the mean or median of sample totals and multiply each sample by the target divided by its total. The tutorial also describes a multiplicative factor. The part-list row calls for centring on the median or mean of intensities within a sample. `scale_and_center` centres each feature across samples and therefore does not supply the sample-wise operation either.

- [Mean-total calculation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/norm.py#L69-L74)
- [Median-total calculation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/norm.py#L117-L122)
- [Tutorial formula](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb#L415-L433)
- [Feature-wise centring docs](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/data.py#L822-L845)

## 7. robust scaling (e.g. z-score with robust estimators): Robust estimator settings

The report's cited branch selects `RobustScaler` with the 25th and 75th percentiles and forwards the centring and scaling flags. The following lines apply it to the matrix. The docstring describes the per-feature median and interquartile range.

- [Scaler selection and fit](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/data.py#L902-L915)
- [Robust method documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/data.py#L828-L845)

## 8. internal reference scaling (IRS): Run reference alignment

The implementation computes a reference per feature and run from marked reference channels or the run's mean, then multiplies sample intensities by the ratio of the across-run geometric mean to their run reference. The notebook describes the same method and demonstrates the virtual reference. The proposed label names the method neutrally. The existing method-choice row covers availability of multiple options and has no IRS-specific scope.

- [IRS implementation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/norm.py#L247-L359)
- [IRS tutorial](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb#L600-L627)

# Not run

- Tool installation, examples, test execution and rendered HTML documentation were outside the source-only audit.
- The fixture values were checked as assertions in source and their independent derivation was not audited.
- Study notebooks were searched for relevant methods and guidance. A full notebook-by-notebook reading was outside the source checks performed.
- The Codex harness version was unavailable in the supplied run metadata.
