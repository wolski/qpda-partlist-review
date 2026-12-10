---
title: "prepaired — Summarisation: AI-assisted part review"
author: "unattended AI review (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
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
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: SUM-STD-DOC
      verdict: "✗"
      reason: "R methods each have a primary reference, but the Python TopN and Sum methods document no primary reference. See 1."
    - criterion: SUM-UNB-LABELS
      verdict: "✓"
      reason: "Summarisation functions take no group labels; the Python module loads no metadata. See 2."
    - criterion: SUM-PRV-LINK
      verdict: "✓"
      reason: "The precursor-to-protein link is kept in id_mapping.tsv, and TopN records which precursors were used. See 3."
    - criterion: SUM-STD-TEST
      verdict: "✗"
      reason: "No test files or CI run the summarisation methods against known results or edge cases. See 4."
  features:
    - label: sum or top-N
      status: "found"
      implementation: "topN_summarization() (pooling mean/hmean/gmean/aligned) and precursor_sum() (sum) in modules_python/module_summarisation.py, selected by the summarization_method parameter"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L84-L277"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L8-L11"
    - label: median polish or Tukey's median polish
      status: "found"
      implementation: "summarize_median_polish() in modules_R/module_summarisation.R (iq::create_protein_table method='median_polish')"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_summarisation.R#L118-L156"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L48"
    - label: MaxLFQ
      status: "found"
      implementation: "summarize_fast_maxlfq() in modules_R/module_summarisation.R (iq::fast_MaxLFQ)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_summarisation.R#L159-L213"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L50"
    - label: robust linear model per protein
      status: "found"
      implementation: "summarize_plm() in modules_R/module_summarisation.R (preprocessCore::rcModelPLM)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_summarisation.R#L217-L260"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L49"
    - label: peptide-level model without summarisation
      status: "not found"
  new_features: []
  defects:
    - summary: "The Python summarization_method parameter documents allowed values aligned;mean;hmean;gmean;sum but its primary default is fastmaxlfq, which is not among them."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L114"
    - summary: "docs/Method_description.tsv lists the Python summarisation methods mean/gmean/hmean/sum but omits the aligned method that the module, the parameter table and the manual all accept."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L8-L11"
  not_run:
    - "No code was executed; the tool and its dependencies (including the R packages iq and preprocessCore) were not installed or run."
    - "The implementation behaviour of the external iq::create_protein_table, iq::fast_MaxLFQ and preprocessCore::rcModelPLM functions was not inspected beyond their calls in module_summarisation.R."
    - "The Manual_PrePAIReD.pdf was read via pdftotext (read-only extraction); the PDF's layout is not line-addressable, so it is not cited as a pinned link."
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

- Components cloned: PrePAIReD at 5269d1639d8ce5c39d3073b47224da1f4b5d1df4.
- Commands run, verbatim, with their exit status:
  - `git init -q src/PrePAIReD` (0)
  - `git -C src/PrePAIReD fetch -q --depth 1 https://github.com/Ralser-lab/PrePAIReD 5269d1639d8ce5c39d3073b47224da1f4b5d1df4` (0)
  - `git -C src/PrePAIReD checkout -q --detach FETCH_HEAD` (0)
  - `git -C src/PrePAIReD rev-parse HEAD` (0, prints 5269d1639d8ce5c39d3073b47224da1f4b5d1df4)
  - Read-only inspection: `find`, `grep`, `nl -ba`, `sed -n`, `pdftotext -layout` on `docs/Manual_PrePAIReD.pdf`.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

PrePAIReD is a Nextflow preprocessing pipeline that rolls precursor/peptide intensities up to proteins in a `SUMMARISATION` step, implemented twice: a Python module (`topN_summarization`, `precursor_sum`) and an R module (`medianpolish`, `fastmaxlfq`, `plm`). The part is claimed and well populated (four of five feature rows found; peptide-level modelling is not claimed), but documentation of the Python methods lacks primary references and there is no automated test suite for any method.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| SUM-STD-DOC | ✗ | R methods each carry a primary reference, but the Python TopN and Sum methods document none. See 1. |
| SUM-UNB-LABELS | ✓ | Summarisation takes no group labels; the Python module loads no metadata. See 2. |
| SUM-PRV-LINK | ✓ | The precursor-to-protein link is preserved in id_mapping.tsv, and TopN records which precursors were used. See 3. |
| SUM-STD-TEST | ✗ | No test files or CI exercise the methods against known results or edge cases. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| sum or top-N | found | [topN_summarization](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L84-L277), [precursor_sum](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L410-L449), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L8-L11) |
| median polish or Tukey's median polish | found | [summarize_median_polish](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_summarisation.R#L118-L156), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L48) |
| MaxLFQ | found | [summarize_fast_maxlfq](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_summarisation.R#L159-L213), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L50) |
| robust linear model per protein | found | [summarize_plm](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_summarisation.R#L217-L260), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L49) |
| peptide-level model without summarisation | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| (none) | |

# Details

## 1. SUM-STD-DOC: documentation and primary references for each method

The part is offered in two engines. The R methods each carry a primary reference in the documentation table: `medianpolish` cites `ISBN 0-201-07616-0` (Tukey's median polish), `plm` cites `https://doi.org/10.1093/biostatistics/4.2.249`, and `fastmaxlfq` cites `https://doi.org/10.1093/bioinformatics/btz961`. These are implemented as `iq::create_protein_table(method = "median_polish")`, `preprocessCore::rcModelPLM` and `iq::fast_MaxLFQ` respectively.

The Python methods are the exception. In `docs/Method_description.tsv`, the Python summarisation rows for `mean`, `gmean`, `hmean` and `sum` all have a reference field of `-` (none). The tool's own TopN method is described in the log as "own method", yet no primary reference to an equivalent published algorithm is given anywhere I found. Its assumptions, however, are documented at length in the `topN_summarization` docstring (how precursors are scored, and the behaviour of the `mean`/`hmean`/`gmean`/`aligned` pooling). Because the criterion asks that *each* method be documented with a primary reference, and the Python methods have none, this is ✗ even though the R methods satisfy it.

- [docs/Method_description.tsv, Python methods with reference "-"](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L8-L11)
- [docs/Method_description.tsv, R methods with references](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L48-L50)
- [topN_summarization docstring (assumptions documented)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L84-L148)
- [log line calling the TopN method "own method"](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L165-L167)

## 2. SUM-UNB-LABELS: group labels do not enter summarisation

Neither engine passes group/condition labels into the summarisation step. The Python module calls `helper.init_module(... get_metadata=False, ...)`, so metadata (the only source of group labels in the pipeline) is not loaded, and both `topN_summarization` and `precursor_sum` take only the data frame, the precursor-to-protein `id_mapping_df`, the `filter_mask` and a few numeric/string parameters. The R `summarize()` function takes `datapath`, `parampath`, `outpath`, `idmappath`, `log_file` and `counter` — no metadata or group vector — and the three method functions take `quant_df`, `parameter_list` and `mapping_df`. The `filter_mask` used for precursor selection encodes detection/filtering and imputation status, not group membership. The criterion is met.

- [Python summarisation loads no metadata](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L477-L490)
- [topN_summarization signature (no group labels)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L84)
- [R summarize() signature (no group labels)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_summarisation.R#L40-L80)

## 3. SUM-PRV-LINK: the precursor-to-protein link is kept

The link between each protein value and its precursor/peptide inputs is preserved. For the TopN methods, `topN_summarization` returns an `id_mapping_df` carrying a `Summarisation` column (1 = precursor used, 0 = not used, -1 = protein group below `min_peptides`), and the module writes this to `id_mapping.tsv` in the step output. For the `sum` method and the R methods the module does not rewrite the mapping, but the pre-existing `id_mapping.tsv` (precursor → protein) is carried through the workflow and published alongside the protein table by the Nextflow runner. So a protein value can be traced to the precursors that produced it, and for TopN the used subset is recorded explicitly.

- [Summarisation column built in topN_summarization](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L261-L262)
- [id_mapping.tsv written for the TopN methods](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L546-L547)
- [R methods group by protein via the mapping](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_summarisation.R#L128-L144)
- [Nextflow publishes id_mapping.tsv for every step](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L685)

## 4. SUM-STD-TEST: no automated tests for the methods

I searched the checked-out commit for any test suite (test directories, `testthat`, `pytest`, CI configuration) and found none. The only files whose names match "test" are example data tables `example/data_02__test__.tsv` and `example/data_03__test__.tsv`, which are input data for the example, not tests of the summarisation methods. Consequently there are no correctness tests against known results (G5.4) and no edge-case tests for a single-peptide protein or an all-missing protein/sample (G5.8a, G5.8c). This criterion is not met.

- [only files matching "test" are a small example data set, not unit tests](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/example/README.md#L1)
- [the R module contains no test assertions](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_summarisation.R#L118-L260)
- [the Python module contains no test assertions](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L84-L277)

# Defects noticed

- The Python `summarization_method` parameter documents allowed values `aligned;mean;hmean;gmean;sum`, but its primary default is `fastmaxlfq`, which is not among them (the same default is valid only for the R module). [Parameter_Overview.tsv#L114](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L114) vs [Parameter_Overview.tsv#L159](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L159).
- `docs/Method_description.tsv` lists the Python summarisation methods `mean`, `gmean`, `hmean` and `sum` but omits the `aligned` method, which is accepted by the module, listed in the parameter table and described in the manual. [Method_description.tsv#L8-L11](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L8-L11) vs [Parameter_Overview.tsv#L114](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L114).

# Not run

- No code was executed; the tool and its dependencies (including the R packages `iq` and `preprocessCore`) were not installed or run.
- The implementation behaviour of the external `iq::create_protein_table`, `iq::fast_MaxLFQ` and `preprocessCore::rcModelPLM` functions was not inspected beyond their calls in `module_summarisation.R`.
- `docs/Manual_PrePAIReD.pdf` was read via `pdftotext` (read-only extraction); PDF pages are not line-addressable, so it is not cited as a pinned link.
