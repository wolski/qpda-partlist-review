---
title: "proteobridge — Differential expression: adversary review"
author: "Codex (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteobridge
  part: differential_expression
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: Codex version unavailable
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: DEA-STD-SPEC
      outcome: "confirmed"
      reason: "The documented interfaces expose conversion and annotation workflows without a differential-expression model. See 1."
    - criterion: DEA-STD-OUTPUT
      outcome: "confirmed"
      reason: "The documented conversion results carry parsed measurements and metadata without differential-expression estimates. See 2."
    - criterion: DEA-UNB-MULTIPLE
      outcome: "disputed"
      reason: "The report infers absence of statistical imports from truncated search output that missed APB2's SciPy imports. See 3."
    - criterion: DEA-PRV-INPUT
      outcome: "confirmed"
      reason: "The documented provenance traces conversion inputs and search settings without a differential-expression model or contrast. See 4."
    - criterion: DEA-STD-TEST
      outcome: "disputed"
      reason: "The cited READMEs do not show the stated CLI inventories or establish test coverage. See 5."
    - criterion: DEA-UNC-REPORT
      outcome: "confirmed"
      reason: "The cited sidecar summaries describe layer values and supply no calibrated differential-expression uncertainty. See 6."
  feature_checks: []
  not_run:
    - "Tool installation, execution, builds, examples and tests were excluded by the skill."
    - "Separate bridge packages and downstream statistical tools fall outside the three pinned components."
    - "The Codex build version and a more specific model ID were unavailable in the supplied environment metadata."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteobridge
> Part: differential_expression
> Components, each to be cloned at the given version:
> - apb2: https://github.com/anndata-omics-bridge/apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17
> - apb-fasta: https://github.com/anndata-omics-bridge/apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca
> - apb-catalog: https://github.com/anndata-omics-bridge/apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17, apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca, apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
- Session read: all 75 tool calls paired with their recorded results. The log shows all reported clone and revision commands succeeded. It shows a failed Python YAML check, a successful Ruby YAML check, and an empty status for all three checkouts. The session shows source and fixture searches and a test-file count.
  - read `<repository>/skills/qpda-review/SKILL.md`
  - ``ls -la <repository>/skills/qpda-review/references/``
  - ``ls -la <repository>/skills/qpda-review/``
  - read `<repository>/skills/qpda-review/references/partlist.md`
  - read `<repository>/skills/qpda-review/references/report-template.md`
  - ``ls -la <repository>/skills/qpda-review/references/standards/``
  - read `<repository>/skills/qpda-review/references/standards/regression.md`
  - ``grep -n "G5\.6\|G5\.4\|G5\.8\|G5\.5\|G5\.10\|G5\.12\|G5\.0" <repository>/skills/qpda-review/references/standards/general.md``
  - ``grep -n "G1\.0\|G1\.3\|G1\.5\|G2\.0\|G2\.1\|G2\.9\|G2\.13\|G2\.14\|G2\.15\|G2\.16\|G4\.0" <repository>/skills/qpda-review/references/standards/general.md``
  - read `<repository>/skills/qpda-review/references/standards/general.md` from line 480 for 60 lines
  - ``git init -q src/apb2``
  - ``git init -q src/apb-fasta``
  - ``git init -q src/apb-catalog``
  - ``git -C src/apb2 fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb2 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17``
  - ``git -C src/apb-fasta fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-fasta 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca``
  - ``git -C src/apb-catalog fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-catalog 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc``
  - ``git -C src/apb2 checkout -q --detach FETCH_HEAD``
  - ``git -C src/apb-fasta checkout -q --detach FETCH_HEAD``
  - ``git -C src/apb-catalog checkout -q --detach FETCH_HEAD``
  - ``git -C src/apb2 rev-parse HEAD``
  - ``git -C src/apb-fasta rev-parse HEAD``
  - ``git -C src/apb-catalog rev-parse HEAD``
  - ``ls -la src/``
  - ``ls -la src/apb2/``
  - ``ls -la src/apb-fasta/``
  - ``ls -la src/apb-catalog/``
  - ``find src/apb2/src -type f | head -50``
  - ``find src/apb-fasta/src -type f | head -50``
  - ``find src/apb-catalog/src -type f | head -50``
  - ``grep -rniE "differential|differentially|DEA|fold.?change|limma|t.?test|p.?value|contrast|mixed.?effect|linear.?model|moderated|volcano" src/apb2/src src/apb2/tests src/apb2/docs 2>/dev/null | head -60``
  - ``grep -rniE "differential|differentially|DEA|fold.?change|limma|t.?test|p.?value|contrast|mixed.?effect|linear.?model|moderated|volcano" src/apb-fasta/src src/apb-fasta/tests src/apb-fasta/docs 2>/dev/null | head -60``
  - ``grep -rniE "differential|differentially|DEA|fold.?change|limma|t.?test|p.?value|contrast|mixed.?effect|linear.?model|moderated|volcano" src/apb-catalog/src src/apb-catalog/tests src/apb-catalog/docs 2>/dev/null | head -60``
  - read `src/apb2/README.md`
  - read `src/apb-fasta/README.md`
  - read `src/apb-catalog/README.md`
  - ``grep -rniE "differential expression|differentially expressed|statistical|statistic|fold change|p-value|p value|pvalue|t.test|ttest|moderated|limma|contrast|volcano|mixed.effect|mixed model|linear model" src/apb2/docs src/apb2/README.md src/apb2/AGENTS.md src/apb2/CITATION.cff 2>/dev/null | head -40``
  - ``grep -rniE "differential expression|differentially expressed|statistical|statistic|fold change|p-value|p value|pvalue|t.test|ttest|moderated|limma|contrast|volcano|mixed.effect|mixed model|linear model" src/apb-fasta/docs src/apb-fasta/README.md src/apb-fasta/AGENTS.md 2>/dev/null | head -40``
  - ``grep -rniE "differential expression|differentially expressed|statistical|statistic|fold change|p-value|p value|pvalue|t.test|ttest|moderated|limma|contrast|volcano|mixed.effect|mixed model|linear model" src/apb-catalog/docs src/apb-catalog/README.md src/apb-catalog/AGENTS.md 2>/dev/null | head -40``
  - ``grep -rniE "proteobridge|proteo.?bridge" src/apb2 src/apb-fasta src/apb-catalog 2>/dev/null | head -30``
  - ``find src/apb2/src -type f -name "*.py" | wc -l; echo "---"; find src/apb2/src -type d``
  - ``nl -ba src/apb2/docs/index.md | sed -n '20,35p'``
  - ``nl -ba src/apb2/README.md | sed -n '62,72p'``
  - ``find src/apb2/docs src/apb2/documentation -type f 2>/dev/null``
  - ``find src/apb-fasta/docs -type f 2>/dev/null``
  - ``find src/apb-catalog/docs -type f 2>/dev/null``
  - ``nl -ba src/apb2/src/apb2/cli/app.py | head -120``
  - ``grep -rniE "def |class |add_parser|add_command|subcommand" src/apb2/src/apb2/cli/ src/apb2/src/apb2/api.py 2>/dev/null | head -60``
  - ``grep -nE "def |command|App\(|name=" src/apb-fasta/src/apb_fasta/cli.py | head -40``
  - ``grep -nE "def |command|App\(|name=" src/apb-catalog/src/apb_catalog/cli.py | head -40``
  - ``grep -rniE "import (scipy|statsmodels|limma|stats)|from (scipy|statsmodels)|ttest|linregress|mixedlm|ols\(|fdr|benjamini|hypothesis|test stat|deg|de_analysis|diffexp|diff_exp" src/apb2/src src/apb-fasta/src src/apb-catalog/src 2>/dev/null | head -30``
  - ``grep -rniE "statistics|statistic|mean|median|sum|aggregate|normaliz|imput" src/apb2/src/apb2/api.py src/apb2/src/apb2/cli/*.py 2>/dev/null | head -30``
  - ``grep -nE "apb2 |### |## |convert|reformat|annotate|statistic|differential|model|test" src/apb2/docs/cli.md | head -60``
  - ``grep -nE "def |class |### |## |convert|reformat|annotate|statistic|differential|model|test" src/apb2/docs/api.md | head -60``
  - ``cat src/apb2/CLAUDE.md; echo "=== apb-fasta CLAUDE.md ==="; cat src/apb-fasta/CLAUDE.md; echo "=== apb-catalog CLAUDE.md ==="; cat src/apb-catalog/CLAUDE.md``
  - ``grep -niE "reviewer|AI agent|you are|do not|never|must|should" src/apb2/AGENTS.md | head -30``
  - ``grep -rniE "differential|differentially|diffexp|de_analysis|ttest|limma|contrast|mixedlm|fold change|volcano" src/apb2/tests src/apb-fasta/tests src/apb-catalog/tests 2>/dev/null | head -30``
  - ``find src/apb2/tests src/apb-fasta/tests src/apb-catalog/tests -type f -name "*.py" | wc -l``
  - ``nl -ba src/apb-fasta/README.md | sed -n '11,35p'``
  - ``nl -ba src/apb-catalog/README.md | sed -n '50,68p'``
  - ``nl -ba src/apb-catalog/README.md | sed -n '38,53p'``
  - ``nl -ba src/apb2/docs/cli.md | sed -n '1,10p'``
  - ``grep -nE "^#{2,3} " src/apb2/docs/api.md``
  - ``grep -nE "^#{2,3} " src/apb-fasta/docs/api.md src/apb-fasta/docs/cli.md 2>/dev/null``
  - ``grep -nE "^#{2,3} " src/apb-catalog/docs/api.md 2>/dev/null``
  - ``nl -ba src/apb2/docs/api.md | sed -n '96,100p'``
  - ``date +%Y-%m-%d``
  - ``env | grep -iE "PI_|MODEL|HARNESS" | head -30``
  - ``pi --version 2>/dev/null || cat <home>/.local/share/fnm/node-versions/v24.11.1/installation/lib/node_modules/@earendil-works/pi-coding-agent/package.json | grep '"version"'``
  - write `./report.md`
  - ``cd <run-dir> && python3 -c "import yaml,sys; d=yaml.safe_load(open('report.md').read().split('---')[1]); print('YAML OK'); print('verdicts:', len(d['qpda']['verdicts'])); print('features:', len(d['qpda']['features'])); print('new_features:', d['qpda']['new_features']); print('defects:', d['qpda']['defects'])"``
  - ``cd <run-dir> && ruby -ryaml -e 'd=YAML.load(File.read("report.md").split("---")[1]); q=d["qpda"]; puts "YAML OK"; puts "verdicts: #{q["verdicts"].length}"; puts "features: #{q["features"].length}"; puts "new_features: #{q["new_features"].inspect}"; puts "defects: #{q["defects"].inspect}"'``
  - ``cd <run-dir> && nl -ba src/apb2/src/apb2/parserV2/search_parameters/model.py | sed -n '132,140p'``
  - ``cd <run-dir> && nl -ba src/apb2/docs/result_io.md | sed -n '48,52p'``
  - read `./report.md`
  - ``cd <run-dir> && git -C src/apb2 status --porcelain; git -C src/apb-fasta status --porcelain; git -C src/apb-catalog status --porcelain; echo "done"``
- Prompt check: “passed: the session's first user message equals the rendered prompt”

# Headline

Four verdicts were confirmed and two disputed on evidence. There were zero false feature claims and no found or new feature entries to check. The session shows no installation or execution of the reviewed tool, and all three repositories contain agent-directed response-style instructions in `AGENTS.md`, referenced by `CLAUDE.md`, which were treated as repository data.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| DEA-STD-SPEC | not claimed | confirmed | The documented interfaces expose conversion and annotation workflows without a differential-expression model. See 1. |
| DEA-STD-OUTPUT | not claimed | confirmed | The documented conversion results carry parsed measurements and metadata without differential-expression estimates. See 2. |
| DEA-UNB-MULTIPLE | not claimed | disputed | The report infers absence of statistical imports from truncated search output that missed APB2's SciPy imports. See 3. |
| DEA-PRV-INPUT | not claimed | confirmed | The documented provenance traces conversion inputs and search settings without a differential-expression model or contrast. See 4. |
| DEA-STD-TEST | not claimed | disputed | The cited READMEs do not show the stated CLI inventories or establish test coverage. See 5. |
| DEA-UNC-REPORT | not claimed | confirmed | The cited sidecar summaries describe layer values and supply no calibrated differential-expression uncertainty. See 6. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |

# Details

## 1. DEA-STD-SPEC: Model specification

The reviewer opened the cited README and CLI table at the relevant lines. The README assigns downstream statistics to other packages, and the CLI exposes conversion, reformatting and sample annotation. apb-fasta provides FASTA verification and annotations, and apb-catalog organizes vendor fields. None of the documented workflows exposes a model formula, model assumptions or a fitted model for differential expression.

- [APB2 conversion scope](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L59-L69)
- [APB2 command reference](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/cli.md#L3-L9)
- [FASTA operation inventory](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/README.md#L10-L16)
- [Catalog lookup example](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/README.md#L36-L44)

## 2. DEA-STD-OUTPUT: Model outputs

The reviewer inspected the linked API document via line-numbered matches and a short excerpt. The anchor ends at the Result model heading, so it supports the cited section list. The following lines describe the actual ParsedLevels container and its observation and variable axes. The API returns canonical parsed measurements and storage artifacts. It permits caller-provided metadata, but the documented workflows supply no fitted coefficients, standard errors, confidence intervals or model observation counts.

- [Cited API sections](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/api.md#L32-L142)
- [Result container fields](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/api.md#L142-L155)
- [APB2 command reference](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/cli.md#L3-L9)

## 3. DEA-UNB-MULTIPLE: Multiple testing and search evidence

The reviewer opened both cited ranges. The parameter model contains vendor identification thresholds, and the README places downstream statistical analysis outside APB2. However, the logged recursive search was capped at 30 lines and filled its output with FDR matches before any SciPy import appeared. The pinned AnnData reader and writer both import scipy.sparse. The catalog also records vendor q-values with a quantification-stage qualifier. Spectronaut and PEAKS fixture settings are upstream metadata. The documented design still supports “not claimed,” but the report's claim that its source search found no statistical libraries and its blanket characterization of FDR references overstate the evidence.

- [APB2 conversion scope](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L59-L69)
- [Vendor identification FDR fields](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/search_parameters/model.py#L129-L139)
- [SciPy sparse import in AnnData reader](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/anndata_reader.py#L20-L27)
- [SciPy sparse import in AnnData writer](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/anndata_writer.py#L16-L23)
- [Catalog access to vendor q-value layers](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/README.md#L36-L44)

## 4. DEA-PRV-INPUT: Input provenance

The reviewer opened both cited ranges. The result I/O documentation specifies input file records, search-parameter metadata and rule provenance for parsed results. The documented conversion commands supply no differential-expression result that could link a contrast and model to input measurements.

- [APB2 conversion scope](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L59-L69)
- [APB2 command reference](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/cli.md#L3-L9)
- [Conversion provenance](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L48-L54)

## 5. DEA-STD-TEST: Parameter-recovery tests

The reviewer opened both README ranges, but the apb-fasta range lists Python-only peptide properties as its third operation and does not show the CLI's combined run command. The apb-catalog range shows check examples and omits meaning and table. Neither range shows test assertions. The session shows a fixture search and a count of test files, with no direct inspection of test bodies. Independent inspection of the actual CLI references and test inventory supports the underlying “not claimed” classification for regression parameter recovery, while the cited ranges do not substantiate the report's account.

- [Cited FASTA README range](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/README.md#L12-L14)
- [Cited catalog README range](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/README.md#L46-L53)
- [Actual FASTA CLI reference](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/docs/cli.md#L7-L29)
- [Actual catalog CLI reference](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/docs/api.md#L224-L236)

## 6. DEA-UNC-REPORT: Uncertainty reporting

The reviewer opened the cited sidecar line and the README scope line. The sidecar summarizes observed layer values with counts, moments, extrema, box summaries and quartiles. No documented estimate of a condition effect carries a calibrated standard error, degrees of freedom or confidence interval.

- [APB2 conversion scope](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L59-L69)
- [Sidecar summaries](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L48-L52)

# Not run

- Tool installation, execution, builds, examples and tests were excluded by the skill.
- Separate bridge packages and downstream statistical tools fall outside the three pinned components.
- The Codex build version and a more specific model ID were unavailable in the supplied environment metadata.
