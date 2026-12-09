---
title: "msmu — Workflow: adversary review"
author: "qpda adversary review harness operator (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: msmu
  part: workflow
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: Codex (version unavailable)
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: WRK-REP-RECORD
      outcome: "confirmed"
      reason: "Recorded settings omit the NumPy RNG state used by the documented randomised permutation path. See 1."
    - criterion: WRK-REP-RERUN
      outcome: "disputed"
      reason: "The seed gap is real, but the cited tests assert normalized hash equality and do not establish the claimed byte-identical reruns. See 2."
    - criterion: WRK-STD-EXTTEST
      outcome: "disputed"
      reason: "The cited design configures notebook tests, but the DDA-LFQ range only defines remote input URLs and the extended-test guidance is only partly met. See 3."
  feature_checks:
    - label: "pre-execution parameter validation"
      outcome: "confirmed"
      reason: "The cited code checks selected DEA parameters before the statistical test and validates the replay plan before dispatch. See 4."
    - label: "provenance record of the analysis history"
      outcome: "false claim"
      reason: "The cited decorator range ends before log storage and omits the public history reader. See 5."
    - label: "verified replay and script export of a recorded workflow"
      outcome: "false claim"
      reason: "The cited replay range only refers to the export APIs and ends before replay executes its hash checks. See 6."
  not_run:
    - "Tool installation, builds, tests, notebooks, and examples were outside the static review. Actual CI execution and the current availability of the tutorial data URLs were not verified."
    - "The published documentation site was outside the pinned-source check."
    - "The Codex harness version was not available from the supplied session metadata."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: msmu
> Part: workflow
> Components, each to be cloned at the given version:
> - msmu: https://github.com/bertis-informatics/msmu at v0.4.5
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: msmu at `fafd424cfe6f96e45f34524878d6983b5c4d4d82` (tag `v0.4.5`).
- Session read: The pi log shows reads of the review skill, part list, report template and general standards. In the clone, it shows reads or searches of `README.md`, `pyproject.toml`, `.github/workflows/release.yml`, `docs/installation.md`, `docs/how-it-works/{provenance,data,dea}.md`, `docs/tutorials/{dda-lfq,dda-tmt,dia-lfq,ptm,dea,verification}.ipynb`, `msmu/_core/{_provenance,_replay}.py`, `msmu/_statistics/{_permutation,_permutation_core}.py`, `msmu/_tools/{_dea,_pca,_umap}.py`, `tests/conftest.py` and `tests/test_replay.py`. Commands covered cloning and checking HEAD, directory and tracked-file listings, source searches and excerpts, and a symlink existence check. The session wrote the report and parsed its YAML. The report calls its command list verbatim, but several commands are abbreviated or differ from the log. For example, the notebook seed search was piped to `head` and the log shows empty output without the claimed exit status of 1.
- Prompt check: passed. “passed: the session's first user message equals the rendered prompt”

# Headline

One verdict is confirmed and two are disputed. Two feature entries are false claims under the cited-range rule, although both capabilities exist elsewhere in the pinned source. The reviewer session shows no installation or execution of msmu or its tests.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| WRK-REP-RECORD | ✗ | confirmed | Recorded settings omit the NumPy RNG state used by the documented randomised permutation path. See 1. |
| WRK-REP-RERUN | ✗ | disputed | The seed gap is real, but the cited tests assert normalized hash equality and do not establish the claimed byte-identical reruns. See 2. |
| WRK-STD-EXTTEST | ✓ | disputed | The cited design configures notebook tests, but the DDA-LFQ range only defines remote input URLs and the extended-test guidance is only partly met. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| pre-execution parameter validation | confirmed | The cited code checks selected DEA parameters before the statistical test and validates the replay plan before dispatch. See 4. |
| provenance record of the analysis history | false claim | The cited decorator range ends before log storage and omits the public history reader. See 5. |
| verified replay and script export of a recorded workflow | false claim | The cited replay range only refers to the export APIs and ends before replay executes its hash checks. See 6. |

# Details

## 1. WRK-REP-RECORD: permutation RNG state is absent from provenance

Provenance records defaults and package versions, and PCA and UMAP expose a recorded `random_state`. The environment capture reads `PYTHONHASHSEED`, which controls Python hashing. The documented `run_de` permutation methods use the global NumPy RNG in randomised mode, and the public signature offers no seed argument. The source search found no capture of that RNG's state. DEA provenance lives on the input MuData object, while `run_de` returns a separate analysis result. The session opened the cited files.

- [Recorded call metadata](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L12-L23)
- [Environment capture](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L395-L451)
- [DEA signature and documented methods](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L340-L388)
- [Exact and randomised splits](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_permutation_core.py#L23-L37)
- [DEA provenance storage](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L646-L666)

## 2. WRK-REP-RERUN: hash equality has narrower scope than byte equality

The randomised DEA design independently supports the negative conclusion for the full analysis. Replay is documented for file-backed workflows with supported MuData results, and PCA and UMAP require an integer seed in the history. The cited tests compare `compute_hash` results, including after an H5MU reload and script replay. The hash policy retains up to 12 significant digits by default and excludes provenance. The tests therefore do not show the byte identity asserted in the report. The exact-permutation cell cited as an end-to-end test is in the DEA tutorial, which is absent from the tracked test notebook links. The session opened the cited files, including the unseeded-UMAP test in its unnumbered excerpt.

- [Hash policy](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L25-L35)
- [Replay scope and seed gate](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L236-L274)
- [Rerun hash assertions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_replay.py#L39-L49)
- [Save/reload, script and UMAP assertions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_replay.py#L161-L206)
- [Exact enumeration example](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/dea.ipynb#L352-L361)

## 3. WRK-STD-EXTTEST: CI configuration and notebook inputs

The dev extra includes nbval and pytest, and the test job is configured to run pytest with the default notebook options. The linked DDA-LFQ notebook does implement a pipeline, with the reader, normalization, protein aggregation and export in later cells. The cited range only sets URLs on the moving `dev` branch. It gives no evidence that CI executes the pipeline on bundled tag data, as claimed in the verdict reason. PR triggers cover `dev` and `main`, following lint. G5.10 specifies flag-controlled extended tests, whereas the notebook options apply by default. The installation guide documents network access for a tutorial, which covers one prerequisite under G5.12. The cited files do not describe the extended test conditions together. The existing FlashLFQ defect is supported by the Git symlink blob and the absent target in the tag. The reviewer inspected the symlink via listings and an existence check, and the dispute rests on the verdict's evidence and scope.

- [Development dependencies](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/pyproject.toml#L36-L42)
- [Default pytest options](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/pyproject.toml#L71-L73)
- [CI triggers](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/.github/workflows/release.yml#L3-L11)
- [CI test recipe](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/.github/workflows/release.yml#L42-L64)
- [Remote example inputs](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/dda-lfq.ipynb#L32-L37)
- [Tutorial network requirement](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/installation.md#L49-L52)
- [Tracked FlashLFQ symlink](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_tutorial_flashlfq.ipynb#L1)

## 4. pre-execution parameter validation: checks before analysis

The DEA docstring describes validation as the first analysis stage. The named helper checks method, adjustment, contrast requirements and permutation resample count. Other arguments are handled during input preparation and engine validation, and the provenance decorator can hash inputs before the analysis body. The replay plan checks local file existence, recorded hash presence when verification is enabled, seed requirements and signature compatibility. Replay checks actual content digests during execution. The cited ranges establish the feature as labeled, with these limits on the report's broader wording.

- [DEA validation stage](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L360-L362)
- [DEA validation before the engine test](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L404-L441)
- [DEA argument checks](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L463-L495)
- [Replay plan checks](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L228-L255)
- [Replay content verification](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L298-L323)

## 5. provenance record of the analysis history: cited range omits storage

The proposed label is neutral and no Workflow feature row covers it. The cited source range introduces the decorator and documents attachment of history, then ends at the decorator factory branch. The actual write to `target.uns["_log"]` occurs at line 666, and the public reader is defined separately. The documentation describes recorded fields and continuity checks. The feature exists at the tag, but its cited implementation range does not show the reported storage or read path.

- [Report's decorator citation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L526-L551)
- [Actual history storage](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L646-L666)
- [Public history reader](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L145-L171)
- [Recorded information](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L12-L23)

## 6. verified replay and script export of a recorded workflow: cited range omits exports

The proposed label is neutral. The configuration-file row concerns starting an analysis from configuration, and the restart row concerns resuming from an intermediate step. Replay and export from a recorded file-backed history are distinct from those rows. The documentation describes all three APIs. The implementation citation shows replay's contract and plan construction and mentions the exports in a docstring. The replay loop, script generation and environment export have separate implementation ranges.

- [Report's replay citation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L262-L294)
- [Replay execution and verification](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L298-L331)
- [Script source output](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L516-L524)
- [Environment export](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L174-L185)
- [Replay and export documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L70-L89)

# Not run

- Tool installation, builds, tests, notebooks, and examples were outside the static review. Actual CI execution and the current availability of the tutorial data URLs were not verified.
- The published documentation site was outside the pinned-source check.
- The Codex harness version was not available from the supplied session metadata.
