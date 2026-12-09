---
title: "msmu — Transparency: AI-assisted part review"
author: "wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: msmu
  part: transparency
  components:
    - name: msmu
      repository: https://github.com/bertis-informatics/msmu
      version: v0.4.5
      commit: fafd424cfe6f96e45f34524878d6983b5c4d4d82
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: TRN-PRV-VALUE
      verdict: "✗"
      reason: "Step-level provenance is rich, but the output does not record each value's history: filtered rows are dropped silently and no value is ever marked imputed (the tool has no imputation at all). See 1."
    - criterion: TRN-PRV-STEP
      verdict: "✓"
      reason: "Every supported processing call records function, all parameters, input/output content hashes, timing, environment and lineage in mdata.uns['_log'], documented and tested. See 2."
    - criterion: TRN-STD-REPRO
      verdict: "not claimed"
      reason: "No performance or benchmark claims are made in the repository, and no code is tied to a claim in the cited preprint; the preprint itself could not be checked. See 3."
  features:
    - label: "per-value filtering and imputation provenance"
      status: "not found"
    - label: "automated per-step visual QC"
      status: "not found"
    - label: "analysis report (HTML or PDF)"
      status: "not found"
  new_features:
    - label: "command provenance with hash-verified replay"
      implementation: "mm.pv.log decorator; mm.pv.get_log, mm.pv.replay, mm.pv.to_script, mm.pv.to_env"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L526-L666"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L1-L23"
  defects: []
  not_run:
    - "The cited bioRxiv preprint (doi 10.64898/2026.01.07.698308) was not read: the network was restricted to cloning the tool's repository, so whether the publication makes performance claims requiring reproduction code could not be checked."
    - "No code was installed or executed; tests were read, not run, per the skill's ground rules."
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

# Skill

qpda-review, from local plugin (`<repository>/skills/qpda-review`).

# Method

- Components cloned: msmu at `fafd424cfe6f96e45f34524878d6983b5c4d4d82` (tag `v0.4.5`)
- Commands run, verbatim, with their exit status:
  - `git clone --depth 1 --branch v0.4.5 https://github.com/bertis-informatics/msmu src/msmu` (exit 0)
  - `git -C src/msmu rev-parse HEAD` (exit 0)
  - read-only inspection only: `ls`, `find`, `cat`, `head`, `wc`, `grep -n`, `nl -ba ... | sed -n`, `env | grep`, `pi --version` (all exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

`msmu` makes traceability its central selling point: every supported processing call is recorded — function, parameters including defaults, SHA-256 input/output content hashes, timings, full environment and parent-event lineage — inside the `MuData` object (`uns["_log"]`), and that history can be inspected, exported as a script or environment file, and replayed with hash verification. What it does not do is record anything about individual values: filtered rows are dropped without a trace in the output, values are never marked as imputed (the tool has no imputation at this version), processing steps generate no automatic visual QC, and there is no HTML/PDF analysis report. So step provenance (TRN-PRV-STEP) is met strongly, while per-value provenance (TRN-PRV-VALUE) is not offered, and publication-reproduction code (TRN-STD-REPRO) is not claimed.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TRN-PRV-VALUE | ✗ | Steps and filter rules are recorded, but individual removed or imputed values are not; no per-value history exists in the output. See 1. |
| TRN-PRV-STEP | ✓ | Each recorded call stores its parameters, hashes, timing, environment and lineage with the output in `uns["_log"]`. See 2. |
| TRN-STD-REPRO | not claimed | No performance claims in the repository and no reproduction code tied to the cited preprint. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| per-value filtering and imputation provenance | not found | |
| automated per-step visual QC | not found | |
| analysis report (HTML or PDF) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| command provenance with hash-verified replay | [`mm.pv.log`, `mm.pv.get_log`, `mm.pv.replay`, `mm.pv.to_script`, `mm.pv.to_env`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_provenance.py#L1-L12) |

# Details

## 1. TRN-PRV-VALUE: no per-value history of observed, filtered or imputed values

The tool offers filtering that removes values, so this criterion applies, and the tool has a rich step-level provenance system — but the history is per step, never per value. [`apply_filter`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L297) subsets the modality with a boolean mask and returns the result; the rows and columns that fail the filter are not written anywhere in the output object. What survives is rule-level: the filter's source, column, operator and value are stored in `adata.uns["filter_conditions"]` when a name is given ([`add_filter`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L101-L145)), and the whole call is recorded as a provenance event — but no individual removed value is recorded.

Imputation does not exist in this version: `grep -rn -i "imput"` over `msmu/` finds no imputation code, the [DEA documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L30) states "`run_de()` does not impute missing values", and the [data documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L35) describes `.layers` as a place users may store imputed values themselves (the bundled Fulcher tutorial imputes with an external model, outside `msmu`). The [provenance documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L12-L23) lists what is recorded — function, parameters, hashes, times, environment — all per call. One could in principle reconstruct which values a filter removed by replaying the recorded workflow from the original inputs and diffing states, but that is a reconstruction through rerunning steps, not a record kept with the output; nothing marks any output value as observed, filtered or imputed. The criterion is therefore not met: the step half of traceability is strong, the per-value half is absent.

## 2. TRN-PRV-STEP: every supported step records its parameters with the output

The [`log_provenance` decorator](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L526-L666) wraps supported public calls (it decorates functions across `_preprocessing`, `_read_write`, `_tools`, `_data`, `_utils` — 20 modules carry `@log_provenance`). For each call it binds the arguments with defaults applied, serialises every parameter ([event construction at L573-L585](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L573-L585)), computes SHA-256 content hashes of input and output entities (with a documented 12-significant-digit float policy), records start/end times and duration, collects the environment (Python and package versions, OS, architecture, `msmu` source commit and dirty state, numpy error and thread settings), links parent events for lineage across branches and merges, warns when input data changed outside the recorded workflow, and finally writes the whole log into `target.uns["_log"]` of the returned `MuData` ([L626-L666](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L626-L666)). The history is readable back with [`get_log`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L145-L171) and survives `.h5mu` round-trips.

This is documented in the repository: the [provenance page](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L1-L23) states that each completed call records "the function and its parameters, including defaults", "input and output references and content hashes", and "execution times and the Python/package environment", and the [README key features](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/README.md#L22) list "Command provenance" as a headline feature. Tests confirm the recorded content: [`test_hash_off_does_not_visit_content`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_provenance.py#L32-L49) asserts that parameters (including long values), the environment's package versions and hash-disabled status appear in the event, and [`test_replay_roundtrip_leaves_original_unchanged`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_replay.py#L39-L49) asserts that replaying the recorded history reproduces the same data hash and event sequence. The design provides and documents per-step recording with parameters, so the criterion is met.

## 3. TRN-STD-REPRO: no performance claims and no publication-linked reproduction code

G1.5 asks that the software include all code necessary to reproduce the results forming the basis of performance claims made in associated publications. The repository's [citation section](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/README.md#L51-L55) points to a bioRxiv preprint describing the toolkit, and a `grep` over README, docs and CHANGELOG found no performance, benchmark or accuracy claim that such code would need to reproduce. The repository does contain application material — tutorials on public datasets, including the [Fulcher tutorial with pinned requirements and a recorded workflow script](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/CHANGELOG.md#L43-L47), and a dedicated verification tutorial — but none of it is linked in the repository to a specific claim in the preprint. Because no performance claim is made in the repository and no reproduction code is tied to a publication claim, this criterion is treated as not claimed; whether the preprint itself makes claims needing reproduction code could not be checked (see Not run).

# Defects noticed

- none

# Not run

- The cited bioRxiv preprint (https://doi.org/10.64898/2026.01.07.698308) was not read — network access was restricted to cloning the tool's repository — so whether its claims require reproduction code could not be verified; TRN-STD-REPRO was judged from the repository alone.
- Nothing was installed or executed: tests (e.g. `tests/test_provenance.py`, `tests/test_replay.py`) were read as evidence of intended behaviour, not run.