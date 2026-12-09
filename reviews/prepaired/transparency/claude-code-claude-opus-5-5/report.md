---
title: "prepaired — Transparency: AI-assisted part review"
author: "Requesting reviewer (AI-assisted, claude-code unknown version / claude-opus-5-5)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: prepaired
  part: transparency
  components:
    - name: PrePAIReD
      repository: https://github.com/Ralser-lab/PrePAIReD
      version: 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
      commit: 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
  harness: claude-code (version not reported to the session)
  model: claude-opus-5-5
  skill: qpda-review
  verdicts:
    - criterion: TRN-PRV-VALUE
      verdict: "✓"
      reason: "A precursor × sample mask (data_NN_mask.tsv + mask_description.tsv) is written with every step's output and codes each value as not measured, measured and kept, removed by a named filter, or imputed (optionally with missingness type). See 1."
    - criterion: TRN-PRV-STEP
      verdict: "✓"
      reason: "Each step's parameter JSON is rendered into the cumulative report.pdf, step logs are published per step, and run_history/ stores settings, generated parameter files, git commit, image ID and input SHA-256. See 2."
    - criterion: TRN-STD-REPRO
      verdict: "✗"
      reason: "The repository cites a bioRxiv preprint but contains no code or pointer to code that reproduces its results; only a small normalisation example notebook is provided. See 3."
  features:
    - label: per-value filtering and imputation provenance
      status: "found"
      implementation: "data_NN_mask.tsv / data_NN_mask_description.tsv written by every module via helper.close_module(mask=True); created in FILTERING_LONG (create_mask), updated by FILTERING_WIDE (update_mask) and IMPUTATION (update_mask)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_helper.py#L1464-L1507"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L660-L687"
    - label: automated per-step visual QC
      status: "found"
      implementation: "module_quality_assessment.py, called by the Nextflow workflow after every module (QA phase), writing figures F01… into each step's report_folder/"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1081-L1136"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L685-L687"
    - label: analysis report (HTML or PDF)
      status: "found"
      implementation: "modules_python/report.py, called by the Nextflow workflow after each step; appends a per-step section (parameters, methods with references, evaluation figures, warnings/errors) to the cumulative report.pdf"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/report.py#L759-L879"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L660-L689"
  new_features:
    - label: "run history with settings snapshot, code version, container image and input checksums"
      implementation: "Nextflow writeRunHistory(): run_history/<timestamp>_<newrun|rerun_from_step>/ with run_info.txt, env_log.txt/pdf, settings files, Parameter_Files/"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L205-L232"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L695-L701"
  defects:
    - summary: "README links the manual as docs/Manual_alpha_version.pdf, but the repository ships docs/Manual_PrePAIReD.pdf; the link is broken."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L17-L17"
    - summary: "QA figure functions are wrapped in bare except blocks that only print 'Skipped.' without an ###ERROR### marker, so a failed QC figure is not recorded as a QA failure in qa_status.tsv, contrary to the README statement that QA failures are recorded."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_quality_assessment.py#L3231-L3258"
  not_run:
    - "Nothing was executed: masks, reports and run_history contents are source-traced, not observed from a run."
    - "The bioRxiv preprint (doi 10.64898/2026.11.27.769732) was not read (no network access beyond cloning), so it could not be checked whether the paper points to a separate analysis repository; TRN-STD-REPRO is judged on the repository only."
    - "docs/Manual_PrePAIReD.pdf was read only for pages 1–6 (overview); later sections on reports and evaluation were not read."
    - "The R module variants (modules_R/) were not traced in detail for mask updates."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: prepaired
> Part: transparency
> Components, each to be cloned at the given version:
> - PrePAIReD: https://github.com/Ralser-lab/PrePAIReD at 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin (`.qpda-plugin/skills/qpda-review`), commit unknown.

# Method

- Components cloned: PrePAIReD at 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
- Commands run, verbatim, with their exit status (all exit 0):
  - `git init -q src/PrePAIReD && git -C src/PrePAIReD fetch -q --depth 1 https://github.com/Ralser-lab/PrePAIReD 5269d1639d8ce5c39d3073b47224da1f4b5d1df4 && git -C src/PrePAIReD checkout -q --detach FETCH_HEAD && git -C src/PrePAIReD rev-parse HEAD`
  - `find src/PrePAIReD -not -path "*/.git/*" -type f`
  - `nl -ba` on README.md, REPRODUCIBILITY.md, CITATION.cff, example/README.md and line ranges of nextflow.nf, modules_python/module_helper.py, module_filtering_long.py, module_filtering_wide.py, module_imputation.py, module_summarisation.py, module_quality_assessment.py, report.py (via `nl -ba <file> | sed -n <a>,<b>p`)
  - `grep -n` for mask, report, figure, parameter and publication keywords across those files
  - Read tool on docs/Manual_PrePAIReD.pdf pages 1–6
- Nothing of the tool was installed or executed; tests were read, not run (the repository contains no test suite). All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

PrePAIReD is a Nextflow preprocessing pipeline whose transparency design is extensive: a per-value filter/imputation mask accompanies every step's output, a QA module produces step-specific figures, and a cumulative PDF report records each step's parameters, methods, figures and warnings, with a run history capturing settings, code commit, image and input checksums. Both provenance criteria are met; code reproducing the results of the cited preprint is not in the repository.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TRN-PRV-VALUE | ✓ | Per-value mask coding not measured / kept / filter that removed it / imputed is written with every step's output. See 1. |
| TRN-PRV-STEP | ✓ | Per-step parameters in report.pdf and published logs; run_history stores settings, parameter files, git commit, image, checksums. See 2. |
| TRN-STD-REPRO | ✗ | No code or pointer to code reproducing the preprint's results; only a small example notebook. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| per-value filtering and imputation provenance | found | [data_NN_mask.tsv via helper.close_module](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_helper.py#L1464-L1507), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L660-L687) |
| automated per-step visual QC | found | [QA phase in nextflow.nf calling module_quality_assessment.py](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1081-L1136), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L685-L687) |
| analysis report (HTML or PDF) | found | [report.py main (cumulative report.pdf)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/report.py#L759-L879), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L660-L689) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| run history with settings snapshot, code version, container image and input checksums | [writeRunHistory / run_history/](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L205-L232) |

# Details

## 1. TRN-PRV-VALUE: per-value mask carried through all steps

FILTERING_LONG builds a precursor × sample mask with a description table mapping codes to "not measured" (0), "measured and kept" (1), each named filter (Q.Value, PEP, Proteotypic, missingness, min. peptides …) and "Imputed" (0.99). The filtering loop writes the code of the filter that removed each value into the mask array, and `create_mask` turns it into a sparse precursor × run DataFrame that is saved with the step output. FILTERING_WIDE's `update_mask` assigns a new code per wide filter method and overwrites "measured and kept" for removed rows or samples. IMPUTATION adds the "Imputed" value (or, with `remember_missingness_type_in_mask`, a missingness-type code) to exactly the cells it filled. `helper.close_module(mask=True)` writes `data_NN_mask.tsv` and `data_NN_mask_description.tsv`, and the Nextflow step publisher copies both into every step folder; SUMMARISATION also saves the mask and uses it to exclude imputed values from top-N precursor selection. The README folder layout and the manual's data-contract figure (page 5, "Filtering mask") document this. Limitation noted, not changing the verdict: after summarisation the mask stays at precursor level, so a protein value's history must be derived from its precursors.

- [filtering_long: filter code written per value](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L492-L505)
- [filtering_long: create_mask](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L514-L555)
- [mask description codes incl. Imputed = 0.99](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_helper.py#L501-L513)
- [filtering_wide: update_mask](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L821-L888)
- [imputation: update_mask](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L954-L974)
- [imputation: imputed cells marked](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L1322-L1328)
- [summarisation: imputed values identified from mask](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L169-L172)
- [close_module saves mask](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_helper.py#L1503-L1507)
- [Nextflow publishes mask per step](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L678-L689)
- [README folder structure](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L660-L687)

## 2. TRN-PRV-STEP: step parameters recorded with the output

Each step copies its `<counter>_<step>_Parameters.json` into the task directory before running the module. `report.py` loads that file and adds a "Parameters" table (all keys and values, plus the effective seed and counter), a "Methods" section with method descriptions and references matched to the chosen flags, the step's evaluation figures and tagged warnings/errors; the section is appended to the cumulative report.pdf. `step_log.txt`, `report.pdf` and the data/mask files are published into each step folder. On a successful run, run_history/ receives copies of the settings files, Parameter_Files/, logs, the final report, and a `run_info.txt` recording run name, command line, git commit, uncommitted-changes flag, image name/ID and SHA-256 checksums of input data and metadata.

- [step parameter file copied before the module runs](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L965-L999)
- [report.py: parameters loaded, seed and counter added](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/report.py#L773-L792)
- [report.py: parameters section](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/report.py#L555-L561)
- [report.py: build_params_table](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/report.py#L363-L394)
- [run history contents](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L205-L232)
- [run info fields](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1803-L1817)
- [README run history](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L695-L701)

## 3. TRN-STD-REPRO: code for publication results

The README and CITATION.cff cite the bioRxiv preprint "PrePAIReD: Preprocessing of Proteomic data sets to obtain robust and AI-Ready Data" (doi 10.64898/2026.11.27.769732). The repository contains the pipeline, a manual, REPRODUCIBILITY.md (which concerns rebuilding the Docker image and re-running the pipeline, not paper results) and `example/` with a small test dataset and a normalisation notebook described as highlighting "an example module call". No scripts, data references (e.g. PRIDE accessions) or links to a separate analysis repository that would reproduce the preprint's figures or benchmark claims were found. G1.5 is therefore not met by the repository at this commit.

- [README citation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L778-L780)
- [CITATION.cff preferred citation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/CITATION.cff#L66-L74)
- [example/README.md](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/example/README.md#L1-L1)
- [REPRODUCIBILITY.md scope](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/REPRODUCIBILITY.md#L1-L10)

# Defects noticed

- README links the manual as `docs/Manual_alpha_version.pdf` (also at lines 368 and 621), but the repository ships `docs/Manual_PrePAIReD.pdf`: [README.md#L17](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L17-L17)
- QA figures are generated inside bare `except:` blocks that print "Error in … plotting. Skipped." without a `###ERROR###`/`###QA_ERROR###` marker, so the Nextflow QA phase (which detects failures by those markers or the exit code) records the step as PASSED in `qa_status.tsv` even if figures were skipped; the README states QA failures are recorded: [module_quality_assessment.py#L3231-L3258](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_quality_assessment.py#L3231-L3258), [nextflow.nf#L1105-L1134](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1105-L1134)

# Not run

- Nothing was executed: masks, reports and run_history contents are source-traced, not observed from a run.
- The bioRxiv preprint was not read (no network access beyond cloning), so whether it points to a separate analysis repository could not be checked; TRN-STD-REPRO is judged on the repository only.
- docs/Manual_PrePAIReD.pdf was read only for pages 1–6; later sections on reports and evaluation were not read.
- The R module variants (modules_R/) were not traced in detail for mask updates.
