---
title: "msmu — Transparency: AI-assisted part review"
author: "Codex (AI-assisted, Codex version unknown / GPT-6)"
date: 2026-01-29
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
  harness: Codex version unknown
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: TRN-PRV-VALUE
      verdict: "✗"
      reason: "Filter masks describe whole axes before subsetting, and the output carries no observed, filtered, or imputed history for each value. See 1."
    - criterion: TRN-PRV-STEP
      verdict: "✓"
      reason: "Supported processing calls and their arguments, including defaults, are stored with the MuData workflow. See 2."
    - criterion: TRN-STD-REPRO
      verdict: "✗"
      reason: "The release supplies Figure 2 analysis and plotting code, with no complete mapping from the cited preprint’s performance claims to reproduction code. See 3."
  features:
    - label: "per-value filtering and imputation provenance"
      status: "unclear"
      implementation: "msmu.pp.add_filter(), msmu.pp.apply_filter()"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L113-L129"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L3-L17"
      note: "Named masks record feature or sample decisions before subsetting. The filtered output drops excluded axes, and the tutorial’s imputed layer is created externally."
    - label: "automated per-step visual QC"
      status: "unclear"
      implementation: "msmu.pl.plot_intensity(), msmu.pl.plot_missingness()"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_plotting/_plots_distribution.py#L129-L190"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/visualization.md#L62-L76"
      note: "QC plots can be requested for a data snapshot. The documented examples call them explicitly, and the processing log does not generate plots."
    - label: "analysis report (HTML or PDF)"
      status: "not found"
  new_features:
    - label: "processing-call provenance log"
      implementation: "msmu.pv.get_log()"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L646-L666"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L3-L18"
    - label: "workflow replay and script export"
      implementation: "msmu.pv.to_script(), msmu.pv.replay()"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L462-L524"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L70-L84"
    - label: "recorded environment export"
      implementation: "msmu.pv.to_env()"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L212-L272"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L86-L89"
  defects:
    - summary: "Continuity documentation describes a comparison before each recorded call, but the code skips it when the preceding event has multiple MuData outputs."
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L586-L604"
  not_run:
    - "Runtime behavior, tests, example notebooks, replay, and generated artifacts were not checked because the skill requires a source-only review."
    - "The external preprint and its supplementary material were not inspected under the skill’s repository-only scope, so complete coverage of its performance claims could not be independently checked."
    - "Harness version and exact model variant were unavailable."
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

qpda-review, from local plugin.

# Method

- Components cloned: msmu at `fafd424cfe6f96e45f34524878d6983b5c4d4d82`.
- Commands run, verbatim, with their exit status:
  - `cat .agents/skills/qpda-review/SKILL.md && ls -a` (exit 0)
  - `git clone --depth 1 --branch v0.4.5 https://github.com/bertis-informatics/msmu src/msmu` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -n -i transparency .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `sed -n '190,225p' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `git -C src/msmu rev-parse HEAD` (exit 0)
  - `git -C src/msmu ls-files` (exit 0)
  - `cat harness.log` (exit 0)
  - `rg -n -F 'G1.5' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `nl -ba src/msmu/README.md` (exit 0)
  - `nl -ba src/msmu/docs/how-it-works/provenance.md` (exit 0)
  - `nl -ba src/msmu/docs/tutorials/2024_Fulcher/index.md` (exit 0)
  - `rg -n -i -g '*.py' -g '*.md' 'to_html|write_html|write_image|analysis report|quality control|imputation|publication' src/msmu/msmu src/msmu/docs src/msmu/tests src/msmu/README.md` (exit 0)
  - `sed -n '145,152p' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `nl -ba src/msmu/msmu/_preprocessing/_filter.py` (exit 0)
  - `nl -ba src/msmu/msmu/_preprocessing/_missingness.py` (exit 0)
  - `nl -ba src/msmu/docs/how-it-works/visualization.md` (exit 0)
  - `rg -n 'def |apply_defaults|\["_log"\]|params' src/msmu/msmu/_core/_provenance.py src/msmu/msmu/_provenance.py src/msmu/tests/test_provenance.py` (exit 0)
  - `nl -ba src/msmu/msmu/msmu.py` (exit 0)
  - `rg -n -i -o '.{0,100}(figure [1-9]|698308|preprint|write_html|\.pdf|imputed|plot_intensity).{0,100}' src/msmu/docs/tutorials/2024_Fulcher/B_figures.ipynb src/msmu/docs/tutorials/2024_Fulcher/02_impute_protein_data.ipynb src/msmu/docs/tutorials/verification.ipynb src/msmu/docs/tutorials/dda-lfq.ipynb` (exit 0)
  - `rg -n 'def (replay|to_script|to_env)|def plot_(intensity|missingness)|@log_provenance' src/msmu/msmu/_core/_replay.py src/msmu/msmu/_plotting src/msmu/msmu/_read_write/_export.py` (exit 0)
  - `git -C src/msmu diff --name-only` (exit 0)
  - `nl -ba src/msmu/msmu/__init__.py` (exit 0)
  - `nl -ba src/msmu/docs/how-it-works/filter.md` (exit 0)
  - `rg -n '^.{0,220}$' src/msmu/msmu/_core/_provenance.py` (exit 0)
  - `rg -n -i -o '.{0,60}(write_image|698308|preprint|publication|benchmark).{0,100}' src/msmu/docs/tutorials src/msmu/CHANGELOG.md` (exit 0)
  - `rg -n '^[ ]*(def |assert |.*write_h5mu)' src/msmu/tests/test_provenance.py src/msmu/tests/test_plotting_plots.py src/msmu/tests/test_preprocessing_filter.py` (exit 0)
  - `nl -ba src/msmu/msmu/_plotting/_plots_distribution.py` (exit 0)
  - `nl -ba src/msmu/msmu/_provenance.py` (exit 0)
  - `rg -n '^.*$' -g '_provenance.py' src/msmu/msmu/_core` (exit 0)
  - `rg -n -o '.{0,70}(write_image|MSV000089280_debian|698308|preprint|benchmark).{0,90}' src/msmu/docs/tutorials/2024_Fulcher/B_figures.ipynb src/msmu/docs/tutorials/2024_Fulcher/A_export_and_validate.ipynb` (exit 0)
  - `rg -n -A 24 '^def test_h5mu_roundtrip_and_read_continuation' src/msmu/tests/test_provenance.py` (exit 0)
  - `rg -n -A 16 '^def to_script' src/msmu/msmu/_core/_replay.py` (exit 0)
  - `rg -n -i 'imput|\.pdf|reportlab|jinja|nbconvert|weasyprint' src/msmu/msmu src/msmu/pyproject.toml` (exit 1)
  - `nl -ba src/msmu/msmu/_core/_replay.py` (exit 0)
  - `nl -ba src/msmu/msmu/_core/_provenance.py` (exit 0)
  - `nl -ba src/msmu/tests/test_provenance.py` (exit 0)
  - `grep -n -E 'fig2b.write_image|fig2e.write_image|MSV000089280_debian' src/msmu/docs/tutorials/2024_Fulcher/B_figures.ipynb` (exit 0)
  - `grep -n -E 'MSV000089280_debian' src/msmu/docs/tutorials/2024_Fulcher/A_export_and_validate.ipynb` (exit 0)
  - `grep -n -E 'layers.*imputed|df_imputed.index.difference' src/msmu/docs/tutorials/2024_Fulcher/02_impute_protein_data.ipynb` (exit 0)
  - `git --no-optional-locks -C src/msmu status --short` (exit 0)
  - `cat report.md` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

msmu stores supported processing calls and their parameters in the MuData object and provides tools to inspect, replay, and export that history. It lacks a history for individual values, and the source review found Figure 2 reproduction code without establishing complete coverage of the cited preprint’s performance claims.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TRN-PRV-VALUE | ✗ | Filter masks describe whole axes before subsetting, and the output carries no observed, filtered, or imputed history for each value. See 1. |
| TRN-PRV-STEP | ✓ | Supported processing calls and their arguments, including defaults, are stored with the MuData workflow. See 2. |
| TRN-STD-REPRO | ✗ | The release supplies Figure 2 analysis and plotting code, with no complete mapping from the cited preprint’s performance claims to reproduction code. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| per-value filtering and imputation provenance | unclear | [msmu.pp.add_filter(), msmu.pp.apply_filter()](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L113-L129), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L3-L17). Named masks record feature or sample decisions before subsetting. The filtered output drops excluded axes, and the tutorial’s imputed layer is created externally. |
| automated per-step visual QC | unclear | [msmu.pl.plot_intensity(), msmu.pl.plot_missingness()](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_plotting/_plots_distribution.py#L129-L190), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/visualization.md#L62-L76). QC plots can be requested for a data snapshot. The documented examples call them explicitly, and the processing log does not generate plots. |
| analysis report (HTML or PDF) | not found |  |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| processing-call provenance log | [msmu.pv.get_log()](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L646-L666) |
| workflow replay and script export | [msmu.pv.to_script(), msmu.pv.replay()](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L462-L524) |
| recorded environment export | [msmu.pv.to_env()](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L212-L272) |

# Details

## 1. TRN-PRV-VALUE: History of individual values

`add_filter()` stores named Boolean columns for features or samples. `apply_filter()` uses those masks to subset the modality and returns the subset, so the filtered output lacks an inventory of removed coordinates. The processing event identifies inputs and outputs at the object level. The Fulcher tutorial separately uses PIMMS and manually stores an imputed matrix layer, outside msmu’s per-call recording.

- [Documented filter masks and subsetting](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L3-L17)
- [Mask storage](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L113-L129)
- [Filtered output](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L297-L316)
- [Output references in the provenance event](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L646-L666)
- [Imputation tutorial design](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/2024_Fulcher/index.md#L9-L20)
- [Notebook assignment of the imputed layer](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/2024_Fulcher/02_impute_protein_data.ipynb#L1552-L1552)

## 2. TRN-PRV-STEP: Processing calls and parameters

For supported public processing calls, the logger binds arguments and fills in defaults. It records the function, arguments or references, lineage, timing, and environment, then attaches the event to the returned MuData or to the input MuData for operations with a separate result. The round-trip test asserts that writing and reopening an H5MU file preserves the history and that a subsequent event links to it. The documented recording scope is supported calls, with nested calls represented by the outer call.

- [Documented call records and persistence](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L3-L18)
- [Call scope and parameter capture](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L526-L584)
- [Environment and output log storage](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L626-L666)
- [H5MU round-trip and history continuation assertions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_provenance.py#L153-L175)

## 3. TRN-STD-REPRO: Code for publication results

G1.5 asks for the code needed to reproduce results that support publication performance claims. The repository cites the msmu preprint and supplies a Fulcher case-study workflow with an environment specification, a checkpoint verification procedure, and code to generate Figure 2 panels. Appendix A describes preparing the Debian checkpoint consumed by the comparison in Appendix B. The reviewed repository documentation identifies these artifacts but does not map the preprint’s full set of performance claims to runnable reproduction code. The available evidence establishes coverage for the documented case study only.

- [Citation of the msmu preprint](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/README.md#L51-L55)
- [Case-study notebooks, outputs, and environment](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/2024_Fulcher/index.md#L7-L24)
- [Debian checkpoint generation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/2024_Fulcher/A_export_and_validate.ipynb#L96-L100)
- [Figure 2 differential-expression SVG export](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/2024_Fulcher/B_figures.ipynb#L11775-L11775)
- [Debian checkpoint read for the figure comparison](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/2024_Fulcher/B_figures.ipynb#L11804-L11804)

# Defects noticed

- The provenance guide describes a continuity comparison before each recorded call. The implementation skips this comparison for an ambiguous prior event, and the test explicitly expects no warning when the previous event lists multiple outputs. [Guide](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L20-L23), [implementation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L586-L604), [test](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_provenance.py#L381-L391).

# Not run

- Runtime behavior, tests, example notebooks, replay, and generated artifacts were not checked because the skill requires a source-only review.
- The external preprint and its supplementary material were not inspected under the skill’s repository-only scope, so complete coverage of its performance claims could not be independently checked.
- Harness version and exact model variant were unavailable.
