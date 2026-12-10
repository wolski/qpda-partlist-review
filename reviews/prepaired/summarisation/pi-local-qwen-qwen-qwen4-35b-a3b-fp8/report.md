---
title: "prepaired — Summarisation: AI-assisted part review"
author: "qpda review operator (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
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
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: SUM-STD-DOC
      verdict: "✗"
      reason: "The three R methods carry primary references and the docstrings document assumptions, but the four Python methods (mean, gmean, hmean, sum, plus the aligned variant) have no primary or equivalent reference anywhere. See 1."
    - criterion: SUM-UNB-LABELS
      verdict: "✓"
      reason: "No group labels or metadata enter any summarisation entry point; only the precursor-to-protein mapping and the detection/imputation mask are used. See 2."
    - criterion: SUM-PRV-LINK
      verdict: "✓"
      reason: "The precursor-to-protein id mapping is published into every step folder, and the Python top-N methods additionally flag which precursors produced each protein value in a Summarisation column. See 3."
    - criterion: SUM-STD-TEST
      verdict: "✗"
      reason: "The repository contains no test files at all; no summarisation method is tested against known results or edge cases. See 4."
  features:
    - label: "sum or top-N"
      status: "found"
      implementation: "Python summarization_method parameter: \"sum\" (precursor_sum) and \"mean\"/\"hmean\"/\"gmean\" (top-N selection in topN_summarization), set in Parameters.txt or the GUI"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L521-L536"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L8-L11"
    - label: "median polish or Tukey's median polish"
      status: "found"
      implementation: "R summarization_method parameter \"medianpolish\" (summarize_median_polish, via iq::create_protein_table with method=\"median_polish\")"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_summarisation.R#L117-L156"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L48"
    - label: "MaxLFQ"
      status: "found"
      implementation: "R summarization_method parameter \"fastmaxlfq\" (summarize_fast_maxlfq, via iq::fast_MaxLFQ); the pipeline default"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_summarisation.R#L158-L213"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L50"
    - label: "robust linear model per protein"
      status: "found"
      implementation: "R summarization_method parameter \"plm\" (summarize_plm, per-protein preprocessCore::rcModelPLM)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_summarisation.R#L216-L261"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L49"
    - label: "peptide-level model without summarisation"
      status: "not found"
  new_features:
    - label: "aligned-median pooling"
      implementation: "topN_summarization with pooling=\"aligned\" (the default Python method), using aligned_pooling"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L321-L365"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L85-L150"
  defects:
    - summary: "Parameter_Overview.tsv documents min_peptides as setting the protein intensity to 0 below the threshold, but the code and the function docstring exclude the protein group from the output entirely (precursors flagged Summarisation = -1, no protein row produced)."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L118"
    - summary: "The selectable \"aligned\" summarisation method (default Python method) is missing from docs/Method_description.tsv, which lists only mean, gmean, hmean and sum for Python, although dict_flags.json and Parameter_Overview.tsv offer it."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L8-L11"
  not_run:
    - "docs/Manual_PrePAIReD.pdf could not be inspected as text (compressed PDF; no PDF text extractor among the permitted read-only commands), so any summarisation claims made only in the manual are unchecked."
    - "Nothing was installed or executed, including tests; all evidence is source-traced (per the skill's ground rules)."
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

qpda-review, from local plugin (<repository>/skills/qpda-review).

# Method

- Components cloned: PrePAIReD at 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
- Commands run, verbatim, with their exit status:
  - `git init -q src/PrePAIReD` (0)
  - `git -C src/PrePAIReD fetch -q --depth 1 https://github.com/Ralser-lab/PrePAIReD 5269d1639d8ce5c39d3073b47224da1f4b5d1df4` (0)
  - `git -C src/PrePAIReD checkout -q --detach FETCH_HEAD` (0)
  - `git -C src/PrePAIReD rev-parse HEAD` (0) → 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
  - read-only inspection only: `ls`, `grep -n`, `nl -ba`, `sed -n`, `head`, `wc`, `find` on the checkout (all 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced. (No test files exist in the repository.)
- No files in the cloned repositories were modified.

# Headline

PrePAIReD's summarisation step (06_SUMMARISATION) rolls precursor-level intensities up to protein-group abundances through eight selectable methods: sum and three top-N mean pooling variants plus an aligned-median pooling in Python, and median polish, fast MaxLFQ and per-protein robust linear models (PLM) in R. The step is label-blind and keeps the precursor-to-protein link in its outputs, but none of the methods is tested anywhere in the repository, and the Python methods carry no primary reference.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| SUM-STD-DOC | ✗ | R methods have primary references; the Python methods have none. See 1. |
| SUM-UNB-LABELS | ✓ | No group labels enter any summarisation entry point. See 2. |
| SUM-PRV-LINK | ✓ | id_mapping.tsv is published per step; Python top-N flags the precursors used per protein. See 3. |
| SUM-STD-TEST | ✗ | The repository contains no tests at all. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| sum or top-N | found | [`summarization_method` sum / mean / hmean / gmean → `precursor_sum`, `topN_summarization`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L521-L536), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L8-L11) |
| median polish or Tukey's median polish | found | [`summarization_method` medianpolish → `summarize_median_polish`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_summarisation.R#L117-L156), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L48) |
| MaxLFQ | found | [`summarization_method` fastmaxlfq → `summarize_fast_maxlfq`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_summarisation.R#L158-L213), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L50) |
| robust linear model per protein | found | [`summarization_method` plm → `summarize_plm`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_summarisation.R#L216-L261), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L49) |
| peptide-level model without summarisation | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| aligned-median pooling | [`topN_summarization` pooling="aligned" / `aligned_pooling`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L321-L365) |

# Details

## 1. SUM-STD-DOC: documentation and references per method

The summarisation methods are enumerated in `docs/Method_description.tsv` and in `Initialization/Parameter_Overview.tsv` (rows 114–118 for Python, 159–161 for R), with the full option list in `Initialization/dict_flags.json` (`aligned;mean;hmean;gmean;sum;medianpolish;plm;fastmaxlfq`, default `fastmaxlfq`). The three R methods each cite a primary reference in `docs/Method_description.tsv`: median polish (ISBN 0-201-07616-0, package `iq`), PLM (doi:10.1093/biostatistics/4.2.249, `preprocessCore`) and fast MaxLFQ (doi:10.1093/bioinformatics/btz961, `iq`); package references are also listed in `docs/Package_references.tsv`.

The four Python methods (`mean`, `gmean`, `hmean`, `sum`, plus the selectable `aligned` variant) are the tool's own method and carry no reference at all — the Reference column in `docs/Method_description.tsv` is "-" for all of them (lines 8–11), and no equivalent-algorithm reference appears in `docs/Package_references.tsv` or in the module docstrings. Assumptions are well documented in the `topN_summarization` and `precursor_sum` docstrings (e.g. pooling mean/hmean/gmean "pool missing values as 0 and therefore require complete (imputed) data"; sum "should only be done on complete data"), but the criterion asks for a primary reference *and* assumptions per method, and the Python methods provide neither a primary nor an equivalent reference (G1.0). Verdict: ✗, because half of the offered methods lack any reference.

- [Method_description.tsv, Python SUMMARISATION rows](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L8-L11)
- [Method_description.tsv, R SUMMARISATION rows](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L48-L50)
- [topN_summarization docstring (method and assumptions)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L85-L150)
- [Package_references.tsv](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Package_references.tsv#L1-L20)
- [Parameter_Overview.tsv, Python and R SUMMARISATION parameters](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L114-L118)

## 2. SUM-UNB-LABELS: no group labels in summarisation

The R entry point `summarize(datapath, parampath, outpath, idmappath, log_file, counter)` receives no metadata or group information; its body uses only the quantification table, the parameter JSON and the precursor-to-protein mapping (`mapping_df`), which dispatches to the three method functions (lines 69–80). None of `summarize_median_polish`, `summarize_fast_maxlfq` or `summarize_plm` takes or derives any condition label.

The Python entry point `topN_summarization(data_df, id_mapping_df, filter_mask, ...)` uses the precursor-to-protein mapping and the filtering/imputation mask only; the module is initialised with `get_metadata=False` (lines 477–481). The top-N selection scores (lines 211–234) are built from measured abundance, pairwise correlation among the protein's own precursors, and the count of measured values — all computed within a protein group across samples, with no condition or group term. `precursor_sum` likewise uses only the id mapping. No group labels enter any summarisation path.

- [R summarize signature and dispatch](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_summarisation.R#L40-L80)
- [Python module init with get_metadata=False](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L477-L481)
- [top-N selection scores (abundance, correlation, measured count)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L211-L234)
- [precursor_sum](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L410-L449)

## 3. SUM-PRV-LINK: link from protein values to precursors

Every pipeline step folder receives a copy of `id_mapping.tsv`, the precursor-to-protein mapping (`nextflow.nf` line 685, in `publish_current_step`), so the mapping that produced each protein table stays alongside the step's outputs. The R methods use all precursors of each protein group (median polish, fast MaxLFQ, PLM), so the published mapping links every protein value to its precursors; the step also writes unlogged precursor and protein tables (`module_summarisation.R` lines 92–111).

For the Python top-N methods, where only a selected subset of precursors produces each protein value, `topN_summarization` adds a `Summarisation` column to the id mapping (1 = precursor used, 0 = not used, −1 = protein group below `min_peptides`, lines 261–262) and writes the annotated mapping to `id_mapping.tsv` in the step output (lines 546–547), which the pipeline then publishes. Each protein value can therefore be traced to the exact precursors that produced it.

- [nextflow.nf publishes id_mapping.tsv into each step folder](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L679-L688)
- [Summarisation flag column in id mapping](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L261-L263)
- [annotated id_mapping.tsv written to step output](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L546-L547)
- [R module writes precursor and protein tables](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_summarisation.R#L92-L111)

## 4. SUM-STD-TEST: testing against known results and edge cases

A search of the repository (`find` for `*test*`/`*spec*` files, and a grep for `test_that`, `unittest`, `pytest`, `assert`, `expect_` across all Python, R and notebook files) found no test files: the only matches were two example data files (`example/data_02__test__.tsv`, `example/data_03__test__.tsv`). There is no `tests/` directory and no CI test configuration.

The code contains some edge-case handling — PLM stops on NAs with a diagnostic (`module_summarisation.R` lines 227–230), protein/sample estimates below `min_feat_per_prot` are set to NA (lines 146–150, 203–207, 252–255), `geometric_mean` returns 0 when any value is ≤ 0, and pooling mean/hmean/gmean on incomplete data raises a `###WARNING###` (lines 265–270) — but none of this is exercised by any test, and no method is checked against known results. G5.4, G5.8a and G5.8c are therefore not met. Verdict: ✗.

- [R module: PLM NA check and low-feature filtering](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_summarisation.R#L216-L261)
- [Python module: warning on pooling with missing values](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L265-L270)
- [Repository root listing (no tests directory)](https://github.com/Ralser-lab/PrePAIReD)

# Defects noticed

- `Initialization/Parameter_Overview.tsv` line 118 documents `min_peptides` as "require at least min_peptides precursors to calculate a protein intensity, else the protein intensity is set to 0", but the code (`module_summarisation.py` lines 236–263 and the docstring at lines 131–134) excludes protein groups below the threshold from the output entirely and flags their precursors with `Summarisation = -1`; no intensity of 0 is produced. Pinned: [Parameter_Overview.tsv#L118](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L118) vs [module_summarisation.py#L236-L263](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L236-L263).
- The selectable `aligned` summarisation method (offered in `dict_flags.json` and `Parameter_Overview.tsv` line 114, and the default Python method per the docstring) has no row in `docs/Method_description.tsv`, which lists only mean, gmean, hmean and sum for Python. Pinned: [Method_description.tsv#L8-L11](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L8-L11) vs [Parameter_Overview.tsv#L114](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L114).

# Not run

- `docs/Manual_PrePAIReD.pdf` could not be inspected as text (compressed PDF; no PDF text extractor among the permitted read-only commands), so any summarisation claims made only in the manual are unchecked.
- Nothing was installed or executed, including tests; all evidence is source-traced (per the skill's ground rules). No test files exist to read.