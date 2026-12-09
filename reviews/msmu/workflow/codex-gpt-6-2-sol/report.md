---
title: "msmu — Workflow: AI-assisted part review"
author: "Accountable reviewer unspecified (AI-assisted, codex-cli 0.174.0 / model undisclosed)"
date: 2026-12-22
qpda:
  schema: 1
  kind: "review"
  tool: "msmu"
  part: "workflow"
  components:
    - name: "msmu"
      repository: "https://github.com/bertis-informatics/msmu"
      version: "v0.4.5"
      commit: "fafd424cfe6f96e45f34524878d6983b5c4d4d82"
  harness: "codex-cli 0.174.0"
  model: "undisclosed"
  skill: "qpda-review"
  verdicts:
    - criterion: "WRK-REP-RECORD"
      verdict: "✗"
      reason: "MuData history stores package versions and call parameters, but omits the RNG seed used for randomised differential expression. See 1."
    - criterion: "WRK-REP-RERUN"
      verdict: "✗"
      reason: "Verified replay demonstrates matching MuData content for supported preprocessing, but excludes differential-expression results and does not restore the RNG state for randomised tests. See 2."
    - criterion: "WRK-STD-EXTTEST"
      verdict: "✗"
      reason: "Pytest exercises example-data import, preprocessing and replay, but the reviewed suite contains no test spanning the documented analysis from search output to final differential-expression results. See 3."
  features:
    - label: "full run without interaction, from a configuration file"
      status: "unclear"
      implementation: "mm.pv.replay(); mm.pv.to_script()"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L262-L294"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L70-L89"
      note: "Replay accepts a results object or a decoded provenance log. Script export writes executable Python. Neither path establishes a full first run from a standalone analysis configuration file."
    - label: "container image (Docker, Apptainer)"
      status: "not found"
    - label: "pre-execution parameter validation"
      status: "found"
      implementation: "mm.pv.replay()"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L225-L259"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/verification.ipynb#L44-L50"
    - label: "re-entry or restart from any step"
      status: "found"
      implementation: "MuData.write_h5mu() and mm.read_h5mu(), followed by the next processing call"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L317-L328"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/2024_Fulcher/index.md#L5-L18"
    - label: "workflow manager integration (Nextflow, Snakemake)"
      status: "not found"
  new_features:
    - label: "Provenance-based replay with content verification"
      implementation: "mm.pv.replay()"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L288-L331"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L70-L78"
    - label: "Replay script export"
      implementation: "mm.pv.to_script()"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L419-L446"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L80-L84"
    - label: "Recorded software environment export"
      implementation: "mm.pv.to_env()"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L265-L299"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L48-L61"
  defects: []
  not_run:
    - "Tool installation, execution, notebooks, exported scripts, and pytest/CI jobs were not run under the source-only review method. Observed runtime reproducibility and test outcomes remain unverified."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: msmu
> Part: workflow
> Components, each to be cloned at the given version:
> - msmu: https://github.com/bertis-informatics/msmu at v0.4.5
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin.

# Method

- Components cloned: msmu at `fafd424cfe6f96e45f34524878d6983b5c4d4d82`.
- Commands run, verbatim, with their exit status

  - `cat .agents/skills/qpda-review/SKILL.md; ls -a` (exit 0)
  - `git clone --depth 1 --branch v0.4.5 https://github.com/bertis-informatics/msmu src/msmu` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -n -i workflow .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `git -C src/msmu rev-parse HEAD` (exit 0)
  - `sed -n '210,245p' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `rg --files --hidden -g '!.git' src/msmu` (exit 0)
  - `rg -n 'G5\.10|G5\.12' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `head -25 harness.log` (exit 0)
  - `sed -n '525,575p' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `nl -ba src/msmu/docs/how-it-works/provenance.md` (exit 0)
  - `nl -ba src/msmu/pyproject.toml` (exit 0)
  - `nl -ba src/msmu/.github/workflows/release.yml` (exit 0)
  - `rg -n -i 'nextflow|snakemake|docker|apptainer|singularity|resume|checkpoint|config(uration)? file|end.to.end' src/msmu -g '*.py' -g '*.md' -g '*.toml' -g '*.yml'` (exit 0)
  - `sed -n '509,526p' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `rg -n 'def |random_state|seed|call_args|msmu.__version__' src/msmu/msmu/_core/_provenance.py src/msmu/msmu/_core/_replay.py src/msmu/msmu/_provenance.py` (exit 0)
  - `rg -n 'def test|assert|pytest.mark|skip' src/msmu/tests/test_replay.py src/msmu/tests/test_hashing_h5mu_metadata.py` (exit 0)
  - `rg -n 'read_h5mu|write_h5mu|pytest|nbval|random_state|checkpoint' src/msmu/README.md src/msmu/docs/installation.md src/msmu/docs/tutorials/verification.ipynb src/msmu/docs/tutorials/dia-lfq.ipynb src/msmu/mkdocs.yml` (exit 0)
  - `rg -n 'random_state|default_rng' src/msmu/msmu` (exit 0)
  - `nl -ba src/msmu/msmu/_core/_provenance.py | sed -n '396,427p; 553,598p; 624,669p'` (exit 0)
  - `nl -ba src/msmu/msmu/_core/_replay.py | sed -n '22,47p; 128,153p; 225,333p'` (exit 0)
  - `nl -ba src/msmu/tests/test_replay.py | sed -n '161,207p'` (exit 0)
  - `nl -ba src/msmu/tests/test_hashing_h5mu_metadata.py | sed -n '63,88p'` (exit 0)
  - `nl -ba src/msmu/docs/tutorials/verification.ipynb | sed -n '20,121p'` (exit 0)
  - `nl -ba src/msmu/docs/installation.md | sed -n '50,92p'` (exit 0)
  - `nl -ba src/msmu/mkdocs.yml | sed -n '90,150p'` (exit 0)
  - `nl -ba src/msmu/msmu/_read_write/_import.py | sed -n '1,135p'` (exit 0)
  - `rg -n -i 'seed|random|read_h5mu' src/msmu/msmu/_statistics src/msmu/msmu/_tools/_dea.py src/msmu/msmu/msmu.py` (exit 0)
  - `rg -n 'G5\.5' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `rg -n 'read_diann|read_sage|\.tl\.dea|\.pp\.to_protein|pytest.mark.*(slow|integration)|pytest_addoption|nbval|mm.pv.replay' src/msmu/tests src/msmu/docs/tutorials/verification.ipynb src/msmu/docs/tutorials/2024_Fulcher/script.py -g '*.py' -g 'verification.ipynb'` (exit 0)
  - `rg -n 'read_h5mu|to_script|def replay' src/msmu/msmu/__init__.py src/msmu/msmu/msmu.py src/msmu/msmu/_read_write/__init__.py src/msmu/msmu/_read_write/_mdata_status.py` (exit 0)
  - `rg -n 'write_h5mu|read_h5mu|dea\(' src/msmu/docs/tutorials/2024_Fulcher -g '*.ipynb' --max-columns 200` (exit 0)
  - `sed -n '496,508p' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `rg -n 'def read_h5mu|def dea|@log_provenance|n_resamples|_permutation' src/msmu/msmu/_read_write/_reader_registry.py src/msmu/msmu/_tools/_dea.py` (exit 0)
  - `nl -ba src/msmu/msmu/_statistics/_permutation_core.py` (exit 0)
  - `nl -ba src/msmu/msmu/_provenance.py` (exit 0)
  - `nl -ba src/msmu/docs/tutorials/2024_Fulcher/index.md` (exit 0)
  - `rg -n 'read_diann|\.tl\.|\.pp\.to_protein|write_h5mu' src/msmu/docs/tutorials/dia-lfq.ipynb` (exit 0)
  - `rg -n 'seed|def test' src/msmu/tests/test_statistics_permutation_floor.py src/msmu/tests/test_statistics_permutation_storey.py` (exit 0)
  - `git -C src/msmu status --short` (exit 0)
  - `nl -ba src/msmu/msmu/_read_write/_reader_registry.py | sed -n '317,357p'` (exit 0)
  - `nl -ba src/msmu/msmu/_tools/_dea.py | sed -n '225,248p; 340,428p'` (exit 0)
  - `rg -n 'make_iterations|force_resample' src/msmu/msmu/_statistics/_permutation.py src/msmu/msmu/_statistics/_fc_threshold.py` (exit 0)
  - `rg -n 'mm\.tl\.run_de|read_h5mu' src/msmu/docs/tutorials/dea.ipynb` (exit 0)
  - `nl -ba src/msmu/docs/tutorials/verification.ipynb | sed -n '163,181p; 330,336p'` (exit 0)
  - `nl -ba src/msmu/tests/test_preprocessing_summarisation.py | sed -n '422,450p'` (exit 0)
  - `codex --version` (exit 0)
  - `nl -ba src/msmu/msmu/_core/_replay.py | sed -n '154,191p; 351,363p; 384,449p'` (exit 0)
  - `nl -ba src/msmu/msmu/_statistics/_permutation.py | sed -n '249,265p'` (exit 0)
  - `nl -ba src/msmu/docs/tutorials/dea.ipynb | sed -n '69,87p; 349,366p'` (exit 0)
  - `nl -ba src/msmu/README.md | sed -n '1,64p'` (exit 0)
  - `nl -ba src/msmu/CHANGELOG.md | sed -n '1,24p'` (exit 0)
  - `nl -ba src/msmu/msmu/_core/_provenance.py | sed -n '174,204p; 265,299p'` (exit 0)
  - `nl -ba src/msmu/docs/tutorials/dia-lfq.ipynb | sed -n '381,389p; 773,779p; 936,942p'` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

msmu connects search-output import, preprocessing, and statistical analysis through Python APIs and saved MuData checkpoints. Provenance supports verified replay through supported MuData-returning steps. Randomised differential expression lacks seed capture, and the reviewed tests cover segments of the documented analysis.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| WRK-REP-RECORD | ✗ | MuData history stores package versions and call parameters, but omits the RNG seed used for randomised differential expression. See 1. |
| WRK-REP-RERUN | ✗ | Verified replay demonstrates matching MuData content for supported preprocessing, but excludes differential-expression results and does not restore the RNG state for randomised tests. See 2. |
| WRK-STD-EXTTEST | ✗ | Pytest exercises example-data import, preprocessing and replay, but the reviewed suite contains no test spanning the documented analysis from search output to final differential-expression results. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| full run without interaction, from a configuration file | unclear | [mm.pv.replay(); mm.pv.to_script()](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L262-L294), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L70-L89). Replay accepts a results object or a decoded provenance log. Script export writes executable Python. Neither path establishes a full first run from a standalone analysis configuration file. |
| container image (Docker, Apptainer) | not found |  |
| pre-execution parameter validation | found | [mm.pv.replay()](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L225-L259), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/verification.ipynb#L44-L50). Checks recorded arguments and prerequisites before replay executes. Initial analyses are assembled from individual Python calls. |
| re-entry or restart from any step | found | [MuData.write_h5mu() and mm.read_h5mu(), followed by the next processing call](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L317-L328), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/2024_Fulcher/index.md#L5-L18). Re-entry requires saving the intermediate MuData first. |
| workflow manager integration (Nextflow, Snakemake) | not found |  |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| Provenance-based replay with content verification | [mm.pv.replay()](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L288-L331) |
| Replay script export | [mm.pv.to_script()](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L419-L446) |
| Recorded software environment export | [mm.pv.to_env()](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L265-L299) |

# Details

## 1. WRK-REP-RECORD: Version, parameters and seeds

The provenance wrapper binds arguments and applies defaults before serializing parameters. It links each event to an environment record with installed distribution versions and available msmu source information, then attaches the history to the result MuData or the input MuData that owns the history. Integer PCA and UMAP seeds are ordinary recorded parameters, and replay requires an integer seed for both.

The differential-expression entry point exposes the number of resamples and a switch to force randomised resampling. The randomised permutation path draws from NumPy's global RNG and the event contains no seed or RNG state for those draws. For differential expression the separate result is hashed and the history lives on the input MuData.

- [Environment metadata and installed versions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L396-L427)
- [Default parameter capture](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L553-L585)
- [Environment links and history storage](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L626-L666)
- [Seed checks for PCA and UMAP](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L234-L254)
- [Differential-expression arguments](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L340-L394)
- [Randomised permutation draws](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_permutation_core.py#L23-L37)

## 2. WRK-REP-RERUN: Reproducing analysis results

The verification tutorial reloads a saved MuData and documents replay under a matching software environment. The DIA-NN replay test uses bundled data and asserts matching content hashes after both replay and exported-script execution. Default verification checks inputs and outputs against recorded hashes. The documented policy hashes floating-point values to 12 significant digits, and replay creates fresh provenance. This establishes agreement at the recorded precision for supported data states.

The full analysis also includes differential expression. The replay planner requires one returned MuData per call, and `run_de()` returns a separate DeaResult. The tutorial's small permutation example enumerates its 20 splits. For designs that use randomised resampling, repeating the input and public call parameters leaves the global NumPy RNG state unspecified. The evidence therefore covers verified preprocessing and a deterministic permutation example, with a gap for reproducing the full workflow's randomised results under the fixed-seed principle in G5.5.

- [Recorded hash precision and replay scope](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L25-L35)
- [Documented replay procedure](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/verification.ipynb#L163-L170)
- [DIA-NN replay and script comparison test](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_replay.py#L161-L195)
- [Replay return-type requirement](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L154-L161)
- [Differential-expression result contract](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L375-L401)
- [Exact-enumeration tutorial example](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/dea.ipynb#L352-L361)
- [RNG dependency for randomised resampling](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_permutation_core.py#L23-L37)

## 3. WRK-STD-EXTTEST: End-to-end example-data tests

The release workflow installs the development dependencies and calls pytest on Ubuntu with Python 3.13. Pytest targets `tests/` and enables nbval options. The DIA-NN example-data test goes from import and SDRF metadata through a PSM log transformation, checkpoint, and verified rerun. A separate checkpoint test verifies resumed normalisation and lineage. The reviewer found no automated case following the documented sequence from search results through protein summarisation to differential-expression results.

G5.10 recommends that extended tests use the same framework with a way to opt in. The reviewed configuration defines a common framework and no switch for a complete example analysis. For G5.12 the documentation gives development setup and notebook prerequisites, while the strict site build renders saved notebook outputs. The reviewed instructions contain no invocation or prerequisites for a full extended workflow test.

- [Pytest configuration](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/pyproject.toml#L71-L74)
- [Release workflow test job](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/.github/workflows/release.yml#L42-L64)
- [Example-data import and replay assertions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_replay.py#L161-L195)
- [Checkpoint continuation assertions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_hashing_h5mu_metadata.py#L63-L88)
- [DIA-LFQ tutorial protein summarisation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/dia-lfq.ipynb#L773-L779)
- [Differential-expression tutorial starting from a checkpoint](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/dea.ipynb#L69-L85)
- [Notebook prerequisites and documentation checks](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/installation.md#L50-L89)

# Defects noticed

- none

# Not run

- Tool installation, execution, notebooks, exported scripts, and pytest/CI jobs were not run under the source-only review method. Observed runtime reproducibility and test outcomes remain unverified.
