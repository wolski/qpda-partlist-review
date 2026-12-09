---
title: "proteobridge — Filtering: AI-assisted part review"
author: "Accountable reviewer unspecified (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: proteobridge
  part: filtering
  components:
    - name: apb2
      repository: https://github.com/anndata-omics-bridge/apb2
      version: 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17
      commit: 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17
    - name: apb-fasta
      repository: https://github.com/anndata-omics-bridge/apb-fasta
      version: 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca
      commit: 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca
    - name: apb-catalog
      repository: https://github.com/anndata-omics-bridge/apb-catalog
      version: 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
      commit: 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
  harness: "Codex (version unavailable)"
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: FLT-STD-DOC
      verdict: "✓"
      reason: "The documentation describes the selection rules, which use direct predicates or ranking of inputs. See 1."
    - criterion: FLT-UNB-LABELS
      verdict: "✓"
      reason: "The built-in rules use sample identities, a Boolean inclusion field, mapping flags, key completeness or relative rank without evaluating experimental groups. See 2."
    - criterion: FLT-PRV-RECORD
      verdict: "✗"
      reason: "The output includes matching and conversion diagnostics but lacks a recoverable record of each removal and its rule. See 3."
    - criterion: FLT-STD-TEST
      verdict: "✗"
      reason: "Fixed-result tests and some boundary cases are present, with gaps in zero-length and all-missing coverage across the filters. See 4."
  features:
    - label: filter by q-value or score
      status: "not found"
    - label: filter by number of peptides per protein
      status: "not found"
    - label: filter by detection count across all samples
      status: "not found"
    - label: filter by detection count per group
      status: "not found"
  new_features:
    - label: "sample allowlist and Boolean inclusion"
      implementation: "apb2 annotate --unmatched drop [--include COLUMN], AnnotationCompiler(unmatched=\"drop\", include=...)"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/annotation/application/policies.py#L58-L110"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/sample_annotation.md#L23-L35"
    - label: "exclusion of ambiguously mapped peaks"
      implementation: "apb2 convert with MetaMorpheus or WOMBAT-P preparation"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/joins/metamorpheus.py#L21-L29"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/rule-based.md#L26-L28"
    - label: "exclusion of random-retention-time match-between-runs peaks"
      implementation: "apb2 convert with MetaMorpheus preparation"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/joins/metamorpheus.py#L21-L29"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/rule-based.md#L26-L26"
    - label: "exclusion of incomplete feature or sample identifiers"
      implementation: "apb2 convert with canonical axis keys"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/parser.py#L390-L403"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/rule-coverage.md#L27-L32"
    - label: "selection of the best-scoring assignment per feature"
      implementation: "apb2 convert with rank_rows, including MSAngel and ProlineStudio"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/decomposition.py#L173-L206"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/rule-based.md#L227-L229"
    - label: "selection of the best-ranked row per repeated measurement"
      implementation: "apb2 convert with measurements.repeated_cells.mode = keep_best"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/duplicates.py#L186-L203"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/rule-coverage.md#L38-L43"
  defects:
    - summary: "The MetaMorpheus guide attributes numeric casting to the preparation hook, whose output retains peak intensity as text."
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_joins.py#L149-L167"
    - summary: "apb2's repository contains agent-directed instructions to read an external local style file."
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/AGENTS.md#L142-L142"
    - summary: "apb-fasta's repository contains agent-directed instructions to read an external local style file."
      evidence: "https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/AGENTS.md#L39-L39"
    - summary: "apb-catalog's repository contains agent-directed instructions to read an external local style file."
      evidence: "https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/AGENTS.md#L85-L85"
  not_run:
    - "Runtime behavior and test results were not checked because the review is source-only. No tool code, tests, scripts, examples, or builds were run."
    - "The harness version and the skill's source commit were unavailable in the review context."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteobridge
> Part: filtering
> Components, each to be cloned at the given version:
> - apb2: https://github.com/anndata-omics-bridge/apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17
> - apb-fasta: https://github.com/anndata-omics-bridge/apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca
> - apb-catalog: https://github.com/anndata-omics-bridge/apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin.

# Method

- Components cloned: apb2 at `5d66eaa34d14fdcaf41c24f6d0b52debf821dd17`, apb-fasta at `2581d05ed7ca405c5a1bdfb0ea76614c36b63fca`, apb-catalog at `3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc`.
- Commands run, verbatim, with their exit status
  - `cat .agents/skills/qpda-review/SKILL.md; ls -a` — exit 0
  - `cat .agents/skills/qpda-review/references/report-template.md` — exit 0
  - `rg -n -i filtering .agents/skills/qpda-review/references/partlist.md` — exit 0
  - `git init -q src/apb2` — exit 0
  - `git init -q src/apb-fasta` — exit 0
  - `git init -q src/apb-catalog` — exit 0
  - `sed -n '33,62p' .agents/skills/qpda-review/references/partlist.md` — exit 0
  - `head -35 harness.log` — exit 0
  - `git -C src/apb2 fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb2 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17` — exit 0
  - `git -C src/apb-fasta fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-fasta 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca` — exit 0
  - `git -C src/apb-catalog fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-catalog 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc` — exit 0
  - `rg -n 'G1\.0|G1\.3|G5\.4|G5\.8' .agents/skills/qpda-review/references/standards/general.md` — exit 0
  - `git -C src/apb-fasta checkout -q --detach FETCH_HEAD` — exit 0
  - `git -C src/apb-catalog checkout -q --detach FETCH_HEAD` — exit 0
  - `git -C src/apb2 checkout -q --detach FETCH_HEAD` — exit 0
  - `sed -n '60,65p;110,116p;484,499p;526,534p' .agents/skills/qpda-review/references/standards/general.md` — exit 0
  - `rg --files src` — exit 0
  - `git -C src/apb-fasta rev-parse HEAD` — exit 0
  - `git -C src/apb-catalog rev-parse HEAD` — exit 0
  - `git -C src/apb2 rev-parse HEAD` — exit 0
  - `rg -il 'q.?value|filter|contaminant|decoy|detection count|min.?peptide|completeness' src -g '!*.lock' -g '!*.ipynb'` — exit 0
  - `rg -n -i 'filter|threshold' src/apb-catalog -g '*.py' -g '*.md' -m 3` — exit 0
  - `rg -n 'dropna|drop_uninformative|row_filter|filter_rows|filter_values|exclude' src/apb2/src -g '*.py' -m 5` — exit 0
  - `rg -n -i '"(filter|exclude|predicate|threshold)[^"]*"\s*:' src/apb2/src -g rules.json -m 4` — exit 1
  - `rg -n -i 'filter|uninformative|all.missing|drop' src/apb2/docs -m 12` — exit 0
  - `rg -n -i 'filter|drop|threshold' src/apb-fasta -g '*.py' -g '*.md' -m 5` — exit 0
  - `rg -n -i 'rank_rows|q.?value|keep_best' src/apb2/docs/rule-coverage.md src/apb2/docs/rule-based.md` — exit 0
  - `nl -ba src/apb2/src/apb2/annotation/application/policies.py` — exit 0
  - `rg -n '"rank_rows"|"keep_best"' src/apb2/src/apb2/parserV2/vendor_parse_rules/documents -g rules.json` — exit 0
  - `rg -n 'def |filter\(|provenance|nrows|dropped' src/apb2/src/apb2/parserV2/joins/{metamorpheus,wombat,alphadia,maxquant}.py` — exit 0
  - `rg -n 'rank_rows|unmatched="drop"|include=|ambiguous|random.RT|incomplete.*key' src/apb2/tests -g 'test*.py' -m 5` — exit 0
  - `rg -n 'def |include|unmatched|metadata' src/apb2/src/apb2/annotation/compiler.py` — exit 0
  - `rg -n 'def test_|include|no observations' src/apb2/tests/annotation/test_annotation.py -m 100` — exit 0
  - `rg -n 'keep_best|def ' src/apb2/src/apb2/parserV2/parse_quant/duplicates.py` — exit 0
  - `rg -n 'def |q.value|fdr' src/apb-catalog/src/apb_catalog/api.py -m 25` — exit 1
  - `rg -n 'def |left|varm|replace' src/apb-fasta/src/apb_fasta/integration.py -m 30` — exit 0
  - `rg -n 'rank_rows|ranked|with_valid|valid_key|incomplete' src/apb2/src/apb2/parserV2/parse_quant/{parser,decomposition}.py` — exit 0
  - `rg -n -i 'filter|drop|q.?value|score|peptide' src/apb2/docs/rule-coverage.md` — exit 0
  - `rg -n -i 'agent|claude|codex|reviewer' src/{apb2,apb-catalog,apb-fasta}/AGENTS.md -m 6` — exit 0
  - `rg -n -A17 '^    def ranked|^    def resolve' src/apb2/src/apb2/parserV2/parse_quant/duplicates.py -m 5` — exit 0
  - `rg -n -A32 '^class Best|^    def select\(' src/apb2/src/apb2/parserV2/parse_quant/decomposition.py` — exit 0
  - `rg -n -A27 'def _final_axis|def _place|is_not_null\(\)' src/apb2/src/apb2/parserV2/parse_quant/parser.py -m 5` — exit 0
  - `rg -n -A23 'def test_an_incomplete_final_key' src/apb2/tests/parserV2/test_parser.py` — exit 0
  - `rg -n -A9 -B2 'rank_rows=' src/apb2/tests/parserV2/test_facade.py` — exit 0
  - `rg -n -A25 'def test_metamorpheus_drops|def test_.*wombat' src/apb2/tests/parserV2/test_joins.py` — exit 0
  - `rg -n -A20 'def test_drop_and_boolean|def test_boolean_selection|def test_prolfquapp_parser_does_not' src/apb2/tests/annotation/test_annotation.py` — exit 0
  - `rg -n 'def test_|all.missing|empty' src/apb2/tests/parserV2/test_duplicates.py -m 45` — exit 0
  - `rg -n -i 'detection count|at least .*samples|min(imum)?.{0,12}peptide|q.?value.{0,20}threshold|threshold.{0,20}q.?value|decoy.*(filter|drop)|contaminant.*(filter|drop)' src -g '*.md' -g '*.py' -m 4` — exit 0
  - `rg -n '^' src/apb2/docs/rule-coverage.md -m 55` — exit 0
  - `rg -n -A34 'def test_an_incomplete_final_key' src/apb2/tests/parserV2/test_parser.py` — exit 0
  - `rg -n -A8 -B5 'valid =|_valid_final_key_rows\(' src/apb2/src/apb2/parserV2/parse_quant/parser.py` — exit 0
  - `rg -n -A10 'def test_keep_best_prefers|def test_every_resolving_policy' src/apb2/tests/parserV2/test_duplicates.py` — exit 0
  - `rg -n -A22 '^def join' src/apb2/src/apb2/parserV2/joins/metamorpheus.py src/apb2/src/apb2/parserV2/joins/wombat.py` — exit 0
  - `rg -n '^' src/apb2/docs/sample_annotation.md -m 75` — exit 0
  - `rg -n '^' src/apb-catalog/docs/index.md -m 37` — exit 0
  - `rg -n -A8 -B2 'min_peptides_protein' src/apb-catalog/docs/exporters.md` — exit 0
  - `rg -n -A10 -B3 '^def apply_peptide_matches|^def apply_protein_group_matches' src/apb-fasta/src/apb_fasta/integration.py` — exit 0
  - `rg -n 'def .*annotate|record_annotation_provenance|"include"|"unmatched"' src/apb2/src/apb2/cli/annotation.py` — exit 0
  - `rg -n 'FlashLFQ|Bayesian|doi.org|q-value' src/apb2/docs -m 4` — exit 0
  - `rg -n -A18 'assert parsed.*|assert result.*' src/apb2/tests/parserV2/test_facade.py -m 3` — exit 0
  - `rg -n '^' src/apb2/src/apb2/cli/annotation.py` — exit 0
  - `rg -n -A9 -B2 'Peak_intensity' src/apb2/src/apb2/parserV2/vendor_parse_rules/documents/metamorpheus/rules.json` — exit 0
  - `rg -n -A5 -B4 'e.g.|FlashLFQ' src/apb2/CHANGES.md -m 7` — exit 0
  - `rg -n -A12 'result = deepcopy\(parsed\)' src/apb-fasta/src/apb_fasta/integration.py` — exit 0
  - `rg -n -i 'empty|all.missing|all.null' src/apb2/tests/{annotation,parserV2} -g 'test_annotation.py' -g 'test_joins.py' -g 'test_facade.py' -g 'test_parser.py' -m 10` — exit 0
  - `rg -n 'version|model' .agents -g '*.json' -g '*.toml' -m 4` — exit 1
  - `rg -n -A9 -B3 '## MetaMorpheus|## WOMBAT|## MSAngel' src/apb2/docs/rule-based.md` — exit 1
  - `rg -n -A28 '^def test_a_level_without_valid' src/apb2/tests/parserV2/test_parser.py` — exit 0
  - `rg -n -B4 -A12 'rows \= self.rows.select' src/apb2/src/apb2/parserV2/parse_quant/decomposition.py` — exit 1
  - `rg -n -A8 -B2 'FLNB.*FLNA|obs_1.*200' src/apb2/tests/parserV2/test_facade.py -m 10` — exit 0
  - `rg -n '^(name|version):' src/apb2/CITATION.cff` — exit 0
  - `rg -n '"(item.completed)".*"exit_code"' harness.log -m 1 -o` — exit 0
  - `ruby -ryaml -e 'text = File.read("report.md"); cfg = YAML.safe_load(text.split(/^---\s*$/, 3)[1], permitted_classes: [Date]).fetch("qpda"); part = File.read(".agents/skills/qpda-review/references/partlist.md").split("## Filtering", 2)[1].split(/^## /, 2)[0]; rows = part.split("### Feature rows", 2)[1].scan(/^- (.+)$/).flatten; abort "feature labels" unless cfg["features"].map { |f| f["label"] } == rows; abort "proposals" unless (cfg["new_features"].map { |f| f["label"] } & rows).empty?; ids = part.scan(/^- (FLT-[A-Z-]+) \(/).flatten; abort "criteria" unless cfg["verdicts"].map { |v| v["criterion"] } == ids; cfg["verdicts"].each_with_index { |v,i| abort "verdict" unless ["✓","✗","not claimed"].include?(v["verdict"]); abort "detail" unless text.split("## #{i+1}. #{v["criterion"]}:",2)[1]&.split(/^#/,2)&.first&.include?("/blob/") }; prefixes = cfg["components"].map { |c| "#{c["repository"]}/blob/#{c["commit"]}/" }; cfg["features"].select { |f| f["status"] == "found" }.concat(cfg["new_features"]).each { |f| %w[implementation evidence documentation].each { |k| abort "missing #{k}" if f[k].to_s.empty? } }; text.scan(%r{https://github.com/[^\s)"]+/blob/[^\s)"]+}).each { |url| abort url unless prefixes.any? { |p| url.start_with?(p) } && url.match?(/#L\d+-L\d+$/) }; puts "Report checks passed"'` — exit 1 (Ruby's Date class was not loaded).
  - `ruby -rdate -ryaml -e 'text = File.read("report.md"); cfg = YAML.safe_load(text.split(/^---\s*$/, 3)[1], permitted_classes: [Date]).fetch("qpda"); part = File.read(".agents/skills/qpda-review/references/partlist.md").split("## Filtering", 2)[1].split(/^## /, 2)[0]; rows = part.split("### Feature rows", 2)[1].scan(/^- (.+)$/).flatten; abort "feature labels" unless cfg["features"].map { |f| f["label"] } == rows; abort "proposals" unless (cfg["new_features"].map { |f| f["label"] } & rows).empty?; ids = part.scan(/^- (FLT-[A-Z-]+) \(/).flatten; abort "criteria" unless cfg["verdicts"].map { |v| v["criterion"] } == ids; cfg["verdicts"].each_with_index { |v,i| abort "verdict" unless ["✓","✗","not claimed"].include?(v["verdict"]); abort "detail" unless text.split("## #{i+1}. #{v["criterion"]}:",2)[1]&.split(/^#/,2)&.first&.include?("/blob/") }; prefixes = cfg["components"].map { |c| "#{c["repository"]}/blob/#{c["commit"]}/" }; cfg["features"].select { |f| f["status"] == "found" }.concat(cfg["new_features"]).each { |f| %w[implementation evidence documentation].each { |k| abort "missing #{k}" if f[k].to_s.empty? } }; text.scan(%r{https://github.com/[^\s)"]+/blob/[^\s)"]+}).each { |url| abort url unless prefixes.any? { |p| url.start_with?(p) } && url.match?(/#L\d+-L\d+$/) }; puts "Report checks passed"'` — exit 0.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

Proteobridge filters samples through annotation and excludes selected vendor rows, assignments and repeated measurements during APB2 conversion. The four threshold and detection-count filters in the feature table were absent from the reviewed entry points. The documented rules operate without experimental group labels, and the review found gaps in recovery records and edge-case tests.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| FLT-STD-DOC | ✓ | The documentation describes the selection rules, which use direct predicates or ranking of inputs. See 1. |
| FLT-UNB-LABELS | ✓ | The built-in rules use sample identities, a Boolean inclusion field, mapping flags, key completeness or relative rank without evaluating experimental groups. See 2. |
| FLT-PRV-RECORD | ✗ | The output includes matching and conversion diagnostics but lacks a recoverable record of each removal and its rule. See 3. |
| FLT-STD-TEST | ✗ | Fixed-result tests and some boundary cases are present, with gaps in zero-length and all-missing coverage across the filters. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| filter by q-value or score | not found | |
| filter by number of peptides per protein | not found | |
| filter by detection count across all samples | not found | |
| filter by detection count per group | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| sample allowlist and Boolean inclusion | [`apb2 annotate --unmatched drop [--include COLUMN], AnnotationCompiler(unmatched="drop", include=...)`](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/annotation/application/policies.py#L58-L110), [documentation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/sample_annotation.md#L23-L35) |
| exclusion of ambiguously mapped peaks | [`apb2 convert with MetaMorpheus or WOMBAT-P preparation`](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/joins/metamorpheus.py#L21-L29), [documentation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/rule-based.md#L26-L28) |
| exclusion of random-retention-time match-between-runs peaks | [`apb2 convert with MetaMorpheus preparation`](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/joins/metamorpheus.py#L21-L29), [documentation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/rule-based.md#L26-L26) |
| exclusion of incomplete feature or sample identifiers | [`apb2 convert with canonical axis keys`](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/parser.py#L390-L403), [documentation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/rule-coverage.md#L27-L32) |
| selection of the best-scoring assignment per feature | [`apb2 convert with rank_rows, including MSAngel and ProlineStudio`](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/decomposition.py#L173-L206), [documentation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/rule-based.md#L227-L229) |
| selection of the best-ranked row per repeated measurement | [`apb2 convert with measurements.repeated_cells.mode = keep_best`](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/duplicates.py#L186-L203), [documentation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/rule-coverage.md#L38-L43) |

APB2 imports q-values as fields and uses scores to select the best among competing rows. APB Catalog exposes confidence fields and its prolfqua export example writes a minimum-peptide setting into output metadata. APB FASTA attaches verification and protein-group annotations to the input features. The reviewed documentation and code offered no score cutoff for identifications, minimum-peptide filter applied by a reviewed component, or feature filter based on detection counts. Layer missing-value declarations and pruning of uninformative columns and layers are conversion rules for representing missingness and omitting fields. [APB2 q-value handling](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/rule-based.md#L229-L236) · [APB Catalog field lookup](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/docs/index.md#L3-L17) · [prolfqua export example](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/docs/exporters.md#L193-L201) · [FASTA verification output](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/src/apb_fasta/integration.py#L159-L166) · [FASTA group output](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/src/apb_fasta/integration.py#L192-L204) · [APB2 measurement rules](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/rule-coverage.md#L33-L43).

# Details

## 1. FLT-STD-DOC: Documented selection rules

APB2 documents the annotation allowlist and Boolean gate, the MetaMorpheus and WOMBAT-P exclusions, the incomplete-key rule, and selection by relative rank within a feature or repeated measurement. These are conversion and sample-selection rules applied to existing records and scores. The review found no published statistical filtering method implemented by these rules that would require a primary method reference under G1.0. The guides describe what passes the filters under G1.3.

- [Sample allowlist and Boolean gate](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/sample_annotation.md#L23-L35)
- [Vendor-specific exclusions and selection](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/rule-based.md#L22-L30)
- [Key and repeated-measurement rules](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/rule-coverage.md#L30-L43)
- [Feature rank direction and timing](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/rule-based.md#L227-L229)

## 2. FLT-UNB-LABELS: Inputs to selection

The annotation policies use the match mask and, if specified, the requested Boolean column. APB2 imposes no restriction on how a caller creates that Boolean field. The conversion hooks use vendor fields for mapping ambiguity and random retention time, axis selection uses key completeness, and ranking uses a feature or measurement key plus a numeric input. Run identity locates a measurement cell. No filter traced computes a statistic by condition or contrast.

- [Annotation criteria](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/annotation/application/policies.py#L58-L110)
- [MetaMorpheus predicates](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/joins/metamorpheus.py#L21-L29)
- [WOMBAT-P predicate](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/joins/wombat.py#L24-L41)
- [Final key completeness](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/parser.py#L459-L464)
- [Feature ranking](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/decomposition.py#L173-L206)
- [Repeated-cell ranking](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/duplicates.py#L186-L203)

## 3. FLT-PRV-RECORD: Recovery and removal records

The annotation result subsets observations and their measurement values. Its report captures pre-selection coverage, examples, corrections and columns added, with no complete list of observations excluded by the Boolean gate or recoverable copy of their data. The CLI reads from a separate input path, so that input is still available and the filtered result alone cannot reconstruct it. Conversion records input checksums and rules, while the WOMBAT-P hook logs a count and bounded examples and returns the retained rows.

- [Annotation report construction](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/annotation/application/policies.py#L209-L240)
- [Output subsetting](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/annotation/application/policies.py#L256-L283)
- [Serialized annotation diagnostics](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/annotation/application/policies.py#L331-L355)
- [CLI input and output](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/cli/annotation.py#L39-L51)
- [Conversion provenance](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L75-L75)
- [WOMBAT-P diagnostics](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/joins/wombat.py#L31-L41)

## 4. FLT-STD-TEST: Known outputs and edge cases

Fixed-data assertions cover sample subsetting and aligned values, MetaMorpheus peak rejection, WOMBAT-P peak rejection and logging, incomplete identifiers, and the winning feature assignment and values (G5.4). Edge assertions cover zero annotation matches, a null-only column whose inferred type fails Boolean validation, missing ranks and ties, and empty axes after dropping invalid keys. The source review found no zero-length input assertions for the MetaMorpheus and WOMBAT-P exclusion hooks and no all-missing ranking assertion for feature-level `rank_rows` (G5.8a and G5.8c).

- [Sample subsetting and null-only input](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/annotation/test_annotation.py#L228-L253)
- [Zero annotation matches](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/annotation/test_annotation.py#L173-L177)
- [Vendor selection expectations](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_joins.py#L149-L201)
- [Expected axes and measurement values](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_parser.py#L573-L600)
- [Empty axes](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_parser.py#L1140-L1158)
- [Winning assignment and quantity](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_facade.py#L1193-L1212)
- [Missing rank among ranked rows and ties](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_duplicates.py#L559-L567)

# Defects noticed

- The MetaMorpheus guide attributes numeric casting to the preparation hook, whose output retains peak intensity as text. [Preparation test](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_joins.py#L149-L167) · [Guide](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/rule-based.md#L26-L26)
- apb2's repository contains agent-directed instructions to read an external local style file. [Repository agent instructions](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/AGENTS.md#L142-L142)
- apb-fasta's repository contains agent-directed instructions to read an external local style file. [Repository agent instructions](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/AGENTS.md#L39-L39)
- apb-catalog's repository contains agent-directed instructions to read an external local style file. [Repository agent instructions](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/AGENTS.md#L85-L85)

# Not run

- Runtime behavior and test results were not checked because the review is source-only. No tool code, tests, scripts, examples, or builds were run.
- The harness version and the skill's source commit were unavailable in the review context.
