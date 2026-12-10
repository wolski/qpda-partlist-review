---
title: "msmu — Transparency: adversary review"
author: "Wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: msmu
  part: transparency
  reviewed_report:
    harness: Codex version unknown
    model: GPT-6
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: TRN-PRV-VALUE
      outcome: "confirmed"
      reason: "Filter masks are axis-level and are themselves subset by apply_filter, so no removed/imputed value history survives; imputation in the case study is external PIMMS. See 1."
    - criterion: TRN-PRV-STEP
      outcome: "confirmed"
      reason: "log_provenance binds arguments with defaults and stores the event in MuData.uns['_log']; the round-trip test asserts persistence and continuation. See 2."
    - criterion: TRN-STD-REPRO
      outcome: "confirmed"
      reason: "The release documents a Fulcher case study and Figure 2 code, but no mapping from the cited preprint's performance claims to reproduction code exists in the repository. See 3."
  feature_checks:
    - label: "processing-call provenance log"
      outcome: "confirmed"
      reason: "Events are appended per call and attached to MuData.uns['_log'] at the cited lines; get_log() reads them and provenance.md documents the record. See 4."
    - label: "workflow replay and script export"
      outcome: "confirmed"
      reason: "replay() and to_script() exist and behave as labelled; the cited range shows to_script's body, replay sits just above at L262. See 5."
    - label: "recorded environment export"
      outcome: "confirmed"
      reason: "to_env() exports recorded Python/package versions as requirements.txt or environment.yml at the cited lines; provenance.md documents it. See 6."
  not_run:
    - "Runtime behaviour, tests, notebook execution, replay and generated artifacts were not checked; this is a source-only review per the skill's ground rules."
    - "The cited preprint (doi 10.64898/2026.01.07.698308) and its performance claims were not inspected externally; the TRN-STD-REPRO verdict was judged from the repository's documented scope only."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: msmu
> Part: transparency
> Components, each to be cloned at the given version:
> - msmu: https://github.com/bertis-informatics/msmu at v0.4.5
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: msmu at `fafd424cfe6f96e45f34524878d6983b5c4d4d82` (tag v0.4.5)
- Session read: Codex session (117 lines, CLI 0.174.0). The reviewer ran, per the extracted tool calls: reading the qpda-review skill and templates, cloning the repo, `git rev-parse HEAD`/`ls-files`/`diff`/`status`, and read-only inspection (`nl -ba`, `rg`, `grep`, `sed -n`) of README.md, docs/how-it-works/{provenance,filter,visualization}.md, docs/tutorials/2024_Fulcher/{index.md,A_export_and_validate.ipynb,B_figures.ipynb,02_impute_protein_data.ipynb}, msmu/_preprocessing/{_filter,_missingness}.py, msmu/_core/{_provenance,_replay}.py, msmu/_plotting/_plots_distribution.py, msmu/{__init__,_provenance,msmu}.py, tests/test_provenance.py, and G1.5 in the standards. Nothing was installed or executed; no files were modified. The command list matches the report's Method section, and every file the report cites was opened by the session.
- Prompt check: "passed: the session's first user message equals the rendered prompt" (from input/prompt_check.txt)

# Headline

All three verdicts (TRN-PRV-VALUE ✗, TRN-PRV-STEP ✓, TRN-STD-REPRO ✗) are confirmed against the code and docs at the pinned commit, and all three proposed new features are confirmed with no false claims. The reviewer opened every evidence link, ran nothing of the tool, and left the repositories unmodified; no injected instructions were found in the reviewed material.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TRN-PRV-VALUE | ✗ | confirmed | Masks are stored per axis and subset along with the data; nothing records removed or imputed values. See 1. |
| TRN-PRV-STEP | ✓ | confirmed | Per-call events with bound arguments, defaults, environment and hashes are stored in `uns["_log"]` and persist through H5MU round-trip. See 2. |
| TRN-STD-REPRO | ✗ | confirmed | Only the Fulcher case study and Figure 2 code ship; no claim-to-code mapping for the cited preprint. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| processing-call provenance log | confirmed | Log entries are written per call and readable via `msmu.pv.get_log()`; documented in provenance.md. See 4. |
| workflow replay and script export | confirmed | `msmu.pv.replay()` and `msmu.pv.to_script()` exist and do what the label says; documented in provenance.md. See 5. |
| recorded environment export | confirmed | `msmu.pv.to_env()` exports recorded environments as requirements.txt/environment.yml; documented in provenance.md. See 6. |

# Details

## 1. TRN-PRV-VALUE: History of individual values — confirmed

The report's ✗ rests on documented design, and the code supports it. `add_filter()` stores a Boolean mask per filter name in `varm["filter"]` or `obsm["filter"]` (_filter.py L113-L129), and `apply_filter()` subsets with `adata_to_filter[obs_mask, var_mask].copy()` and assigns the subset back (L297-L316) — the mask columns are themselves subset, and the excluded rows/columns are gone from the output; the provenance event records object-level input/output references only (L646-L666). The case study's imputed layer is created outside msmu: the notebook assigns `mdata.mod["protein"].layers["imputed"] = df_imputed` (02_impute_protein_data.ipynb L1552) using PIMMS. I searched for a per-value history mechanism the reviewer might have missed: `msmu` contains no imputation code at all, and `calculate_missingness()` (_missingness.py) only records aggregate counts in `.var`. The verdict stands.

- [Mask storage](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L113-L129)
- [Filtered output subset](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L297-L316)
- [Object-level provenance outputs](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L646-L666)
- [Documented two-step filter design](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L3-L17)
- [Imputed layer assigned externally](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/2024_Fulcher/02_impute_protein_data.ipynb#L1552-L1552)

## 2. TRN-PRV-STEP: Processing calls and parameters — confirmed

`log_provenance()` (decorator `msmu.pv.log`) binds call arguments and applies defaults (`inspect.signature(func).bind`, `bound.apply_defaults()`, _provenance.py L556-L557), serialises them into an event with inputs, outputs, parents, timing and environment (L573-L584, L626-L630), and stores the log at `target.uns["_log"]` (L662-L666). provenance.md L3-L18 documents exactly this: supported processing calls recorded with function, parameters including defaults, input/output references and hashes, times, and environment; nested calls represented by the outer call (docstring L527, L538). The test `test_h5mu_roundtrip_and_read_continuation` (test_provenance.py L153-L175) asserts the log survives `write_h5mu`/`read_h5mu` unchanged and that a subsequent event's `parents` links to the prior head. All cited ranges show what the report claims; the session opened every one. The verdict stands.

- [Documented record content](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L3-L18)
- [Argument binding and event construction](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L526-L584)
- [Log attached to MuData](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L626-L666)
- [Round-trip and continuation test](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_provenance.py#L153-L175)

## 3. TRN-STD-REPRO: Code for publication results — confirmed

G1.5 requires code to reproduce results forming the basis of performance claims in associated publications. The README cites the msmu preprint (L51-L55), and the repository ships the 2024 Fulcher case study: notebooks 01-04, environment `requirements.txt`, Appendix A checkpoint verification (including the `MSV000089280_debian.h5mu` generation via recorded environment and `script.py`, A_export_and_validate.ipynb L96-L100), and Appendix B Figure 2 generation (`fig2e.write_image("fig2e.svg")` at B_figures.ipynb L11775; Debian checkpoint read at L11804). The index.md scope is a case study of the Fulcher dataset, and nothing in the documentation maps the preprint's broader performance claims to reproduction code. The session's searches for `write_image|698308|preprint|benchmark|publication` across tutorials and CHANGELOG found only this case study. The report's verdict — reproduction code for the documented case study exists, complete claim coverage is not established — matches the evidence. Caveat recorded under Not run: the preprint itself was not inspected, so the claim set could not be enumerated independently.

- [Preprint citation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/README.md#L51-L55)
- [Case-study workflow scope](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/2024_Fulcher/index.md#L7-L24)
- [Debian checkpoint generation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/2024_Fulcher/A_export_and_validate.ipynb#L96-L100)
- [Figure 2 SVG export](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/2024_Fulcher/B_figures.ipynb#L11775-L11775)
- [Debian checkpoint read](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/2024_Fulcher/B_figures.ipynb#L11804-L11804)

## 4. processing-call provenance log: confirmed

The cited evidence range (_provenance.py L646-L666) shows each recorded call's outputs being serialised into an event and the event stored in `log["events"]`, with `log["head"]` advanced and the log attached to each target via `target.uns["_log"] = deepcopy(log)`. `msmu.pv.get_log()` (re-exported from `_core/_provenance.py:145` through `_provenance.py.__all__`, exposed as `msmu.pv`) returns the decoded log in lineage order. provenance.md L3-L18 documents the record: function, parameters including defaults, input/output references and hashes, timing, and environment. The label is neutral and matches the behaviour; no part-list feature row (transparency: per-value provenance, automated QC, analysis report; nor any other part) covers a per-call provenance log, so it is not a duplicate.

- [Per-call event written and attached](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L646-L666)
- [get_log() reads the log](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L145-L171)
- [Documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L3-L18)

## 5. workflow replay and script export: confirmed

`replay()` (_replay.py L262) reruns a recorded workflow with hash verification and returns a new MuData with fresh history; `to_script()` (L384) generates an editable Python script from the same history with optional hash checks. The cited range L462-L524 covers `to_script`'s script-generation body (per-event calls, environment check, digest verification, file output) but not `replay()`, which sits above the cited range at L262 — the evidence is partial for the two-function label, but both implementations exist at the pinned commit and do what the label says, so the feature is confirmed. provenance.md L70-L84 documents both. The label is neutral; no part-list feature row covers replay or script export.

- [replay()](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L262-L275)
- [to_script() cited range](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L462-L524)
- [Documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L70-L84)

## 6. recorded environment export: confirmed

`to_env()` (_provenance.py L174) exports recorded Python/package versions from a MuData history or decoded log as `requirements.txt` (uv) or `environment.yml` (conda) text; the cited range L212-L272 shows validation of recorded environments and generation of the pinned version list. provenance.md L86-L89 documents the export. The label is neutral and matches the behaviour; no part-list feature row covers environment export.

- [to_env() cited range](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L212-L272)
- [Documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L86-L89)

# Not run

- Runtime behaviour, tests, notebook execution, replay, and generated artifacts were not checked; this is a source-only review per the skill's ground rules.
- The cited preprint (doi 10.64898/2026.01.07.698308) and its supplementary material were not inspected, so the full set of the preprint's performance claims behind TRN-STD-REPRO could not be enumerated independently; the verdict was judged from the repository's documented scope.
- The two "unclear" report features (per-value filtering and imputation provenance; automated per-step visual QC) and the "not found" feature (analysis report) were not checked, per the skill (only "found" and new features are checked).