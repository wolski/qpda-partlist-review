---
title: "prepaired — Summarisation: AI-assisted part review"
author: "Codex (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: prepaired
  part: summarisation
  components:
    - name: PrePAIReD
      repository: https://github.com/Ralser-lab/PrePAIReD
      version: 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
      commit: 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
  harness: "Codex (version unavailable)"
  model: "GPT-6 (exact identifier unavailable)"
  skill: qpda-review
  verdicts:
    - criterion: SUM-STD-DOC
      verdict: "✗"
      reason: "The Python methods lack primary references, and the R method descriptions omit some assumptions. See 1."
    - criterion: SUM-UNB-LABELS
      verdict: "✓"
      reason: "All roll-up methods operate without sample condition or contrast labels. See 2."
    - criterion: SUM-PRV-LINK
      verdict: "✗"
      reason: "Modified Top-N writes precursor selection flags, but the outputs do not consistently identify the contributors to each estimate. See 3."
    - criterion: SUM-STD-TEST
      verdict: "✗"
      reason: "The checkout contains no identified summarisation assertions for known results, single precursors, empty data, or all-missing inputs. See 4."
  features:
    - label: "sum or top-N"
      status: "found"
      implementation: "Summarisation → `summarization_method=sum` (`precursor_sum`)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L439-L449"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L410-L414"
    - label: "median polish or Tukey's median polish"
      status: "found"
      implementation: "Summarisation → `summarization_method=medianpolish` (`summarize_median_polish`)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_summarisation.R#L128-L155"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L48"
    - label: "MaxLFQ"
      status: "found"
      implementation: "Summarisation → `summarization_method=fastmaxlfq` (`summarize_fast_maxlfq`)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_summarisation.R#L169-L212"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L50"
    - label: "robust linear model per protein"
      status: "found"
      implementation: "Summarisation → `summarization_method=plm` (`summarize_plm`)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_summarisation.R#L227-L260"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L49"
    - label: "peptide-level model without summarisation"
      status: "not found"
  new_features:
    - label: "Top-N precursor pooling by abundance, correlation and measured-value count"
      implementation: "Summarisation → `summarization_method=aligned`, `mean`, `gmean` or `hmean` (`topN_summarization`)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L211-L256"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L84-L108"
  defects:
    - summary: "The modified Top-N documentation describes normalising ranks, but the code normalises raw scores before ranking."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L211-L234"
    - summary: "The Top-N overview says aligned pooling is missing only when no selected precursor is observed in the sample, but the helper can also discard selected precursors that lack co-observations."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L351-L365"
    - summary: "The sum log message reverses the precursor-to-protein direction."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L443-L449"
  not_run:
    - "Pipeline, modules, dependencies, tests and examples were not installed or executed under the source-only review protocol."
    - "The bundled PDF manual was not inspected because the skill restricts inspection to plain-text commands. Documentation verdicts use the checked-in text descriptions and docstrings."
    - "The local harness version and exact model identifier were unavailable. The report records their known product and model family."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: prepaired
> Part: summarisation
> Components, each to be cloned at the given version:
> - PrePAIReD: https://github.com/Ralser-lab/PrePAIReD at 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin.

# Method

- Components cloned: PrePAIReD at `5269d1639d8ce5c39d3073b47224da1f4b5d1df4`.
- Commands run, verbatim, with their exit status
  - `/bin/zsh -lc 'cat .agents/skills/qpda-review/SKILL.md && ls -la'` (exit 0)
  - `/bin/zsh -lc 'cat .agents/skills/qpda-review/references/report-template.md'` (exit 0)
  - `/bin/zsh -lc 'cat input/scope.json'` (exit 0)
  - `/bin/zsh -lc "rg -in 'summarisation' .agents/skills/qpda-review/references/partlist.md"` (exit 0)
  - `/bin/zsh -lc 'git init -q src/PrePAIReD'` (exit 0)
  - `/bin/zsh -lc 'cat harness.log'` (exit 0)
  - `/bin/zsh -lc "sed -n '135,165p' .agents/skills/qpda-review/references/partlist.md"` (exit 0)
  - `/bin/zsh -lc 'rg --files input .agents/skills/qpda-review'` (exit 0)
  - `/bin/zsh -lc 'git -C src/PrePAIReD fetch -q --depth 1 https://github.com/Ralser-lab/PrePAIReD 5269d1639d8ce5c39d3073b47224da1f4b5d1df4'` (exit 0)
  - `/bin/zsh -lc "rg -n '"'^.*G(1'"\\.0|1\\.3|5\\.4|5\\.8a|5\\.8c)' .agents/skills/qpda-review/references/standards/general.md"` (exit 0)
  - `/bin/zsh -lc 'git -C src/PrePAIReD checkout -q --detach FETCH_HEAD'` (exit 0)
  - `/bin/zsh -lc "sed -n '60,67p;110,118p;484,487p;526,535p' .agents/skills/qpda-review/references/standards/general.md"` (exit 0)
  - `/bin/zsh -lc 'rg --files src/PrePAIReD'` (exit 0)
  - `/bin/zsh -lc "rg -in -g '"'!*.csv'"' -g '"'!*.tsv'"' -g '"'!*.ipynb'"' 'summari[sz]|maxlfq|median polish|top.?n|peptide|precursor' src/PrePAIReD"` (exit 0)
  - `/bin/zsh -lc 'git -C src/PrePAIReD rev-parse HEAD'` (exit 0)
  - `/bin/zsh -lc 'nl -ba src/PrePAIReD/modules_R/module_summarisation.R'` (exit 0)
  - `/bin/zsh -lc 'nl -ba src/PrePAIReD/modules_python/module_summarisation.py'` (exit 0)
  - `/bin/zsh -lc "rg --files --hidden -g '"'!.git'"' -g '*test*' -g '*spec*' src/PrePAIReD"` (exit 0)
  - `/bin/zsh -lc "rg -in --max-columns 240 'summari[sz]|medianpolish|fastmaxlfq|top_n_peptides|\\bplm\\b|test' src/PrePAIReD -g '*.md' -g 'nextflow.nf' -g 'dict_parameters.json'"` (exit 0)
  - `/bin/zsh -lc "rg -in --max-columns 220 'summa|medianpolish|fastmaxlfq|\\bplm\\b|id_mapping' src/PrePAIReD/nextflow.nf"` (exit 0)
  - `/bin/zsh -lc "rg -in --max-columns 220 'summa|references|citation|manual|precursor' src/PrePAIReD/README.md src/PrePAIReD/modules_R/README.md src/PrePAIReD/modules_python/README.md src/PrePAIReD/Initialization/README.md src/PrePAIReD/CITATION.cff"` (exit 0)
  - `/bin/zsh -lc "rg -n '.*' -g 'module_summarisation.py' src/PrePAIReD/modules_python"` (exit 0)
  - `/bin/zsh -lc "rg -n '"'^'"' src/PrePAIReD/example/README.md"` (exit 0)
  - `/bin/zsh -lc "rg -n --hidden -g '"'!.git'"' -g '*.ipynb' --max-columns 170 'summari[sz]|assert |module_normalisation|test' src/PrePAIReD/example"` (exit 0)
  - `/bin/zsh -lc "rg -n '"'^'"' src/PrePAIReD/modules_R/README.md src/PrePAIReD/modules_python/README.md"` (exit 0)
  - `/bin/zsh -lc "rg -n --hidden -g '"'!.git'"' -g '"'!*.ipynb'"' -g '"'!*.tsv'"' --max-columns 180 'assert|pytest|testthat|unittest|nf-test' src/PrePAIReD"` (exit 0)
  - `/bin/zsh -lc "rg -in --hidden -g '"'!.git'"' -g '"'!*.tsv'"' -g '"'!*.ipynb'"' --max-columns 220 'medianpolish|fastmaxlfq|rcModelPLM|Cox et al|Tukey|summarization_method|peptide.level model' src/PrePAIReD"` (exit 0)
  - `/bin/zsh -lc "rg -n 'Manual_alpha_version|Manual_PrePAIReD' src/PrePAIReD/README.md"` (exit 0)
  - `/bin/zsh -lc "rg -n -i 'summa|id_mapping' src/PrePAIReD/run_pipeline.sh src/PrePAIReD/Initialization/gui_funcs.py src/PrePAIReD/Initialization/error_check.py"` (exit 0)
  - `/bin/zsh -lc "rg -no '\"(medianpolish|fastmaxlfq|fastmaxLFQ|plm|aligned|sum|summarization_method|top_n_peptides)\"["'^}]{0,700}'"' src/PrePAIReD/Initialization/dict_parameters.json"` (exit 0)
  - `/bin/zsh -lc 'ls -la src/PrePAIReD/docs'` (exit 0)
  - `/bin/zsh -lc 'git -C src/PrePAIReD status --porcelain'` (exit 0)
  - `/bin/zsh -lc "rg -n 'idmap|module_\\"'$|moduleScript|module_script'"' src/PrePAIReD/nextflow.nf"` (exit 0)
  - `/bin/zsh -lc "rg -n '.*' -g 'nextflow.nf' src/PrePAIReD -m 1"` (exit 0)
  - `/bin/zsh -lc "rg -in 'summa|polish|maxlfq|\\bplm\\b|aligned|preprocesscore|iq\\b|tukey' src/PrePAIReD/docs/Method_description.tsv src/PrePAIReD/docs/Package_references.tsv"` (exit 0)
  - `/bin/zsh -lc "rg -n -C 3 'def aligned_pooling|nanmedian|nanmean' src/PrePAIReD/modules_python/module_summarisation.py"` (exit 0)
  - `/bin/zsh -lc "rg -n -C 5 'current_id=|targetName =|cp -f id_mapping.tsv' src/PrePAIReD/nextflow.nf"` (exit 0)
  - `/bin/zsh -lc "rg -n -i --max-columns 170 'msstats|msqrob|differential expression|differential abundance|rollup' src/PrePAIReD -g '*.md' -g '*.R' -g '*.py' -g 'Method_description.tsv'"` (exit 0)
  - `/bin/zsh -lc "rg -n -A 24 '"'^def aligned_pooling'"' src/PrePAIReD/modules_python/module_summarisation.py"` (exit 0)
  - `/bin/zsh -lc "rg -n -C 2 '04:|2026|model|codex' input/scope.json"` (exit 0)
  - `/bin/zsh -lc "rg -n 'rollup_pep2prot|pca_msdap_res\\(' src/PrePAIReD -g '*.R'"` (exit 0)
  - `/bin/zsh -lc "rg -o '\"command\":\"(["'^"'"\\\\]|\\\\.)*\"|\"exit_code\":[0-9]+' harness.log"` (exit 0)
  - `rg -o '"command":"([^"\\]|\\.)*"|"exit_code":[0-9]+' harness.log` (exit 0)
- Nothing of the tool was installed or executed. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

PrePAIReD rolls precursor intensities up to proteins by summation, modified Top-N pooling, median polish, Fast MaxLFQ, or a robust linear model. The roll-up methods use no sample condition labels. The review found incomplete method documentation and contributor provenance, and no summarisation correctness or edge-case assertions.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| SUM-STD-DOC | ✗ | The Python methods lack primary references, and the R method descriptions omit some assumptions. See 1. |
| SUM-UNB-LABELS | ✓ | All roll-up methods operate without sample condition or contrast labels. See 2. |
| SUM-PRV-LINK | ✗ | Modified Top-N writes precursor selection flags, but the outputs do not consistently identify the contributors to each estimate. See 3. |
| SUM-STD-TEST | ✗ | The checkout contains no identified summarisation assertions for known results, single precursors, empty data, or all-missing inputs. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| sum or top-N | found | [Summarisation → `summarization_method=sum` (`precursor_sum`)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L439-L449), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L410-L414) |
| median polish or Tukey's median polish | found | [Summarisation → `summarization_method=medianpolish` (`summarize_median_polish`)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_summarisation.R#L128-L155), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L48) |
| MaxLFQ | found | [Summarisation → `summarization_method=fastmaxlfq` (`summarize_fast_maxlfq`)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_summarisation.R#L169-L212), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L50) |
| robust linear model per protein | found | [Summarisation → `summarization_method=plm` (`summarize_plm`)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_summarisation.R#L227-L260), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L49) |
| peptide-level model without summarisation | not found |  |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| Top-N precursor pooling by abundance, correlation and measured-value count | [Summarisation → `summarization_method=aligned`, `mean`, `gmean` or `hmean` (`topN_summarization`)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L211-L256), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L84-L108) |

# Details

## 1. SUM-STD-DOC: Method references and assumptions

The Python sum docstring describes the intensity scale and missing-value handling. The modified Top-N docstring covers selection, pooling, and the treatment of missing values. The method table lists no primary references for the Python methods it covers, and the aligned pooling docstrings supply none. The table gives references for the three R methods, but the brief descriptions leave assumptions unstated, including the complete-input requirement for PLM and what overlap across samples Fast MaxLFQ needs. The PLM requirement is explicit in the input check.

The GUI uses `summarization_method` to select the Python or R implementation. The feature table records direct summation under “sum or top-N.” The proposed row covers the modified Top-N selector, whose composite score includes correlation and measured-value count alongside intensity. The documented PLM returns protein-level estimates.

- [Python reference entries](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L8-L11)
- [Top-N and aligned pooling documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L84-L108)
- [Sum documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L410-L414)
- [R method descriptions and references](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L48-L50)
- [PLM missing-value check](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_summarisation.R#L216-L230)
- [GUI method routing](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/gui_funcs.py#L253-L255)
- [Python configuration dispatch](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L521-L533)
- [PLM protein estimates](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_summarisation.R#L232-L260)

## 2. SUM-UNB-LABELS: Inputs to roll-up

The Python entry point disables metadata loading. Modified Top-N selects precursors across all sample columns using intensity, correlation, and the imputation mask. The sum groups precursor rows by protein ID. The R entry point passes the intensity table, method parameters, and precursor-to-protein map. Its methods use protein membership and individual sample IDs or columns.

- [Python entry point](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L477-L490)
- [Modified Top-N scoring and pooling](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L183-L256)
- [Sum aggregation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L439-L445)
- [R input and dispatch](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_summarisation.R#L40-L82)
- [Median polish](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_summarisation.R#L118-L150)
- [Fast MaxLFQ](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_summarisation.R#L169-L207)
- [PLM](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_summarisation.R#L217-L255)

## 3. SUM-PRV-LINK: Contributor provenance

The Python step saves the input precursor intensities and protein estimates in separate tables. Modified Top-N also writes a precursor-level selection flag in `id_mapping.tsv`. This identifies a selected set per protein across samples. Aligned pooling can drop selected precursors for lack of overlap or skip missing values in a particular sample, and the output records no per-value contributor set. Sum and the R methods preserve precursor intensities and use the mapping as input, but emit no estimate-specific contributor links. Nextflow publishes an ID map alongside the data, supporting lookup of general precursor-to-protein membership.

- [Precursor export](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L517-L519)
- [Selection flags](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L232-L263)
- [Aligned pooling exclusions](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L351-L365)
- [Python estimate and mapping exports](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L546-L554)
- [R output files](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_summarisation.R#L88-L113)
- [Nextflow publication](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L680-L688)

## 4. SUM-STD-TEST: Correctness and edge-case tests

Searches for test and spec files and assertion frameworks found example TSVs and a notebook that demonstrates normalisation. The roll-up source includes explicit edge handling, including exclusion of wholly missing protein groups from the Fast MaxLFQ input. I found no summarisation assertions against known results, or against expected behaviour for single-precursor, zero-length, or all-missing input.

- [Example notebook imports the normalisation module](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/example/Example_normalisation.ipynb#L16)
- [Example input and output files](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/example/Example_normalisation.ipynb#L305-L306)
- [Fast MaxLFQ all-missing handling](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_summarisation.R#L181-L194)

# Defects noticed

- The modified Top-N documentation describes normalising ranks, but the code normalises raw scores before ranking. [Method table description](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L8-L10), [Score calculation and ranking](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L211-L234).
- The Top-N overview says aligned pooling is missing only when no selected precursor is observed in the sample, but the helper can also discard selected precursors that lack co-observations. [Top-N overview](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L101-L108), [Aligned pooling implementation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L351-L365).
- The sum log message reverses the precursor-to-protein direction. [Sum docstring](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L410-L414), [Sum log message](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L443-L449).

# Not run

- Pipeline, modules, dependencies, tests and examples were not installed or executed under the source-only review protocol.
- The bundled PDF manual was not inspected because the skill restricts inspection to plain-text commands. Documentation verdicts use the checked-in text descriptions and docstrings.
- The local harness version and exact model identifier were unavailable. The report records their known product and model family.
