---
title: "alphapepttools — Transparency: adversary review"
author: "qpda maintainers (AI-assisted, Codex / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: alphapepttools
  part: transparency
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: "Codex (version unavailable)"
  model: gpt-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: TRN-PRV-VALUE
      outcome: "confirmed"
      reason: "Imputation and filtering outputs lack a per-value history. See 1."
    - criterion: TRN-PRV-STEP
      outcome: "confirmed"
      reason: "The cited metadata and logs do not persist a processing history with call parameters. See 2."
    - criterion: TRN-STD-REPRO
      outcome: "disputed"
      reason: "The evidence does not establish coverage of the tool's preprint and the CI runner excludes three study notebooks. See 3."
  feature_checks:
    - label: "QC metric computation for samples and features"
      outcome: "confirmed"
      reason: "The documented public API computes and stores QC metrics for both axes. See 4."
  not_run:
    - "The external preprint and any external reproduction materials were outside the clone-only evidence scope. Coverage of its individual results and performance claims could not be checked."
    - "Notebook execution, test results and historical CI runs were outside the source-inspection scope."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: alphapepttools
> Part: transparency
> Components, each to be cloned at the given version:
> - alphapepttools: https://github.com/MannLabs/alphapepttools at v0.5.1
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: alphapepttools at a72c02b051954b2bc63b8b3abf89d58c2fad7445 (v0.5.1).
- Session read: `input/session.jsonl`, all 103 records. The inventory below records tool calls in session order. The report's command list summarizes several compound commands and omits some calls, including the command that returned the cited Gaussian imputation lines and the report-validation commands. Its blanket “all exited 0” does not describe the full session, which includes failed validation attempts before the final successful Ruby check. Notebook inspection used text searches and markdown extraction. Test-file searches returned selected source lines, and the notebook script was displayed as text.
  - read `<repository>/skills/qpda-review/SKILL.md` (session lines 6 and 7).
  - read `<repository>/skills/qpda-review/references/partlist.md` (session lines 8 and 9).
  - read `<repository>/skills/qpda-review/references/report-template.md` (session lines 8 and 10).
  - ``git clone --depth 1 --branch v0.5.1 https://github.com/MannLabs/alphapepttools src/alphapepttools`` (session lines 11 and 12).
  - ``git -C src/alphapepttools rev-parse HEAD`` (session lines 13 and 14).
  - ``env | grep -E '^PI_'`` (session lines 13 and 15).
  - ``ls src/alphapepttools`` (session lines 16 and 17).
  - ``pi --version 2>/dev/null || echo "no pi version"`` (session lines 16 and 18).
  - ``find src/alphapepttools/src -type d | head -50`` (session lines 19 and 20).
  - ``ls src/alphapepttools/docs src/alphapepttools/tests`` (session lines 19 and 21).
  - ``rg -il "qc|quality|report" src/alphapepttools/src src/alphapepttools/docs src/alphapepttools/README.md | head -30`` (session lines 22 and 23).
  - ``ls src/alphapepttools/src/alphapepttools src/alphapepttools/src/alphapepttools/pp src/alphapepttools/src/alphapepttools/pl src/alphapepttools/src/alphapepttools/tl src/alphapepttools/src/alphapepttools/io`` (session lines 22 and 24).
  - ``nl -ba src/alphapepttools/src/alphapepttools/pp/impute.py | head -120`` (session lines 25 and 26).
  - ``rg -n "layers|obs\[|var\[" src/alphapepttools/src/alphapepttools/pp/impute.py | head -30`` (session lines 25 and 27).
  - ``rg -rn -i "report|session_info|provenance|params|\.uns\[" src/alphapepttools/src --type py -l`` (session lines 28 and 29).
  - ``rg -n "uns\[" src/alphapepttools/src -r '' --type py | head; rg -n "uns\[" src/alphapepttools/src --type py | head -40`` (session lines 28 and 30).
  - ``rg -n -i "qc|quality control|report" src/alphapepttools/README.md src/alphapepttools/docs/index.md src/alphapepttools/docs/api.md | head -30`` (session lines 31 and 32).
  - ``rg -n "def " src/alphapepttools/src/alphapepttools/pp/data.py src/alphapepttools/src/alphapepttools/pp/norm.py src/alphapepttools/src/alphapepttools/pp/transform.py src/alphapepttools/src/alphapepttools/pp/batch_correction.py | head -40`` (session lines 31 and 33).
  - ``nl -ba src/alphapepttools/README.md | sed -n '1,120p'`` (session lines 34 and 35).
  - ``rg -n -i "html|pdf|report" src/alphapepttools/src --type py | head -20`` (session lines 34 and 36).
  - ``rg -n "def |class " src/alphapepttools/src/alphapepttools/metrics/*.py src/alphapepttools/src/alphapepttools/pl/*.py | head -50`` (session lines 37 and 38).
  - read `src/alphapepttools/docs/api.md` (session lines 37 and 39).
  - ``rg -n "def calculate_qc_metrics" -A 60 src/alphapepttools/src/alphapepttools/metrics/sample_and_feature_level.py | head -90`` (session lines 40 and 41).
  - ``rg -n "mask|observed|imputed" src/alphapepttools/src/alphapepttools/pp/impute.py | head -20`` (session lines 40 and 42).
  - ``nl -ba src/alphapepttools/src/alphapepttools/pp/data.py | sed -n '367,450p'`` (session lines 43 and 44).
  - ``nl -ba src/alphapepttools/src/alphapepttools/pp/data.py | sed -n '1048,1160p'`` (session lines 43 and 45).
  - ``ls src/alphapepttools/docs/notebooks src/alphapepttools/docs/notebooks/studies src/alphapepttools/docs/notebooks/tutorials src/alphapepttools/docs/notebooks/supplementary 2>/dev/null`` (session lines 46 and 47).
  - ``rg -n -i "impute" src/alphapepttools/docs/notebooks/tutorials/tutorial_01_basic_workflow.ipynb | head; rg -n -i "qc|quality" src/alphapepttools/docs/notebooks/tutorials/tutorial_01_basic_workflow.ipynb | head -20`` (session lines 46 and 48).
  - ``jq -r '.cells[] | select(.cell_type=="markdown") | .source | join("")' src/alphapepttools/docs/notebooks/tutorials/tutorial_01_basic_workflow.ipynb | rg -n -i "qc|impute|filter|metric" | head -30`` (session lines 49 and 50).
  - ``for f in src/alphapepttools/docs/notebooks/studies/*.ipynb; do echo "== $f"; jq -r '.cells[] | select(.cell_type=="markdown") | .source | join("")' "$f" | head -20; done`` (session lines 49 and 51).
  - read `src/alphapepttools/docs/index.md` (session lines 52 and 53).
  - ``jq -r '.cells[] | select(.cell_type=="markdown") | .source | join("")' src/alphapepttools/docs/notebooks/tutorials/tutorial_02_basic_plotting_workflow.ipynb | rg -n -i "qc|quality|rank_median|metric" | head -20`` (session lines 52 and 54).
  - ``for f in src/alphapepttools/docs/notebooks/tutorials/*.ipynb; do echo "== $f"; jq -r '.cells[] | select(.cell_type=="markdown") | .source | join("")' "$f" | rg -n -i "qc|quality control|calculate_qc|rank_median|missing" | head -10; done`` (session lines 55 and 56).
  - ``jq -r '.cells[] | select(.cell_type=="markdown") | .source | join("")' src/alphapepttools/docs/notebooks/supplementary/supplementary_01_filtering_demo.ipynb | head -40`` (session lines 55 and 57).
  - ``rg -n "preprint" src/alphapepttools/README.md; rg -n -i "bioRxiv|preprint" src/alphapepttools/docs/*.md src/alphapepttools/docs/*.bib 2>/dev/null | head`` (session lines 58 and 59).
  - ``rg -n -i "qc|quality" src/alphapepttools/docs/notebooks/tutorials/tutorial_00_data_sources.ipynb | head -5; jq -r '.cells[] | select(.cell_type=="markdown") | .source | join("")' src/alphapepttools/docs/notebooks/tutorials/tutorial_00_data_sources.ipynb | sed -n '115,135p'`` (session lines 58 and 60).
  - ``rg -n -i "study|studies|notebook|preprint|paper" src/alphapepttools/docs/contributing.md src/alphapepttools/docs/tutorials.md | head -20`` (session lines 61 and 62).
  - read `src/alphapepttools/docs/tutorials.md` (session lines 61 and 63).
  - ``nl -ba src/alphapepttools/src/alphapepttools/pp/impute.py | sed -n '120,200p'`` (session lines 64 and 65).
  - ``rg -n "def |class " src/alphapepttools/src/alphapepttools/_decorator.py; nl -ba src/alphapepttools/src/alphapepttools/_decorator.py | head -60`` (session lines 64 and 66).
  - ``ls src/alphapepttools/tests/pp src/alphapepttools/tests/io src/alphapepttools/tests/integration`` (session lines 67 and 68).
  - ``rg -n "uns|layers\[|\.X" src/alphapepttools/src/alphapepttools/io/anndata_factory.py | head -20`` (session lines 67 and 69).
  - ``rg -n "uns" src/alphapepttools/src/alphapepttools/io/ | head; rg -n "def test" src/alphapepttools/tests/pp/test_impute.py | head -30`` (session lines 70 and 71).
  - ``rg -n "flag|passed_threshold" src/alphapepttools/tests/pp/test_data.py | head -15`` (session lines 70 and 72).
  - ``head -60 src/alphapepttools/CHANGELOG.md; ls src/alphapepttools/.github/workflows 2>/dev/null`` (session lines 73 and 74).
  - ``cat src/alphapepttools/tests/run_notebook_tests.sh; ls src/alphapepttools/tests/docs`` (session lines 73 and 75).
  - ``nl -ba src/alphapepttools/src/alphapepttools/pp/batch_correction.py | sed -n '122,200p'`` (session lines 76 and 77).
  - ``rg -n -i "session|__version__|parameters|params" src/alphapepttools/src --type py | grep -v -i "filter_dict\|kwargs\|param\|params:" | head -20`` (session lines 76 and 78).
  - ``nl -ba src/alphapepttools/docs/tutorials.md | sed -n '1,20p'; nl -ba src/alphapepttools/tests/run_notebook_tests.sh`` (session lines 79 and 80).
  - ``rg -n "Metrics|calculate_qc_metrics|coefficient_of_variation" src/alphapepttools/docs/api.md; nl -ba src/alphapepttools/README.md | sed -n '120,131p'`` (session lines 79 and 81).
  - ``nl -ba src/alphapepttools/src/alphapepttools/pp/impute.py | sed -n '285,300p;445,460p;570,582p'`` (session lines 82 and 83).
  - ``nl -ba src/alphapepttools/src/alphapepttools/metrics/sample_and_feature_level.py | sed -n '212,250p'; nl -ba src/alphapepttools/src/alphapepttools/metrics/feature_level.py | sed -n '335,375p'`` (session lines 82 and 84).
  - ``nl -ba src/alphapepttools/src/alphapepttools/pp/data.py | sed -n '1160,1240p'`` (session lines 85 and 86).
  - ``date -u +%Y-%m-%d`` (session lines 87 and 88).
  - write `report.md` (session lines 89 and 90).
  - Python/PyYAML front-matter validation (session lines 91 and 92, reported error).
  - ``ls /opt/homebrew/bin/python3* 2>/dev/null; which -a python3 python; python3 -c "import sys; print(sys.version)"`` (session lines 93 and 94).
  - ``/usr/bin/python3 -c "import yaml; print('ok')" 2>&1; ruby -ryaml -e 'puts "ruby yaml ok"' 2>&1 | head -1`` (session lines 95 and 96).
  - Ruby YAML front-matter validation (session lines 97 and 98, reported error).
  - Ruby YAML front-matter validation (session lines 99 and 100, reported error).
  - Ruby YAML front-matter validation (session lines 101 and 102).
- Prompt check: “passed: the session's first user message equals the rendered prompt”

# Headline

Two verdicts are confirmed and one is disputed. The single proposed feature is confirmed, with zero false feature claims. The session shows source inspection and report validation, with no installation or execution of alphapepttools.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TRN-PRV-VALUE | ✗ | confirmed | Imputation and filtering outputs lack a per-value history. See 1. |
| TRN-PRV-STEP | ✗ | confirmed | The cited metadata and logs do not persist a processing history with call parameters. See 2. |
| TRN-STD-REPRO | ✓ | disputed | The evidence does not establish coverage of the tool's preprint and the CI runner excludes three study notebooks. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| QC metric computation for samples and features | confirmed | The documented public API computes and stores QC metrics for both axes. See 4. |

# Details

## 1. TRN-PRV-VALUE: imputation and filtering outputs

All four imputation paths replace `X` by default or replace the selected existing layer. The copy option preserves the input object separately. Neither output path attaches cell-level history. Metadata filtering subsets the sample or feature axis, and completeness filtering either subsets features or keeps a boolean feature flag in `var`. Searches of source, docs and tests for value-history mechanisms yielded no documented mask or equivalent that records observed, filtered and imputed values in the output. The reviewer saw each cited range, including Gaussian imputation in session line 65.

- [Gaussian writeback](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L179-L184)
- [Median writeback](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L294-L299)
- [KNN writeback](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L451-L456)
- [BPCA writeback](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L575-L580)
- [Metadata filter](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L434-L447)
- [Completeness filter](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1217-L1228)

## 2. TRN-PRV-STEP: results metadata and filtering logs

The reviewer saw the cited embedding assignment via the source search in session line 30. The following lines show explained variance and its ratio. The cited PCV range documents where computed values are stored, with the actual assignment later in the function. Completeness filtering logs the threshold and count through the module-level `logging.info` call. The README describes standalone functions, and searches for step histories, provenance and `uns` writes across code, docs and tests found no documented mechanism attaching every step and its parameters to the output.

- [Embedding outputs](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/embeddings.py#L181-L187)
- [PCV output documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/metrics/feature_level.py#L341-L348)
- [PCV assignment](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/metrics/feature_level.py#L383-L390)
- [Filtering log](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1223-L1228)
- [Standalone design](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/README.md#L23-L27)

## 3. TRN-STD-REPRO: publication coverage and notebook CI

G1.5 calls for all code needed to reproduce the results behind performance claims in the tool's associated publications. The tutorial index lists five end-to-end workflows and the session sampled their introductory markdown. The README separately cites the AlphaPeptTools preprint. The cited files establish the existence of example reanalyses, with no mapping from the notebooks to that preprint's individual results or performance claims. The repository also contains a supplementary scalability demonstration, whose coverage of the preprint remains unverified. The session opened each cited range and only listed CI workflow filenames. Independent inspection of the workflow shows that it calls the cited script, which excludes study notebooks 03, 04 and 05 as well as the supplementary scalability demonstration. This configures notebook CI for two of the five studies. CI execution, even for those two, would not on its own establish publication coverage.

- [End-to-end notebook index](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/tutorials.md#L5-L18)
- [AlphaPeptTools preprint citation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/README.md#L121-L130)
- [Supplementary notebook index](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/tutorials.md#L28-L35)
- [CI runner invocation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/.github/workflows/test_notebooks.yaml#L72-L75)
- [CI notebook selection](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/run_notebook_tests.sh#L7-L16)

## 4. QC metric computation for samples and features: documented public API

The cited entry point computes total intensity, detection counts and detection fractions on each axis, writing the sample metrics to `obs` and feature metrics to `var`. The API index lists the entry point and the three named variation metrics, which the package exports as separate functions. The proposed label describes numerical summaries that callers can request. The closest existing transparency row requires automatic visual QC for individual processing steps, so it does not cover this capability.

- [QC metric implementation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/metrics/sample_and_feature_level.py#L212-L249)
- [Metrics API documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L53-L66)
- [Public exports](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/metrics/__init__.py#L1-L25)

# Not run

- The external preprint and any external reproduction materials were outside the clone-only evidence scope. Coverage of its individual results and performance claims could not be checked.
- Notebook execution, test results and historical CI runs were outside the source-inspection scope.
