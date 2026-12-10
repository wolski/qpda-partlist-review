---
title: "alphapepttools — Normalisation: adversary review"
author: "automated reviewer (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: alphapepttools
  part: normalisation
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: Codex version unavailable
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: "NRM-STD-DOC"
      outcome: "disputed"
      reason: "The total-intensity strategies lack a method-specific primary reference, and the cited IRS tutorial section contains no references. See 1."
    - criterion: "NRM-UNB-LABELS"
      outcome: "disputed"
      reason: "The negative finding is supported by the group-wise normalization path, but the IRS citation stops at its signature. See 2."
    - criterion: "NRM-PRV-RAW"
      outcome: "disputed"
      reason: "The design supports preserving raw values, but the cited tutorial range omits the unnormalised log2 baseline and IRS output. See 3."
    - criterion: "NRM-STD-TEST"
      outcome: "disputed"
      reason: "Fixed-output tests exist, but the session does not show the cited scale-only assertions. See 4."
  feature_checks:
    - label: "choice among several normalisation methods"
      outcome: "false claim"
      reason: "Both APIs exist, but the cited implementation range shows only the normalize signature and omits IRS. See 5."
    - label: "median or mean centring"
      outcome: "false claim"
      reason: "The cited code aligns sample totals by multiplication, and the additional scaler centres features across samples. See 6."
    - label: "robust scaling (e.g. z-score with robust estimators)"
      outcome: "confirmed"
      reason: "The cited docstring and implementation agree on median centring and interquartile-range scaling. See 7."
  not_run:
    - "Runtime behaviour, test execution and notebook outputs were not checked because the skill requires read-only inspection."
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

- Components cloned: alphapepttools at `a72c02b051954b2bc63b8b3abf89d58c2fad7445`.
- Session read: The reviewer read the review skill, part list, report template and general standards. The session shows cloning the tag, checking HEAD and worktree status, and using file listings, reads, searches and numbered excerpts. Files opened included `norm.py`, `data.py`, `transform.py`, package exports, decorator and utility modules, the API index, README, changelog, bibliography, TMT and PCA tutorial excerpts, `test_norm.py` and part of `test_data.py`. The reviewer queried the pi version, wrote and reread the report, and used Python, Node and Ruby to check the report’s front matter. Ruby returned the final successful YAML check. Study notebooks appeared in searches, with no corresponding notebook execution. The session supports the report’s claims about cloning and static inspection.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

The prompt check passed. The audit confirmed zero verdicts as written, disputed four, and found two false feature claims among the three checked, including one where the feature exists but its cited implementation range is incomplete. The original session shows no tool installation or execution.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| NRM-STD-DOC | ✓ | disputed | The total-intensity strategies lack a method-specific primary reference, and the cited IRS tutorial section contains no references. See 1. |
| NRM-UNB-LABELS | ✗ | disputed | The negative finding is supported by the group-wise normalization path, but the IRS citation stops at its signature. See 2. |
| NRM-PRV-RAW | ✓ | disputed | The design supports preserving raw values, but the cited tutorial range omits the unnormalised log2 baseline and IRS output. See 3. |
| NRM-STD-TEST | ✓ | disputed | Fixed-output tests exist, but the session does not show the cited scale-only assertions. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| choice among several normalisation methods | false claim | Both APIs exist, but the cited implementation range shows only the normalize signature and omits IRS. See 5. |
| median or mean centring | false claim | The cited code aligns sample totals by multiplication, and the additional scaler centres features across samples. See 6. |
| robust scaling (e.g. z-score with robust estimators) | confirmed | The cited docstring and implementation agree on median centring and interquartile-range scaling. See 7. |

# Details

## 1. NRM-STD-DOC: Primary references

The part criterion adds a per-method requirement to G1.0. The `normalize` docstring defines both targets, satisfying the relevant terminology check in G1.3. The tutorial describes equal protein loading and derives the mean-of-totals strategy. Its introduction cites Huang et al. for an overview of TMT normalisation, without identifying a primary reference for either implemented total-intensity strategy. The IRS docstring supplies the Plubell reference and explains reference selection. The tutorial range cited as containing IRS references describes assumptions and usage, while its bibliography is earlier in the notebook.

- [Strategy definitions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L135-L154)
- [IRS assumptions and references](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L257-L298)
- [Tutorial introduction and bibliography](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb#L17-L35)
- [Total-sum assumptions and mean formula](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb#L415-L433)
- [IRS tutorial section cited by the report](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb#L602-L622)

## 2. NRM-UNB-LABELS: Group labels

The documented `normalize` path computes statistics separately for any caller-selected observation column. The TMT example uses technical plex labels. The relevant documentation explains why scaling is done per plex, but I found no explanation of the downstream test consequences of using biological groups. The report’s cited IRS range ends at the function signature. The explanation of what defines a run begins at line 259 and the grouping code is at line 321. IRS in the tutorial uses technical run labels, while the generic `normalize` path provides the basis for the negative finding.

- [Group-wise option](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L150-L154)
- [Group-wise implementation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L218-L233)
- [IRS signature cited by the report](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L248-L256)
- [IRS description and run grouping](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L257-L279)
- [Within-plex tutorial example](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb#L431-L446)

## 3. NRM-PRV-RAW: Retention of unnormalised values

The documented `normalize` example copies `X` into a working layer before normalising it. Both functions replace the selected matrix or layer, so keeping both versions in the same object requires a separate input copy. With `inplace=False`, the original object retains its values and a separate object receives the result. The cited tutorial lines show copying `raw` into `normalized__tss` and creating a log-transformed TSS layer. The unnormalised `log2` baseline and the IRS output are created in separate notebook cells outside that citation.

- [Layer copy and separate-object example](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L189-L208)
- [IRS layer read and write](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L311-L359)
- [Cited TSS cell](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb#L443-L450)
- [Raw and log2 baseline creation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb#L250-L252)
- [IRS output layer creation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb#L618-L622)

## 4. NRM-STD-TEST: Correctness tests and session coverage

The pinned tests assert fixed expected outputs and factors for the two total-intensity strategies, and use hand-specified factors to check both IRS reference modes. These satisfy G5.4, and the reviewed fixtures use fixed inputs, so G5.5 requires no seed in these cases. The session shows a full read of `test_norm.py`. For the cited `test_data.py` range, the session shows a name search and a numbered excerpt ending at line 860. The actual centre-only and scale-only assertions occur after that excerpt. The assertions exist at the pinned version, but the original session does not show that the reviewer read them.

- [Total-intensity assertions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_norm.py#L90-L191)
- [IRS expected outputs and assertions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_norm.py#L195-L353)
- [Scale-and-centre test range cited by the report](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_data.py#L749-L905)

## 5. choice among several normalisation methods: Method selection

The API index points to both functions and the tutorial demonstrates IRS. The report’s single implementation citation ends at the `normalize` signature, which lists the strategy options. Its dispatch and the separate IRS implementation are outside the cited range, so the row’s implementation link fails to substantiate the full claim even though users have this choice.

- [Cited implementation range](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L125-L134)
- [Public API entries](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L15-L19)
- [Strategy dispatch](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L210-L233)
- [IRS factors and layer output](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L321-L359)

## 6. median or mean centring: Sample-wise centring

The part list defines this row as centring on a sample mean or median. `normalize` sums each sample row and multiplies it by a factor derived from the mean or median of the sample totals. `scale_and_center` can subtract a mean or median across observations for each feature, along a different axis, and it is absent from the row’s cited implementation and documentation ranges.

- [Cited total-intensity helpers](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L34-L122)
- [Cited strategy definitions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L143-L149)
- [Feature-wise centring documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L828-L845)

## 7. robust scaling (e.g. z-score with robust estimators): Robust scaling

The public function maps `scaler="robust"` to `RobustScaler` with the 25th and 75th percentiles and passes through the centring and scaling flags. The docstring describes median centring and IQR scaling. The same function exposes standard scaling with mean and standard deviation.

- [Scaler documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L828-L845)
- [Scaler selection and application](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L895-L917)

# Not run

- Runtime behaviour, test execution and notebook outputs were not checked because the skill requires read-only inspection.
