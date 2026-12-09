---
title: "alphapepttools — Workflow: AI-assisted part review"
author: "Codex (AI-assisted, Codex / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: alphapepttools
  part: workflow
  components:
    - name: alphapepttools
      repository: https://github.com/MannLabs/alphapepttools
      version: v0.5.1
      commit: a72c02b051954b2bc63b8b3abf89d58c2fad7445
  harness: Codex
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: WRK-REP-RECORD
      verdict: "✗"
      reason: "The workflow outputs omit a record of the tool version, complete parameters and random seeds. See 1."
    - criterion: WRK-REP-RERUN
      verdict: "✗"
      reason: "The Gaussian imputation step is seeded, but no test or documented procedure establishes identical full-run results. See 2."
    - criterion: WRK-STD-EXTTEST
      verdict: "✗"
      reason: "CI executes end-to-end example notebooks, but developer documentation omits notebook-specific test requirements. See 3."
  features:
    - label: full run without interaction, from a configuration file
      status: "not found"
    - label: container image (Docker, Apptainer)
      status: "not found"
    - label: pre-execution parameter validation
      status: "not found"
    - label: re-entry or restart from any step
      status: "unclear"
      implementation: "AnnData write_h5ad / read_h5ad in the PCA scalability notebook"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/supplementary/supplementary_02_scalability-demo_PCAn.ipynb#L229-L252"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/supplementary/supplementary_02_scalability-demo_PCAn.ipynb#L255-L260"
      note: "The example saves and reloads one precursor data object. It does not show a full analysis resuming from arbitrary steps."
    - label: workflow manager integration (Nextflow, Snakemake)
      status: "not found"
  new_features:
    - label: "end-to-end analysis notebooks"
      implementation: "Documented Jupyter study notebooks"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_01_biomarker_csf.ipynb#L1975-L1999"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/tutorials.md#L5-L18"
  defects:
    - summary: "The README tests link names test.yml, while the tracked CI workflow is test.yaml."
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/README.md#L126-L130"
  not_run:
    - "Package installation, examples, notebooks, and test suites were not run because the review is source-only."
    - "Actual notebook completion, external example data availability, and equality of rerun outputs were not verified because no analysis was executed."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: alphapepttools
> Part: workflow
> Components, each to be cloned at the given version:
> - alphapepttools: https://github.com/MannLabs/alphapepttools at v0.5.1
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin.

# Method

- Components cloned: alphapepttools at `a72c02b051954b2bc63b8b3abf89d58c2fad7445`.
- Commands run, verbatim, with their exit status:
  - `cat .agents/skills/qpda-review/SKILL.md; ls -a` (exit 0)
  - `git clone --depth 1 --branch v0.5.1 https://github.com/MannLabs/alphapepttools src/alphapepttools` (exit 0)
  - `rg -n -i 'workflow' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `git -C src/alphapepttools rev-parse HEAD` (exit 0)
  - `sed -n '210,242p' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `rg --files src/alphapepttools` (exit 0)
  - `rg -n 'G5.10|G5.12' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `cat harness.log` (exit 0)
  - `sed -n '525,577p' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `nl -ba src/alphapepttools/README.md` (exit 0)
  - `nl -ba src/alphapepttools/tests/integration/test_alphaquant_pipeline.py` (exit 0)
  - `nl -ba src/alphapepttools/tests/run_notebook_tests.sh` (exit 0)
  - `nl -ba src/alphapepttools/docs/tutorials.md` (exit 0)
  - `rg --files --hidden -g '!.git' src/alphapepttools/.github` (exit 0)
  - `rg -n 'seed|provenance|checkpoint|Docker|Apptainer|Snakemake|Nextflow|project.scripts' src/alphapepttools/src src/alphapepttools/pyproject.toml` (exit 0)
  - `sed -n '507,525p' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `nl -ba src/alphapepttools/.github/workflows/test_notebooks.yaml` (exit 0)
  - `nl -ba src/alphapepttools/.github/workflows/test.yaml` (exit 0)
  - `rg -n -i 'pytest|notebook|test|runtime|memory' src/alphapepttools/docs/contributing.md` (exit 0)
  - `rg -n -i 'read_pg|load_dataset|seed|random_state|write_h5ad|to_csv|apt\.pp\.|apt\.tl\.|assert|reproduc' src/alphapepttools/docs/notebooks/studies/study_01_biomarker_csf.ipynb src/alphapepttools/docs/notebooks/studies/study_02_peptidomics_pelsa.ipynb` (exit 0)
  - `rg -n -i 'docker|apptainer|singularity|snakemake|nextflow|checkpoint|resume|validate.config|provenance|sessioninfo|repeatab|reproduc' src/alphapepttools --glob '!*.ipynb' --glob '!*.csv' --glob '!*.tsv'` (exit 0)
  - `rg -n 'version|optional-dependencies|nbmake|pytest|scripts|entry-points' src/alphapepttools/pyproject.toml src/alphapepttools/src/alphapepttools/__init__.py` (exit 0)
  - `rg -n -A 5 '\[\*\*G5.5\*\*\]' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `rg -n -i 'get_dataset|load_|read_|IS_PYTEST_RUN|diff_exp_table|volcano|savefig|__version__' src/alphapepttools/docs/notebooks/studies/study_01_biomarker_csf.ipynb src/alphapepttools/docs/notebooks/studies/study_02_peptidomics_pelsa.ipynb --max-columns 180` (exit 0)
  - `rg -n 'adata.uns|return|random_state' src/alphapepttools/src/alphapepttools/pp/impute.py` (exit 0)
  - `rg -n 'def diff_exp_ebayes|return|params' src/alphapepttools/src/alphapepttools/tl/diff_exp/ebayes.py` (exit 0)
  - `rg -n -i 'assert|def test' src/alphapepttools/tests/integration/test_anndata.py src/alphapepttools/tests/pp/test_impute.py` (exit 0)
  - `git --no-optional-locks -C src/alphapepttools status --short` (exit 0)
  - `nl -ba src/alphapepttools/docs/notebooks/studies/study_01_biomarker_csf.ipynb | sed -n '218,236p;1125,1139p;1975,2001p;2051,2084p'` (exit 0)
  - `nl -ba src/alphapepttools/src/alphapepttools/pp/impute.py | sed -n '53,60p;74,85p;157,184p'` (exit 0)
  - `nl -ba src/alphapepttools/src/alphapepttools/tl/diff_exp/ebayes.py | sed -n '619,636p;839,852p'` (exit 0)
  - `rg -n -i 'docker|apptainer|snakemake|nextflow|checkpoint|resume|write_h5ad|read_h5ad|__version__|assert_frame_equal' src/alphapepttools/docs/notebooks --glob '*.ipynb' --max-columns 160` (exit 0)
  - `sed -n '147,193p' src/alphapepttools/docs/contributing.md` (exit 0)
  - `grep -n -A 13 -B 9 'write_h5ad\|read_h5ad' src/alphapepttools/docs/notebooks/supplementary/supplementary_02_scalability-demo_PCAn.ipynb` (exit 0)
  - `grep -n -A 8 -B 4 'def test__impute_gaussian' src/alphapepttools/tests/pp/test_impute.py` (exit 0)
  - `grep -n -A 8 -B 4 'testpaths' src/alphapepttools/pyproject.toml` (exit 0)
  - `grep -n -A 3 -B 3 'Alternatively, you can run all tests\|in the root of the repository' src/alphapepttools/docs/contributing.md` (exit 0)
  - `rg -n -i 'yaml|toml|config file|validate.*param|preflight' src/alphapepttools/src src/alphapepttools/docs --glob '!*.ipynb' --max-columns 200` (exit 0)
  - `grep -n -A 12 -B 6 'Reading the same data' src/alphapepttools/docs/notebooks/supplementary/supplementary_02_scalability-demo_PCAn.ipynb` (exit 0)
  - `grep -n -A 14 -B 5 'fig.savefig' src/alphapepttools/src/alphapepttools/pl/figure.py` (exit 0)
  - `grep -n -A 25 'def from_yaml' src/alphapepttools/src/alphapepttools/data/datasets.py` (exit 0)
  - `grep -n -A 10 -B 3 'Test\]\|\[tests\]:' src/alphapepttools/README.md` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

alphapepttools provides standalone Python functions and documents full analyses as Jupyter study notebooks. CI is configured to execute selected end-to-end studies, but the review found gaps in run metadata, evidence of identical reruns, and developer documentation for the extended tests.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| WRK-REP-RECORD | ✗ | The workflow outputs omit a record of the tool version, complete parameters and random seeds. See 1. |
| WRK-REP-RERUN | ✗ | The Gaussian imputation step is seeded, but no test or documented procedure establishes identical full-run results. See 2. |
| WRK-STD-EXTTEST | ✗ | CI executes end-to-end example notebooks, but developer documentation omits notebook-specific test requirements. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| full run without interaction, from a configuration file | not found | |
| container image (Docker, Apptainer) | not found | |
| pre-execution parameter validation | not found | |
| re-entry or restart from any step | unclear | [AnnData write_h5ad / read_h5ad in the PCA scalability notebook](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/supplementary/supplementary_02_scalability-demo_PCAn.ipynb#L229-L252). The example saves and reloads one precursor data object. It does not show a full analysis resuming from arbitrary steps. |
| workflow manager integration (Nextflow, Snakemake) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| end-to-end analysis notebooks | [Documented Jupyter study notebooks](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_01_biomarker_csf.ipynb#L1975-L1999), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/tutorials.md#L5-L18) |

# Details

## 1. WRK-REP-RECORD: Recording run metadata

The example records arguments in notebook cells and identifies the differential expression method in the result table. The Gaussian imputation code writes the matrix to AnnData, and the plotting helper saves the figure. These output paths do not automatically attach the alphapepttools version, complete analysis parameters, or random seed to the results.

- [CSF analysis arguments and result table](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_01_biomarker_csf.ipynb#L1975-L1999)
- [Differential expression result columns](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L619-L635)
- [Imputation output](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L157-L184)
- [Figure saving implementation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pl/figure.py#L742-L752)

## 2. WRK-REP-RERUN: Identical reruns

The CSF notebook uses Gaussian imputation with the default seed of 42 for its PCA branch. A component test compares imputation against a reference with numerical tolerance. The notebook suite executes each selected notebook once per CI environment and supplies no output comparison between identical runs. The documented analyses describe the steps and settings but give no procedure to verify identical workflow results.

- [CSF imputation and PCA cells](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_01_biomarker_csf.ipynb#L1128-L1137)
- [Default seed and random generator](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L53-L85)
- [Gaussian imputation reference test](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_impute.py#L150-L156)
- [Notebook test invocation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/run_notebook_tests.sh#L5-L16)

## 3. WRK-STD-EXTTEST: End-to-end and extended testing

The notebook runner uses pytest with nbmake to execute the selected studies, including the CSF analysis from dataset loading through differential expression and figures. This shares the regular pytest framework and can be selected through a dedicated command. CI specifies Python versions, Linux, dependency extras, and the runner invocation. The contributor guide describes the regular test suite but does not document the separate notebook runner, its data access needs, or the runtime and resources needed for the extended studies, leaving G5.12 unmet.

- [End-to-end studies in the tutorial index](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/tutorials.md#L5-L18)
- [CSF notebook dataset loading](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_01_biomarker_csf.ipynb#L218-L235)
- [CSF notebook differential expression](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_01_biomarker_csf.ipynb#L1975-L1999)
- [CSF plot export](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_01_biomarker_csf.ipynb#L2078-L2084)
- [Extended test selection](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/run_notebook_tests.sh#L5-L16)
- [Notebook CI platform and extras](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/.github/workflows/test_notebooks.yaml#L22-L41)
- [Notebook CI invocation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/.github/workflows/test_notebooks.yaml#L62-L75)
- [Developer testing instructions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/contributing.md#L147-L193)

# Defects noticed

- The README tests link names test.yml, while the tracked CI workflow is test.yaml. [README tests link](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/README.md#L126-L130), [tracked CI workflow](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/.github/workflows/test.yaml#L1-L9).

# Not run

- Package installation, examples, notebooks, and test suites were not run because the review is source-only.
- Actual notebook completion, external example data availability, and equality of rerun outputs were not verified because no analysis was executed.
