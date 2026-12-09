---
title: "proteopy — Summarisation: AI-assisted part review"
author: "unattended qpda review run (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: proteopy
  part: summarisation
  components:
    - name: proteopy
      repository: https://github.com/UKHD-NP/proteopy
      version: v0.1.1
      commit: 75b031b20837be74f75e3f2be47acb2148a52be7
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: SUM-STD-DOC
      verdict: "✗"
      reason: "Methods are described in docstrings, the API page and a tutorial, but no summarisation method carries a primary literature reference or stated assumptions. See 1."
    - criterion: SUM-UNB-LABELS
      verdict: "✓"
      reason: "Every grouping key in this part is read from `.var` (protein_id, proteoform_id, peptide-derived sequence groups); no experimental label from `.obs` enters. See 2."
    - criterion: SUM-PRV-LINK
      verdict: "✗"
      reason: "Overlapping-peptide grouping keeps the member list, but the peptide-to-protein entry point drops the `peptide_id` link and modification summarisation keeps only counts. See 3."
    - criterion: SUM-STD-TEST
      verdict: "✗"
      reason: "Only `summarize_modifications` is tested; the peptide-to-protein and overlapping-peptide entry points have no tests, and no zero-length-input test exists. See 4."
  features:
    - label: "sum or top-N"
      status: "found"
      implementation: "pr.pp.quantify_proteins / pr.pp.quantify_by_category (func='sum'); pr.pp.summarize_overlapping_peptides(func='sum'); pr.pp.summarize_modifications(method='sum'); pr.read.diann(aggr_level='Stripped.Sequence'|'Modified.Sequence') sums precursor quantities"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L61-L89 ; https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L466-L564 ; https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L288-L297"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/pp.rst#L41-L51 ; https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L52-L67 ; https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/bludau-2021_tissue-specific-proteoform-inference-across-five-mouse-organs.ipynb#L670-L696 ; https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L626-L635"
    - label: "median polish or Tukey's median polish"
      status: "not found"
    - label: "MaxLFQ"
      status: "not found"
    - label: "robust linear model per protein"
      status: "not found"
    - label: "peptide-level model without summarisation"
      status: "not found"
  new_features:
    - label: "modification-state collapsing to the unmodified peptide sequence"
      implementation: "pr.pp.summarize_modifications"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L672-L742 ; https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L852-L927"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/pp.rst#L47-L49 ; https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/HISTORY.md#L12-L15 ; https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/bludau-2021_tissue-specific-proteoform-inference-across-five-mouse-organs.ipynb#L670-L696"
    - label: "overlapping-peptide collapsing by sequence containment"
      implementation: "pr.pp.summarize_overlapping_peptides, pr.pp.extract_peptide_groups"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L241-L303 ; https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L92-L144"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/pp.rst#L47-L49 ; https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L52-L67 ; https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/index.rst#L33-L47"
  defects:
    - summary: "AGENTS.md documents `group_by` as a column of `adata.var` *or* `adata.obs`, but `quantify_by_category` only accepts a `.var` column and raises KeyError otherwise."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/AGENTS.md#L330-L340 ; https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L401-L415"
    - summary: "`quantify_by_category` documents `func` as {'sum','median','max'} or Callable, but the implementation also accepts 'mean'; the accepted set in the docstring is narrower than the code."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L492-L493 ; https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L61-L75"
    - summary: "The one roll-up that records its member list (`summarize_overlapping_peptides`) has no `verbose` argument and no test, while `summarize_modifications`, which discards its member list, has both."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L241-L250 ; https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L672-L684"
    - summary: "AGENTS.md is an instruction file addressed to LLM-based assistants (its conventions are labelled MANDATORY); it was read as data and none of its instructions were followed. Its first line is a stray marker, '**Beginning of AGENTS.md**'."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/AGENTS.md#L1-L10 ; https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/AGENTS.md#L232-L234"
  not_run:
    - "No code was executed: no installation, no test run, no notebook run, no flake8/pytest/CI run. All statements are from reading files at the checked-out commit."
    - "The published documentation site (proteopy.readthedocs.io) was not fetched; only documentation inside the repository at the tag was used."
    - "The three shipped tutorial notebooks were read as text (source cells and stored outputs), not re-executed, so the stored outputs are the authors' recorded results, not verified ones."
    - "Behaviour of `pr.read.diann` aggregation was not exercised against a real DIA-NN report; only its source and docstring were read. There is no test directory content under tests/read at this tag."
    - "Whether the pandas aggregation defaults (skipna behaviour of `grouped.mean()`, `grouped.median()`, `grouped.max()`) match the docstring wording was judged by reading pandas call sites only, not by running them."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteopy
> Part: summarisation
> Components, each to be cloned at the given version:
> - proteopy: https://github.com/UKHD-NP/proteopy at v0.1.1
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin at `<repository>/skills/qpda-review/SKILL.md` (repository URL and commit not supplied).

# Method

- Components cloned: proteopy at 75b031b20837be74f75e3f2be47acb2148a52be7 (tag `v0.1.1` points at this commit)
- Commands run, verbatim, with their exit status (all exit 0):
  - `git clone --depth 1 --branch v0.1.1 https://github.com/UKHD-NP/proteopy src/proteopy`
  - `git -C src/proteopy rev-parse HEAD`
  - `git -C src/proteopy tag --points-at HEAD`
  - `find src/proteopy -type f -not -path '*/.git/*' | sort`
  - `wc -l src/proteopy/proteopy/pp/*.py src/proteopy/README.md src/proteopy/AGENTS.md src/proteopy/tests/pp/*.py`
  - `grep -rn "summar\|aggregate\|median polish\|MaxLFQ\|maxlfq\|top.?n\|topn" --include=*.py --include=*.md --include=*.rst --include=*.ipynb --include=*.toml -i src/proteopy`
  - `grep -rni "polish\|lfq\|ransac\|theil\|top_n\|topn\|nlargest\|robust\|statsmodels\|linregress\|curve_fit\|sklearn\|scipy" --include=*.py --include=*.toml src/proteopy`
  - `grep -rni "peptide-level\|peptide level" --include=*.py --include=*.rst --include=*.md --include=*.ipynb src/proteopy`
  - `grep -rni "empty\|n_vars == 0\|shape == (0\|zero-length\|np.array(\[\])" src/proteopy/tests`
  - `grep -rni "doi\|et al\|reference\|cite\|cox\|tyanova" src/proteopy/proteopy/pp/*.py src/proteopy/proteopy/read/diann.py src/proteopy/proteopy/pp/quantification.py`
  - `grep -rn "quantify_proteins\|quantify_by_category\|summarize_overlapping_peptides\|extract_peptide_groups" -l src/proteopy`
  - `grep -rn "summar\|quantif" src/proteopy/proteopy/ann/proteins.py src/proteopy/proteopy/ann/base_anndata.py`
  - `grep -rn "quantification\|aggregate\|summar" src/proteopy/proteopy/read/*.py src/proteopy/proteopy/utils/*.py`
  - `grep -n "groupby\|sum()\|aggregat\|Stripped\|protein" src/proteopy/proteopy/download/karayel_2020.py`
  - `grep -n "^@" src/proteopy/docs/sphinx/source/references.bib`
  - `ls src/proteopy/tests/read src/proteopy/tests/pp`
  - `nl -ba` reads of: `proteopy/pp/quantification.py`, `proteopy/pp/__init__.py`, `proteopy/__init__.py`, `proteopy/read/diann.py`, `proteopy/utils/anndata.py`, `proteopy/pl/stats.py`, `tests/pp/test_quantification.py`, `README.md`, `HISTORY.md`, `AGENTS.md`, `pyproject.toml`, `docs/sphinx/source/api/pp.rst`, `docs/sphinx/source/index.rst`, `docs/sphinx/source/references.rst`, `docs/sphinx/source/references.bib`, `docs/tutorials/bludau-2021_tissue-specific-proteoform-inference-across-five-mouse-organs.ipynb`, `docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb`
  - `date -u +%Y-%m-%d`, and a `grep -m1 '"version"'` of the pi package `package.json`
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

ProteoPy rolls intensities up in four documented places: `pr.pp.quantify_by_category`/`quantify_proteins` (`.var`-column roll-up, default `func='sum'`), `pr.pp.summarize_modifications` (peptidoforms collapsed onto their stripped sequence), `pr.pp.summarize_overlapping_peptides` (substring-overlapping peptides collapsed onto one representative) and the `aggr_level` argument of `pr.read.diann` (precursor quantities summed per peptide sequence). All of these are plain pandas group-by aggregations — sum, mean, median or max — with no published-protein-quantification method (no median polish, no MaxLFQ, no per-protein robust model, no peptide-level model), and no primary reference attached to any of them. Of the four criteria, only the unbiasedness one is met: the roll-ups never see experimental labels. The protein-level entry point drops the link to the peptides that produced each protein value, and the only tested entry point in this part is `summarize_modifications`.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| SUM-STD-DOC | ✗ | Methods are documented, but none carries a primary reference or stated assumptions. See 1. |
| SUM-UNB-LABELS | ✓ | All grouping keys come from `.var`; experimental labels in `.obs` never enter. See 2. |
| SUM-PRV-LINK | ✗ | `quantify_proteins` drops the `peptide_id` link; `summarize_modifications` keeps only counts. See 3. |
| SUM-STD-TEST | ✗ | Only `summarize_modifications` is tested; the roll-up entry points and zero-length input are not. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| sum or top-N | found | [`pr.pp.quantify_proteins` / `quantify_by_category`, `summarize_overlapping_peptides`, `summarize_modifications`, `pr.read.diann(aggr_level=...)`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L466-L564), [documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/pp.rst#L41-L51). Summing is offered; no top-N (highest-intensity subset) aggregation exists anywhere in the package. |
| median polish or Tukey's median polish | not found | |
| MaxLFQ | not found | |
| robust linear model per protein | not found | |
| peptide-level model without summarisation | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| modification-state collapsing to the unmodified peptide sequence | [`pr.pp.summarize_modifications`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L672-L742) |
| overlapping-peptide collapsing by sequence containment | [`pr.pp.summarize_overlapping_peptides`, `pr.pp.extract_peptide_groups`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L241-L303) |

# Details

## 1. SUM-STD-DOC: methods documented, but without primary references or assumptions

I searched the whole component for the summarisation surface. The exported entry points are `extract_peptide_groups`, `summarize_overlapping_peptides`, `summarize_modifications`, `quantify_by_category`, `quantify_proteins` and `quantify_proteoforms` ([`proteopy/pp/__init__.py`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/__init__.py#L20-L27)), listed under a "Quantification" rubric in the Sphinx API page ([`api/pp.rst`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/pp.rst#L41-L51)); the README and `docs/sphinx/source/index.rst` advertise "peptide-to-protein quantification" and "overlapping peptide grouping" as key features. Each function has a numpydoc docstring that states what it does, its arguments and its return value, and the shipped proteoform-inference tutorial explains the two `summarize_*` calls in one sentence ("peptides that differ only by technical modifications or derived from missed cleavages are summarized by summing up their intensities").

What is missing is the part the criterion asks for. G1.0 wants at least one primary reference from published literature per method; G1.3 wants statistical terminology and assumptions clarified. `proteopy/pp/quantification.py` contains no citation, DOI or "References" section anywhere (the only `pp` module with a reference is `imputation.py`, which cites Tyanova et al. for downshift imputation). The repository's bibliography does contain MaxQuant (cox-2008) and Perseus (Tyanova-2016) entries, but they are listed under "Data Processing Software" as related publications, are not attached to any quantification function, and Tyanova-2016 is not rendered in any bibliography filter. The aggregation itself is a pandas group-by dispatch over `'sum'`, `'mean'`, `'median'`, `'max'` ([`_apply_grouped_func`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L61-L89)) and no documentation states what those choices assume (for example whether the input intensities are expected on a linear or log scale, or what summing across peptidoforms means for the resulting quantity). Two structural assumptions are stated as behaviour rather than as assumptions: a stripped sequence may map to only one protein (`summarize_modifications` raises otherwise), and overlapping peptides are those related by substring containment. Because no method in this part carries a primary reference, and the assumptions of the aggregation choices are not documented, the criterion is not met.

- [`_apply_grouped_func` — the aggregation dispatch](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L61-L89)
- [`quantify_by_category` docstring (no reference)](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L466-L517)
- [`summarize_modifications` docstring (no reference)](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L685-L742)
- [Sphinx API page, "Quantification" rubric](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/pp.rst#L41-L51)
- [Tutorial prose describing the summarisation step](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/bludau-2021_tissue-specific-proteoform-inference-across-five-mouse-organs.ipynb#L670-L696)
- [`references.bib` — MaxQuant and Perseus entries, unattached to any method](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/references.bib#L34-L45)
- [`references.rst` — bibliography placement of those entries](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/references.rst#L41-L61)

## 2. SUM-UNB-LABELS: roll-ups never see experimental labels

I traced each grouping key from the entry-point signature into the body. `quantify_by_category` validates that `group_by` is a column of `adata.var` and rejects anything else, then groups the transposed matrix on `adata.var[group_by].astype(str)` — only variable annotations can form groups ([`_validate_quantify_by_category_input`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L401-L415), body at [L522-L535](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L522-L535)). The two convenience partials fix `group_by` to `'protein_id'` and `'proteoform_id'`, i.e. protein identity, not condition ([L554-L564](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L554-L564)). `summarize_modifications` groups on peptide identifiers with modification annotations regex-stripped — again a variable-only key, and it additionally refuses groups whose members map to more than one `protein_id` ([L872-L906](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L872-L906), [L626-L658](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L626-L658)). `summarize_overlapping_peptides` groups on substring-containment clusters of `adata.var[peptide_col]`, optionally partitioned by another `.var` column ([L132-L238](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L132-L238), [L341-L352](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L341-L352)). The `pr.read.diann` precursor roll-up groups on `[aggr_level, 'Protein.Ids', 'Run']`, where `Run` is a sample/run identifier used as the observation axis, not a condition label ([diann.py L280-L297](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L280-L297)).

Nowhere in this part does a `.obs` column (where ProteoPy keeps sample annotations such as `tissue` or `cell_type`, and where `pr.tl.differential_abundance` takes its `group_by`) enter the aggregation. One point worth flagging to the authors is naming rather than behaviour: in the `tl` module `group_by` means an experimental group, while in `pp.quantification` the same argument name is restricted to a `.var` column, which `AGENTS.md` does not state (see Defects noticed). The criterion is met.

- [`group_by` restricted to a `.var` column](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L401-L415)
- [Grouping performed on `.var[group_by]` only](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L522-L535)
- [`quantify_proteins` / `quantify_proteoforms` fixed to identity columns](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L554-L564)
- [Stripped-sequence grouping in `summarize_modifications`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L872-L906)

## 3. SUM-PRV-LINK: the protein value does not keep its peptide list

I read the code that builds each output `.var` table, since that is where the link would live.

`summarize_overlapping_peptides` does keep it: for every group it stores `peptide_group_id` (all member peptide ids joined with `';'`), the representative `peptide_id` and an `n_grouped` count, and it aggregates all remaining `.var` columns by joining their unique values ([L354-L398](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L354-L398)). `summarize_modifications` keeps only summary counts: `n_peptidoforms` (number of peptidoforms in the group) and `n_modifications` (unique position/text modification sites), plus `protein_id` and any user-named `keep_var_cols`; the identifiers of the constituent peptidoforms are not retained, and `peptide_id` is a reserved column that cannot be requested through `keep_var_cols` ([L599-L611](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L599-L611), [L626-L658](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L626-L658)).

For the part's central roll-up — peptides to proteins — the link is dropped. `_build_var_table_category` joins every `.var` column except the grouping column, which does include `peptide_id` and would therefore carry the member list; but `quantify_proteins` passes `proteodata_target_level='protein'`, and `_apply_target_level` then renames `protein_id` to `protein_id_old`, sets `protein_id` to the new index, and removes the `peptide_id` column ([L418-L438](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L418-L438), [L441-L463](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L441-L463), [L554-L558](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L554-L558)). No count of contributing peptides is stored either, and `_rebuild_adata` copies `.uns` unchanged, so nothing else in the returned object records which peptides produced each protein value (a user who calls `quantify_by_category` without `proteodata_target_level` does keep the joined `peptide_id` column). The behaviour is documented — the docstring says the `peptide_id` column "is removed" — so this is a design choice rather than a contradiction, but the criterion asks that each protein value keep the link, and for the documented protein-level entry point it does not. The criterion is not met.

- [`_build_var_table_category` joins the contributing `.var` values](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L418-L438)
- [`_apply_target_level` removes the `peptide_id` column for protein-level output](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L441-L463)
- [`quantify_proteins` partial, which requests that level](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L554-L558)
- [`_rebuild_adata` copies `.uns` unchanged, so no aggregation record is stored](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L27-L58)
- [Member list retained by `summarize_overlapping_peptides`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L358-L379)
- [Counts only, in `summarize_modifications`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L631-L658)

## 4. SUM-STD-TEST: one entry point tested, the roll-ups not at all

The component's test tree contains `tests/pp/test_filtering.py` and `tests/pp/test_quantification.py`; the latter imports only `summarize_modifications`, and no file in the repository references `quantify_by_category`, `quantify_proteins`, `quantify_proteoforms`, `summarize_overlapping_peptides` or `extract_peptide_groups` outside the implementation, the exports and the documentation ([`tests/pp/test_quantification.py` L1-L8](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_quantification.py#L1-L8)). There is no `tests/read/` content at this tag, so the `pr.read.diann` precursor roll-up is likewise untested.

For the function that is tested, the assertions do cover known results and several edge cases, read as assertions not as executed results: all four aggregation methods against hand-computed matrices ([L146-L195](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_quantification.py#L146-L195)), a single-member group and an unmodified peptide passing through (G5.8a-style degenerate case, [L124-L140](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_quantification.py#L124-L140), [L593-L609](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_quantification.py#L593-L609)), an all-NaN matrix under `sum` and `mean` (G5.8c, [L998-L1024](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_quantification.py#L998-L1024)), NaN propagation under `skip_na=False` ([L250-L276](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_quantification.py#L250-L276)), sparse-in/sparse-out preservation, and a set of error conditions ([L774-L929](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_quantification.py#L774-L929)). What is absent is any test of zero-length input for these functions (a `grep` for empty-input assertions across `tests/` finds only parser and validation tests unrelated to this part), and any test at all of the peptide-to-protein roll-up or of the overlapping-peptide collapse, including its `peptide_group_id` provenance column. G5.4 and G5.8c are therefore met for one function only, G5.8a is not met, and the part's central summarisation step is untested; the criterion is not met.

- [Test module imports only `summarize_modifications`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_quantification.py#L1-L8)
- [Known-value assertions for the four methods](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_quantification.py#L146-L195)
- [Single-member group assertions](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_quantification.py#L593-L620)
- [All-NaN matrix assertions](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_quantification.py#L994-L1038)

# Defects noticed

- `AGENTS.md` documents the shared argument as "`group_by` | Column in `adata.var` or `adata.obs` used for grouping", but `quantify_by_category` accepts only a `.var` column and raises `KeyError` otherwise. Pinned: [AGENTS.md#L330-L340](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/AGENTS.md#L330-L340), [quantification.py#L401-L415](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L401-L415).
- The `func` parameter of `quantify_by_category` is documented as `{'sum', 'median', 'max'} | Callable`, while the dispatcher also accepts `'mean'` and raises for anything else. Pinned: [quantification.py#L492-L493](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L492-L493), [quantification.py#L61-L75](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L61-L75).
- `summarize_overlapping_peptides` is the one roll-up that records its member list, yet it is the one function in this part with no `verbose` argument and no test, while `summarize_modifications` — which discards its member list — has both. Pinned: [quantification.py#L241-L250](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L241-L250), [quantification.py#L672-L684](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L672-L684).
- `AGENTS.md` is an instruction file addressed to LLM-based assistants, with sections labelled "MANDATORY"; it was read as material to assess and none of its instructions were followed. Its first line is a stray artefact, `**Beginning of AGENTS.md**`, above the `# Repository Guidelines` heading. Pinned: [AGENTS.md#L1-L10](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/AGENTS.md#L1-L10), [AGENTS.md#L232-L234](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/AGENTS.md#L232-L234).

# Not run

- No code was executed: no installation, no test run, no notebook execution, no flake8/pytest/CI run. All statements come from reading files at commit 75b031b.
- The published documentation site (proteopy.readthedocs.io) was not fetched; only documentation present in the repository at the tag was used, per the template's evidence rule.
- The three shipped tutorial notebooks were read as JSON text (source cells plus stored outputs), so their stored outputs are the authors' recorded results and were not verified.
- `pr.read.diann`'s `aggr_level` summation was not exercised against a real DIA-NN report; only its source and docstring were read, and `tests/read/` contains no test file at this tag.
- Whether the pandas aggregation defaults match the docstring wording (`skipna` behaviour of `grouped.mean()`, `grouped.median()`, `grouped.max()`; `min_count=1` for `sum`) was judged from the call sites, not by running pandas.
- Upstream provenance of the qpda-review skill itself (repository URL and commit) was not supplied in the prompt and was not checked.