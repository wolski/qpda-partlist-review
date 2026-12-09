---
title: "msmu — Filtering: AI-assisted part review"
author: "qpda-review harness operator (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: msmu
  part: filtering
  components:
    - name: msmu
      repository: https://github.com/bertis-informatics/msmu
      version: v0.4.5
      commit: fafd424cfe6f96e45f34524878d6983b5c4d4d82
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: FLT-STD-DOC
      verdict: "✓"
      reason: "Filters and the missingness counters are documented with their exact rules; no published method is implemented, and the tool lists a primary reference. See 1."
    - criterion: FLT-UNB-LABELS
      verdict: "✗"
      reason: "Group-aware filtering exists via calculate_missingness(group_obs=...), but the consequence for downstream testing is nowhere documented or accounted for. See 2."
    - criterion: FLT-PRV-RECORD
      verdict: "✓"
      reason: "Every filter is stored as a named boolean mask with its rule recorded, and the provenance log allows recovery by replay from the recorded inputs. See 3."
    - criterion: FLT-STD-TEST
      verdict: "✗"
      reason: "Correctness against known results is tested, but no test passes empty input to add_filter/apply_filter and no all-missing filter-source column is tested. See 4."
  features:
    - label: "filter by q-value or score"
      status: "found"
      implementation: "msmu.pp.add_filter + msmu.pp.apply_filter (mm.pp.add_filter on a q_value or score column, then mm.pp.apply_filter)"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L16-L49"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L50-L59"
    - label: "filter by number of peptides per protein"
      status: "not found"
    - label: "filter by detection count across all samples"
      status: "found"
      implementation: "msmu.pp.calculate_missingness (writes .var['n_missing'] and .var['missing_ratio']) combined with msmu.pp.add_filter + msmu.pp.apply_filter"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_missingness.py#L35-L81"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L100-L116"
    - label: "filter by detection count per group"
      status: "found"
      implementation: "msmu.pp.calculate_missingness with group_obs=<obs column> (writes .var['missing_ratio_<level>'] per group) combined with msmu.pp.add_filter + msmu.pp.apply_filter"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_missingness.py#L83-L98"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_missingness.py#L41-L71"
  new_features:
    - label: "sample filtering by metadata-column condition"
      implementation: "msmu.pp.add_filter with on='obs' (mask stored in .obsm['filter'], applied by msmu.pp.apply_filter)"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L67-L72"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L61-L69"
    - label: "precursor isolation purity threshold during aggregation"
      implementation: "msmu.pp.to_peptide with purity_threshold (TMT data; restricts precursors used for quantification aggregation)"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L94-L101"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L95-L97"
  defects: []
  not_run:
    - "The generated API reference pages (docs/reference/...) are not present in the repository at this commit; they are built by docs/gen_ref_pages.py at site build, so only in-repo docs (docs/how-it-works/, README) and docstrings were cited as documentation."
    - "No code, tests, or examples were executed (skill rule: read-only source review); test behaviour verdicts are based on reading assertions."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: msmu
> Part: filtering
> Components, each to be cloned at the given version:
> - msmu: https://github.com/bertis-informatics/msmu at v0.4.5
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, local plugin at <repository>/skills/qpda-review.

# Method

- Components cloned: msmu at fafd424cfe6f96e45f34524878d6983b5c4d4d82 (tag v0.4.5)
- Commands run, verbatim, with their exit status:
  - `git clone --depth 1 --branch v0.4.5 https://github.com/bertis-informatics/msmu src/msmu` (exit 0)
  - `git -C src/msmu rev-parse HEAD` (exit 0)
  - `ls src/msmu`, `ls src/msmu/msmu src/msmu/tests src/msmu/docs`, `find`/`grep`/`rg`-style searches and `nl -ba` reads of the files cited below (all exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

msmu implements filtering as a two-step design — `pp.add_filter` records a named boolean mask (from `.var`, `.obs`, `.varm` or `.obsm` sources with eight comparison operators) and `pp.apply_filter` subsets the modality — plus `pp.calculate_missingness` for detection-count filtering overall and per group. Documentation, provenance recording and correctness tests for the mask logic are strong; the two failures are that group-aware filtering (per-group missingness) is offered without documenting or accounting for its consequence on downstream testing, and that the filter entry points lack edge-case tests for empty input and all-missing source columns. There is no filter on the number of peptides per protein.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| FLT-STD-DOC | ✓ | Every filter rule (operators, sources, missing-value semantics, naming) is documented in `docs/how-it-works/filter.md` and docstrings; no published method is implemented, and the README lists the msmu publication. See 1. |
| FLT-UNB-LABELS | ✗ | Per-group filtering via `calculate_missingness(group_obs=...)` uses group labels and is documented as offered, but the consequence for the differential-expression test is nowhere documented or accounted for. See 2. |
| FLT-PRV-RECORD | ✓ | Each filter is stored as a named mask whose rule is recorded (name pattern, `uns["filter_conditions"]`, provenance log with parameters), and removed data is recoverable by replaying from the recorded original inputs. See 3. |
| FLT-STD-TEST | ✗ | Operators are tested against fixed expected masks and missing values are rejected under test, but no test passes empty input to `add_filter`/`apply_filter` (G5.8a) and no all-missing filter-source column is tested (G5.8c). See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| filter by q-value or score | found | [`mm.pp.add_filter` + `mm.pp.apply_filter`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L16-L49), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L50-L59) |
| filter by number of peptides per protein | not found | |
| filter by detection count across all samples | found | [`mm.pp.calculate_missingness`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_missingness.py#L35-L81) + [`add_filter`/`apply_filter`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L100-L116), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L100-L116) |
| filter by detection count per group | found | [`mm.pp.calculate_missingness(group_obs=...)`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_missingness.py#L83-L98), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_missingness.py#L41-L71) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| sample filtering by metadata-column condition | [`mm.pp.add_filter(on="obs")`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L67-L72) |
| precursor isolation purity threshold during aggregation | [`mm.pp.to_peptide(purity_threshold=...)`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L94-L101) |

# Details

## 1. FLT-STD-DOC: filter rules documented

Filtering is documented in `docs/how-it-works/filter.md`: the two-step design, the four sources (`var`, `obs`, `varm[key]`, `obsm[key]`), the eight `keep` operators, the automatic name pattern `{column}_{keep}_{value}`, the rule that missing source values never satisfy a filter (including `ne`/`not_contains`), the missingness-filter recipe, and decoy/contaminant handling. The `add_filter` and `apply_filter` docstrings restate the parameters and the missing-value rule, and `calculate_missingness`'s docstring documents exactly which columns it writes and their semantics. None of the filters implements a published method — they are generic conditional filters and missing-value counts — so no method-specific primary reference is required; the tool nonetheless lists its publication in the README (G1.0), and the terminology (q-value, missing ratio, decoy) is defined unambiguously in the docs (G1.3).

- [add_filter signature and docstring](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L16-L49)
- [Filter documentation: define filters](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L10-L48)
- [Filter documentation: missingness](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L100-L116)
- [calculate_missingness docstring](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_missingness.py#L41-L71)
- [README citation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/README.md#L51-L55)

## 2. FLT-UNB-LABELS: group-aware filtering without documented test consequences

Group labels enter this part in two places. First, `add_filter(on="obs")` can drop samples by any `.obs` column, including group columns (the documented example excludes samples whose `condition` contains "BLANK"); sample exclusion by metadata is a routine design choice. Second, and more consequentially, `calculate_missingness(group_obs=...)` computes `missing_ratio_<level>` per group, and the docs explicitly invite "a filter ... set within one group" — i.e. keeping features by a detection count calculated inside experimental groups. The code implements exactly this (`_missingness.py` L83–L98 selects the in-group samples and counts observed values within them). However, filtering features on a statistic computed within groups conditions selection on the group structure, which affects the validity of a subsequent test; a search of the repository documentation (`docs/`, README, docstrings) for any statement of this consequence — independent filtering, selection bias, or similar — found none, and no accounting mechanism exists. The group-aware path is therefore documented as offered but its consequence for the test is neither documented nor accounted for, so the criterion is not met.

- [calculate_missingness group_obs implementation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_missingness.py#L83-L98)
- [Docstring: "so a filter can be set within one group"](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_missingness.py#L44-L47)
- [Filter docs: per-group missing_ratio_<level>](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L100-L111)
- [Sample-level filter example using a condition column](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L61-L69)

## 3. FLT-PRV-RECORD: removals recorded with their rule and recoverable

`add_filter` computes a boolean mask and stores it as a named column in `.varm["filter"]` (feature filters) or `.obsm["filter"]` (sample filters), one column per filter, with the name encoding the rule (`{column}_{keep}_{value}`, or source-qualified for matrix sources) or an explicit user name whose full condition (source, column, operator, value) is recorded in `adata.uns["filter_conditions"]`; reusing a name with a different condition raises an error. So for every feature or sample the record of which rule passed or failed it is retained, and decoy filters are recorded in parallel in `.uns["decoy_filter"]`. Both functions are decorated with `@log_provenance`, which records the call and its parameters in `mdata.uns["_log"]` together with input/output references and content hashes; the provenance documentation states that steps "can be inspected, exported, and replayed from the original inputs", and `mm.pv.replay()` reruns the recorded workflow with verification. Removed rows are not retained inside the post-`apply_filter` object, but the rule and the full input lineage are recorded, so the removed data is recoverable by replaying the recorded steps from the original inputs; a test verifies that a filtered object replays to an identical hash and exports to a script that reproduces it.

- [add_filter: mask storage, name recording, filter_conditions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L100-L145)
- [Docs: names and recorded conditions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L34-L44)
- [Provenance docs: recorded information and replay](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L3-L18)
- [Test: filter workflow replays and generates a script](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_filter.py#L400-L424)

## 4. FLT-STD-TEST: correctness tested, edge cases incomplete

What is met: the mask operators are tested against fixed expected results (`test_mask_boolean_filter_ops` asserts exact masks for `contains`/`not_contains`/`gt`; parametrised tests assert that missing values never pass for all six numeric operators and both string operators), invalid operators and axes raise tested errors, decoy-parallel filtering is tested, and the missingness counters are tested against hand-computed expected values for dense and sparse matrices including per-group ratios; the all-missing feature in the fixture (v4) is shown to be dropped by a `missing_ratio < 1.0` filter, and `calculate_missingness` raises a tested error on zero observations. What is not met: no test passes empty input (zero-length `.var`/`.obs` or empty modality) to `add_filter` or `apply_filter` (G5.8a), and no test uses an entirely all-`NA` filter-source column (G5.8c) — the missing-value tests contain single missing entries, not all-missing columns. Per the no-partial rule this is ✗ despite the strong correctness coverage.

- [Operator correctness tests](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_filter.py#L13-L30)
- [Missing-value rejection tests](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_filter.py#L312-L334)
- [Missingness counts against known expected values](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_missingness.py#L54-L73)
- [All-missing feature dropped by filter; zero-observation error tested](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_missingness.py#L76-L82)
- [test_no_observations_raises](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_missingness.py#L119-L124)

# Defects noticed

- none

# Not run

- The generated API reference pages (`docs/reference/pp/add_filter.md` etc.) are not present in the repository at this commit — they are produced by `docs/gen_ref_pages.py` at site build — so docstrings and `docs/how-it-works/` were used as the in-repository documentation.
- No code, tests, tutorials or examples were executed (skill rule: source-traced review only); statements about test behaviour rest on reading the assertions.
- The `filter by number of peptides per protein` row was judged "not found" from searches of `msmu/`, `docs/` and `README.md` for peptide-count thresholds or filters (no `n_peptides`-style column, no minimum-peptide argument in `to_protein` or the filter API); the summarisation and protein-inference modules were only skimmed for such an entry point, not reviewed in full, as they belong to other parts.