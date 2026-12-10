---
title: "prepaired — Summarisation: AI-assisted part review"
author: "witold (AI-assisted, claude-code unknown version / claude-opus-5-5)"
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
  harness: claude-code (version not recorded)
  model: claude-opus-5-5
  skill: qpda-review
  verdicts:
    - criterion: SUM-STD-DOC
      verdict: "✗"
      reason: "The R methods (median polish, PLM, fast MaxLFQ) cite a primary reference, but the Python top-N and sum methods list no reference ('-'), and the 'aligned' pooling has no row in the method table. See 1."
    - criterion: SUM-UNB-LABELS
      verdict: "✓"
      reason: "Neither summarisation module reads the metadata; the Python module calls init_module with get_metadata=False and the R module reads only the data, parameters, id mapping and mask. See 2."
    - criterion: SUM-PRV-LINK
      verdict: "✓"
      reason: "id_mapping.tsv (precursor to protein) is published with each step folder; top-N adds a per-precursor Summarisation column (used / not used / below min_peptides), and both modules write the precursor-level table next to the protein table. See 3."
    - criterion: SUM-STD-TEST
      verdict: "✗"
      reason: "The repository contains no test suite; no test checks any summarisation method against known results or edge cases. See 4."
  features:
    - label: sum or top-N
      status: "found"
      implementation: "summarization_method = mean | hmean | gmean | aligned (topN_summarization, Python); summarization_method = sum (precursor_sum, Python)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L84-L277"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L8-L11"
    - label: median polish or Tukey's median polish
      status: "found"
      implementation: "summarization_method = medianpolish (summarize_median_polish, R, via iq::create_protein_table)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_summarisation.R#L118-L156"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L48"
    - label: MaxLFQ
      status: "found"
      implementation: "summarization_method = fastmaxlfq (summarize_fast_maxlfq, R, via iq::fast_MaxLFQ)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_summarisation.R#L159-L213"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L50"
    - label: robust linear model per protein
      status: "found"
      implementation: "summarization_method = plm (summarize_plm, R, via preprocessCore::rcModelPLM)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_summarisation.R#L217-L261"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L49"
    - label: peptide-level model without summarisation
      status: "not found"
  new_features:
    - label: "median of ratio-aligned precursor profiles (precursor offsets from pairwise median log-ratios)"
      implementation: "summarization_method = aligned (topN_summarization with pooling='aligned', aligned_pooling)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L321-L365"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L98-L108"
  defects:
    - summary: "Parameter_Overview.tsv says that below min_peptides 'the protein intensity is set to 0', but topN_summarization drops the protein group from the output and flags its precursors -1"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L236-L259"
    - summary: "The 'aligned' pooling is the default of topN_summarization and a valid summarization_method, but Method_description.tsv has no row for it"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L8-L11"
    - summary: "The manual (section 5.8) says only the Python methods write delogarithmised data, but the R module also writes data_XX_precursors_unlog.tsv and data_XX_unlog.tsv"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_summarisation.R#L107-L109"
    - summary: "An unknown summarization_method in the Python module logs a warning and passes the precursor table on unchanged as the step output instead of failing"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L534-L536"
  not_run:
    - "No code was executed (by design of the review): summarisation outputs were traced from source only."
    - "The Nextflow staging of id_mapping.tsv was traced only as far as the module call (-i $BASE/id_mapping.tsv) and publish_current_step; I did not confirm in an actual run that the R step folder receives the carried-forward mapping file."
    - "The behaviour of the external functions iq::create_protein_table, iq::fast_MaxLFQ and preprocessCore::rcModelPLM was not inspected; those packages are not part of the pinned component."
    - "The manual PDF (docs/Manual_PrePAIReD.pdf, section 5.8, pp. 72-75) was read, but a PDF cannot be cited with line anchors, so the documentation links point to docs/Method_description.tsv and docstrings."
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

qpda-review, from local plugin (qpda-partlist-review) at an unknown commit.

# Method

- Components cloned: PrePAIReD at 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
- Commands run, verbatim, with their exit status:
  - `git init -q src/PrePAIReD && git -C src/PrePAIReD fetch -q --depth 1 https://github.com/Ralser-lab/PrePAIReD 5269d1639d8ce5c39d3073b47224da1f4b5d1df4 && git -C src/PrePAIReD checkout -q --detach FETCH_HEAD && git -C src/PrePAIReD rev-parse HEAD` (0)
  - `grep -n -i "summaris" .qpda-plugin/skills/qpda-review/references/partlist.md` (0)
  - `find src/PrePAIReD -not -path "*/.git/*" -type f` (0)
  - `nl -ba src/PrePAIReD/modules_R/module_summarisation.R` (0)
  - `nl -ba src/PrePAIReD/modules_python/module_summarisation.py` (0)
  - `grep -n -i -E "summari[sz]|maxlfq|median.?polish|plm|top.?n|rcModel" src/PrePAIReD/README.md src/PrePAIReD/docs/Method_description.tsv src/PrePAIReD/docs/Package_references.tsv src/PrePAIReD/Initialization/Parameter_Overview.tsv src/PrePAIReD/Initialization/README.md src/PrePAIReD/modules_R/README.md src/PrePAIReD/modules_python/README.md src/PrePAIReD/REPRODUCIBILITY.md src/PrePAIReD/example/README.md` (0)
  - `grep -rn -i -l -E "test_|unittest|pytest|testthat" src/PrePAIReD --exclude-dir=.git` (0)
  - `nl -ba src/PrePAIReD/docs/Method_description.tsv` (0)
  - `grep -n -i -E "summar|module|method|id_mapping|mask" src/PrePAIReD/README.md` (0)
  - `sed -n 640,700p src/PrePAIReD/README.md` (0)
  - `grep -n -E "def close_module|def init_module|def save_data|get_metadata|to_csv|def unlog_transform" src/PrePAIReD/modules_python/module_helper.py` (0)
  - `grep -n -i -E "summar|id_mapping" src/PrePAIReD/nextflow.nf` (0)
  - `nl -ba src/PrePAIReD/nextflow.nf | sed -n 640,700p` (0)
  - `nl -ba src/PrePAIReD/modules_python/module_helper.py | sed -n 1324,1345p` (0)
  - `nl -ba src/PrePAIReD/modules_python/module_helper.py | sed -n 1436,1500p` (0)
  - `grep -n -E "^\- \*\*G(1\.0|1\.3|5\.4|5\.8a|5\.8c)\*\*|G1\.0|G1\.3|G5\.4|G5\.8a|G5\.8c" .qpda-plugin/skills/qpda-review/references/standards/general.md` (0)
  - `sed -n 58,116p .qpda-plugin/skills/qpda-review/references/standards/general.md` (0)
  - `nl -ba src/PrePAIReD/nextflow.nf | sed -n 1285,1300p` (0)
  - `grep -n -E "current_id|idmap|--ids" src/PrePAIReD/nextflow.nf` (0)
  - `nl -ba src/PrePAIReD/nextflow.nf | sed -n 975,1030p` (0)
  - Read the manual PDF pages 1-3 and 72-77 with the file reader (docs/Manual_PrePAIReD.pdf)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

PrePAIReD summarises precursors to protein groups in its SUMMARISATION step. Python offers top-N with mean, harmonic-mean, geometric-mean or ratio-aligned median pooling, plus a sum. R offers Tukey median polish and fast MaxLFQ (both through `iq`) and a robust probe-level model (`preprocessCore::rcModelPLM`). Group labels never enter the step, and the precursor-to-protein link is kept, with top-N also recording which precursors it used. The Python methods have no primary reference and nothing in the step is covered by tests.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| SUM-STD-DOC | ✗ | The R methods cite primary references; the Python top-N and sum methods list none, and 'aligned' pooling has no row in the method table. See 1. |
| SUM-UNB-LABELS | ✓ | Neither module reads metadata or group labels. See 2. |
| SUM-PRV-LINK | ✓ | id_mapping.tsv is published per step; top-N adds a per-precursor Summarisation flag; the precursor tables are written alongside. See 3. |
| SUM-STD-TEST | ✗ | No test suite; no summarisation method is tested. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| sum or top-N | found | [topN_summarization / precursor_sum](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L84-L277), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L8-L11) |
| median polish or Tukey's median polish | found | [summarize_median_polish](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_summarisation.R#L118-L156), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L48) |
| MaxLFQ | found | [summarize_fast_maxlfq](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_summarisation.R#L159-L213), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L50) |
| robust linear model per protein | found | [summarize_plm](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_summarisation.R#L217-L261), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L49) |
| peptide-level model without summarisation | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| median of ratio-aligned precursor profiles (precursor offsets from pairwise median log-ratios) | [aligned_pooling (summarization_method = aligned)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L321-L365) |

# Details

## 1. SUM-STD-DOC: references present for R methods, missing for Python methods

G1.0 asks for a primary reference and G1.3 for clearly defined terms. The method table `docs/Method_description.tsv` gives references for the three R methods: median polish (ISBN 0-201-07616-0, Tukey's EDA), PLM (doi 10.1093/biostatistics/4.2.249) and fast MaxLFQ (doi 10.1093/bioinformatics/btz961). The Python rows for `mean`, `gmean`, `hmean` and `sum` have "-" in the reference column. The top-N selection is a custom score: the harmonic mean of normalised abundance, correlation and measured-value count. It is described in detail in the docstring, including what the pooling assumes and that missing values pooled as 0 bias the result, but no published method is cited for it, nor for the closest prior method. The `aligned` pooling has no row in the method table at all; it is described only in the docstring and in one sentence of the manual (p. 73). The sum row does state its assumption ("should only be done on complete data"). The R rows give little beyond the name about assumptions. The R side meets G1.0 and the Python side does not, hence ✗.

- [Method_description.tsv summarisation rows](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L8-L11)
- [Method_description.tsv R summarisation rows](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L48-L50)
- [topN_summarization docstring](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L85-L150)
- [precursor_sum docstring](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L410-L438)

## 2. SUM-UNB-LABELS: no group labels enter summarisation

The Python entry point calls `helper.init_module` with `get_metadata=False`. In `init_module` this leaves `metadata_df = []`, so no sample annotation is loaded. `topN_summarization` and `precursor_sum` take only the data, the id mapping, the filter/imputation mask and scalar parameters. The R `summarize` function reads the data table, the parameter JSON, the id mapping and the mask files, and never reads metadata. The per-protein functions receive only `quant_df`, `parameter_list` and `mapping_df`. Top-N precursor selection uses the imputation mask to exclude imputed values. That mask is a per-value flag, not a group label.

- [Python module initialisation with get_metadata=False](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L477-L490)
- [init_module: metadata only loaded when get_metadata is True](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_helper.py#L1441-L1448)
- [R summarize: inputs read](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_summarisation.R#L40-L82)

## 3. SUM-PRV-LINK: precursor-to-protein link kept, used precursors flagged for top-N

For top-N, `topN_summarization` returns a copy of the id mapping with a `Summarisation` column: 1 for a precursor that was used, 0 for one that was not, and -1 when the protein group had fewer than `min_peptides` precursors. The module writes it as `id_mapping.tsv` in the step output. For `sum` and the R methods, the step receives the mapping as `-i $BASE/id_mapping.tsv`, and `publish_current_step` copies `id_mapping.tsv` into each step folder. Every protein row therefore stays linked to its precursors through the mapping. Sum and the R methods do not flag which precursors contributed, but they use all mapped precursors, and the R methods mask estimates by a per-sample feature count. Both modules also write the precursor-level table (`data_XX_precursors_unlog.tsv`) next to the protein table. The mask is carried through unchanged.

- [Summarisation flag column](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L261-L262)
- [id_mapping.tsv written for top-N; precursor and protein tables saved](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L517-L554)
- [R outputs: protein table, precursor table, mask](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_summarisation.R#L88-L111)
- [Nextflow passes id_mapping.tsv to the module](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L992-L999)
- [Nextflow publishes id_mapping.tsv per step](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L667-L689)

## 4. SUM-STD-TEST: no tests

The repository has no test directory and no test files. A search for `test_`, `unittest`, `pytest` and `testthat` matched only an example log, an example notebook, `Initialization/error_check.py` (a parameter validator) and `.gitignore`. No assertion checks any summarisation method against known results, or against the single-peptide or all-missing cases that G5.4, G5.8a and G5.8c cover. The code does handle some edge cases: a single precursor in `aligned_pooling`, and all-missing proteins in the fast MaxLFQ wrapper. Handling is not testing.

- [single-precursor branch in aligned_pooling (handled, untested)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L344-L346)
- [all-missing protein skipped in fast MaxLFQ wrapper (handled, untested)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_summarisation.R#L181-L194)

# Defects noticed

- `Initialization/Parameter_Overview.tsv` (line 118) describes `min_peptides` as "else the protein intensity is set to 0". The code instead leaves the protein group out of the output and flags its precursors -1: [module_summarisation.py#L236-L259](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L236-L259).
- `aligned` is the default pooling of `topN_summarization` and an accepted `summarization_method`, but it has no row in `docs/Method_description.tsv`: [Method_description.tsv#L8-L11](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L8-L11).
- The manual (section 5.8, p. 72) says delogarithmised data are saved "at the moment only for the Python methods". The R module writes them too: [module_summarisation.R#L107-L109](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_summarisation.R#L107-L109).
- An unknown `summarization_method` in the Python module only logs a warning and passes the precursor-level table on as the step output: [module_summarisation.py#L534-L536](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L534-L536).

# Not run

- No code was executed (by design of the review): summarisation outputs were traced from source only.
- I traced the Nextflow staging of `id_mapping.tsv` only to the module call (`-i $BASE/id_mapping.tsv`) and `publish_current_step`. I did not confirm in an actual run that the R step folder receives the carried-forward mapping file.
- I did not inspect the external functions `iq::create_protein_table`, `iq::fast_MaxLFQ` and `preprocessCore::rcModelPLM`, because they are not part of the pinned component.
- I read the manual PDF (`docs/Manual_PrePAIReD.pdf`, section 5.8, pp. 72–75), but a PDF cannot be cited with line anchors, so the documentation links point to `docs/Method_description.tsv` and to docstrings.
