---
title: "msmu — Transparency: AI-assisted part review"
author: "AI-assisted review (pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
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
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: TRN-PRV-VALUE
      verdict: "✗"
      reason: "Filters are recorded as per-feature/per-sample boolean masks, not per value; no imputation exists, so the output does not record each value's observed/filtered/imputed history. See 1."
    - criterion: TRN-PRV-STEP
      verdict: "✓"
      reason: "Each recorded processing call stores its function, parameters, inputs/outputs, timing and environment in mdata.uns['_log'], which travels with the MuData and its .h5mu file. See 2."
    - criterion: TRN-STD-REPRO
      verdict: "✗"
      reason: "Reproducible tutorials and a replay/verification mechanism (get_log/replay/to_script/to_env) exist, but no code reproducing the specific results of the associated msmu bioRxiv preprint was found; the included 2024_Fulcher reproduction targets a different publication. See 3."
  features:
    - label: per-value filtering and imputation provenance
      status: "not found"
    - label: automated per-step visual QC
      status: "unclear"
      implementation: "mm.pl.plot_id, plot_intensity, plot_missingness, plot_var, plot_correlation, plot_upset (user-invoked QC/exploratory plots)"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_plotting/__init__.py#L5-L24"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/visualization.md#L1-L3"
      note: "msmu offers QC/exploratory plots, but they must be invoked by the user; no automated visual QC is generated for each processing step, and the provenance log records steps but does not emit QC figures."
    - label: analysis report (HTML or PDF)
      status: "not found"
  new_features: []
  defects: []
  not_run:
    - "The associated msmu bioRxiv preprint (2026.01.07.698308) could not be inspected (no copy in the repository and no other downloads permitted), so which specific results/figures it claims, and whether the repository's tutorials reproduce them, could not be verified."
    - "Nothing of the tool was installed or executed (tests were read, not run), per the read-only review rules."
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

- Components cloned: `msmu` at `fafd424cfe6f96e45f34524878d6983b5c4d4d82` (tag `v0.4.5`).
- Commands run, verbatim:
  - `git clone --depth 1 --branch v0.4.5 https://github.com/bertis-informatics/msmu src/msmu` — exit 0 (note: the tag is an annotated tag; the checkout resolved to commit `fafd424cfe6f96e45f34524878d6983b5c4d4d82`, whose subject is "BID-386 Release msmu 0.4.5 (#74)").
  - `git -C src/msmu rev-parse HEAD` — exit 0.
  - read-only inspection: `find`, `grep`, `rg`, `nl -ba`, `sed -n`, `head`, `python3 -c` to decode the notebook cell sources. All exited 0.
- Nothing of the tool was installed or executed; tests, scripts, examples and builds were read, not run. All evidence is source-traced.
- No files in the cloned repository were modified.

# Headline

The `transparency` part of `msmu` is dominated by a strong command-provenance system: every recorded processing call is logged with its function, parameters, inputs/outputs, timing and environment in `mdata.uns["_log"]`, which stays with the `MuData` and its `.h5mu` file, and can be replayed or exported as a script plus an environment file. This satisfies the "each step and its parameters recorded" criterion. What the part does not offer is per-value (cell-level) provenance: filters are recorded as per-feature/per-sample boolean masks, not per value, and the tool never imputes, so no per-value observed/filtered/imputed history is produced. There is also no automated per-step visual QC generation (QC plots are user-invoked) and no HTML/PDF analysis report. Reproducibility of the tool's own publication could not be confirmed: the repository provides reproducible tutorials and a replay/verification mechanism, but the included 2024_Fulcher reproduction targets a different publication and the msmu preprint itself could not be inspected.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TRN-PRV-VALUE | ✗ | Filters are recorded as per-feature/per-sample boolean masks, not per value; no imputation exists. See 1. |
| TRN-PRV-STEP | ✓ | Each processing call is logged with function, parameters, inputs/outputs, timing and environment in `mdata.uns["_log"]`. See 2. |
| TRN-STD-REPRO | ✗ | Reproducible tutorials and replay/verification exist, but no code reproducing the msmu preprint's specific results was found. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| per-value filtering and imputation provenance | not found | |
| automated per-step visual QC | unclear | `mm.pl.plot_id`, `plot_intensity`, `plot_missingness`, `plot_var`, `plot_correlation`, `plot_upset` (user-invoked QC/exploratory plots), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/visualization.md#L1-L3). QC plots exist but are not generated automatically per processing step. |
| analysis report (HTML or PDF) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| *(none)* | |

# Details

## 1. TRN-PRV-VALUE: The output does not record each value's observed/filtered/imputed history

I traced how filtering and missing values are represented, and searched the public API for any imputation.

Filtering is row-level, not value-level. `add_filter` computes a boolean mask over a feature column (`.var`, `.varm`) or a sample column (`.obs`, `.obsm`) and stores it as a named column in `.varm["filter"]` or `.obsm["filter"]`; the source column, operator and value are recorded in `adata.uns["filter_conditions"]`. `apply_filter` then subsets the modality with those masks (`filtered_adata = adata_to_filter[obs_mask, var_mask].copy()`), which removes whole features or samples rather than individual cells, so no per-value (cell) history of what was kept or removed is produced.

- [Filter masks stored per feature/sample](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L115-L124)
- [Filter condition recorded (per feature/sample rule)](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L144-L145)
- [apply_filter subsets whole rows/columns, not cells](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L297)

Imputation is absent from the public preprocessing API. The `msmu.pp` exports contain no imputation function, and the DE documentation states that `run_de()` "does not impute missing values"; missing values are retained as `NaN` (in the tutorial, imputed values are produced by the external PIMMS tool and stored in a `.layers["imputed"]` layer).

- [Public preprocessing API has no imputation function](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/__init__.py#L17-L36)
- [DE documentation: run_de() does not impute](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L30)

Because filters are recorded per feature/sample rather than per value, and because the tool never imputes, the output does not record each value's observed/filtered/imputed history. The criterion is not met.

## 2. TRN-PRV-STEP: Each processing step and its parameters are recorded with the output

The `log_provenance` decorator wraps supported public calls and builds an event per call holding the function name/path, the bound arguments (parameters, including defaults), the input/output references and hashes, the execution environment id, and start/end timestamps; the event is stored in `mdata.uns["_log"]` with the head advanced to the new event. `get_log` returns the decoded events in lineage and execution order, and the documentation states the history "stays with the MuData object and its .h5mu file". Tests assert that recorded parameters, parents, and function names are present in the log.

- [Event dict built per call (function, parameters, outputs)](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L573-L585)
- [Environment id recorded with the event](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L629-L630)
- [Events stored and head advanced](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L662-L664)
- [get_log returns decoded events and environments](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L145-L170)
- [Documentation: recorded information and history stays with the object](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L3-L18)
- [Test asserts parameters, source_event and parent lineage are recorded](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_provenance.py#L40-L46)

The criterion is met: the step and its parameters are recorded with the output object.

## 3. TRN-STD-REPRO: Code needed to reproduce the results claimed in the tool's publications

The tool has an associated publication (the bioRxiv preprint cited in the README/docs). The repository provides substantial reproducibility machinery: a verification tutorial and `mm.pv.replay`, `mm.pv.to_script` and `mm.pv.to_env`, which rerun recorded workflows, generate editable Python scripts and export recorded package versions. A generated `script.py` for the 2024_Fulcher workflow is checked in, and the 2024_Fulcher tutorial reproduces the Fulcher et al. (2024) dataset with an Appendix B that generates publication figures.

- [Documentation of replay / to_script / to_env](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L70-L89)
- [replay implementation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L262)
- [to_script implementation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L384)
- [2024_Fulcher tutorial targets Fulcher et al. (2024), not the msmu preprint](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/2024_Fulcher/index.md#L1-L16)

However, the tutorials reproduce analyses on external datasets (e.g. PXD013361 / Magnusson et al. 2019, and the Fulcher et al. 2024 dataset), and I found no code in the repository that reproduces the specific results or figures claimed in the msmu preprint itself. The associated preprint could not be inspected, so I could not confirm that the repository's tutorials are the reproduction code for its claims. The criterion is therefore not met as far as could be verified.

# Defects noticed

none

# Not run

- The associated msmu bioRxiv preprint (2026.01.07.698308) could not be inspected (no copy in the repository, and no other downloads were permitted), so which specific results/figures it claims, and whether the repository's tutorials reproduce them, could not be verified.
- Nothing of the tool was installed or executed (tests were read, not run), per the read-only review rules.
