---
title: "msmu — Filtering: AI-assisted part review"
author: "Accountable reviewer unspecified (AI-assisted, Codex version unknown / GPT-6)"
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
  harness: "Codex version unknown"
  model: "GPT-6"
  skill: qpda-review
  verdicts:
    - criterion: FLT-STD-DOC
      verdict: "✓"
      reason: "The filtering guide and API describe the rules and their inputs. See 1."
    - criterion: FLT-UNB-LABELS
      verdict: "✗"
      reason: "Group labels can determine which features and samples survive, with no documented adjustment for that upstream selection. See 2."
    - criterion: FLT-PRV-RECORD
      verdict: "✗"
      reason: "The output records filter calls and parameters but lacks a recoverable item-level record of removals. See 3."
    - criterion: FLT-STD-TEST
      verdict: "✗"
      reason: "Tests cover expected selections and all-missing features, with empty-input coverage limited to missingness calculation. See 4."
  features:
    - label: "filter by q-value or score"
      status: "found"
      implementation: "msmu.pp.add_filter() → msmu.pp.apply_filter() on a q-value or score column"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L150-L171"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L24-L32"
    - label: "filter by number of peptides per protein"
      status: "unclear"
      implementation: "msmu.pp.to_protein() → msmu.pp.add_filter() → msmu.pp.apply_filter() on count_stripped_peptide"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L620-L620"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/dda-tmt.ipynb#L878-L878"
      note: "The rollup computes a distinct stripped-peptide count, and the generic comparison can use that column. The tutorial shows the column but gives no minimum-support filtering recipe or instructions for providing the corresponding metric when decoys are present."
    - label: "filter by detection count across all samples"
      status: "found"
      implementation: "msmu.pp.calculate_missingness() → msmu.pp.add_filter() → msmu.pp.apply_filter() on n_missing or missing_ratio"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_missingness.py#L72-L81"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L100-L116"
    - label: "filter by detection count per group"
      status: "found"
      implementation: "msmu.pp.calculate_missingness() → msmu.pp.add_filter() → msmu.pp.apply_filter() on missing_ratio_<level> with group_obs"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_missingness.py#L83-L101"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_missingness.py#L41-L59"
  new_features:
    - label: "filter samples or features by metadata"
      implementation: "msmu.pp.add_filter() → msmu.pp.apply_filter() on observation or feature metadata"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L65-L89"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L61-L69"
    - label: "filter by contaminant flag"
      implementation: "msmu.pp.add_filter() → msmu.pp.apply_filter() on contaminant"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L150-L171"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L125-L134"
    - label: "filter PSM contributions by precursor isolation purity"
      implementation: "msmu.pp.to_peptide(purity_threshold=...)"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L94-L110"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L93-L97"
    - label: "exclude shared peptides before protein rollup"
      implementation: "msmu.pp.to_protein()"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L235-L250"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L215-L224"
    - label: "restrict quantification rollup to top-ranked features"
      implementation: "msmu.pp.to_peptide(), msmu.pp.to_protein(), msmu.pp.to_ptm() with top_n and rank_method"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L804-L852"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L93-L97"
  defects:
    - summary: "The guide says a variable filter source column must exist in the decoy table. A varm source instead reindexes the target mask to decoy IDs and fills unmatched IDs with false."
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L131-L142"
    - summary: "The TMT tutorial describes excluding features below the purity cutoff. The strict greater-than comparison also excludes features exactly at the cutoff."
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L94-L101"
  not_run:
    - "Runtime behavior, examples, tests, and replay were not executed under the source-only review protocol."
    - "The exact Codex harness version and model identifier were unavailable in the reviewed session metadata."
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

qpda-review, from local plugin.

# Method

- Components cloned: msmu at fafd424cfe6f96e45f34524878d6983b5c4d4d82
- Commands run, verbatim, with their exit status

  - `cat .agents/skills/qpda-review/SKILL.md; ls -a` (exit 0)
  - `git clone --depth 1 --branch v0.4.5 https://github.com/bertis-informatics/msmu src/msmu` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -n -i filtering .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `git -C src/msmu rev-parse HEAD` (exit 0)
  - `sed -n '30,75p' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `rg --files src/msmu` (exit 0)
  - `head -25 harness.log` (exit 0)
  - `nl -ba src/msmu/msmu/_preprocessing/_filter.py` (exit 0)
  - `nl -ba src/msmu/docs/how-it-works/filter.md` (exit 0)
  - `nl -ba src/msmu/tests/test_preprocessing_filter.py` (exit 0)
  - `rg -n 'G1\.[03]|G5\.(4|8)' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `nl -ba src/msmu/docs/how-it-works/filter.md` (exit 0)
  - `sed -n '56,67p;108,120p;484,488p;526,535p' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `rg -n -i 'min_(pept|detect|valid)|peptide count|detection (count|rate)|add_missingness|def .*filter|q_value.*(threshold|filter)' src/msmu/msmu src/msmu/docs -g '!*.ipynb'` (exit 0)
  - `rg -n 'add_filter|apply_filter|missingness' src/msmu/docs/tutorials -g '*.ipynb' -o` (exit 0)
  - `rg -n 'parameters|def log_provenance|def wrapper|EVENT' src/msmu/msmu/_core/_provenance.py` (exit 0)
  - `nl -ba src/msmu/msmu/_preprocessing/_missingness.py` (exit 0)
  - `rg -n 'add_filter|apply_filter|calculate_missingness|n_peptides|peptide_counts|filter_dict' src/msmu/msmu src/msmu/tests -g '*.py' -l` (exit 0)
  - `rg -n '".*(add_filter|apply_filter|calculate_missingness)' src/msmu/docs/tutorials -g '*.ipynb' -M 260` (exit 0)
  - `rg -n '^[[:space:]]*def test_|empty|all_missing' src/msmu/tests/test_preprocessing_missingness.py src/msmu/tests/test_preprocessing_filter.py` (exit 0)
  - `rg -n 'independent filter|group.*filter|filter.*group|Benjamini' src/msmu/docs/how-it-works/dea.md src/msmu/msmu/_tools/_dea.py` (exit 0)
  - `nl -ba src/msmu/tests/test_preprocessing_missingness.py` (exit 0)
  - `rg -n -i 'n_peptides|num_peptides|peptide_count|filter_dict|precursor purity|razor' src/msmu/msmu/_preprocessing src/msmu/docs/how-it-works` (exit 0)
  - `nl -ba src/msmu/msmu/_preprocessing/_summarise.py` (exit 0)
  - `rg -n 'replay|parameters|original' src/msmu/docs/how-it-works/provenance.md` (exit 0)
  - `rg -n '^#|adjust|filter' src/msmu/docs/how-it-works/dea.md` (exit 0)
  - `rg -n -i 'count.{0,15}pept|pept.{0,15}count|minimum.{0,20}pept|uniquepeptides|razor' src/msmu/msmu src/msmu/docs -g '!*.ipynb'` (exit 0)
  - `sed -n '780,855p' src/msmu/msmu/_preprocessing/_summarisation.py` (exit 0)
  - `rg -n 'purity|top_n' src/msmu/docs/how-it-works/summarization.md src/msmu/tests/test_preprocessing_summarisation.py src/msmu/tests/test_preprocessing_tmt.py` (exit 0)
  - `git -C src/msmu status --short` (exit 0)
  - `rg -n 'filter|precursor' src/msmu/README.md` (exit 0)
  - `rg -n 'count_(stripped_)?peptide' src/msmu/docs src/msmu/tests -M 210` (exit 0)
  - `rg -n 'count_(stripped_)?peptide|def aggregate_identification|class FeatureRanker|def median_intensity' src/msmu/msmu/_preprocessing/_summarisation.py` (exit 0)
  - `rg -n 'purity|doi|reference' src/msmu/docs/how-it-works/purity.md` (exit 0)
  - `rg -n 'target.decoy|q.value|Elias|Storey' src/msmu/msmu/_statistics/_target_decoy_q.py src/msmu/docs/how-it-works/inference.md` (exit 0)
  - `rg -n '.' src/msmu/msmu/_preprocessing/_summarisation.py -m 1` (exit 0)
  - `rg -n 'filter|purity' src/msmu/docs/tutorials/dda-tmt.ipynb -M 220` (exit 0)
  - `rg -n '^[[:space:]]*(bound|event|outputs|return|result|log|"parameters")' src/msmu/msmu/_core/_provenance.py -m 100` (exit 0)
  - `rg -n '^(def|    assert)' src/msmu/tests/test_preprocessing_filter.py -m 45` (exit 0)
  - `rg -n '^' src/msmu/msmu/_preprocessing/_summarisation.py --max-columns 180 -m 0` (exit 1)
  - `sed -n '604,630p' src/msmu/msmu/_preprocessing/_summarisation.py` (exit 0)
  - `rg -n 'contaminant' src/msmu/docs/tutorials/dda-tmt.ipynb -M 200` (exit 0)
  - `sed -n '26,72p' src/msmu/docs/how-it-works/dea.md` (exit 0)
  - `rg -n 'min_pct|observed|eligib' src/msmu/msmu/_tools/_dea.py -m 30` (exit 0)
  - `rg -n 'count_stripped_peptide|Group the|agg\(|_make_filter_mask|_mask_quantification|rank_mask =|if self._filter_dict' src/msmu/msmu/_preprocessing/_summarisation.py` (exit 0)
  - `rg -n '^.' src/msmu/docs/how-it-works/dea.md -m 59` (exit 0)
  - `rg -n 'empty|zero.length|0, 0' src/msmu/tests -g '*filter*'` (exit 1)

  - `cat report.md` (exit 0)
  - `rg -n '^|$' src/msmu/msmu/_preprocessing/_summarisation.py -m 855` (exit 0)

- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

msmu builds named masks from feature or sample metadata and applies them to subset a modality. The documented workflows cover q-value and score thresholds, overall missingness, and missingness within groups. The rules are documented, while the review found gaps in accounting for label-dependent selection, recording removals, and testing empty inputs to mask creation and application.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| FLT-STD-DOC | ✓ | The filtering guide and API describe the rules and their inputs. See 1. |
| FLT-UNB-LABELS | ✗ | Group labels can determine which features and samples survive, with no documented adjustment for that upstream selection. See 2. |
| FLT-PRV-RECORD | ✗ | The output records filter calls and parameters but lacks a recoverable item-level record of removals. See 3. |
| FLT-STD-TEST | ✗ | Tests cover expected selections and all-missing features, with empty-input coverage limited to missingness calculation. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| filter by q-value or score | found | [msmu.pp.add_filter() → msmu.pp.apply_filter() on a q-value or score column](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L150-L171), [score documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L24-L32), [q-value documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L50-L59) |
| filter by number of peptides per protein | unclear | [msmu.pp.to_protein() → msmu.pp.add_filter() → msmu.pp.apply_filter() on count_stripped_peptide](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L620-L620), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/dda-tmt.ipynb#L878-L878). The rollup computes a distinct stripped-peptide count, and the generic comparison can use that column. The tutorial shows the column but gives no minimum-support filtering recipe or instructions for providing the corresponding metric when decoys are present. |
| filter by detection count across all samples | found | [msmu.pp.calculate_missingness() → msmu.pp.add_filter() → msmu.pp.apply_filter() on n_missing or missing_ratio](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_missingness.py#L72-L81), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L100-L116) |
| filter by detection count per group | found | [msmu.pp.calculate_missingness() → msmu.pp.add_filter() → msmu.pp.apply_filter() on missing_ratio_<level> with group_obs](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_missingness.py#L83-L101), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_missingness.py#L41-L59) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| filter samples or features by metadata | [msmu.pp.add_filter() → msmu.pp.apply_filter() on observation or feature metadata](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L65-L89) |
| filter by contaminant flag | [msmu.pp.add_filter() → msmu.pp.apply_filter() on contaminant](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L150-L171) |
| filter PSM contributions by precursor isolation purity | [msmu.pp.to_peptide(purity_threshold=...)](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L94-L110) |
| exclude shared peptides before protein rollup | [msmu.pp.to_protein()](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L235-L250) |
| restrict quantification rollup to top-ranked features | [msmu.pp.to_peptide(), msmu.pp.to_protein(), msmu.pp.to_ptm() with top_n and rank_method](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L804-L852) |

# Details

## 1. FLT-STD-DOC: Filter rules

The guide specifies which columns supply filter values, the available comparison operators, how missing values are treated, and how to select stored masks. The examples specify a strict q-value cutoff, a score cutoff and a sample condition rule. The missingness API defines the overall count and denominator, how group labels affect denominators, and the convention for decoys. For a fixed sample set, a maximum missing count or fraction is equivalent to a minimum observed count or fraction. Within groups, the available statistic is a missing fraction for each observed group, which can be thresholded directly.

These filtering rules are direct comparisons and count-derived thresholds, so a primary method reference is inapplicable to the comparisons themselves. For the precursor purity metric used by the TMT rollup, the guide defines the metric and cites the pyOpenMS publication. The rollup guide also identifies the ranking and peptide selection rules.

- [Filter operators, score example and naming](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L12-L48)
- [Q-value and sample rules](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L50-L69)
- [Missingness definitions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_missingness.py#L41-L59)
- [Precursor purity definition and reference](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/purity.md#L3-L20)
- [Rollup selection rules](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L93-L97)
- [Protein rollup selection](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L215-L224)

## 2. FLT-UNB-LABELS: Experimental labels in filtering

Overall missingness sums observations across all samples. With `group_obs`, the function reads the specified observation labels, selects the matrix rows for each group and writes group-specific fractions. A mask on one of those fractions can remove features before testing. The metadata filter can also remove samples based directly on a condition label, as shown in the guide.

The differential expression guide documents within-test eligibility through `min_pct`, and corrections based on the current comparison. That eligibility rule operates on the supplied data. The reviewed filtering and testing paths provide no documented adjustment for features or samples already removed using group labels, or explanation of the inferential consequence of that upstream selection.

- [Overall and group-wise missingness calculations](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_missingness.py#L77-L101)
- [Condition-based sample selection](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L61-L69)
- [Application of observation masks](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L242-L267)
- [Differential expression inputs and eligibility](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L9-L30)
- [Multiple-testing correction](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L45-L66)

## 3. FLT-PRV-RECORD: Removal records and recovery

Before application, masks are stored on the feature and observation axes, and explicit names have their conditions stored in `uns["filter_conditions"]`. The provenance decorator records call parameters. Application slices the selected modality on both axes, subsets the decoy table and decoy masks to retained entries, and returns the copied result. The filtered output contains no separate record identifying every rejected entry, its failing rule or its removed data.

The test suite asserts replay and script reproduction from a retained H5MU source. The documented replay mechanism depends on original inputs. This supports reproducing a filtering run when those inputs remain available.

- [Mask storage and named conditions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L113-L147)
- [Call parameter serialization](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L573-L581)
- [Result and decoy subsetting](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L297-L316)
- [Replay using original inputs](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L74-L76)
- [Filtering replay test](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_filter.py#L400-L424)

## 4. FLT-STD-TEST: Known results and edge cases

Tests assert exact retained features and decoys for score filtering, exact retained samples for group metadata filtering, expected group-wise missing fractions for dense and sparse inputs, and removal of an all-missing feature. The no-observation fixture asserts a clear error from `calculate_missingness()`. The mask application suite tests absent filter names and a nonempty input whose intersection produces an empty result. I found no zero-length input assertion for `add_filter()` or `apply_filter()`.

- [Known score selection for targets and decoys](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_filter.py#L33-L40)
- [Known group-based sample selection](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_filter.py#L185-L193)
- [Expected missingness fractions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_missingness.py#L53-L69)
- [All-missing feature removal](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_missingness.py#L76-L81)
- [Zero-observation input to missingness counting](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_missingness.py#L119-L124)
- [Nonempty input with empty output](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_filter.py#L338-L354)

# Defects noticed

- The guide says a variable filter source column must exist in the decoy table. A varm source instead reindexes the target mask to decoy IDs and fills unmatched IDs with false. [Guide](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L139-L146), [decoy mask code](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L131-L142).
- The TMT tutorial describes excluding features below the purity cutoff. The strict greater-than comparison also excludes features exactly at the cutoff. [Tutorial](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/dda-tmt.ipynb#L608-L608), [threshold code](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L94-L101).

# Not run

- Runtime behavior, examples, tests, and replay were not executed under the source-only review protocol.
- The exact Codex harness version and model identifier were unavailable in the reviewed session metadata.
