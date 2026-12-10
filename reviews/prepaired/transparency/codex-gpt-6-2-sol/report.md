---
title: "prepaired — Transparency: AI-assisted part review"
author: "Codex (AI-assisted, Codex API, version unavailable / GPT-6)"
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
  harness: "Codex API (version unavailable)"
  model: "GPT-6"
  skill: qpda-review
  verdicts:
    - criterion: TRN-PRV-VALUE
      verdict: "✓"
      reason: "Published precursor-by-sample masks distinguish observed, filtered and imputed values. See 1."
    - criterion: TRN-PRV-STEP
      verdict: "✓"
      reason: "The workflow saves numbered step outputs, parameter files, step logs and a cumulative PDF with parameter tables. See 2."
    - criterion: TRN-STD-REPRO
      verdict: "✗"
      reason: "The checkout provides the workflow and a normalisation example, with no publication-specific reproduction code or mapping to the preprint results. See 3."
  features:
    - label: "per-value filtering and imputation provenance"
      status: "found"
      implementation: "nextflow run nextflow.nf (filtering and imputation steps)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L686-L688"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L119-L121"
    - label: "automated per-step visual QC"
      status: "found"
      implementation: "nextflow run nextflow.nf (Config_evaluation.txt)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1088-L1093"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L685-L687"
    - label: "analysis report (HTML or PDF)"
      status: "found"
      implementation: "nextflow run nextflow.nf (report.pdf)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/report.py#L859-L877"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L663-L687"
  new_features:
    - label: "archived run settings and input checksums"
      implementation: "nextflow run nextflow.nf (run_history/)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1782-L1799"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L695-L701"
    - label: "precursor selection flags for protein summarisation"
      implementation: "topN_summarization()"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L257-L263"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L143-L146"
  defects:
    - summary: "The README’s detailed manual links point to docs/Manual_alpha_version.pdf, while the checkout ships docs/Manual_PrePAIReD.pdf."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L13-L17"
  not_run:
    - "Pipeline, individual modules, example notebook, and generation of masks, plots and PDFs were not executed under the source-only review protocol."
    - "The preprint and any externally hosted reproduction materials were outside the pinned-repository review, so coverage of specific published results and external code availability could not be verified."
    - "The local PDF manual was identified by path but its contents were not inspected using the permitted text-source commands."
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

qpda-review, from local plugin.

# Method

- Components cloned: PrePAIReD at `5269d1639d8ce5c39d3073b47224da1f4b5d1df4`.
- Commands run, verbatim, with their exit status:

  - `cat .agents/skills/qpda-review/SKILL.md; ls -a` (exit 0)
  - `git init -q src/PrePAIReD` (exit 0)
  - `cat input/scope.json .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -n -i transparency .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `git -C src/PrePAIReD fetch -q --depth 1 https://github.com/Ralser-lab/PrePAIReD 5269d1639d8ce5c39d3073b47224da1f4b5d1df4` (exit 0)
  - `sed -n '190,230p' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `cat harness.log` (exit 0)
  - `git -C src/PrePAIReD checkout -q --detach FETCH_HEAD` (exit 0)
  - `rg -n -C 3 G1.5 .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `ls -a input` (exit 0)
  - `git -C src/PrePAIReD rev-parse HEAD` (exit 0)
  - `rg --files --hidden -g '!.git' src/PrePAIReD` (exit 0)
  - `nl -ba src/PrePAIReD/README.md` (exit 0)
  - `nl -ba src/PrePAIReD/REPRODUCIBILITY.md` (exit 0)
  - `nl -ba src/PrePAIReD/example/README.md` (exit 0)
  - `rg -n 'report.py|module_quality|mask.tsv|step_log|Parameter_Files|run_history|QA_ARGS' src/PrePAIReD/nextflow.nf` (exit 0)
  - `rg -n -i 'mask|provenance|quality assessment|report' src/PrePAIReD/modules_python/README.md src/PrePAIReD/modules_R/README.md` (exit 1)
  - `rg -n -i 'benchmark|manuscript|performance claim|figure [0-9]|bioRxiv' src/PrePAIReD -g '!*.ipynb'` (exit 0)
  - `rg -n 'mask|savefig' src/PrePAIReD/modules_python/module_filtering_long.py src/PrePAIReD/modules_python/module_filtering_wide.py src/PrePAIReD/modules_python/module_imputation.py src/PrePAIReD/modules_R/module_imputation.R src/PrePAIReD/modules_python/module_quality_assessment.py` (exit 0)
  - `rg -n 'PdfPages|savefig|merge|def |mask|Parameters' src/PrePAIReD/modules_python/report.py` (exit 0)
  - `rg -n 'Parameter|json.dump' src/PrePAIReD/Initialization/Initialize.py` (exit 0)
  - `rg -n '^' src/PrePAIReD/nextflow.nf -m 1` (exit 0)
  - `rg -n -C 3 'mask.*to_csv|write.*mask' src/PrePAIReD/modules_python/module_helper.py src/PrePAIReD/modules_R/module_imputation.R` (exit 0)
  - `rg -n -C 2 'SAVE|savefig|figure_folder|figures_folder' src/PrePAIReD/modules_python/module_quality_assessment.py -m 8` (exit 0)
  - `rg -n -C 3 'qa_script|report_script|figures_dir|cp.*Parameters|append_params' src/PrePAIReD/nextflow.nf -m 24` (exit 0)
  - `rg -n -C 3 'SimpleDocTemplate|\.build\(story|merge_pdfs\(|load_params_json\(params|build_params_table\(params' src/PrePAIReD/modules_python/report.py` (exit 0)
  - `rg -n -C 2 'not measured|mask.*loc\[|close_module\(' src/PrePAIReD/modules_python/module_filtering_wide.py -m 15` (exit 0)
  - `rg -n -C 1 'report.pdf|captions|checksums' src/PrePAIReD/nextflow.nf -m 15` (exit 0)
  - `rg -n -C 5 'out_mask_file|newly_imputed|mask\[' src/PrePAIReD/modules_R/module_imputation.R` (exit 0)
  - `rg -n -C 3 'qa_status.tsv|cp.*json|params_file|Parameter_Files' src/PrePAIReD/nextflow.nf -m 27` (exit 0)
  - `rg -n -C 2 'outfolder.*F0|outfile.*F0|report_folder|if __name__' src/PrePAIReD/modules_python/module_quality_assessment.py -m 18` (exit 0)
  - `rg -n 'Method_description|Figures_Captions' src/PrePAIReD` (exit 0)
  - `rg -n -C 2 'mask|summaris' src/PrePAIReD/modules_python/module_summarisation.py -m 12` (exit 0)
  - `rg -n -C 3 'not measured|mask_arr\[~filter_arr\]' src/PrePAIReD/modules_python/module_filtering_long.py -m 4` (exit 0)
  - `rg -n 'assert|benchmark|10\.64898' src/PrePAIReD/example -g '*.md' -g '*.ipynb' -m 4` (exit 1)
  - `rg -n -C 6 'def mustExist|def writeRunHistory|def saveRunHistory|def archiveRunHistory' src/PrePAIReD/nextflow.nf` (exit 1)
  - `rg -n -C 5 'cp -f.*param|param_json|\$\{qa_script\}|report_new.pdf' src/PrePAIReD/nextflow.nf -m 15` (exit 0)
  - `rg -n -C 3 'figure_dir|plot_missing|missingness.*outfile|F05|F01' src/PrePAIReD/modules_python/module_quality_assessment.py -m 12` (exit 0)
  - `rg -n -C 2 'summarisation_flags|close_module\(' src/PrePAIReD/modules_python/module_summarisation.py` (exit 0)
  - `ls -a src/PrePAIReD/docs src/PrePAIReD/modules_python` (exit 0)
  - `git -C src/PrePAIReD status --short` (exit 0)
  - `git -C src/PrePAIReD ls-tree -r --name-only HEAD` (exit 0)
  - `rg -n -C 3 'mustExist =|archive.*History|save.*History' src/PrePAIReD/nextflow.nf` (exit 1)
  - `nl -ba src/PrePAIReD/.gitignore` (exit 0)
  - `rg -n -C 2 'Summarisation|save_id_mapping' src/PrePAIReD/modules_python/module_summarisation.py -m 16` (exit 0)
  - `rg -n -C 3 'plot_distribution\(data_origin' src/PrePAIReD/modules_python/module_quality_assessment.py` (exit 0)
  - `rg -n -C 4 'historyFolderName|saveRun|sha256' src/PrePAIReD/nextflow.nf -m 15` (exit 0)
  - `rg -n -C 2 'id_mapping_df.*to_csv|topN_summarization\(' src/PrePAIReD/modules_python/module_summarisation.py` (exit 0)
  - `rg -n -C 2 'Figure|Distribution|Missing' src/PrePAIReD/modules_python/Figures_Captions.tsv -m 5` (exit 0)
  - `rg -n -C 2 'Config_evaluation|F01|F05' src/PrePAIReD/Initialization/README.md -m 8` (exit 1)
  - `rg -n 'Manual_alpha_version.pdf|Manual_PrePAIReD.pdf' src/PrePAIReD/README.md` (exit 0)
  - `rg -n -i 'benchmark|manuscript|performance claim|biorxiv' --no-ignore src/PrePAIReD -g '!.git/**' -g '*.{md,py,R,nf,ipynb}' -m 4` (exit 0)

  - `rg -n -A 24 '^        build_module_pdf\(' src/PrePAIReD/modules_python/report.py` (exit 0)
  - `head -n 18 report.md` (exit 0)
  - `git -C src/PrePAIReD status --short` (exit 0)

- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced. The checkout contained a worked example and no dedicated test suite.
- No files in the cloned repositories were modified.

# Headline

PrePAIReD publishes precursor-by-sample masks, generates configurable visual QC after processing steps, and builds a cumulative PDF with step parameters. The pinned checkout includes a normalisation example and run-reproduction guidance, but supplies no code identified as reproducing the cited preprint’s results.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TRN-PRV-VALUE | ✓ | Published precursor-by-sample masks distinguish observed, filtered and imputed values. See 1. |
| TRN-PRV-STEP | ✓ | The workflow saves numbered step outputs, parameter files, step logs and a cumulative PDF with parameter tables. See 2. |
| TRN-STD-REPRO | ✗ | The checkout provides the workflow and a normalisation example, with no publication-specific reproduction code or mapping to the preprint results. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| per-value filtering and imputation provenance | found | [nextflow run nextflow.nf (filtering and imputation steps)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L686-L688), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L119-L121) |
| automated per-step visual QC | found | [nextflow run nextflow.nf (Config_evaluation.txt)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1088-L1093), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L685-L687) |
| analysis report (HTML or PDF) | found | [nextflow run nextflow.nf (report.pdf)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/report.py#L859-L877), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L663-L687) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| archived run settings and input checksums | [nextflow run nextflow.nf (run_history/)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1782-L1799) |
| precursor selection flags for protein summarisation | [topN_summarization()](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L257-L263) |

# Details

## 1. TRN-PRV-VALUE: Value history

The mask documentation defines integer codes for non-detection, retained observations and filtering, and a fractional part for imputation. Long filtering assigns filter codes at excluded positions. Wide filtering changes the retained-observation code for affected sample columns or precursor rows. Python imputation adds a code at filled positions, optionally encoding the missingness type, and the R path adds 0.99 at imputed positions. The workflow publishes each step’s mask and code legend when produced. These masks refer to precursor-by-sample measurements. Protein summarisation separately records precursor selection in the ID mapping.

- [Mask encoding](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L119-L121)
- [Long filtering mask update](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L498-L505)
- [Wide filtering mask update](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L874-L888)
- [Python imputation mask update](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L1424-L1438)
- [R imputation mask update and export](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_imputation.R#L83-L103)
- [Step mask publication](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L680-L689)
- [Protein summarisation ID mapping export](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L545-L549)

## 2. TRN-PRV-STEP: Processing steps and parameters

The workflow stages the JSON for each numbered module. The report generator loads the staged parameters and renders a parameter table. Nextflow passes the previous PDF to the report generator, then publishes the updated report alongside the step log and figures. The documented run history archives the saved settings and generated parameter files on successful runs, with warnings possible if archiving fails.

- [Staging the step’s parameter JSON](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L961-L966)
- [Parameter table in the PDF](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/report.py#L543-L563)
- [Loading step parameters](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/report.py#L783-L789)
- [Cumulative report invocation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1156-L1177)
- [Step output publication](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L680-L689)
- [Run history documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L695-L701)
- [Archiving parameters and reports](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1935-L1951)

## 3. TRN-STD-REPRO: Publication reproduction code

G1.5 calls for code that reproduces the results underlying performance claims in associated publications. The README cites the PrePAIReD bioRxiv preprint. The tracked example describes a single module demonstration, and the reproducibility guide describes the software environment and how to validate its version reports. The pinned tree supplies neither an identified publication reproduction workflow nor a mapping from the preprint’s results to the code and settings used to produce them. The verdict reflects the materials supplied in this checkout.

- [Associated preprint citation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L776-L780)
- [Scope of the checked-in example](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/example/README.md#L1)
- [Scope of the reproducibility guide](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/REPRODUCIBILITY.md#L1-L10)
- [Documented general workflow invocation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L505-L516)

# Defects noticed

- The README’s detailed manual links point to docs/Manual_alpha_version.pdf, while the checkout ships docs/Manual_PrePAIReD.pdf. [Manual link in the README](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L13-L17) and [README badge with the shipped path](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L5-L6).

# Not run

- Pipeline, individual modules, example notebook, and generation of masks, plots and PDFs were not executed under the source-only review protocol.
- The preprint and any externally hosted reproduction materials were outside the pinned-repository review, so coverage of specific published results and external code availability could not be verified.
- The local PDF manual was identified by path but its contents were not inspected using the permitted text-source commands.
