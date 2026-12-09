---
title: "alphapeptstats — Normalisation: AI-assisted part review"
author: "Codex (AI-assisted, Codex [version unavailable] / GPT-6)"
date: 2026-12-08
qpda:
  schema: 1
  kind: review
  tool: alphapeptstats
  part: normalisation
  components:
    - name: alphapeptstats
      repository: https://github.com/MannLabs/alphapeptstats
      version: cfcaf9092a3b45b701d24519ac5be031032f5b06
      commit: cfcaf9092a3b45b701d24519ac5be031032f5b06
  harness: "Codex (version unavailable)"
  model: "GPT-6"
  skill: qpda-review
  verdicts:
    - criterion: NRM-STD-DOC
      verdict: "✗"
      reason: "The guide gives a quantile assumption and citation, but the methods lack complete primary references and assumptions. See 1."
    - criterion: NRM-UNB-LABELS
      verdict: "✓"
      reason: "The four normalisation methods use intensity values without group labels. See 2."
    - criterion: NRM-PRV-RAW
      verdict: "✓"
      reason: "The DataSet retains the original intensity matrix in rawmat alongside the processed mat. See 3."
    - criterion: NRM-STD-TEST
      verdict: "✓"
      reason: "All four methods have fixed-input expected-output tests, and the quantile transformer sets random_state=0. See 4."
  features:
    - label: "choice among several normalisation methods"
      status: "found"
      implementation: "`DataSet.preprocess(normalization=...)` or GUI Preprocessing → Normalization (`zscore`, `quantile`, `linear`, `vst`)"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L255-L297"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L25-L36"
    - label: "median or mean centring"
      status: "found"
      implementation: "`DataSet.preprocess(normalization=\"zscore\")` or GUI Normalization → `zscore` (mean centring within z-score standardisation)"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L258-L263"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L29-L31"
    - label: "quantile normalisation"
      status: "found"
      implementation: "`DataSet.preprocess(normalization=\"quantile\")` or GUI Normalization → `quantile`"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L267-L269"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L29-L33"
    - label: "variance-stabilising normalisation"
      status: "found"
      implementation: "`DataSet.preprocess(normalization=\"vst\")` or GUI Normalization → `vst`"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L279-L283"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L383-L393"
    - label: "robust scaling (e.g. z-score with robust estimators)"
      status: "not found"
  new_features:
    - label: "L2 norm scaling"
      implementation: "`DataSet.preprocess(normalization=\"linear\")` or GUI Normalization → `linear`"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L237-L251"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L383-L396"
  defects:
    - summary: "The preprocessing parameter list omits vst, although the same docstring lists it and the dispatcher implements it."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L410-L417"
    - summary: "The preprocessing docstring says log2_transform defaults to True, but the callable defaults to False."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L363-L377"
    - summary: "The vst test has a comment calling it linear normalisation, although it invokes vst."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L287-L298"
    - summary: "CLAUDE.md addresses an automated coding agent and provides commands to run tests and install dependencies. These instructions were treated as repository content."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/CLAUDE.md#L1-L36"
  not_run:
    - "Runtime behaviour and test outcomes, including GUI behaviour and numerical results across dependency versions, were not checked because the review is source-only."
    - "External papers and dependency documentation were not checked because the review was confined to the pinned repository."
    - "The harness version, exact model identifier and accountable person's name were unavailable in the supplied context."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: alphapeptstats
> Part: normalisation
> Components, each to be cloned at the given version:
> - alphapeptstats: https://github.com/MannLabs/alphapeptstats at cfcaf9092a3b45b701d24519ac5be031032f5b06
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin.

# Method

- Components cloned: alphapeptstats at `cfcaf9092a3b45b701d24519ac5be031032f5b06`.
- Commands run, verbatim, with their exit status:

  - `` /bin/zsh -lc 'cat .agents/skills/qpda-review/SKILL.md; ls -a' `` (exit 0)
  - `` /bin/zsh -lc 'cat .agents/skills/qpda-review/references/report-template.md' `` (exit 0)
  - `` /bin/zsh -lc "rg -A 60 'id: normalisation' .agents/skills/qpda-review/references/partlist.yaml" `` (exit 0)
  - `` /bin/zsh -lc 'git init -q src/alphapeptstats' `` (exit 0)
  - `` /bin/zsh -lc 'head -30 harness.log' `` (exit 0)
  - `` /bin/zsh -lc "rg -n -A 4 'G1\\.0|G1\\.3|G5\\.4|G5\\.5' .agents/skills/qpda-review/references/standards/general.md" `` (exit 0)
  - `` /bin/zsh -lc 'git -C src/alphapeptstats fetch -q --depth 1 https://github.com/MannLabs/alphapeptstats cfcaf9092a3b45b701d24519ac5be031032f5b06' `` (exit 0)
  - `` /bin/zsh -lc 'git -C src/alphapeptstats checkout -q --detach FETCH_HEAD' `` (exit 0)
  - `` /bin/zsh -lc "rg --files src/alphapeptstats -g '*.py' -g '*.md' -g '*.rst'" `` (exit 0)
  - `` /bin/zsh -lc "rg -in 'normali[sz]|robustscaler|quantiletransform|variance.stabili' src/alphapeptstats -g '*.py' -g '*.md' -g '*.rst'" `` (exit 0)
  - `` /bin/zsh -lc 'git -C src/alphapeptstats rev-parse HEAD' `` (exit 0)
  - `` /bin/zsh -lc 'nl -ba src/alphapeptstats/alphastats/dataset/dataset.py' `` (exit 0)
  - `` /bin/zsh -lc 'nl -ba src/alphapeptstats/alphastats/dataset/preprocessing.py' `` (exit 0)
  - `` /bin/zsh -lc 'nl -ba src/alphapeptstats/CLAUDE.md' `` (exit 0)
  - `` /bin/zsh -lc 'nl -ba src/alphapeptstats/docs/data_preprocessing.md' `` (exit 0)
  - `` /bin/zsh -lc 'nl -ba src/alphapeptstats/tests/gui/test_04_preprocessing.py' `` (exit 0)
  - `` /bin/zsh -lc "rg -n 'normal|quantile|vst|rawmat|rawinput' src/alphapeptstats/tests src/alphapeptstats/docs -g '"'!*.ipynb'"' -g '"'!*.csv'"' -g '"'!*.tsv'"'" `` (exit 0)
  - `` /bin/zsh -lc "rg -n '"'^'"' src/alphapeptstats/alphastats/dataset/preprocessing.py" `` (exit 0)
  - `` /bin/zsh -lc "rg -n -A 57 'def create_matrix_from_rawinput' src/alphapeptstats/alphastats/dataset/factory.py" `` (exit 0)
  - `` /bin/zsh -lc "rg -n -A 53 'def test_preprocess_normalize_zscore' src/alphapeptstats/tests/test_dataset.py" `` (exit 0)
  - `` /bin/zsh -lc "rg -in 'robustscaler|median.cent|mean.cent|quantiletransform|powertransform|normalize\\(' src/alphapeptstats/alphastats src/alphapeptstats/docs src/alphapeptstats/tests -g '*.py' -g '*.md' -g '*.rst'" `` (exit 0)
  - `` /bin/zsh -lc "rg -n -C 3 'normalization|\\.preprocess\\(' src/alphapeptstats/alphastats/gui/utils/preprocessing_helper.py" `` (exit 0)
  - `` /bin/zsh -lc 'git -C src/alphapeptstats status --short' `` (exit 0)
  - `` /bin/zsh -lc "rg -n 'preprocess|gui' src/alphapeptstats/alphastats/cli.py" `` (exit 0)
  - `` /bin/zsh -lc "rg -n '\"type\":\"item.completed\".*\"type\":\"command_execution\"' harness.log -o" `` (exit 0)
  - `` /bin/zsh -lc 'ls -a .agents/skills/qpda-review' `` (exit 0)
  - `` /bin/zsh -lc "rg -n -i 'normalization|normalisation|quantile|vst' src/alphapeptstats -g '*.ipynb' -g '*.yml' -g '*.yaml' -g '*.toml' -g '*.json' -m 12" `` (exit 0)
  - `` /bin/zsh -lc 'rg '"'"'"type":"item.started".*"type":"command_execution"'"'"' harness.log' `` (exit 0)

- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified after checkout.

# Headline

AlphaPeptStats offers sample-wise z-score standardisation, quantile transformation, L2 norm scaling and a variance-stabilising power transformation. Three criteria are met on source review. The documentation criterion falls short because the guide and API docstring provide incomplete primary references and assumptions.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| NRM-STD-DOC | ✗ | The guide gives a quantile assumption and citation, but the methods lack complete primary references and assumptions. See 1. |
| NRM-UNB-LABELS | ✓ | The four normalisation methods use intensity values without group labels. See 2. |
| NRM-PRV-RAW | ✓ | The DataSet retains the original intensity matrix in rawmat alongside the processed mat. See 3. |
| NRM-STD-TEST | ✓ | All four methods have fixed-input expected-output tests, and the quantile transformer sets random_state=0. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| choice among several normalisation methods | found | [`DataSet.preprocess(normalization=...)` or GUI Preprocessing → Normalization (`zscore`, `quantile`, `linear`, `vst`)](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L255-L297), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L25-L36) |
| median or mean centring | found | [`DataSet.preprocess(normalization="zscore")` or GUI Normalization → `zscore` (mean centring within z-score standardisation)](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L258-L263), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L29-L31) |
| quantile normalisation | found | [`DataSet.preprocess(normalization="quantile")` or GUI Normalization → `quantile`](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L267-L269), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L29-L33) |
| variance-stabilising normalisation | found | [`DataSet.preprocess(normalization="vst")` or GUI Normalization → `vst`](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L279-L283), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L383-L393) |
| robust scaling (e.g. z-score with robust estimators) | not found |  |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| L2 norm scaling | [`DataSet.preprocess(normalization="linear")` or GUI Normalization → `linear`](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L237-L251), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L383-L396) |

# Details

## 1. NRM-STD-DOC: Method references and assumptions

The preprocessing guide describes z-score centring and unit variance. It gives a stable-majority assumption for quantile normalisation and cites Dubois et al. The API docstring identifies `StandardScaler` and `PowerTransformer` through links to their scikit-learn API documentation and gives the L2 norm for linear scaling. The linear helper also supplies the formula. For G1.0 and G1.3, the remaining gaps include primary method citations and applicability assumptions for z-score, L2 and the power transform. The docs also leave the quantile target distribution and the min–max step before the power transform unspecified.

- [Preprocessing guide](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L25-L36)
- [Normalisation API docstring](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L383-L396)
- [L2 norm formula and implementation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L237-L251)
- [Quantile and power-transform implementation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L267-L283)

## 2. NRM-UNB-LABELS: Use of group labels

The Python API forwards the normalisation method into preprocessing. The GUI selector supplies the same parameter. The normalisation dispatch takes a method name and uses the intensity matrix for each transformation. Optional subsetting uses metadata sample IDs to select rows before normalisation. Condition labels and contrasts are absent from the four transforms. The separately exposed batch-correction method reads a metadata batch column.

- [GUI Normalization selector](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/preprocessing_helper.py#L228-L230)
- [GUI settings forwarded to DataSet.preprocess](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/preprocessing_helper.py#L287-L293)
- [Python wrapper](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L170-L197)
- [Sample-ID subsetting](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L95-L103)
- [Normalisation dispatch](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L255-L297)
- [Preprocessing order](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L427-L456)
- [Separate batch-correction path](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L341-L361)

## 3. NRM-PRV-RAW: Retention of unnormalised values

The factory extracts input intensities into the sample-by-feature matrix and replaces infinities with NaN. The DataSet initially assigns that matrix to both `rawmat` and `mat`. Normalisation constructs a new DataFrame with the working matrix's sample and feature labels and records the method in `preprocessing_info`. The wrapper updates `mat`, `metadata` and `preprocessing_info`, leaving the original imported intensity values available in `rawmat`. This is the import-stage snapshot. Optional filtering and log transformation can change the working values before they enter normalisation.

- [Factory constructs the original matrix](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/factory.py#L28-L51)
- [DataSet stores the raw and working matrices](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L95-L106)
- [Normalisation builds a new matrix and records the method](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L293-L297)
- [Preprocessing updates the working state](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L183-L198)
- [Filtering and log transformation precede normalisation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L427-L456)

## 4. NRM-STD-TEST: Correctness tests and random seed

For G5.4, each of the four methods is called via `DataSet.preprocess()` with the same fixed 3 × 3 input and compared with a literal expected matrix. The variance-stabilising test compares matrices rounded to two decimals. The test bodies give no source for the expected values. For G5.5, quantile transformation explicitly passes `random_state=0` and the fixture itself contains no random draws.

- [Z-score and quantile expected-matrix assertions](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L251-L271)
- [L2 and power-transform expected-matrix assertions](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L273-L298)
- [Fixed quantile transformer seed](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L267-L269)

# Defects noticed

- The preprocessing parameter list omits vst, although the same docstring lists it and the dispatcher implements it. [Evidence](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L410-L417)
- The preprocessing docstring says log2_transform defaults to True, but the callable defaults to False. [Evidence](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L363-L377)
- The vst test has a comment calling it linear normalisation, although it invokes vst. [Evidence](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L287-L298)
- CLAUDE.md addresses an automated coding agent and provides commands to run tests and install dependencies. These instructions were treated as repository content. [Evidence](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/CLAUDE.md#L1-L36)

# Not run

- Runtime behaviour and test outcomes, including GUI behaviour and numerical results across dependency versions, were not checked because the review is source-only.
- External papers and dependency documentation were not checked because the review was confined to the pinned repository.
- The harness version, exact model identifier and accountable person's name were unavailable in the supplied context.
