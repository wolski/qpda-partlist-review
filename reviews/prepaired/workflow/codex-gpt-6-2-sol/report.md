---
title: "prepaired — Workflow: AI-assisted part review"
author: "Codex (AI-assisted, Codex / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: "review"
  tool: "prepaired"
  part: "workflow"
  components:
    - name: "PrePAIReD"
      repository: "https://github.com/Ralser-lab/PrePAIReD"
      version: "5269d1639d8ce5c39d3073b47224da1f4b5d1df4"
      commit: "5269d1639d8ce5c39d3073b47224da1f4b5d1df4"
  harness: "Codex (version not exposed)"
  model: "GPT-6"
  skill: "qpda-review"
  verdicts:
    - criterion: "WRK-REP-RECORD"
      verdict: "✓"
      reason: "Successful runs archive the Git commit, configuration snapshots and generated parameter files containing the configured seed. See 1."
    - criterion: "WRK-REP-RERUN"
      verdict: "✗"
      reason: "The documented replay procedure verifies inputs and restores settings, but provides no comparison demonstrating identical results. See 2."
    - criterion: "WRK-STD-EXTTEST"
      verdict: "✗"
      reason: "The example exercises one normalisation module and no end-to-end workflow test was found. See 3."
  features:
    - label: "full run without interaction, from a configuration file"
      status: "found"
      implementation: "nextflow run nextflow.nf [--config_data <path>]"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1432-L1498"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L505-L516"
    - label: "container image (Docker, Apptainer)"
      status: "found"
      implementation: "nextflow run nextflow.nf --container_image <image> (Docker)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.config#L31-L48"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L471-L489"
    - label: "pre-execution parameter validation"
      status: "found"
      implementation: "nextflow run nextflow.nf → INIT_PARAMS / Initialize.py"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L490-L539"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Initialize.py#L44-L53"
    - label: "re-entry or restart from any step"
      status: "found"
      implementation: "Config.txt → Run = <seed step> and Order"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1495-L1605"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L543-L556"
    - label: "workflow manager integration (Nextflow, Snakemake)"
      status: "found"
      implementation: "nextflow run nextflow.nf"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1870-L1921"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L505-L516"
  new_features:
    - label: "per-run provenance archive"
      implementation: "nextflow run nextflow.nf → run_history/"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1933-L1953"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L695-L701"
  defects:
    - summary: "The README says Config_data.txt must be made manually, but the GUI writes it."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/gui_funcs.py#L862-L871"
    - summary: "The README says the CLI parameter generator can generate all four files, but its output path writes only the parameters, run configuration and evaluation configuration."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/parameter_generation.py#L760-L786"
    - summary: "The README manual link in the configuration instructions targets an absent filename."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L358-L372"
  not_run:
    - "Workflow runs, resumed runs, validation failures, output equality, and notebook execution were not tested because the review was source-only."
    - "Docker image build, registry availability, and actual runtime environment records were not checked because the review did not build or fetch the image."
    - "The checked-in manual and image-version PDFs were not inspected because the review was limited to line-addressable text evidence."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: prepaired
> Part: workflow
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
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `cat input/scope.json` (exit 0)
  - `rg -n -i workflow .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `rg --files -g AGENTS.md` (exit 1)
  - `git init -q src/PrePAIReD` (exit 0)
  - `ls -a input` (exit 0)
  - `sed -n '210,235p' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `git -C src/PrePAIReD fetch -q --depth 1 https://github.com/Ralser-lab/PrePAIReD 5269d1639d8ce5c39d3073b47224da1f4b5d1df4` (exit 0)
  - `head -20 harness.log` (exit 0)
  - `git -C src/PrePAIReD checkout -q --detach FETCH_HEAD` (exit 0)
  - `rg -n 'G5\.(5|10|12)\b' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `git -C src/PrePAIReD rev-parse HEAD` (exit 0)
  - `rg --files --hidden -g '!.git' src/PrePAIReD` (exit 0)
  - `sed -n '496,578p' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `nl -ba src/PrePAIReD/README.md` (exit 0)
  - `nl -ba src/PrePAIReD/REPRODUCIBILITY.md` (exit 0)
  - `nl -ba src/PrePAIReD/run_pipeline.sh` (exit 0)
  - `nl -ba src/PrePAIReD/nextflow.config` (exit 0)
  - `nl -ba src/PrePAIReD/Initialization/README.md` (exit 0)
  - `nl -ba src/PrePAIReD/example/README.md` (exit 0)
  - `rg -n '^(workflow|process|def )|CONFIG|seed|gitCommit' src/PrePAIReD/nextflow.nf` (exit 0)
  - `rg -n -i 'set.seed|random_state|random.seed|default_rng|manual_seed|assert|pytest|testthat|unittest' src/PrePAIReD -g '*.py' -g '*.R' -g '*.nf' -g '*.ipynb` (exit 1)
  - `rg -n -i 'validat|error_check|def |dry' src/PrePAIReD/Initialization/Initialize.py src/PrePAIReD/Initialization/error_check.py` (exit 0)
  - `rg -n '^.{0,180}$' src/PrePAIReD/README.md -g README.md --max-count 0` (exit 1)
  - `rg -n -i 'set.seed|random_state|random.seed|default_rng|manual_seed|assert|pytest|testthat|unittest' src/PrePAIReD -g '*.py' -g '*.R' -g '*.nf'` (exit 0)
  - `sed -n '471,556{=;p;}' src/PrePAIReD/README.md` (exit 0)
  - `rg -n '.*' src/PrePAIReD/nextflow.nf -r '$0' --max-count 1` (exit 0)
  - `git -C src/PrePAIReD status --short` (exit 0)
  - `sed -n '356,475{=;p;}' src/PrePAIReD/nextflow.nf` (exit 0)
  - `sed -n '1432,1568{=;p;}' src/PrePAIReD/nextflow.nf` (exit 0)
  - `sed -n '1744,1930{=;p;}' src/PrePAIReD/nextflow.nf` (exit 0)
  - `rg -n 'seed|dict_|validat' src/PrePAIReD/Initialization/Initialize.py src/PrePAIReD/Initialization/dict_parameters.json src/PrePAIReD/Initialization/parameter_generation.py` (exit 0)
  - `sed -n '680,709{=;p;}' src/PrePAIReD/README.md` (exit 0)
  - `sed -n '1930,1998{=;p;}' src/PrePAIReD/nextflow.nf` (exit 0)
  - `sed -n '1577,1665{=;p;}' src/PrePAIReD/nextflow.nf` (exit 0)
  - `rg -n 'nextflow|assert|test|module_normalisation' src/PrePAIReD/example/Example_normalisation.ipynb -m 20` (exit 0)
  - `rg -n '^FROM|^ARG BASE_IMAGE|^RUN' src/PrePAIReD/Dockerfile -m 8` (exit 0)
  - `sed -n '476,543{=;p;}' src/PrePAIReD/nextflow.nf` (exit 0)
  - `sed -n '1660,1687{=;p;}' src/PrePAIReD/nextflow.nf` (exit 0)
  - `sed -n '103,151{=;p;}' src/PrePAIReD/Initialization/Initialize.py` (exit 0)
  - `sed -n '175,192{=;p;}' src/PrePAIReD/Initialization/Initialize.py` (exit 0)
  - `rg -n -o '"seed" *: *[0-9]+|parameter_list\[.seed.\]|assert|nextflow run' src/PrePAIReD/example src/PrePAIReD/modules_R/module_imputation.R` (exit 0)
  - `rg -n -i 'test suite|end.to.end|smoke test|identical results|compare.*(output|result)|validate|initiali[sz]ation failure' src/PrePAIReD -g '*.md'` (exit 0)
  - `rg -n 'def mustExist|mustExist =|resolveCode =|init.done|gitCommit' src/PrePAIReD/nextflow.nf` (exit 0)
  - `rg --files --hidden -g '!.git' -g '*[Tt]est*' -g '*Method_description.tsv' -g '*Figures_Captions.tsv' -g '*Manual*' src/PrePAIReD` (exit 0)
  - `sed -n '44,54{=;p;}' src/PrePAIReD/Initialization/Initialize.py` (exit 0)
  - `sed -n '51,61{=;p;}' src/PrePAIReD/modules_R/module_imputation.R` (exit 0)
  - `rg -n -o 'norm\.[A-Za-z_]+' src/PrePAIReD/example/Example_normalisation.ipynb` (exit 0)
  - `rg -n 'parameter_generation|run_pipeline.sh' src/PrePAIReD/README.md` (exit 0)
  - `rg -n -o 'codex [0-9]+\.[0-9]+\.[0-9]+' harness.log -m 1` (exit 1)
  - `git -C src/PrePAIReD ls-files docs/ modules_python/Figures_Captions.tsv example/` (exit 0)
  - `rg -n '^\s*(def |import |from )|Config_data.txt' src/PrePAIReD/Initialization/parameter_generation.py -m 22` (exit 0)
  - `rg -n '##|assert|norm\.' src/PrePAIReD/example/Example_normalisation.ipynb --max-columns 250 -m 22` (exit 0)
  - `git -C src/PrePAIReD ls-files` (exit 0)
  - `sed -n '1,23{=;p;}' src/PrePAIReD/Initialization/parameter_generation.py` (exit 0)
  - `rg -n 'Config_data.txt|config_data' src/PrePAIReD/Initialization/gui.py src/PrePAIReD/Initialization/gui_funcs.py src/PrePAIReD/Initialization/parameter_generation.py` (exit 0)
  - `sed -n '728,752{=;p;}' src/PrePAIReD/Initialization/gui_funcs.py` (exit 0)
  - `sed -n '858,875{=;p;}' src/PrePAIReD/Initialization/gui_funcs.py` (exit 0)
  - `sed -n '760,795{=;p;}' src/PrePAIReD/Initialization/parameter_generation.py` (exit 0)
  - `rg -n -o 'seed.{0,135}' src/PrePAIReD/Initialization/dict_flags.json -m 1` (exit 0)
  - `rg -n -o '"seed": [0-9]+' src/PrePAIReD/example/00_GENERAL_Parameters.json` (exit 0)

- Nothing of the tool was installed or executed. The example notebook was read without execution, and all evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

PrePAIReD runs a configurable proteomics preprocessing workflow under Nextflow and Docker. It can start a new analysis or continue from a saved step, and it archives run provenance after successful runs. The repository documents how to replay a run, but the reviewed materials do not demonstrate identical results or provide an end-to-end workflow test.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| WRK-REP-RECORD | ✓ | Successful runs archive the Git commit, configuration snapshots and generated parameter files containing the configured seed. See 1. |
| WRK-REP-RERUN | ✗ | The documented replay procedure verifies inputs and restores settings, but provides no comparison demonstrating identical results. See 2. |
| WRK-STD-EXTTEST | ✗ | The example exercises one normalisation module and no end-to-end workflow test was found. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| full run without interaction, from a configuration file | found | [nextflow run nextflow.nf [--config_data <path>]](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1432-L1498), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L505-L516) |
| container image (Docker, Apptainer) | found | [nextflow run nextflow.nf --container_image <image> (Docker)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.config#L31-L48), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L471-L489) |
| pre-execution parameter validation | found | [nextflow run nextflow.nf → INIT_PARAMS / Initialize.py](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L490-L539), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Initialize.py#L44-L53) |
| re-entry or restart from any step | found | [Config.txt → Run = <seed step> and Order](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1495-L1605), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L543-L556) |
| workflow manager integration (Nextflow, Snakemake) | found | [nextflow run nextflow.nf](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1870-L1921), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L505-L516) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| per-run provenance archive | [nextflow run nextflow.nf → run_history/](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1933-L1953) |

# Details

## 1. WRK-REP-RECORD: Version, parameters and random seed

At startup, Nextflow captures the Git commit, command line and settings files, including `Parameters.txt`. On successful completion the workflow archives the generated `Parameter_Files` alongside the run metadata and available reports. The initializer writes the general parameter values to JSON, the example general file shows the numeric `seed` field, and R imputation derives its seed from that field plus the step counter. The commit is available when the tool runs from a Git checkout, and the documentation identifies archive write failures as warnings.

- [Startup settings and run information](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1777-L1817)
- [Successful-run archive](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1933-L1953)
- [General parameter serialization](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Initialize.py#L117-L148)
- [Seed in the example general parameter file](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/example/00_GENERAL_Parameters.json#L6)
- [Seed derivation in R imputation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_imputation.R#L51-L61)
- [Run history and archive warning](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L695-L701)

## 2. WRK-REP-RERUN: Identical results on replay

The README tells users to restore settings and inputs, check available input hashes and reuse the recorded command, code and image. Its checksums cover original data and metadata plus the starting table for a resumed run. The release procedure checks the environment record, and the R imputation path uses a configurable seed. The reviewed procedure contains no output equality check and no fixed-seed correctness test was found for the workflow, the testing practice addressed by G5.5.

- [Documented replay procedure](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L695-L701)
- [Input checksums written by the workflow](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1791-L1799)
- [Release run and environment-record checks](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/REPRODUCIBILITY.md#L99-L120)
- [Seed derivation in R imputation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_imputation.R#L51-L61)

## 3. WRK-STD-EXTTEST: End-to-end tests on example data

The tracked example notebook supplies inputs manually and calls median-scaling normalisation on an intermediate table. Its README describes a single-module demonstration. The workflow launch instructions show how to run a configured analysis, but the tracked tree and notebook contain no test that launches the complete workflow on example data and verifies its results. The review found neither a shared framework or opt-in extended test as described by G5.10 nor test-specific execution requirements as described by G5.12.

- [Example scope](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/example/README.md#L1)
- [Notebook setup](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/example/Example_normalisation.ipynb#L25-L62)
- [Direct call to median-scaling normalisation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/example/Example_normalisation.ipynb#L164)
- [Workflow launch instructions](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L505-L516)

# Defects noticed

- The README says `Config_data.txt` must be created manually, although the GUI calls a writer for that file. [README](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L358-L372) [GUI call](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/gui_funcs.py#L862-L871) [File writer](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/gui_funcs.py#L728-L752)
- The README says the CLI parameter generator can generate all four settings files. Its output path writes only the parameters, run configuration and evaluation configuration. [README](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L358-L372) [CLI output code](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/parameter_generation.py#L760-L786)
- The configuration instructions link to `docs/Manual_alpha_version.pdf`, while the checked-in manual is `docs/Manual_PrePAIReD.pdf`. [Configuration instructions](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L358-L372) [Link to the checked-in manual](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L6)

# Not run

- Workflow runs, resumed runs, validation failures, output equality, and notebook execution were not tested because the review was source-only.
- Docker image build, registry availability, and actual runtime environment records were not checked because the review did not build or fetch the image.
- The checked-in manual and image-version PDFs were not inspected because the review was limited to line-addressable text evidence.
