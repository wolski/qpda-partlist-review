---
title: "msmu — Transparency: adversary review"
author: "wolski (AI-assisted, Codex version unreported / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: msmu
  part: transparency
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: Codex (version unreported)
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: TRN-PRV-VALUE
      outcome: "confirmed"
      reason: "The filtered output retains filter definitions and a call log without a history for each removed value. See 1."
    - criterion: TRN-PRV-STEP
      outcome: "disputed"
      reason: "The documented differential-expression step returns a separate result while its event is stored on the input MuData. See 2."
    - criterion: TRN-STD-REPRO
      outcome: "disputed"
      reason: "G1.5 applies to claims in the associated publication, and the repository evidence does not establish what the unread preprint claims. See 3."
  feature_checks:
    - label: command provenance with hash-verified replay
      outcome: "false claim"
      reason: "The pinned feature citations show logging and mention replay, while hash verification is implemented and described outside the cited ranges. See 4."
  not_run:
    - "The bioRxiv preprint (DOI 10.64898/2026.01.07.698308) and any associated reproduction materials outside the pinned clone were outside the repository-only audit. The publication's performance claims and any corresponding code remain unverified."
    - "msmu, its tests, and its examples were inspected as source only, as required by the skill."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: msmu
> Part: transparency
> Components, each to be cloned at the given version:
> - msmu: https://github.com/bertis-informatics/msmu at v0.4.5
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: msmu at `fafd424cfe6f96e45f34524878d6983b5c4d4d82` (tag `v0.4.5`)
- Session read:
  - Lines 6–14 show reads of the review skill, part list and report template, a successful clone, and a call to `git -C src/msmu rev-parse HEAD; ls src/msmu` that returned the pinned SHA. The standalone form of the SHA command listed in the report was part of compound calls.
  - Lines 15–48 show `find`, `sort`, `ls`, `head`, `wc`, `grep`, `cat`, `sed` and `nl` for repository discovery and inspection. The reviewer opened `README.md`, `docs/how-it-works/{provenance,filter}.md`, `msmu/{__init__,_provenance}.py`, `msmu/_plotting/__init__.py`, `msmu/_core/{_status,_provenance}.py`, and `msmu/_preprocessing/{_missingness,_filter}.py`. The G1.5 text was returned by `grep`. Attempts to inspect `msmu/msmu.py` produced a missing-file diagnostic.
  - Lines 49–72 show `head`, `grep`, `wc`, `sort` and `nl | sed` returning excerpts of `msmu/_core/_replay.py`, `tests/{test_provenance,test_replay}.py`, `docs/how-it-works/{provenance,filter}.md`, `README.md`, `CHANGELOG.md`, `docs/index.md`, `msmu/_preprocessing/_filter.py`, and the plotting and provenance exports. Searches returned the cited lines of `docs/how-it-works/{data,dea}.md` and excerpts from the verification and Fulcher imputation notebooks.
  - Lines 73–86 show `env | grep`, `git rev-parse`, `git log`, and `pi --version`, followed by the report write, two Python YAML parse attempts that failed on the missing `yaml` module, a successful Python structural and link-SHA check, an attempted `pip3 install --quiet --user pyyaml`, and a read of the written report. The report's read-only command summary omits the Python checks and install attempt. The install output was suppressed and the subsequent Python import still failed. The record shows no msmu installation, import, test run or example execution.
- Prompt check: `passed: the session's first user message equals the rendered prompt`

# Headline

One verdict is confirmed, two are disputed, and one feature claim receives a false-claim outcome because its citations miss the hash-verification code and documentation. The session records an undeclared PyYAML installation attempt and shows no execution of msmu. No reviewer-directed repository instructions surfaced in the inspected material.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TRN-PRV-VALUE | ✗ | confirmed | The filtered output retains filter definitions and a call log without a history for each removed value. See 1. |
| TRN-PRV-STEP | ✓ | disputed | The documented differential-expression step returns a separate result while its event is stored on the input MuData. See 2. |
| TRN-STD-REPRO | not claimed | disputed | G1.5 applies to claims in the associated publication, and the repository evidence does not establish what the unread preprint claims. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| command provenance with hash-verified replay | false claim | The pinned feature citations show logging and mention replay, while hash verification is implemented and described outside the cited ranges. See 4. |

# Details

## 1. TRN-PRV-VALUE: filter masks precede subsetting

The reviewer opened the filter implementation and obtained the cited DEA and data documentation lines through a search that returned their full text. `add_filter` first stores observation- or feature-level masks, then stores a rule definition for explicitly named filters. `apply_filter` subsets both axes and replaces the modality, leaving no record of individual removed measurements in the returned object. The call log records the operation, and the filter documentation says the function prints the applied filter columns, so the report's description of the removal as silent is imprecise. DEA leaves untestable feature results as NaN, the data guide describes layers that can hold externally imputed values, and the Fulcher tutorial assigns imputation to PIMMS. These facilities do not supply the full per-value history the criterion requires.

- [Stored masks and named rules](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L101-L145)
- [Subsetting and returned object](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L297-L316)
- [Filter logging](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L74-L86)
- [DEA missing-value handling](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L26-L30)
- [Layer storage](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L30-L35)

## 2. TRN-PRV-STEP: differential-expression history stays on the input

The session contains the cited source, documentation and both test excerpts. The decorator binds defaults and attaches event history to returned MuData for the supported paths that return one. The documented `run_de()` entry point is itself decorated and returns a `DeaResult`. The logger explicitly treats that result as an output entity but writes the event into the input MuData when there is no returned MuData. This is a designed exception to recording each processing step with its output. Hashing can also be disabled, some argument values are summarized, and nested calls are represented by the outer event. The cited tests inspect selected parameter and environment fields with hashing disabled and compare data hashes and function-name sequences for a supported replay workflow.

- [Documented DEA entry point and result type](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L340-L391)
- [Decorator scope and parameter capture](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L526-L585)
- [DEA output entity and log target selection](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L639-L666)
- [Optional hashing](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L25-L35)
- [Parameter and environment assertions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_provenance.py#L32-L49)
- [Replay assertions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_replay.py#L39-L49)

## 3. TRN-STD-REPRO: the cited publication determines applicability

The reviewer opened the README and changelog ranges. The README establishes that there is an associated preprint, and the changelog establishes that there is a reproducible Fulcher tutorial. The G1.5 standard refers to the results underlying performance claims in associated publications. The repository keyword searches and the absence of an explicit paper-to-tutorial link do not establish that the preprint makes no such claim. The session contains no preprint read. The verdict is therefore unsupported, and the audit does not establish whether applicable reproduction code exists.

- [Associated preprint citation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/README.md#L51-L55)
- [Fulcher tutorial and workflow script](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/CHANGELOG.md#L43-L47)

## 4. Command provenance with hash-verified replay: the cited ranges miss verification

The public provenance module exports all five listed entry points. The proposed label is neutral, and the part's three existing feature rows cover per-value history, visual QC and analysis reports. The report's feature evidence at `_core/_provenance.py:526–666` implements logging. Its documentation at `provenance.md:1–23` mentions replay and describes the continuity check during ordinary processing. The actual replay implementation checks the recorded input and output hashes for supported file-backed workflows, and the dedicated replay section explains this behavior. The session opened those relevant replay sections, but the feature entry did not cite them. The false-claim outcome applies to the supplied evidence ranges. The capability itself exists at the pinned version.

- [Public provenance exports](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_provenance.py#L1-L12)
- [Feature's cited logging implementation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L526-L666)
- [Feature's cited documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L1-L23)
- [Replay input and output verification](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L262-L323)
- [Output digest comparison](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L351-L361)
- [Replay, script and environment documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L70-L89)

# Not run

- The bioRxiv preprint (DOI 10.64898/2026.01.07.698308) and any associated reproduction materials outside the pinned clone were outside the repository-only audit. The publication's performance claims and any corresponding code remain unverified.
- msmu, its tests, and its examples were inspected as source only, as required by the skill.
