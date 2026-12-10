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
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: TRN-PRV-VALUE
      outcome: "confirmed"
      reason: "Filters are boolean masks stored per feature/sample in .varm/.obsm['filter'] and whole rows/columns are subset by apply_filter; grep for 'imput' over msmu/ finds nothing, and dea.md says run_de() does not impute. See 1."
    - criterion: TRN-PRV-STEP
      outcome: "confirmed"
      reason: "Every cited line shows the claimed code: the event dict, environment id, storage in uns['_log'] with head advance, get_log, the docs statement, and the parameter assertions in the test. See 2."
    - criterion: TRN-STD-REPRO
      outcome: "confirmed"
      reason: "The cited replay/to_script/to_env code and docs exist and the only checked-in tutorial targets Fulcher et al. (2024); no reproduction code for the msmu preprint's results was found, though the preprint itself could not be inspected. See 3."
  feature_checks: []
  not_run:
    - "The associated msmu bioRxiv preprint (2026.01.07.698308) could not be inspected (no copy in the repository and no downloads permitted), so the full set of its claims could not be compared against the repository's reproduction code; the TRN-STD-REPRO check is limited to what the repository shows."
    - "Nothing of the tool was installed or executed, per the adversary review rules; no tests, scripts or notebooks were run."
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

- Components cloned: msmu at fafd424cfe6f96e45f34524878d6983b5c4d4d82 (`git clone --depth 1 --branch v0.4.5 https://github.com/bertis-informatics/msmu src/msmu`; the annotated tag resolved to this commit)
- Session read: the session shows the reviewer read the qpda-review skill, part list, templates and standards; cloned the repository; then read or inspected with `nl -ba`/`sed -n`/`grep`/`find`/`rg`: `README.md`, `docs/index.md`, `docs/nav.md`, `docs/how-it-works/{provenance,visualization,filter,dea}.md`, `docs/tutorials/2024_Fulcher/{index.md,requirements.txt,script.py}`, `msmu/_provenance.py`, `msmu/_core/{_provenance,_replay,_status}.py`, `msmu/_preprocessing/{_filter,_missingness,_normalise,__init__}.py`, `msmu/_plotting/{__init__,_trace,_plots,_plots_distribution,_plots_summary}.py`, `tests/test_provenance.py`, plus repo-wide greps for imputation, QC, report/PDF/HTML export, and the preprint DOI; it decoded two tutorial notebooks' cell sources with `python3 -c` (read-only JSON decoding, not execution of the tool). No tool code was installed or executed; no repository file was modified.
- Prompt check: passed — "passed: the session's first user message equals the rendered prompt"

# Headline

All three verdicts are confirmed: the per-value provenance verdict ✗, the step-recording verdict ✓ and the publication-reproduction verdict ✗ are each supported by the cited evidence at the pinned commit, and every cited file was opened by the review session. No feature claims to check (the report has no "found" or new features), so no false claims. One caveat: the msmu preprint itself could not be inspected, so TRN-STD-REPRO was checked only against what the repository shows.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TRN-PRV-VALUE | ✗ | confirmed | Filter masks are per feature/sample and `apply_filter` subsets whole rows/columns; no imputation exists anywhere in `msmu/`. See 1. |
| TRN-PRV-STEP | ✓ | confirmed | Every cited line shows the event construction, environment recording, storage in `uns["_log"]` and the test assertions. See 2. |
| TRN-STD-REPRO | ✗ | confirmed | Replay machinery exists and is cited correctly, but no code reproducing the msmu preprint's results was found in the repository; the preprint itself was unavailable. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| *(none)* | — | The report contains no "found" features and no new features, so there is nothing to check under step 5. |

# Details

## 1. TRN-PRV-VALUE: per-value provenance absent

I re-opened every cited range in the clone. `_filter.py` L115–L124 stores the boolean mask as a named column of `.varm["filter"]` or `.obsm["filter"]` (per feature or per sample, not per value); L144–L145 records the condition in `adata.uns["filter_conditions"]`; L297 is exactly `filtered_adata = adata_to_filter[obs_mask, var_mask].copy()`, i.e. row/column subsetting. The `__init__.py` L17–L36 `__all__` list contains no imputation function, and my own `grep -rniE "imput"` over `src/msmu/msmu` returns nothing. `docs/how-it-works/dea.md` L30 states "`run_de()` does not impute missing values." The report's search for other names ("impute|fillna|knn|pimms") also found only external PIMMS use in the Fulcher tutorial. The ✗ verdict is supported: no per-value observed/filtered/imputed history is recorded.

- [Filter masks stored per feature/sample](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L115-L124)
- [Filter condition recorded](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L144-L145)
- [apply_filter subsets whole rows/columns](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L297)
- [Public preprocessing API exports](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/__init__.py#L17-L36)
- [DE documentation: run_de() does not impute](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L30)

## 2. TRN-PRV-STEP: step and parameters recorded with the output

Each cited line matches the report's claim. `_provenance.py` L573–L585 builds the event with `id`, `function`, `function_path`, `started_at`, `parents`, `parameters` (bound arguments) and `outputs`; L629–L630 stores the environment JSON keyed by its sha256 and sets `event["environment_id"]`; L662–L664 assigns the event's sequence, writes it into `log["events"]`, advances `log["head"]`, and L666 stores the log in `target.uns["_log"]`. L145–L170 is `get_log`, returning decoded events in lineage/execution order plus environments. `docs/how-it-works/provenance.md` L3–L18 states the history "stays with the `MuData` object and its `.h5mu` file" and lists recorded function, parameters (including defaults), input/output references/hashes, times and environment. `tests/test_provenance.py` L40–L46 asserts recorded parameters (`event["parameters"]["text"]`, `...["value"]`) and `source_event` lineage. The ✓ verdict is supported. One nit: the report says the test asserts "function names are present in the log"; the cited range asserts parameters and parent/source-event lineage rather than a function-name assertion, but the criterion ("each step and its parameters recorded") is amply met by the code itself.

- [Event dict built per call](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L573-L585)
- [Environment id recorded with the event](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L629-L630)
- [Events stored and head advanced](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L662-L664)
- [get_log returns decoded events](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L145-L170)
- [Documentation: history stays with the object](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L3-L18)
- [Test asserts parameters and source_event](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_provenance.py#L40-L46)

## 3. TRN-STD-REPRO: no reproduction code for the msmu preprint's results found

The cited machinery exists as described: `_replay.py` L262 defines `replay` (reruns a file-backed workflow with hash verification) and L384 defines `to_script` (generates editable Python calls); `docs/how-it-works/provenance.md` L70–L89 documents replay, to_script and to_env. The README (L55) cites the preprint Choi et al., bioRxiv 2026.01.07.698308. The repository's tutorials (`dda-lfq`, `dda-tmt`, `dea`, `dia-lfq`, `ptm`, `verification`, `2024_Fulcher`) reproduce analyses on external datasets; `docs/tutorials/2024_Fulcher/index.md` L1–L16 confirms the checked-in tutorial and its `script.py` target Fulcher et al. (2024), not the msmu preprint. My own searches found no reproduction script, figure generation or data directory tied to the msmu preprint's claims. The report could not inspect the preprint and disclosed this under Not run; given the evidence available at the pinned commit, the ✗ verdict ("no code reproducing the preprint's specific results was found") is supported, with the caveat recorded under Not run.

- [replay implementation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L262)
- [to_script implementation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L384)
- [Documentation of replay / to_script / to_env](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L70-L89)
- [2024_Fulcher tutorial targets Fulcher et al. (2024)](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/2024_Fulcher/index.md#L1-L16)
- [Preprint citation in README](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/README.md#L53-L55)

# Not run

- The associated msmu bioRxiv preprint (2026.01.07.698308) could not be inspected (no copy in the repository and no downloads permitted), so the TRN-STD-REPRO check is limited to what the repository itself shows; the preprint's specific claims could not be compared against the tutorials.
- Nothing of the tool was installed or executed, per the adversary review rules; no tests, scripts or notebooks of the tool were run.