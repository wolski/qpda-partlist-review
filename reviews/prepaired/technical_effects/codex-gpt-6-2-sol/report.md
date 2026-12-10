---
title: "prepaired — Technical-effect correction: AI-assisted part review"
author: "Codex (AI-assisted, codex-cli 0.174.0 / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: prepaired
  part: technical_effects
  components:
    - name: PrePAIReD
      repository: https://github.com/Ralser-lab/PrePAIReD
      version: 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
      commit: 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
  harness: codex-cli 0.174.0
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: TEC-STD-DOC
      verdict: "✗"
      reason: "The reviewed documentation gives some assumptions and links to libraries, with gaps in primary method references and assumptions. See 1."
    - criterion: TEC-UNB-BIOLOGY
      verdict: "✗"
      reason: "ComBat and limma can preserve specified biological groups, while Harmony and regression adjustment lack a parallel preservation term. See 2."
    - criterion: TEC-PRV-RAW
      verdict: "✓"
      reason: "The workflow retains the pre-correction matrix and publishes the corrected matrix in separate numbered step folders. See 3."
    - criterion: TEC-STD-TEST
      verdict: "✗"
      reason: "No correction test against a known technical effect was found in the pinned checkout. See 4."
  features:
    - label: technical effects handled as a corrected matrix
      status: "found"
      implementation: "CORRECTION correct_method: combat, harmony, adjust_confounders, adjust_confounders_batchwise, limma, combat_r"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L1575-L1581"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/dict_flags.json#L1"
    - label: technical effects handled as a model term
      status: "not found"
    - label: run-order drift correction
      status: "found"
      implementation: "CORRECTION correct_method: adjust_confounders or adjust_confounders_batchwise, with adjust_cols = [Order], continuous dtype, and adjust_model = loess or a supported linear model"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L727-L804"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/dict_parameters.json#L1"
  new_features: []
  defects:
    - summary: "The confounder-adjustment settings list logistic regression, but the correction code has no logistic fit-and-subtract branch."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L756-L804"
  not_run:
    - "Pipeline, examples, and tests were not executed, and dependency internals were not inspected. The review is limited to the pinned repository source."
    - "The bundled PDF manual was not checked because the skill’s allowed inspection commands do not include a PDF reader. Additional method references or assumptions in the PDF could not be verified."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: prepaired
> Part: technical_effects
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
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -A 48 -B 3 'technical_effects' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `cat input/scope.json` (exit 0)
  - `git -C src/PrePAIReD fetch -q --depth 1 https://github.com/Ralser-lab/PrePAIReD 5269d1639d8ce5c39d3073b47224da1f4b5d1df4` (exit 0)
  - `rg -n 'G1\.0|G1\.3|G5\.4|G5\.6' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `ls -la input` (exit 0)
  - `head -n 30 harness.log` (exit 0)
  - `git -C src/PrePAIReD checkout -q --detach FETCH_HEAD` (exit 0)
  - `sed -n '60,66p;110,116p;484,512p' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `codex --version` (exit 0)
  - `git -C src/PrePAIReD rev-parse HEAD` (exit 0)
  - `rg --files --hidden -g '!.git' src/PrePAIReD` (exit 0)
  - `rg -in 'batch|drift|run.?order|combat|removeBatchEffect|limma|covariat|technical|residual' src/PrePAIReD` (exit 0)
  - `rg -n -i 'batch correction|drift|confounder|ComBat|limma|output|test' src/PrePAIReD/README.md src/PrePAIReD/REPRODUCIBILITY.md src/PrePAIReD/modules_python/README.md src/PrePAIReD/modules_R/README.md` (exit 0)
  - `rg -n 'CORRECTION|publishDir|workflow|DIFFERENTIAL' src/PrePAIReD/nextflow.nf` (exit 0)
  - `rg -n '^def |^if __name__|to_csv|preserve|^ +References' src/PrePAIReD/modules_python/module_correction.py` (exit 0)
  - `git -C src/PrePAIReD ls-files '*test*' '*Test*'` (exit 0)
  - `rg -n -i 'correction|loess|pearson|spearman|harmony|combat|limma|acquisition' src/PrePAIReD/Initialization/dict_parameters.json src/PrePAIReD/Initialization/README.md src/PrePAIReD/README.md src/PrePAIReD/example/README.md` (exit 0)
  - `rg -n 'module_correction|Data.tsv|data.tsv|PRECED|step_input|matrix|cp .*data' src/PrePAIReD/nextflow.nf` (exit 0)
  - `nl -ba src/PrePAIReD/modules_R/module_correction.R` (exit 0)
  - `rg -n -i 'differential expression|acquisition order|injection order|run.order|drift|johnson|ritchie|korsunsky|cleveland' src/PrePAIReD -g '*.md' -g '*.R' -g '*.py'` (exit 0)
  - `grep -n '^' src/PrePAIReD/modules_python/module_correction.py` (exit 0)
  - `rg -n -i 'manual|preprocessing|downstream|data_0[1-6]|input table|step folder' src/PrePAIReD/README.md` (exit 0)
  - `rg -n 'data_.*tsv|publish_step|MODULES|MODULE_DIR|module_\$|module_\{' src/PrePAIReD/nextflow.nf` (exit 0)
  - `nl -ba src/PrePAIReD/example/README.md` (exit 0)
  - `git -C src/PrePAIReD status --short` (exit 0)
  - `rg -n 'def close_module|to_csv' src/PrePAIReD/modules_python/module_helper.py` (exit 0)
  - `rg -n -o '.{0,45}(adjust_model|acquisition|injection order|run.order|correct_method|Class|logistic).{0,160}' src/PrePAIReD/Initialization/dict_flags.json` (exit 0)
  - `rg -n 'normalization|assert|correction' src/PrePAIReD/example/Example_normalisation.ipynb -m 16` (exit 0)
  - `rg -n -o '.{0,40}(logistic|Order|acquisition|adjust_fitsamples|combat_cols_preserve_meta).{0,125}' src/PrePAIReD/Initialization/dict_parameters.json` (exit 0)
  - `rg -n 'current_data|publish_current_step|module_script' src/PrePAIReD/nextflow.nf` (exit 0)
  - `rg -n -i 'assert|pytest|testthat|unittest|simulat' src/PrePAIReD -g '*correction*' -g '*.md'` (exit 1)
  - `grep -n '^' src/PrePAIReD/README.md` (exit 0)
  - `grep -n '^' src/PrePAIReD/nextflow.nf` (exit 0)

  - `ruby -ryaml -rjson -e 'p = YAML.load(File.read("report.md").split(/^---$/)[1], permitted_classes: [Date])["qpda"]; abort unless p["features"].map { |x| x["label"] } == JSON.parse(File.read("input/scope.json"))["feature_labels"]; abort unless p["features"].select { |x| x["status"] == "found" }.all? { |x| %w[implementation evidence documentation].all? { |k| x[k] } }; abort unless p["verdicts"].map { |x| x["criterion"] } == %w[TEC-STD-DOC TEC-UNB-BIOLOGY TEC-PRV-RAW TEC-STD-TEST]; abort unless p["verdicts"].all? { |x| ["✓", "✗", "not claimed"].include?(x["verdict"]) }; puts "YAML, features, and verdicts valid"'` (exit 1)
  - `ruby -rdate -ryaml -rjson -e 'p = YAML.load(File.read("report.md").split(/^---$/)[1], permitted_classes: [Date])["qpda"]; abort unless p["features"].map { |x| x["label"] } == JSON.parse(File.read("input/scope.json"))["feature_labels"]; abort unless p["features"].select { |x| x["status"] == "found" }.all? { |x| %w[implementation evidence documentation].all? { |k| x[k] } }; abort unless p["verdicts"].map { |x| x["criterion"] } == %w[TEC-STD-DOC TEC-UNB-BIOLOGY TEC-PRV-RAW TEC-STD-TEST]; abort unless p["verdicts"].all? { |x| ["✓", "✗", "not claimed"].include?(x["verdict"]) }; puts "YAML, features, and verdicts valid"'` (exit 1)
  - `rg -n '^' src/PrePAIReD/nextflow.nf -m 2053` (exit 0)
  - `nl -ba src/PrePAIReD/nextflow.nf` (exit 0)
  - `nl -ba src/PrePAIReD/README.md` (exit 0)
  - `ruby -rdate -ryaml -rjson -e 'p = YAML.load(File.read("report.md").split(/^---$/)[1])["qpda"]; abort unless p["features"].map { |x| x["label"] } == JSON.parse(File.read("input/scope.json"))["feature_labels"]; abort unless p["features"].select { |x| x["status"] == "found" }.all? { |x| %w[implementation evidence documentation].all? { |k| x[k] } }; abort unless p["verdicts"].map { |x| x["criterion"] } == %w[TEC-STD-DOC TEC-UNB-BIOLOGY TEC-PRV-RAW TEC-STD-TEST]; abort unless p["verdicts"].all? { |x| ["✓", "✗", "not claimed"].include?(x["verdict"]) }; puts "YAML, features, and verdicts valid"'` (exit 0)

- Nothing of the tool was installed or executed. The example notebook was read. All evidence is source-traced.
- No files in the cloned repository were modified.

# Headline

PrePAIReD produces corrected intensity matrices for batch and covariate effects, including run-order drift when acquisition order is supplied as a continuous covariate. The workflow retains pre-correction values in a separate step folder, and biological group protection depends on the correction method. The documentation reviewed has gaps in method references and assumptions, and the checkout yielded no correction tests against known technical effects.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TEC-STD-DOC | ✗ | The reviewed documentation gives some assumptions and links to libraries, with gaps in primary method references and assumptions. See 1. |
| TEC-UNB-BIOLOGY | ✗ | ComBat and limma can preserve specified biological groups, while Harmony and regression adjustment lack a parallel preservation term. See 2. |
| TEC-PRV-RAW | ✓ | The workflow retains the pre-correction matrix and publishes the corrected matrix in separate numbered step folders. See 3. |
| TEC-STD-TEST | ✗ | No correction test against a known technical effect was found in the pinned checkout. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| technical effects handled as a corrected matrix | found | [Python `combat`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L164-L210), [`harmony`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L73-L88), [`adjust_confounders`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L756-L804), [`adjust_confounders_batchwise`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L1547-L1563), [R `limma` and `combat_r`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_correction.R#L221-L247), [method settings](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/dict_flags.json#L1) |
| technical effects handled as a model term | not found | |
| run-order drift correction | found | [`adjust_confounders` or `adjust_confounders_batchwise` with continuous `Order`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L727-L804), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/dict_parameters.json#L1) |

New features (no row yet):

none

# Details

## 1. TEC-STD-DOC: Primary references and assumptions

The Python ComBat docstring describes temporary median replacement and its implications for covariate removal. The Harmony docstring requires aligned metadata and complete data. Both link to software implementations. The R documentation names the library functions and parameters but gives no primary methodological citations in the method descriptions. The regression docstring summarizes the estimators and the LOESS guard explains the continuous-covariate requirement. The reviewed descriptions do not consistently provide primary references or method assumptions, such as the additive batch model used for limma correction. The README cites PrePAIReD itself.

- [Python Harmony and ComBat descriptions](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L49-L124)
- [R limma and ComBat descriptions and calls](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_correction.R#L253-L351)
- [Regression options and LOESS requirements](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L586-L609), [LOESS covariate check](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L221-L251)
- [PrePAIReD citation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L778-L780)

## 2. TEC-UNB-BIOLOGY: Biological differences and inference

Python ComBat encodes optional preservation columns as `X` in fitting and transformation. R ComBat uses optional preservation columns in its design, and limma can include a configured `Class` factor in the design. Users can supply biological group labels through those settings. Harmony forwards the batch keys without a separate preservation term. Confounder regression selects adjustment covariates based on association with each feature and subtracts the fitted effects. The fit-sample option can restrict estimation to a subset such as pooled QC samples. Neither this option nor the adjustment model includes a separate group-preservation term.

PrePAIReD is documented as a preprocessing workflow. Batch and covariate terms are used to construct the corrected matrix. The correction outputs carry no correction degrees of freedom for later tests, and no downstream biological contrast test or joint inferential model was found in this workflow. The verdict rests on the incomplete coverage of biological-signal protection across the offered methods.

- [Python ComBat preservation design](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L179-L210)
- [R limma and ComBat designs](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_correction.R#L278-L351)
- [Harmony call](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L45-L83)
- [Regression feature selection and model fitting](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L674-L754), [effect subtraction](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L776-L804), [fit-sample selection](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L1412-L1419)
- [Workflow scope](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L11-L17), [Python correction output](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L1562-L1581), [R correction output](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_correction.R#L236-L249)

## 3. TEC-PRV-RAW: Retention of pre-correction values

Nextflow copies the numbered table into each step's output folder and uses that table as the next step's input. Consequently, the immediately preceding matrix remains accessible alongside the correction result in the run directory. For a rerun, an existing step table can serve as the seed. The correction modules write corrected data and their companion files. The provenance verdict is based on the separately retained workflow tables.

- [Documented step output and rerun layout](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L660-L687), [saved step as rerun seed](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L543-L549)
- [Publication of the numbered table and companion files](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L667-L689), [handoff of the numbered table](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1291-L1302)
- [R output writing](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_correction.R#L236-L249), [Python output handoff](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L1575-L1581)

## 4. TEC-STD-TEST: Known-effect correctness and recovery tests

The repository example describes a small notebook demonstration. The notebook exercises normalization, including median scaling. The correction modules contain runtime checks, such as the optional per-batch feature presence check and the LOESS covariate eligibility check. I found no test fixture and assertion pair checking expected corrected values or recovery of a known batch shift or run-order drift.

- [Example description](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/example/README.md#L1-L1), [notebook normalization call](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/example/Example_normalisation.ipynb#L161-L165)
- [R runtime presence check](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_correction.R#L191-L219), [Python LOESS runtime eligibility check](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L1394-L1410)

# Defects noticed

- The confounder-adjustment settings list logistic regression, but the correction code has no logistic fit-and-subtract branch. [Documented settings](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/dict_parameters.json#L1), [model selection and correction branches](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L756-L804).

# Not run

- Pipeline, examples, and tests were not executed, and dependency internals were not inspected. The review is limited to the pinned repository source.
- The bundled PDF manual was not checked because the skill’s allowed inspection commands do not include a PDF reader. Additional method references or assumptions in the PDF could not be verified.
