---
title: "proteopy — Summarisation: AI-assisted part review"
author: "Unspecified reviewer (AI-assisted, Codex version unspecified / GPT-6)"
date: 2026-07-19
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
  harness: "Codex (version unspecified)"
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: SUM-STD-DOC
      verdict: "✗"
      reason: "The API names the aggregations but supplies no primary reference or guidance on intensity scale and missing values. See 1."
    - criterion: SUM-UNB-LABELS
      verdict: "✓"
      reason: "The built-in aggregations group feature columns by protein ID and process each sample independently of condition. See 2."
    - criterion: SUM-PRV-LINK
      verdict: "✗"
      reason: "The protein-level output drops peptide IDs and stores no per-value contributor mapping. See 3."
    - criterion: SUM-STD-TEST
      verdict: "✗"
      reason: "No protein roll-up test was found for known values, a single peptide, empty input, or all-missing input. See 4."
  features:
    - label: "sum or top-N"
      status: "found"
      implementation: "proteopy.pp.quantify_proteins(func='sum' or 'max'); proteopy.pp.quantify_by_category(group_by='protein_id', proteodata_target_level='protein')"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L61-L75"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L466-L503"
    - label: "median polish or Tukey's median polish"
      status: "not found"
    - label: "MaxLFQ"
      status: "not found"
    - label: "robust linear model per protein"
      status: "not found"
    - label: "peptide-level model without summarisation"
      status: "unclear"
      implementation: "proteopy.tl.differential_abundance"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L240-L269"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L635-L663"
      note: "The routine can test peptide columns independently. I found no documented model that jointly fits peptide measurements for a protein."
  new_features:
    - label: "Per-sample median of peptide intensities"
      implementation: "proteopy.pp.quantify_proteins(func='median'); proteopy.pp.quantify_by_category(group_by='protein_id', proteodata_target_level='protein', func='median')"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L61-L71"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L483-L503"
  defects:
    - summary: "The func docstring omits 'mean', which the protein quantification dispatcher accepts."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L61-L75"
  not_run:
    - "Runtime behavior, notebook examples, and test outcomes were not checked because the review is source-only."
    - "The author accountable for the review and the Codex harness version were not supplied or independently verified."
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

qpda-review, from the local plugin.

# Method

- Components cloned: proteopy at `75b031b20837be74f75e3f2be47acb2148a52be7`. Git warned about the tag object during clone. The peeled tag and checked-out HEAD resolved to the same commit.
- Commands run:

  - ``cat .agents/skills/qpda-review/SKILL.md; ls -a`` (exit 0)
  - ``cat .agents/skills/qpda-review/references/report-template.md`` (exit 0)
  - ``rg -n -i 'summarisation|summarization' .agents/skills/qpda-review/references/partlist.md`` (exit 0)
  - ``git clone --depth 1 --branch v0.1.1 https://github.com/UKHD-NP/proteopy src/proteopy`` (exit 0)
  - ``git -C src/proteopy rev-parse HEAD`` (exit 0)
  - ``sed -n '135,165p' .agents/skills/qpda-review/references/partlist.md`` (exit 0)
  - ``rg --files src/proteopy`` (exit 0)
  - ``rg -in 'summari[sz]|maxlfq|top.?[n3]|median polish|directlfq' src/proteopy`` (exit 0)
  - ``head -30 harness.log`` (exit 0)
  - ``rg -in -M 230 'roll.?up|maxlfq|directlfq|median polish|summari[sz].{0,45}(protein|peptid|precursor)|(protein|peptid|precursor).{0,45}summari[sz]|peptide.level model|robust linear' src/proteopy`` (exit 0)
  - ``rg --files src/proteopy/tests`` (exit 0)
  - ``rg -n -A 4 'G1\.[03]|G5\.(4|8a|8c)' .agents/skills/qpda-review/references/standards/general.md`` (exit 0)
  - ``nl -ba src/proteopy/docs/sphinx/source/api/pp.rst`` (exit 0)
  - ``rg -n '^def |quantify_proteins|quantify_proteoforms' src/proteopy/proteopy/pp/quantification.py src/proteopy/tests/pp/test_quantification.py`` (exit 0)
  - ``rg -n -M 240 'quantify_proteins|quantify_proteoforms|top[-_ ]?[nN3]|[mM]edian [pP]olish|[Mm]ax[Ll][Ff][Qq]' src/proteopy/docs src/proteopy/README.md`` (exit 0)
  - ``nl -ba src/proteopy/proteopy/pp/__init__.py`` (exit 0)
  - ``rg -n 'def |peptid' src/proteopy/proteopy/tl/stat_tests.py`` (exit 0)
  - ``nl -ba src/proteopy/proteopy/pp/quantification.py`` (exit 0)
  - ``nl -ba src/proteopy/tests/pp/test_quantification.py`` (exit 0)
  - ``nl -ba src/proteopy/README.md`` (exit 0)
  - ``sed -n '60,79p;110,123p;484,503p;521,534p' .agents/skills/qpda-review/references/standards/general.md`` (exit 0)
  - ``git -C src/proteopy status --short`` (exit 0)
  - ``rg -n '^(class |    def test_)|quantify_by_category|quantify_proteins' src/proteopy/tests`` (exit 0)
  - ``sed -n '1,91p;401,465p' src/proteopy/proteopy/pp/quantification.py`` (exit 0)
  - ``rg -n -M 220 'protein level|quantify_proteoforms|median intensity|sum of|missing values' src/proteopy/docs/tutorials/bludau-2021_tissue-specific-proteoform-inference-across-five-mouse-organs.ipynb`` (exit 0)
  - ``sed -n '622,735p' src/proteopy/proteopy/tl/stat_tests.py`` (exit 0)
  - ``rg -in -M 220 'maxlfq|directlfq|median polish|rlm\(|huber|quantify_by_category|top-?n aggregation' src/proteopy`` (exit 0)
  - ``rg -n '^.{0,200}$' src/proteopy/proteopy/pp/quantification.py`` (exit 0)
  - ``rg -n '^(def differential_abundance|    Compares expression|        - ``|    group_by :|        Column in ``adata.obs`` containing group labels|    #|    for )' src/proteopy/proteopy/tl/stat_tests.py`` (exit 0)
  - ``rg -n -M 230 'quantif|Bludau' src/proteopy/docs/sphinx/source/references.bib src/proteopy/docs/tutorials/bludau-2021_tissue-specific-proteoform-inference-across-five-mouse-organs.ipynb`` (exit 0)
  - ``rg -n '^(class TestSummarizeModifications|    def test_(unmodified_peptide|aggregation_methods|all_nan_matrix))|from proteopy.pp' src/proteopy/tests/pp/test_quantification.py`` (exit 0)
  - ``git -C src/proteopy rev-parse 'v0.1.1^{commit}'`` (exit 0)
  - ``rg -n '.*' src/proteopy/proteopy/pp/quantification.py -m 90`` (exit 0)
  - ``sed -n '1900,1919p' src/proteopy/docs/tutorials/bludau-2021_tissue-specific-proteoform-inference-across-five-mouse-organs.ipynb`` (exit 0)
  - ``rg -n 'summarize_modifications|assert_allclose|assert.*np.isnan' src/proteopy/tests/pp/test_quantification.py`` (exit 0)
  - ``git -C src/proteopy config --get remote.origin.url`` (exit 0)
  - ``rg -n '^.{0,200}$' src/proteopy/proteopy/tl/stat_tests.py -g '*.py' -m 270`` (exit 0)
  - ``rg -n '^(    result = summarize_modifications|        result = summarize_modifications|        assert np.all|    def test_all_nan|    def test_unmodified)' src/proteopy/tests/pp/test_quantification.py`` (exit 0)
  - ``ruby -ryaml -rdate -e 'data = YAML.safe_load(File.read("report.md").split(/^---\s*$\n/)[1], permitted_classes: [Date]); abort unless data.fetch("qpda").fetch("features").size == 5 && data.fetch("qpda").fetch("verdicts").size == 4'`` (exit 0)
  - ``rg -n '^.{0,200}$' src/proteopy/proteopy/pp/quantification.py`` (exit 0, repeated to read the full relevant line range)
  - ``ruby -ryaml -rdate -e 'doc = File.read("report.md"); q = YAML.safe_load(doc.split(/^---\s*$\n/)[1], permitted_classes: [Date]).fetch("qpda"); part = File.read(".agents/skills/qpda-review/references/partlist.md").split("## Summarisation\n", 2)[1].split("\n## ", 2)[0]; labels = part.split("### Feature rows\n", 2)[1].scan(/^- (.+)$/).flatten; ids = part.scan(/^- (SUM-[A-Z-]+) /).flatten; abort unless labels == q["features"].map { |f| f["label"] } && ids == q["verdicts"].map { |v| v["criterion"] }; abort unless q["verdicts"].each_with_index.all? { |v,i| ["✓","✗","not claimed"].include?(v["verdict"]) && doc.include?("## #{i+1}. #{v["criterion"]}:") }; abort unless q["features"].all? { |f| f["status"] != "found" || %w[implementation evidence documentation].all? { |k| f.key?(k) } }; abort unless (labels & q["new_features"].map { |f| f["label"] }).empty?; c = q["components"].first; prefix = c["repository"] + "/blob/" + c["commit"] + "/"; doc.scan(/https:\/\/github\.com\/UKHD-NP\/proteopy\/blob\/[^\s)"]+/).each { |url| abort unless url.start_with?(prefix); path, first, last = url.delete_prefix(prefix).match(/\A(.+)#L(\d+)-L(\d+)\z/).captures; abort unless first.to_i <= last.to_i && last.to_i <= File.readlines("src/proteopy/" + path).size }'`` (exit 0)

- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

ProteoPy v0.1.1 summarises peptide intensities into protein abundances with per-sample sum, maximum and median aggregations. The built-in roll-up meets the criterion on group labels and falls short on method documentation, contributor provenance and test coverage.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| SUM-STD-DOC | ✗ | The API names the aggregations but supplies no primary reference or guidance on intensity scale and missing values. See 1. |
| SUM-UNB-LABELS | ✓ | The built-in aggregations group feature columns by protein ID and process each sample independently of condition. See 2. |
| SUM-PRV-LINK | ✗ | The protein-level output drops peptide IDs and stores no per-value contributor mapping. See 3. |
| SUM-STD-TEST | ✗ | No protein roll-up test was found for known values, a single peptide, empty input, or all-missing input. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| sum or top-N | found | [`proteopy.pp.quantify_proteins`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L522-L558) and [`proteopy.pp.quantify_by_category`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L518-L551) support [`func="sum"` and `func="max"` (top one)](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L61-L75). [Documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L466-L503) |
| median polish or Tukey's median polish | not found | |
| MaxLFQ | not found | |
| robust linear model per protein | not found | |
| peptide-level model without summarisation | unclear | [`proteopy.tl.differential_abundance`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L635-L663) offers tests on individual peptide columns. I found no documented model that jointly fits peptide measurements for a protein. |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| Per-sample median of peptide intensities | [`proteopy.pp.quantify_proteins(func="median")`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L554-L558) uses the [grouped median](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L61-L71). [Documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L483-L503) |

# Details

## 1. SUM-STD-DOC: References and assumptions

The API lists protein quantification and the implementation docstring defines the input matrix, protein grouping column, selectable layer and aggregation names. It does not explain which intensity scale to use or how missing peptide values enter the calculation. For example, the sum uses `min_count=1`, which the API does not describe. The primary paper cited in the README is for COPF proteoform inference. I found no primary reference identified for the documented protein aggregation methods. The documentation falls short of G1.0 and G1.3.

- [Quantification API](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/pp.rst#L41-L51)
- [Roll-up docstring](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L466-L517)
- [Aggregation dispatch](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L61-L77)
- [README citations](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L164-L184)

## 2. SUM-UNB-LABELS: Sample group labels

The protein wrapper defaults to `adata.var["protein_id"]`. The function takes values from `X` or a selected layer, transposes the sample-by-feature matrix and groups its feature rows by protein ID. The built-in reducers operate over each group independently for each sample. The signature accepts no condition or contrast parameter. Observation metadata is copied to the result. A supplied callable operates through the grouped aggregation interface and falls outside the judgment on the built-ins.

- [Signature and grouping parameter](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L466-L493)
- [Matrix aggregation and protein wrapper](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L522-L558)
- [Aggregation dispatch](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L61-L89)
- [Observation metadata in the result](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L27-L58)

## 3. SUM-PRV-LINK: Contributor identity

The function collapses feature metadata to one row per protein by joining unique annotation values. Protein output explicitly drops the `peptide_id` column. The new AnnData contains the aggregated matrix and metadata, with no mapping created from individual sample–protein values to their contributing input features. A duplicate identifier stored in a custom metadata column can survive as a protein-wide list, which cannot identify which peptide supplied a maximum or which peptides contributed nonmissing values in a particular sample.

- [Feature metadata aggregation and target-level conversion](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L418-L453)
- [Documented removal of peptide IDs](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L494-L507)
- [AnnData construction](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L27-L58)

## 4. SUM-STD-TEST: Known results and edge cases

I searched the test suite for the protein quantification entry points and read the quantification tests. The fixed expected values, single-peptide case and all-missing checks in that file call `summarize_modifications`, whose output remains at stripped peptide-sequence level. These assertions do not cover protein roll-up. I found no assertions for protein quantification against fixed results or for single-peptide, empty or all-missing input under G5.4, G5.8a and G5.8c.

- [Protein quantification entry point](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L554-L558)
- [Single-peptide and fixed-value tests for modification summarisation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_quantification.py#L124-L169)
- [All-missing tests for modification summarisation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_quantification.py#L998-L1024)
- [Modification summarisation scope](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L685-L702)

# Defects noticed

- The func docstring omits 'mean', which the protein quantification dispatcher accepts. [Documented choices](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L489-L493), [implemented choices](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L61-L75).

# Not run

- Runtime behavior, notebook examples, and test outcomes were not checked because the review is source-only.
- The author accountable for the review and the Codex harness version were not supplied or independently verified.
