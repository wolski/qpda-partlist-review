---
title: "msdap — Summarisation: AI-assisted part review"
author: "Accountable reviewer unspecified (AI-assisted, Codex version unspecified / GPT-6)"
date: 2026-12-08
qpda:
  schema: 1
  kind: review
  tool: msdap
  part: summarisation
  components:
    - name: msdap
      repository: https://github.com/ftwkoopmans/msdap
      version: 8af39053b3b0df82601ee63d75eda275b7cedf6a
      commit: 8af39053b3b0df82601ee63d75eda275b7cedf6a
  harness: Codex (version unspecified)
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: SUM-STD-DOC
      verdict: "✗"
      reason: "The rollup help describes inputs and options but omits primary references and method assumptions for several methods. See 1."
    - criterion: SUM-UNB-LABELS
      verdict: "✗"
      reason: "Standalone rollup is label-free, but the differential-expression workflow selects inputs by contrast and MSqRobSum screens peptides by condition. See 2."
    - criterion: SUM-PRV-LINK
      verdict: "✗"
      reason: "Protein outputs preserve protein and sample identifiers, and separate peptide tables permit joins, but the rollup outputs omit contributor identities. See 3."
    - criterion: SUM-STD-TEST
      verdict: "✗"
      reason: "The reviewed tests compare peptide-level DEA results and reproducibility, with no located assertions for known protein summaries or the required rollup edge cases. See 4."
  features:
    - label: "sum or top-N"
      status: "found"
      implementation: "rollup_pep2prot(rollup_algorithm = 'sum'); rollup_pep2prot_summation()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L41-L81"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/rollup_pep2prot.Rd#L15-L24"
    - label: "median polish or Tukey's median polish"
      status: "found"
      implementation: "rollup_pep2prot(rollup_algorithm = 'tukey_median'); rollup_pep2prot_tmp()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L94-L145"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/rollup_pep2prot.Rd#L15-L24"
    - label: "MaxLFQ"
      status: "found"
      implementation: "rollup_pep2prot(rollup_algorithm = 'maxlfq' or 'maxlfq_diann'); rollup_pep2prot_maxlfq()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L163-L208"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/rollup_pep2prot_maxlfq.Rd#L15-L26"
    - label: "robust linear model per protein"
      status: "found"
      implementation: "dea(dea_algorithm = 'msqrobsum'); de_msqrobsum_msqrob(use_peptide_model = FALSE)"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L443-L452"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/dea_algorithms.Rd#L23-L27"
    - label: "peptide-level model without summarisation"
      status: "found"
      implementation: "dea(dea_algorithm = 'msqrob'); de_msqrobsum_msqrob(use_peptide_model = TRUE)"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L421-L444"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/dea_algorithms.Rd#L19-L25"
  new_features:
    - label: "protein quantification using a detection probability curve"
      implementation: "dea(dea_algorithm = 'limpa'); de_limpa()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L279-L285"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/dea_algorithms.Rd#L25-L27"
  defects:
    - summary: "The de_limpa help describes a protein-level ExpressionSet, but the quantification path accepts peptide-level intensities and maps them to proteins."
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L279-L285"
    - summary: "The de_msqrobsum_msqrob help describes a limma fit and eBayes coefficient, but the wrapper constructs random-effects formulas and dispatches to msqrobsum."
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L421-L452"
  not_run:
    - "No tool code, builds, examples or tests were run under the source-only review. Numerical results and edge-case behaviour were not verified at runtime."
    - "Dependency internals and dependency test suites were outside the pinned component. Calls to iq, DIA-NN, MSnbase and limpa were traced only at the msdap call sites."
    - "The accountable human, harness version, exact model ID and skill revision were not supplied in the available metadata."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: msdap
> Part: summarisation
> Components, each to be cloned at the given version:
> - msdap: https://github.com/ftwkoopmans/msdap at 8af39053b3b0df82601ee63d75eda275b7cedf6a
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin.

# Method

- Components cloned: msdap at `8af39053b3b0df82601ee63d75eda275b7cedf6a`
- Commands run, verbatim, with their exit status
  - `cat .agents/skills/qpda-review/SKILL.md; ls -a` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -n -A 65 'id: summarisation' .agents/skills/qpda-review/references/partlist.yaml` (exit 0)
  - `git init -q src/msdap` (exit 0)
  - `git -C src/msdap fetch -q --depth 1 https://github.com/ftwkoopmans/msdap 8af39053b3b0df82601ee63d75eda275b7cedf6a` (exit 0)
  - `cat harness.log` (exit 0)
  - `rg -n 'G1\.[03]|G5\.(4|8)' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `git -C src/msdap checkout -q --detach FETCH_HEAD` (exit 0)
  - `sed -n '60,69p;110,121p;484,503p;526,534p' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `rg --files src/msdap` (exit 0)
  - `git -C src/msdap rev-parse HEAD` (exit 0)
  - `rg -n -i 'rollup|maxlfq|msqrobsum|expect_' src/msdap/tests` (exit 0)
  - `nl -ba src/msdap/R/rollup.R` (exit 0)
  - `rg -n 'rollup_pep2prot|protein_eset_from_data|export_peptide_abundance_matrix' src/msdap/R src/msdap/NAMESPACE` (exit 0)
  - `rg -n -i 'rollup|maxlfq|median polish|top[- ]?[n3]|msqrobsum|summariz|summaris' src/msdap/doc src/msdap/README.md -g '*.md'` (exit 0)
  - `rg -n -C 3 'topn|count.*group' src/msdap/R/filter_peptides.R` (exit 0)
  - `rg -n -C 4 'msqrobsum|peptides_for_contrast|eset_proteins' src/msdap/R/dea.R` (exit 0)
  - `rg -n -C 4 'msqrobsum|robust|summaris|summariz' src/msdap/R/stats_differential_abundance.R src/msdap/R/msqrobsum__bugfix.R` (exit 0)
  - `rg -n -C 4 'Cox|Tukey|Sticker|Pham|MaxLFQ' src/msdap/man/rollup_pep2prot.Rd src/msdap/doc/intro.md src/msdap/README.md` (exit 0)
  - `rg -n -C 3 'peptide_id|protein_id|rollup' src/msdap/R/util_expressionset.R src/msdap/R/export_data_tables.R` (exit 0)
  - `rg -n -A 21 'de_msqrobsum_msqrob =|^    protset =|^de_limpa =' src/msdap/R/stats_differential_abundance.R` (exit 0)
  - `rg -n -A 28 'mode == "|mode %in%' src/msdap/R/msqrobsum__bugfix.R` (exit 1)
  - `rg -n -i 'maxlfq|rollup|medpolish|combinefeatures|single peptide|all.missing' src/msdap/tests src/msdap/.github` (exit 2)
  - `rg -n '^' src/msdap/R/stats_differential_abundance.R -g '*.R' --max-count 1` (exit 0)
  - `rg -n -i 'maxlfq|median polish|sticker|combinefeatures|robust' src/msdap/man/de_msqrobsum_msqrob.Rd src/msdap/man/dea_algorithms.Rd src/msdap/doc/intro.md src/msdap/DESCRIPTION` (exit 0)
  - `rg -n -A 25 '^    samples_for_contrast|^    col_contr_intensity|^    if\(is.na\(col_contr' src/msdap/R/dea.R` (exit 0)
  - `nl -ba src/msdap/man/de_msqrobsum_msqrob.Rd` (exit 0)
  - `rg -n -A 11 -B 6 'dpcQuant|use_peptide_model\) \{|get_samples_for_regression =|subset_protein_eset_for_dea =' src/msdap/R/stats_differential_abundance.R` (exit 0)
  - `nl -ba src/msdap/man/dea_algorithms.Rd` (exit 0)
  - `rg -n -i 'dpcQuant|median polish|delayed normalization|cox et al|10.1074/mcp.M113|quantification.*missing' src/msdap/doc src/msdap/man src/msdap/README.md` (exit 0)
  - `rg -n -A 17 -B 3 'msqrob =|# run DEA|# compute' src/msdap/tests/testthat/test_dea_reproducibility.R src/msdap/tests/testthat/test_pipeline-vs-msqrob.R` (exit 0)
  - `rg -n -A 14 'define contrasts|by_contrast|by contrast|both groups' src/msdap/doc/intro.md -m 5` (exit 1)
  - `rg -n -A 24 '^  # get|^  # extract|^  min_values =|^  eset = eset\[' src/msdap/R/stats_differential_abundance.R` (exit 0)
  - `rg -n 'limpa|rollup|protein.*abundance' src/msdap/man/de_limpa.Rd src/msdap/man/rollup_pep2prot_summation.Rd src/msdap/man/rollup_pep2prot_tmp.Rd` (exit 0)
  - `rg -n 'export\((de_limpa|de_msqrob|dea|analysis_quickstart|rollup)' src/msdap/NAMESPACE` (exit 0)
  - `rg -n 'lmer|rlm|summarize|summarise' src/msdap/R/msqrobsum__bugfix.R` (exit 0)
  - `nl -ba src/msdap/man/rollup_pep2prot_maxlfq.Rd` (exit 0)
  - `rg -n -i 'top.?[n3]|medpolish|dpcQuant|combineFeatures\(' src/msdap/R -g '*.R' --max-count 8` (exit 0)
  - `git -C src/msdap status --short` (exit 0)
  - `rg -n -A 8 -B 5 'topN peptides|by contrast|per contrast' src/msdap/doc/intro.md -m 5` (exit 0)
  - `rg -n -A 12 '^\s*#.*limpa|^#.*de_limpa' src/msdap/R/stats_differential_abundance.R -m 2` (exit 0)
  - `rg -n -A 15 '^do_mm|^summarizeRobust|mutate\(mode|fit_fun <-' src/msdap/R/msqrobsum__bugfix.R` (exit 0)
  - `rg -n 'status|version|model' .agents/skills/qpda-review -g 'SKILL.md' -m 2` (exit 0)
  - `rg -n -A 12 '^  ## Last step' src/msdap/R/msqrobsum__bugfix.R` (exit 0)
  - `rg -n -A 10 '^test_check|testthat::test_check' src/msdap/tests/testthat.R` (exit 1)
  - `rg -n -A 10 -B 3 'mode = .msqrob.|same dimensions' src/msdap/tests/testthat/test_pipeline-vs-msqrob.R -m 3` (exit 0)
  - `rg -n -A 39 '^\s*mode <- match.arg' src/msdap/R/msqrobsum__bugfix.R` (exit 1)
  - `rg -n -A 10 'protein-level log2' src/msdap/man/de_limpa.Rd` (exit 0)
  - `rg -n -A 8 'topn_peptides filter' src/msdap/R/filter_peptides.R` (exit 0)
  - `rg -n -A 16 'Apply limpa' src/msdap/man/de_limpa.Rd` (exit 0)
  - `rg -n -A 41 'match.arg\(mode\)' src/msdap/R/msqrobsum__bugfix.R` (exit 0)
  - `rg -n -A 12 '^dea = function' src/msdap/R/dea.R` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

MS-DAP offers summation, Tukey’s median polish and MaxLFQ as standalone rollups. Its differential-expression paths also offer robust and detection-probability-based summarisation, plus peptide-level modelling. The review found gaps in method documentation, label independence in the integrated workflow, per-value peptide provenance and tests of known summaries and edge cases.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| SUM-STD-DOC | ✗ | The rollup help describes inputs and options but omits primary references and method assumptions for several methods. See 1. |
| SUM-UNB-LABELS | ✗ | Standalone rollup is label-free, but the differential-expression workflow selects inputs by contrast and MSqRobSum screens peptides by condition. See 2. |
| SUM-PRV-LINK | ✗ | Protein outputs preserve protein and sample identifiers, and separate peptide tables permit joins, but the rollup outputs omit contributor identities. See 3. |
| SUM-STD-TEST | ✗ | The reviewed tests compare peptide-level DEA results and reproducibility, with no located assertions for known protein summaries or the required rollup edge cases. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| sum or top-N | found | [rollup_pep2prot(rollup_algorithm = 'sum'); rollup_pep2prot_summation()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L41-L81), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/rollup_pep2prot.Rd#L15-L24). The optional [top-N filter](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L411-L416) selects peptides upstream of rollup, as described in the [filtering guide](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/intro.md#L103-L111). |
| median polish or Tukey's median polish | found | [rollup_pep2prot(rollup_algorithm = 'tukey_median'); rollup_pep2prot_tmp()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L94-L145), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/rollup_pep2prot.Rd#L15-L24) |
| MaxLFQ | found | [rollup_pep2prot(rollup_algorithm = 'maxlfq' or 'maxlfq_diann'); rollup_pep2prot_maxlfq()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L163-L208), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/rollup_pep2prot_maxlfq.Rd#L15-L26) |
| robust linear model per protein | found | [dea(dea_algorithm = 'msqrobsum'); de_msqrobsum_msqrob(use_peptide_model = FALSE)](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L443-L452), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/dea_algorithms.Rd#L23-L27), [bundled robust sample-effect fit](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/msqrobsum__bugfix.R#L204-L231). |
| peptide-level model without summarisation | found | [dea(dea_algorithm = 'msqrob'); de_msqrobsum_msqrob(use_peptide_model = TRUE)](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L421-L444), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/dea_algorithms.Rd#L19-L25). The MSqRob fit uses peptide data directly. The generic DEA wrapper also computes a protein matrix for shared workflow steps. [DEA preparation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L219-L242). |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| protein quantification using a detection probability curve | [dea(dea_algorithm = 'limpa'); de_limpa()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L279-L285), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/dea_algorithms.Rd#L25-L27) |

# Details

## 1. SUM-STD-DOC: Method references and assumptions

The rollup help gives the required peptide, protein and sample IDs, the missing-value convention and the intensity scale. It describes summation on the original scale and names Tukey’s median polish and both MaxLFQ backends. The median polish help does not state the additive peptide and sample effects on the log scale or cite Tukey’s primary reference. The MaxLFQ help links to implementations and leaves the primary algorithm reference, peptide overlap requirements and wrapper-specific intensity floors undocumented.

The differential-expression help gives primary references for MSqRobSum and limpa. Its MSqRobSum description gives the sequence of rollup and testing. The bundled code supplies detail that the help omits, including a log-intensity model with peptide and sample effects and sum contrasts for peptide effects. This falls short of G1.0 and G1.3 across the methods.

- [Rollup method and input documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/rollup_pep2prot.Rd#L15-L24)
- [Median polish help](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/rollup_pep2prot_tmp.Rd#L5-L17)
- [MaxLFQ backend help](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/rollup_pep2prot_maxlfq.Rd#L15-L26)
- [Backend intensity floors](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L170-L188)
- [MSqRobSum and limpa references](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/dea_algorithms.Rd#L23-L27)
- [Robust model construction](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/msqrobsum__bugfix.R#L204-L219)

## 2. SUM-UNB-LABELS: Condition labels before rollup

On fixed input, summation and median polish group by protein and use sample IDs as matrix columns. MaxLFQ receives protein, peptide, sample and intensity fields. The limpa quantification call receives the peptide intensity matrix and peptide-to-protein assignments, with the design matrix first used for differential testing.

In `dea()`, the contrast chooses the sample set and the filtered intensity column before dispatch to rollup. In the MSqRobSum path, `subset_protein_eset_for_dea()` also extracts the contrast variable from sample metadata and requires observations on both sides before robust aggregation. The robust fit uses sample and peptide effects. This restriction on the peptide inputs means the documented workflow does use labels in preparing values for summarisation.

- [Standalone summation and median polish](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L48-L59)
- [Median polish matrix and fit](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L100-L125)
- [MaxLFQ inputs](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L170-L188)
- [limpa quantification and testing](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L279-L285)
- [Contrast-specific inputs](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L192-L226)
- [Condition-based screening](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L66-L89)
- [MSqRobSum prefilter call](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L395-L407)

## 3. SUM-PRV-LINK: Links from protein values to contributing peptides

The standalone methods return a protein-by-sample matrix or a long table with protein ID, sample ID and intensity. Summation drops peptide IDs during aggregation, median polish keeps the peptide row lookup local, and the MaxLFQ wrapper returns abundance estimates. The protein ExpressionSet drops peptide and sequence fields and the DEA workflow adds a per-protein count of distinct input peptides.

The separately savable peptide ExpressionSet and peptide abundance export retain protein and peptide identifiers, so users can join inputs back by protein and sample when those artifacts are available. The protein outputs themselves carry no per-value peptide contributor record. MSqRobSum likewise unpacks contrasts into a statistics table without exposing its intermediate summaries or contributor mappings.

- [Summation result construction](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L53-L81)
- [Median polish result construction](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L111-L145)
- [MaxLFQ result construction](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L184-L208)
- [Protein ExpressionSet metadata](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_expressionset.R#L74-L77)
- [Peptide counts and paired ExpressionSet files](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L220-L237)
- [Peptide abundance export](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/export_data_tables.R#L132-L148)
- [MSqRobSum result fields](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L458-L469)

## 4. SUM-STD-TEST: Known results and edge cases

The MSqRob reference comparison uses the peptide-level mode and asserts protein ordering, fold changes and p-values. The DEA reproducibility file compares repeated statistical outputs. Neither asserts known protein abundance values. Searches of the test tree located no tests asserting rollup outputs for fixed known inputs or for single-peptide, zero-length or all-missing inputs, so the reviewed component does not demonstrate coverage under G5.4, G5.8a and G5.8c.

There are explicit one-peptide branches in the median polish code and the bundled robust summariser. Those branches describe intended behaviour and do not establish that the cases are tested.

- [Peptide-level comparison setup](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msqrob.R#L43-L46)
- [Reference comparison assertions](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msqrob.R#L111-L119)
- [Reproducibility assertions](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_dea_reproducibility.R#L17-L26)
- [Median polish one-peptide branch](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/rollup.R#L114-L128)
- [Robust summariser one-peptide branch](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/msqrobsum__bugfix.R#L204-L215)

# Defects noticed

- The de_limpa help describes a protein-level ExpressionSet, but the quantification path accepts peptide-level intensities and maps them to proteins. [Help](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/de_limpa.Rd#L15-L21), [implementation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L279-L285).
- The de_msqrobsum_msqrob help describes a limma fit and eBayes coefficient, but the wrapper constructs random-effects formulas and dispatches to msqrobsum. [Help](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/de_msqrobsum_msqrob.Rd#L15-L24), [implementation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L421-L452).

# Not run

- No tool code, builds, examples or tests were run under the source-only review. Numerical results and edge-case behaviour were not verified at runtime.
- Dependency internals and dependency test suites were outside the pinned component. Calls to iq, DIA-NN, MSnbase and limpa were traced only at the msdap call sites.
- The accountable human, harness version, exact model ID and skill revision were not supplied in the available metadata.
