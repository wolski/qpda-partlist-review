---
title: "proteobridge — Transparency: adversary review"
author: "unattended operator (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteobridge
  part: transparency
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: Codex version unavailable
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: TRN-PRV-VALUE
      outcome: "confirmed"
      reason: "Conversion retains aggregate diagnostics and bounded examples, and leaves individual quantitative cell histories unrecorded. See 1."
    - criterion: TRN-PRV-STEP
      outcome: "disputed"
      reason: "Search parameters are conditional, FASTA operations have different provenance payloads, and the cited test does not assert the sidecar checksum. See 2."
    - criterion: TRN-STD-REPRO
      outcome: "confirmed"
      reason: "The pinned repositories cite predecessor work and document engineering benchmarks without identifying a publication with performance claims for the reviewed components. See 3."
  feature_checks:
    - label: "machine-readable result representation (JSON sidecar) with provenance, roles and value summaries"
      outcome: "false claim"
      reason: "The cited range shows the projection wrapper and misses the claimed sidecar writer, its public call path and the layer summaries. See 4."
    - label: "field-level parse diagnostics record (dropped fields, disagreements, unreadable cells)"
      outcome: "confirmed"
      reason: "The cited record stores all three diagnostics and the parser attaches the record to each level. See 5."
  not_run:
    - "Repository code, tests, scripts, examples, builds and benchmark reproduction were not run under the adversary-review skill’s read-only inspection rules."
    - "The external ProteoBench preprint, Zenodo records and linked downstream packages and web tools were outside the pinned-repository inspection. The publication verdict is limited to the claims identified in the three repositories."
    - "The exact Codex harness version and deployed model identifier were unavailable in the run metadata inspected. The header uses the supplied Codex and GPT-6 identities."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: proteobridge
> Part: transparency
> Components, each to be cloned at the given version:
> - apb2: https://github.com/anndata-omics-bridge/apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17
> - apb-fasta: https://github.com/anndata-omics-bridge/apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca
> - apb-catalog: https://github.com/anndata-omics-bridge/apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: apb2 at `5d66eaa34d14fdcaf41c24f6d0b52debf821dd17`, apb-fasta at `2581d05ed7ca405c5a1bdfb0ea76614c36b63fca`, and apb-catalog at `3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc`. Each detached HEAD was verified.
- Session read: The pi log records 19 file reads, 72 shell calls, one write and one edit. The reviewer wrote and edited only `report.md`. The tool log includes report-only Python and Ruby validation attempts, followed by a successful Ruby YAML parse and an edit to the citation anchor. The report’s “verbatim” command list abbreviates or groups several calls, omits those validation calls and the final checkout-status checks, and gives some individual grep exit codes that the logged pipelines do not expose. The original calls are listed below in order. The multiline Python and Ruby commands validate `report.md`.
  
  <details>
  <summary>Session file reads and commands</summary>

  ````text
  [pi read] <repository>/skills/qpda-review/SKILL.md
  ls; pwd
  ls <repository>/skills/qpda-review/references <repository>/skills/qpda-review/references/standards
  [pi read] <repository>/skills/qpda-review/references/partlist.md
  [pi read] <repository>/skills/qpda-review/references/report-template.md
  [pi read] <repository>/skills/qpda-review/references/standards/general.md
  git init -q src/apb2 && git -C src/apb2 fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb2 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17 && git -C src/apb2 checkout -q --detach FETCH_HEAD && git -C src/apb2 rev-parse HEAD
  git init -q src/apb-fasta && git -C src/apb-fasta fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-fasta 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca && git -C src/apb-fasta checkout -q --detach FETCH_HEAD && git -C src/apb-fasta rev-parse HEAD
  git init -q src/apb-catalog && git -C src/apb-catalog fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-catalog 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc && git -C src/apb-catalog checkout -q --detach FETCH_HEAD && git -C src/apb-catalog rev-parse HEAD
  ls src/apb2 src/apb-fasta src/apb-catalog
  find src/apb2/src src/apb2/documentation src/apb2/docs -type f | head -100
  rg -il "provenance|transparency|report" src/apb2/src src/apb2/docs src/apb2/README.md | head -40
  rg -il "imput" src/apb2 src/apb-fasta src/apb-catalog | head; echo ---; rg -il "qc\b|quality control|visual" src/apb2/src src/apb2/docs src/apb-fasta src/apb-catalog | head -20
  rg -il "html|pdf|report" src/apb2/src src/apb2/docs src/apb-fasta/src src/apb-catalog/src | head -30
  rg -in "imput" src/apb2/src/apb2/parserV2/vendor_parse_rules/documents/spectronaut/v21/rules.json | head; rg -in "imput" src/apb2/tests/parserV2/data/spectronaut/v21/header.txt | head -3
  [pi read] src/apb2/README.md
  rg -in "provenance|traceab|record" src/apb2/docs/*.md | head -50
  rg -in "provenance|record|qc|visual" src/apb-fasta/README.md src/apb-fasta/docs 2>/dev/null | head -20; echo ---; ls src/apb-fasta/docs src/apb-catalog/docs
  wc -l src/apb2/src/apb2/parserV2/parse_quant/conversion_record.py src/apb2/src/apb2/parserV2/source_binding.py src/apb2/src/apb2/parserV2/parse_quant/data/parsed.py
  rg -in "html" src/apb2/src -l; echo ---; rg -in "report" src/apb2/docs/index.md src/apb2/docs/conversion.md | head -20
  [pi read] src/apb2/src/apb2/parserV2/parse_quant/conversion_record.py
  rg -n "input_files|sha256|search_parameters|rule_json|plan_json" src/apb2/src/apb2/parserV2/parse_quant -l
  [pi read] src/apb2/src/apb2/parserV2/source_binding.py
  rg -n "input_files|sha256|provenance|search_parameters" src/apb2/src/apb2/parserV2/parse_quant/parser.py | head -40
  rg -n "input_files|sha256|provenance|search_parameters|rule_json|plan_json" src/apb2/src/apb2/parserV2/parse_quant/data/parsed.py | head -60
  rg -n "record\(\)|def record" src/apb2/src/apb2/parserV2/parse_quant/source_resolution.py src/apb2/src/apb2/parserV2/parse_quant/plan_json.py | head; echo ---; rg -n "sha256|nrows|columns|file_name|size_bytes|compression" src/apb2/src/apb2/parserV2/parse_quant/parameters/source.py | head -20
  rg -rn "sha256" src/apb2/src | head
  [pi read] src/apb2/src/apb2/parserV2/parse_quant/parameters/source.py
  rg -n "\"rule_json\"|'rule_json'|rule_json" src/apb2/src/apb2/parserV2/parse_quant/parser.py src/apb2/src/apb2/parserV2/compile.py src/apb2/src/apb2/api.py | head -20
  rg -n "provenance" src/apb2/src/apb2/api.py | head -20; rg -n "search_parameters" src/apb2/src/apb2/api.py | head
  rg -rn --glob '*.py' "rule_json" src/apb2/src -l
  grep -n "rule_json\|plan_json\|provenance\|compiler" src/apb2/src/apb2/parserV2/parse_rule_facade.py | head -30
  [pi read] src/apb2/src/apb2/parserV2/parse_rule_facade.py
  grep -n "def record\|selected\|plan_json\|provenance" src/apb2/src/apb2/parserV2/parse_quant/plan_json.py | head -20
  rg -l "input_files|search_parameters|rule_json|sha256" src/apb2/tests | head; echo ---; rg -l "uninformative|single_valued|effectively_empty|unknown_mod_tokens|unreadable" src/apb2/tests | head
  grep -n "input_files\|sha256\|search_parameters\|rule_json" src/apb2/tests/parserV2/test_conversion.py | head -20
  grep -n "def test" src/apb2/tests/parserV2/test_conversion_record.py | head -20
  [pi read] src/apb2/tests/parserV2/test_conversion.py
  grep -n "unreadable\|cell_count\|unknown_mod" src/apb2/src/apb2/parserV2/parse_quant/parser.py | head -20
  grep -n "drop\|remove\|incomplete" src/apb2/src/apb2/parserV2/parse_quant/decomposition.py | head -30
  [pi read] src/apb2/src/apb2/parserV2/parse_quant/decomposition.py
  grep -n "_prepare_layers\|def _prepare\|unreadable" src/apb2/src/apb2/parserV2/parse_quant/parser.py
  [pi read] src/apb2/src/apb2/parserV2/parse_quant/parser.py
  grep -n "cell_count\|unreadable\|evidence" src/apb2/src/apb2/parserV2/parse_quant/value_parsing.py | head -20
  [pi read] src/apb2/src/apb2/parserV2/parse_quant/value_parsing.py
  grep -n "dropped\|drops out\|removes the" src/apb2/docs/conversion.md src/apb2/docs/architecture_converter.md src/apb2/docs/rule-based.md | head -20
  grep -rn "dropped" src/apb2/src/apb2/parserV2/parse_quant/*.py | head -20
  grep -n "remove\|drop" src/apb2/src/apb2/parserV2/parse_quant/parser.py | head -20; grep -n "removes the row\|drops" src/apb2/docs/*.md | head
  ls src/apb2/src/apb2/parserV2/parse_quant/; grep -rn "class .*Duplicate\|def resolve" src/apb2/src/apb2/parserV2/parse_quant/duplicates.py 2>/dev/null | head
  rg -in "plot|figure|matplotlib|visuali" src/apb2/src -l | head; echo ---fasta---; rg -in "plot|figure|matplotlib|visuali|qc" src/apb-fasta/src -l; echo ---catalog---; rg -in "plot|figure|matplotlib|visuali|qc" src/apb-catalog/src -l
  rg -in "html|pdf" src/apb2/src -l; echo ---; rg -in "html|pdf" src/apb-fasta/src src/apb-catalog/src -l
  rg -in "plot|figure" src/apb2/src/apb2/parserV2/parse_quant/contracts.py src/apb2/src/apb2/annotation/compiler.py | head; echo ---; grep -n "html\|plot\|figure" src/apb-catalog/src/apb_catalog/cli.py | head -20
  ls src/apb2/scripts; cat src/apb2/CITATION.cff
  rg -in "paper|preprint|publication|biorxiv|benchmark" src/apb2/docs/*.md src/apb2/README.md | head -20
  rg -n "provenance" src/apb-fasta/src -l; echo ---; rg -n "checksum|sha256|version" src/apb-fasta/src/apb_fasta/*.py | head -20
  rg -n "tool|version" src/apb2/src/apb2/parserV2/parse_quant/io/json_representation.py | head -20
  [pi read] src/apb-fasta/src/apb_fasta/integration.py
  [pi read] src/apb2/src/apb2/parserV2/parse_quant/parser.py
  grep -rn "search_parameters\|provenance" src/apb2/src/apb2/parserV2/compile.py | head; echo ---; grep -n "provenance\|search_parameters\|software" src/apb2/src/apb2/parserV2/parse_quant/operations.py | head -20
  [pi read] src/apb2/src/apb2/parserV2/compile.py
  [pi read] src/apb2/src/apb2/parserV2/parse_quant/io/json_representation.py
  nl -ba src/apb2/docs/result_io.md | sed -n '40,80p'
  head -60 src/apb-catalog/README.md
  nl -ba src/apb2/docs/conversion.md | sed -n '110,150p'
  rg -in "reproduc" src/apb2 src/apb-fasta src/apb-catalog -g '!*.json' -g '!*.csv' | head -15
  nl -ba src/apb2/docs/rule-based.md | sed -n '265,275p;336,344p'; echo ---; nl -ba src/apb-fasta/docs/results.md | sed -n '60,70p'
  grep -n "compiler\|detection\|software\b" src/apb2/src/apb2/parserV2/compile.py | sed -n '1,40p'
  [pi read] src/apb2/src/apb2/parserV2/parse_quant/plan_json.py
  grep -n "provenance\|rule_json\|input_files\|sha256" src/apb2/tests/parserV2/io/test_formats.py | head -20
  grep -n "def test" src/apb2/tests/parserV2/test_uninformative.py | head; grep -n "uninformative_fields\|single_valued" src/apb2/tests/parserV2/test_uninformative.py | head
  [pi read] src/apb2/src/apb2/parserV2/parse_quant/parser.py
  rg -n "importlib|__version__|version\(" src/apb2/src/apb2/parserV2/parse_quant src/apb2/src/apb2/api.py | head; echo ---; grep -rn "FORMAT_VERSION\s*=" src/apb2/src/apb2/parserV2/parse_quant/io/representation_schema.py src/apb2/src/apb2/parserV2/parse_quant/io/json_representation.py 2>/dev/null | head
  rg -rn "rule_selection_method" src/apb2/docs src/apb2/src 2>/dev/null | head; rg -n "rule_selection_method" src/apb2/docs/*.md src/apb2/src -r '' --glob '*.py' --glob '*.md' | head
  rg -n "observation_relationships" src/apb2/src src/apb2/tests -l | head; rg -n "observation_relationships" src/apb2/src/apb2/parserV2/parse_quant/data/parsed.py | head -5
  nl -ba src/apb2/src/apb2/parserV2/parse_quant/conversion_record.py | sed -n '12,45p'
  nl -ba src/apb2/src/apb2/parserV2/parse_quant/parameters/source.py | sed -n '86,130p'
  nl -ba src/apb2/src/apb2/parserV2/parse_quant/value_parsing.py | sed -n '146,170p'
  nl -ba src/apb2/src/apb2/parserV2/parse_quant/parser.py | sed -n '216,228p;390,404p'
  nl -ba src/apb2/tests/parserV2/test_conversion.py | sed -n '122,162p'
  nl -ba src/apb2/tests/parserV2/test_uninformative.py | sed -n '179,222p'
  nl -ba src/apb-fasta/src/apb_fasta/integration.py | sed -n '255,312p'
  nl -ba src/apb2/src/apb2/parserV2/parse_quant/io/json_representation.py | sed -n '36,45p;71,112p'
  nl -ba src/apb-catalog/README.md | sed -n '40,50p'; echo ---; nl -ba src/apb2/docs/rule-based.md | sed -n '340,342p'; echo ---; nl -ba src/apb-fasta/docs/results.md | sed -n '64,66p'
  env | grep -i "^PI_" | head; pi --version 2>/dev/null | head -1
  grep -n "It only converts" src/apb2/README.md; nl -ba src/apb2/src/apb2/parserV2/parse_quant/duplicates.py | sed -n '45,135p'
  [pi write] report.md
  python3 -c "
  import yaml, re
  text = open('report.md').read()
  m = re.match(r'^---\n(.*?)\n---\n', text, re.S)
  d = yaml.safe_load(m.group(1))
  print('yaml ok')
  print('verdicts:', [(v['criterion'], v['verdict']) for v in d['qpda']['verdicts']])
  print('features:', [(f['label'], f['status']) for f in d['qpda']['features']])
  print('new_features:', [f['label'] for f in d['qpda']['new_features']])
  for f in d['qpda']['new_features']:
      assert 'implementation' in f and 'evidence' in f and 'documentation' in f
  links = re.findall(r'https://github\.com/[^)\s\"]+', text)
  bad = [l for l in links if not re.match(r'https://github\.com/anndata-omics-bridge/(apb2|apb-fasta|apb-catalog)/blob/(5d66eaa34d14fdcaf41c24f6d0b52debf821dd17|2581d05ed7ca405c5a1bdfb0ea76614c36b63fca|3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc)/', l)]
  print('bad links:', bad)
  "
  ruby -ryaml -e '
  text = File.read("report.md")
  m = text.match(/\A---\n(.*?)\n---\n/m)
  d = YAML.safe_load(m[1])
  puts "yaml ok"
  puts d["qpda"]["verdicts"].map { |v| [v["criterion"], v["verdict"]] }.inspect
  puts d["qpda"]["features"].map { |f| [f["label"], f["status"]] }.inspect
  puts d["qpda"]["new_features"].map { |f| f["label"] }.inspect
  links = text.scan(%r{https://github\.com/[^\s")]+})
  bad = links.reject { |l| l =~ %r{https://github\.com/anndata-omics-bridge/(apb2|apb-fasta|apb-catalog)/blob/(5d66eaa34d14fdcaf41c24f6d0b52debf821dd17|2581d05ed7ca405c5a1bdfb0ea76614c36b63fca|3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc)/} }
  puts "bad links: #{bad.inspect}"
  '
  ruby -ryaml -e '
  text = File.read("report.md")
  m = text.match(/\A---\n(.*?)\n---\n/m)
  d = YAML.safe_load(m[1], permitted_classes: [Date])
  puts "yaml ok"
  puts d["qpda"]["verdicts"].map { |v| [v["criterion"], v["verdict"]] }.inspect
  puts d["qpda"]["features"].map { |f| [f["label"], f["status"]] }.inspect
  puts d["qpda"]["new_features"].map { |f| f["label"] }.inspect
  links = text.scan(%r{https://github\.com/[^\s")]+})
  bad = links.reject { |l| l =~ %r{https://github\.com/anndata-omics-bridge/(apb2|apb-fasta|apb-catalog)/blob/(5d66eaa34d14fdcaf41c24f6d0b52debf821dd17|2581d05ed7ca405c5a1bdfb0ea76614c36b63fca|3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc)/} }
  puts "bad links: #{bad.inspect}"
  '
  ruby -ryaml -rdate -e '
  text = File.read("report.md")
  m = text.match(/\A---\n(.*?)\n---\n/m)
  d = YAML.safe_load(m[1], permitted_classes: [Date])
  puts "yaml ok"
  puts d["qpda"]["verdicts"].map { |v| [v["criterion"], v["verdict"]] }.inspect
  puts d["qpda"]["features"].map { |f| [f["label"], f["status"]] }.inspect
  puts d["qpda"]["new_features"].map { |f| f["label"] }.inspect
  links = text.scan(%r{https://github\.com/[^\s")]+})
  bad = links.reject { |l| l =~ %r{https://github\.com/anndata-omics-bridge/(apb2|apb-fasta|apb-catalog)/blob/(5d66eaa34d14fdcaf41c24f6d0b52debf821dd17|2581d05ed7ca405c5a1bdfb0ea76614c36b63fca|3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc)/} }
  puts "bad links: #{bad.inspect}"
  '
  nl -ba src/apb2/CITATION.cff | sed -n '14,26p'; nl -ba src/apb2/README.md | sed -n '67,76p'
  [pi edit] report.md
  git -C src/apb2 status --porcelain; git -C src/apb-fasta status --porcelain; git -C src/apb-catalog status --porcelain; echo "clean: $?"
  ````

  </details>

- Prompt check: “passed: the session's first user message equals the rendered prompt”

# Headline

Two verdicts are confirmed and one is disputed. One of the two new feature claims fails the cited-range check, although the sidecar itself is implemented. The session shows no installation or execution of the reviewed tool, and the repositories’ `AGENTS.md` files contain agent-directed setup, test and build instructions that were treated as source material.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TRN-PRV-VALUE | ✗ | confirmed | Conversion retains aggregate diagnostics and bounded examples, and leaves individual quantitative cell histories unrecorded. See 1. |
| TRN-PRV-STEP | ✓ | disputed | Search parameters are conditional, FASTA operations have different provenance payloads, and the cited test does not assert the sidecar checksum. See 2. |
| TRN-STD-REPRO | not claimed | confirmed | The pinned repositories cite predecessor work and document engineering benchmarks without identifying a publication with performance claims for the reviewed components. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| machine-readable result representation (JSON sidecar) with provenance, roles and value summaries | false claim | The cited range shows the projection wrapper and misses the claimed sidecar writer, its public call path and the layer summaries. See 4. |
| field-level parse diagnostics record (dropped fields, disagreements, unreadable cells) | confirmed | The cited record stores all three diagnostics and the parser attaches the record to each level. See 5. |

# Details

## 1. TRN-PRV-VALUE: no complete history for each quantitative value

The session retrieved the cited diagnostic, row-filtering, duplicate-policy, documentation and test excerpts. The numeric parser exports counts and bounded example tokens without cell coordinates. Axis preparation retains valid keys and rows and carries forward the unresolved tokens. The duplicate excerpt shows selection of shared non-null values and numeric aggregation. The concrete `keep_best` implementation is farther down the file. The uninformative-field test asserts that one constant column is omitted and recorded with its value. It does not test the rest of the diagnostics.

Spectronaut’s rules preserve an upstream `EG.IsImputed` field, and disagreement diagnostics can carry bounded examples with feature keys. Those provide limited detail without recording the observed, filtered or imputed history of each quantitative value through conversion. The report’s statement that the tool “neither filters nor imputes” is too broad about filtering. The incomplete-key filtering cited by the report is itself part of the design.

- [Numeric diagnostics](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/value_parsing.py#L146-L169)
- [Axis filtering](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/parser.py#L390-L404)
- [Duplicate modes and ranked selection](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/duplicates.py#L83-L186)
- [Spectronaut upstream imputation flag](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/spectronaut/v21/rules.json#L99-L105)
- [Constant-field omission test](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_uninformative.py#L179-L215)

## 2. TRN-PRV-STEP: provenance varies by operation

Conversion writes input-file records at the root and authored rule and resolved plan at the level. The report places all of these at the root. The search-parameter record is conditional on reading a parameter file. Observation relationships are stored under the parse `result` section for grouped outputs. The reviewer’s `rg` result shows the cited line in `parsed.py`, with the enclosing `_with_result` call outside that one-line output. The reviewer also retrieved matching lines from the cited facade range with grep. The shown test asserts the parameter-file checksum in the persisted result and the typed record in both the persisted result and the sidecar. Its four-format test checks round-trip equality of the parameter record.

FASTA verification records FASTA source checksums and a requested and resolved matching backend. Protein-group annotation uses its own source metadata. Peptide properties needs no FASTA and records only the installed `protein_fasta_version` as operation provenance. The writer of the operation map accepts the payload supplied by each caller. These documented paths refute the verdict’s claim that each conversion and FASTA annotation saves the same input hashes, search parameters, rule and plan.

- [Root and per-level metadata contract](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/metadata_specification.md#L64-L73)
- [Observation grouping](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/data/parsed.py#L1072-L1081)
- [Result and sidecar assertions](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_conversion.py#L122-L160)
- [FASTA provenance contract](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/docs/results.md#L62-L66)
- [Peptide properties metadata](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/src/apb_fasta/integration.py#L227-L254)

## 3. TRN-STD-REPRO: repository evidence identifies predecessor work

G1.5 concerns code that reproduces results underlying performance claims in associated publications. The reviewer read the cited README and citation metadata. Both attribute the parsing infrastructure to ProteoBench. I searched the pinned repositories for paper, publication and reproduction references. APB2 ships benchmark code and a benchmark README with reported engineering measurements, including APB versus APB2 timings. Those materials do not identify an associated paper making those performance claims. The external preprint’s contents remain outside this check.

- [Predecessor attribution](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L73-L75)
- [Preprint citation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/CITATION.cff#L20-L26)
- [Repository benchmark documentation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/documentation/benchmarks/README.md#L5-L40)

## 4. machine-readable result representation (JSON sidecar) with provenance, roles and value summaries: citation misses the writer

The actual sidecar exists. The report’s evidence at lines 72–107 shows `project_result`, including the root metadata and the call into the level projection. The cited range ends before `write_result_representation` at line 110 and the role and layer summary implementation at lines 179–224. The public `write_parsed_levels` switch is in another file. The report’s documentation range describes the sidecar’s contents. The public publication guarantee itself appears just before that range, at line 40. The supplied code range therefore fails the evidence check for the stated implementation. The feature’s label is neutral and none of the transparency feature rows covers a JSON representation.

- [Cited projection range](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/json_representation.py#L72-L107)
- [Public result write path](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/formats.py#L152-L163)
- [Sidecar publisher](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/json_representation.py#L110-L150)
- [Layer roles and value summaries](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/json_representation.py#L179-L224)
- [Sidecar documentation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L40-L56)

## 5. field-level parse diagnostics record (dropped fields, disagreements, unreadable cells): stored per level

The cited code stores unreadable numeric diagnostics by layer, dropped field information and variable disagreements. The parser constructs this record from conversion findings and assigns it to the level’s metadata. The `summary` member starts at line 41, just beyond the cited implementation range. The cited conversion guide documents dropped fields and their summaries. The metadata specification documents the other diagnostic entries. “Unreadable cells” refers to counts and example tokens rather than cell identities. The label is neutral and distinct from the existing row for individual-value filtering and imputation provenance.

- [Diagnostics record including summary](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/conversion_record.py#L12-L45)
- [Record attached to a parsed level](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/parser.py#L320-L341)
- [Dropped fields documentation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/conversion.md#L114-L121)
- [Complete diagnostic record documentation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/metadata_specification.md#L64-L73)

# Not run

- Repository code, tests, scripts, examples, builds and benchmark reproduction were not run under the adversary-review skill’s read-only inspection rules.
- The external ProteoBench preprint, Zenodo records and linked downstream packages and web tools were outside the pinned-repository inspection. The publication verdict is limited to the claims identified in the three repositories.
- The exact Codex harness version and deployed model identifier were unavailable in the run metadata inspected. The header uses the supplied Codex and GPT-6 identities.
