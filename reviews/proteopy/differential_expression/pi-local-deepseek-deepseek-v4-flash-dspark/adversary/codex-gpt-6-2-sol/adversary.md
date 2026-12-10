---
title: "proteopy — Differential expression: adversary review"
author: "Codex (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteopy
  part: differential_expression
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: Codex version unavailable
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: DEA-STD-SPEC
      outcome: "confirmed"
      reason: "The docstring specifies the tests and input assumptions, but the results do not carry the full specification or assumptions. See 1."
    - criterion: DEA-STD-OUTPUT
      outcome: "disputed"
      reason: "The cited ANOVA range ends before the per-group means it is said to show. See 2."
    - criterion: DEA-UNB-MULTIPLE
      outcome: "confirmed"
      reason: "The documented correction runs per comparison, while the documentation does not explain how imputation affects test statistics. See 3."
    - criterion: DEA-PRV-INPUT
      outcome: "disputed"
      reason: "The result key identifies the source matrix but omits the exact values used after preprocessing. See 4."
    - criterion: DEA-STD-TEST
      outcome: "confirmed"
      reason: "The related assertions test slot parsing, and no differential-abundance parameter-recovery test was found. See 5."
    - criterion: DEA-UNC-REPORT
      outcome: "confirmed"
      reason: "The result tables expose test statistics and p-values without standard errors, degrees of freedom or confidence intervals. See 6."
  feature_checks:
    - label: "differential-expression testing"
      outcome: "confirmed"
      reason: "The public, documented entry point dispatches group-comparison tests and stores the per-feature results. See 7."
    - label: "one-way ANOVA for multi-group comparison"
      outcome: "duplicate"
      reason: "The existing differential-expression testing row covers this documented omnibus group test. See 8."
  not_run:
    - "Runtime behavior, tests, builds and notebook execution were not checked because this review is source-only."
    - "Generated Sphinx API pages were not present in the pinned clone. The checked-in stubs and docstrings were available."
    - "The adversary harness version and backend model identifier were not exposed in the session metadata available to this review."
---
# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteopy
> Part: differential_expression
> Components, each to be cloned at the given version:
> - proteopy: https://github.com/UKHD-NP/proteopy at v0.1.1
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: proteopy at 75b031b20837be74f75e3f2be47acb2148a52be7 (v0.1.1).
- Session read: pi recorded 74 shell calls, 12 file reads, one report write and two report edits. Searches with no matches exited 1, and an attempted Python YAML check failed on a missing PyYAML import. The reviewer subsequently parsed the report with Ruby. The session supports the report's material claims about cloning and inspection. Its command summary omits the harness checks and report validation commands. The command and file-read inventory follows in recorded order.
  - Read: `<repository>/skills/qpda-review/SKILL.md`
  - Shell: `` ls -la <repository>/skills/qpda-review/references/ ``
  - Shell: `` ls -la <run-dir> ``
  - Read: `<repository>/skills/qpda-review/references/partlist.md`
  - Read: `<repository>/skills/qpda-review/references/report-template.md`
  - Shell: `` ls -la <repository>/skills/qpda-review/references/standards/ ``
  - Read: `<repository>/skills/qpda-review/references/standards/regression.md`
  - Shell: `` grep -n "G5.6\|G5.4\|G5.5\|G5.8\|G5.10\|G5.12" <repository>/skills/qpda-review/references/standards/general.md ``
  - Read: `<repository>/skills/qpda-review/references/standards/general.md` (offset 480, limit 50)
  - Shell: `` git clone --depth 1 --branch v0.1.1 https://github.com/UKHD-NP/proteopy src/proteopy ``
  - Shell: `` git -C src/proteopy rev-parse HEAD ``
  - Shell: `` git -C src/proteopy log -1 --oneline ``
  - Shell: `` ls -la src/proteopy ``
  - Shell: `` ls -la src/proteopy/proteopy ``
  - Shell: `` ls -la src/proteopy/tests ``
  - Shell: `` ls -la src/proteopy/docs ``
  - Shell: `` ls -la src/proteopy/proteopy/tl ``
  - Shell: `` ls -la src/proteopy/tests/tl ``
  - Shell: `` ls -la src/proteopy/proteopy/pp ``
  - Read: `src/proteopy/proteopy/tl/stat_tests.py`
  - Shell: `` cat src/proteopy/proteopy/tl/__init__.py ``
  - Shell: `` cat src/proteopy/proteopy/__init__.py ``
  - Shell: `` cat src/proteopy/README.md ``
  - Shell: `` rg -l -i "differential" src/proteopy --glob '!*.ipynb' ``
  - Shell: `` rg -n -i "differential" src/proteopy/docs ``
  - Shell: `` cat src/proteopy/proteopy/get/stat_tests.py ``
  - Shell: `` cat src/proteopy/proteopy/get/__init__.py ``
  - Shell: `` rg -l -i "differential_abundance|stat_test|ttest|welch|anova" src/proteopy/tests ``
  - Shell: `` cat src/proteopy/docs/sphinx/source/api/tl.rst ``
  - Shell: `` ls -laR src/proteopy/tests ``
  - Read: `src/proteopy/tests/utils/test_parsers.py`
  - Shell: `` grep -n "parse_stat_test_varm_slot" src/proteopy/proteopy/utils/parsers.py ``
  - Read: `src/proteopy/proteopy/utils/parsers.py` (offset 259, limit 120)
  - Read: `src/proteopy/proteopy/pl/stat_tests.py`
  - Shell: `` ls -la src/proteopy/proteopy/utils ``
  - Shell: `` grep -n "def volcano_plot" src/proteopy/proteopy/utils/stat_tests.py ``
  - Read: `src/proteopy/proteopy/utils/stat_tests.py` (offset 388, limit 200)
  - Shell: `` cat src/proteopy/proteopy/utils/array.py ``
  - Shell: `` grep -n -i "differential\|ttest\|welch\|anova\|moderated\|limma\|mixed\|bayes\|peptide-level\|mixed-effects" src/proteopy/AGENTS.md ``
  - Shell: `` sed -n '1,70p' src/proteopy/AGENTS.md ``
  - Shell: `` cat src/proteopy/HISTORY.md ``
  - Shell: `` sed -n '1100,1260p' src/proteopy/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb ``
  - Shell: `` rg -n "differential_abundance|_perform_ttest|_execute_anova|ttest_ind|f_oneway|pval_adj|logfc" src/proteopy/tests ``
  - Shell: `` rg -n "impute|imputed|downshift|group_by" src/proteopy/proteopy/pp/imputation.py ``
  - Read: `src/proteopy/proteopy/pp/imputation.py` (offset 184, limit 210)
  - Shell: `` rg -n -i "welch|anova|ttest|differential|stat_test|multipletests|parameter.recovery|recovery" src/proteopy/tests ``
  - Shell: `` cat src/proteopy/proteopy/pp/__init__.py ``
  - Shell: `` nl -ba src/proteopy/proteopy/tl/stat_tests.py | sed -n '1,60p' ``
  - Shell: `` grep -n "^def \|^    # Compute logFC\|^    tstats, pvals = stats.ttest_ind\|^    reject, pval_adj\|^        results_df = pd.DataFrame\|^        target.varm\[slot_name\]\|^        slot_name = f\|^    results\[\"pval_adj\"\]\|^    results\[\"is_diff_abundant\"\]\|^    # Multiple testing correction\|^    results\[f\"mean_\|fstats, pvals = stats.f_oneway\|    results = {\|^    results = dict\|^        results\['mean1'\]\|^        results\['mean2'\]\|^        results\['logfc'\]\|^        results\['tstat'\]\|^        results\['pval'\]" src/proteopy/proteopy/tl/stat_tests.py ``
  - Shell: `` nl -ba src/proteopy/proteopy/tl/stat_tests.py | sed -n '173,270p' ``
  - Shell: `` nl -ba src/proteopy/proteopy/tl/stat_tests.py | sed -n '622,720p' ``
  - Shell: `` nl -ba src/proteopy/proteopy/tl/stat_tests.py | sed -n '720,1000p' ``
  - Shell: `` grep -n "differential\|Differential\|t-test\|Welch" src/proteopy/README.md src/proteopy/HISTORY.md ``
  - Shell: `` nl -ba src/proteopy/docs/sphinx/source/api/get.rst ``
  - Shell: `` nl -ba src/proteopy/README.md | sed -n '55,65p;120,150p' ``
  - Shell: `` nl -ba src/proteopy/HISTORY.md | sed -n '10,20p;50,60p' ``
  - Shell: `` nl -ba src/proteopy/proteopy/tl/stat_tests.py | sed -n '445,525p' ``
  - Shell: `` grep -n "differential_abundance\|volcano\|tests(" src/proteopy/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb | head -40 ``
  - Shell: `` nl -ba src/proteopy/docs/sphinx/source/index.rst | sed -n '15,45p' ``
  - Shell: `` nl -ba src/proteopy/docs/sphinx/source/api/tl.rst ``
  - Shell: `` grep -n "^def differential_abundance_df\|^def tests\|df\[\"test_type\"\] = parsed\[\"test_type\"\]\|df\[\"group_by\"\] = parsed\[\"group_by\"\]\|df\[\"design\"\] = parsed\[\"design\"\]\|parsed = parse_stat_test_varm_slot" src/proteopy/proteopy/get/stat_tests.py ``
  - Shell: `` nl -ba src/proteopy/proteopy/get/stat_tests.py | sed -n '12,40p;140,160p;193,250p' ``
  - Shell: `` grep -n -i "imputation\|imputed\|mask\|uns\[" src/proteopy/proteopy/tl/stat_tests.py ``
  - Shell: `` grep -n -i "peptide" src/proteopy/proteopy/tl/stat_tests.py ``
  - Shell: `` grep -rn -i "peptide" src/proteopy/proteopy/tl/*.py | head -40 ``
  - Shell: `` grep -rn -i "mixedlm\|mixed_model\|OLS\|ols(\|statsmodels.formula\|lm(\|mixed-effects\|LinearMixed\|bayes\|pymc\|emcee\|stan" src/proteopy/proteopy ``
  - Shell: `` nl -ba src/proteopy/tests/utils/test_parsers.py | sed -n '1,30p' ``
  - Shell: `` grep -n "copro" src/proteopy/proteopy/pl/stat_tests.py ``
  - Shell: `` grep -n "volcano" src/proteopy/proteopy/pl/__init__.py ``
  - Shell: `` grep -n "def volcano" src/proteopy/proteopy/pl/stat_tests.py ``
  - Shell: `` grep -rn "volcano_plot" src/proteopy/proteopy | head ``
  - Shell: `` env | grep -i "PI_\|MODEL\|HARNESS" ``
  - Shell: `` pi --version 2>/dev/null || echo "pi version not found via --version" ``
  - Shell: `` nl -ba src/proteopy/proteopy/pp/imputation.py | sed -n '159,182p;210,220p;255,266p' ``
  - Shell: `` date +%Y-%m-%d ``
  - Wrote `./report.md`.
  - Shell: `` cd <run-dir> && python3 -c "import yaml,sys; d=yaml.safe_load(open('report.md')); print('YAML OK'); print('tool',d['qpda']['tool']); print('part',d['qpda']['part']); print('verdicts',len(d['qpda']['verdicts'])); print('features',len(d['qpda']['features'])); print('new_features',len(d['qpda']['new_features'])); print('defects',len(d['qpda']['defects'])); print('not_run',len(d['qpda']['not_run']))" ``
  - Shell: `` cd <run-dir> && node -e "const fs=require('fs'); const s=fs.readFileSync('report.md','utf8'); const m=s.match(/^---\n([\s\S]*?)\n---\n/); if(!m){console.log('no front matter');process.exit(1)} console.log('front matter found, length',m[1].length);" ``
  - Shell: `` cd <run-dir> && sed -n '1,75p' report.md ``
  - Shell: `` cd <run-dir> && ruby -ryaml -e "s=File.read('report.md'); m=s.match(/^---\n(.*?)\n---\n/m); d=YAML.load(m[1]); puts 'YAML OK'; puts d['qpda']['tool']; puts d['qpda']['part']; puts d['qpda']['verdicts'].size; puts d['qpda']['features'].size; puts d['qpda']['new_features'].size; puts d['qpda']['defects'].size" 2>&1 ``
  - Shell: `` cd <run-dir> && nl -ba src/proteopy/tests/tl/test_copro.py | sed -n '1,40p' ``
  - Shell: `` cd <run-dir> && nl -ba src/proteopy/proteopy/pl/__init__.py | sed -n '20,32p' ``
  - Shell: `` cd <run-dir> && nl -ba src/proteopy/proteopy/pl/stat_tests.py | sed -n '385,392p' ``
  - Shell: `` cd <run-dir> && grep -oE "https://github.com/UKHD-NP/proteopy/blob/[a-f0-9]+/[^#)]+" report.md | sort -u ``
  - Read: `./report.md`
  - Shell: `` cd <run-dir> && ruby -ryaml -e "s=File.read('report.md'); m=s.match(/^---\n(.*?)\n---\n/m); d=YAML.load(m[1]); v=d['qpda']['verdicts']; v.each{|x| puts x['criterion']+' = '+x['verdict']}; puts '---'; d['qpda']['features'].each{|f| puts f['label']+' -> '+f['status']}; puts '--- new:'; d['qpda']['new_features'].each{|f| puts f['label']}" 2>&1 ``
  - Shell: `` cd <run-dir> && git -C src/proteopy status --short ``
  - The two edits updated evidence links in `./report.md`.
- Prompt check: “passed: the session's first user message equals the rendered prompt”

# Headline

Four verdicts are confirmed and two are disputed. There are zero false feature claims, and the proposed ANOVA feature duplicates the existing differential-expression testing row. The session shows no ProteoPy installation or execution, and the pinned repository's [AGENTS.md](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/AGENTS.md#L1-L5) contains development instructions addressed to LLM-based assistants that were treated as repository text.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| DEA-STD-SPEC | ✗ | confirmed | The docstring specifies the tests and input assumptions, but the results do not carry the full specification or assumptions. See 1. |
| DEA-STD-OUTPUT | ✗ | disputed | The cited ANOVA range ends before the per-group means it is said to show. See 2. |
| DEA-UNB-MULTIPLE | ✗ | confirmed | The documented correction runs per comparison, while the documentation does not explain how imputation affects test statistics. See 3. |
| DEA-PRV-INPUT | ✓ | disputed | The result key identifies the source matrix but omits the exact values used after preprocessing. See 4. |
| DEA-STD-TEST | ✗ | confirmed | The related assertions test slot parsing, and no differential-abundance parameter-recovery test was found. See 5. |
| DEA-UNC-REPORT | ✗ | confirmed | The result tables expose test statistics and p-values without standard errors, degrees of freedom or confidence intervals. See 6. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| differential-expression testing | confirmed | The public, documented entry point dispatches group-comparison tests and stores the per-feature results. See 7. |
| one-way ANOVA for multi-group comparison | duplicate | The existing differential-expression testing row covers this documented omnibus group test. See 8. |

# Details

## 1. DEA-STD-SPEC: Model specification and assumptions

The public signature accepts a method, grouping column and comparison setup. The docstring describes variance assumptions, sample requirements and intensity scale. The result key retains part of the specification, while the returned AnnData or in-place result has no formula interface or stored assumption record. RE1.0 permits a documented reason to omit the formula interface, and the entry point gives none. RE1.4 concerns input assumptions and RE4.4 concerns access to the model specification. The session opened each cited range.

- [Signature and assumptions](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L622-L720)
- [Returned object and stored fields](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L721-L763)
- [Storage and return](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L978-L996)

## 2. DEA-STD-OUTPUT: ANOVA citation omits per-group means

The negative conclusion survives inspection. The t-test output includes a fold change, test statistic and p-value. The ANOVA output has an F-statistic, p-value and group means. Neither path exposes standard errors, confidence intervals or per-feature observation counts as required by the criterion and its RE4.2, RE4.3 and RE4.5 references. The report's ANOVA citation stops at line 518, and the code adds group means at lines 520–525. The reviewer opened those lines, but the cited range itself omits the code it claims to show.

- [t-test fields](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L250-L269)
- [ANOVA citation and per-group means below it](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L509-L525)
- [Documented columns](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L747-L763)

## 3. DEA-UNB-MULTIPLE: Correction and imputed input

The docstring describes Bonferroni and Benjamini–Hochberg, and the implementation applies the selected correction per comparison. The imputation code records a mask and metadata, while the differential-abundance path reads the matrix and grouping column. The entry point describes filling missing values, and the erythropoiesis tutorial illustrates their effect on the intensity distribution. Neither explains the effect on test statistics. In the cited imputation range, the session opened the mask and metadata helper directly. The fill citation shows the replacement call, while the docstring states the intended behavior.

- [Correction and fill documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L693-L716)
- [Fill path](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L829-L840)
- [Correction implementation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L948-L976)
- [Imputation mask and metadata](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L159-L181)
- [Tutorial description of imputed intensities](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L825-L832)

## 4. DEA-PRV-INPUT: Source layer and effective test input

The result key encodes the method, grouping, contrast and optional layer. The public path can fill missing values or log-transform source values before dispatch, and the result stores neither those settings nor the effective input values. Sharing an AnnData object with the source matrix therefore cannot establish the report's claim about the exact test inputs. The reviewer opened all three cited files and ranges. The cited getter range adds only test type, group and design to the result table. The other cited getter range ends before the layer and design mode fields in the returned record, although those fields appear just below it.

- [Matrix selection and fill](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L829-L840)
- [Transformation and test dispatch](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L899-L945)
- [Result key](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L962-L988)
- [Merged result fields](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/get/stat_tests.py#L144-L155)
- [Test listing fields](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/get/stat_tests.py#L237-L257)

## 5. DEA-STD-TEST: Parameter-recovery tests

The session opened both cited test files and searched the test suite. I checked the suite for the public entry point, statistical helpers and output names. The parser tests assert the decoding of method, contrast and layer. The COPF tests cover proteoform inference. The report's inventory overlooks the test package's __init__.py, but no differential-abundance test fitting a known or simulated relationship was found under RE7.0, RE7.1 or G5.6.

- [Welch slot parser assertions](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/utils/test_parsers.py#L12-L25)
- [COPF test imports](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/tl/test_copro.py#L11-L16)

## 6. DEA-UNC-REPORT: Reported inferential uncertainty

Both cited ranges were opened in the session. The t-test stores t-statistics and p-values, and the ANOVA stores F-statistics and p-values alongside group means. The public path adds adjusted p-values and significance flags. Neither output exposes or documents calibrated uncertainty measures for the estimates. The report's reference to the abundance box plot is imprecise because it plots sample intensities and can annotate p-values. That display supplies no inferential uncertainty for the differential-abundance estimates.

- [t-test outputs](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L256-L269)
- [Documented result fields](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L747-L763)
- [Box plot description](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/stat_tests.py#L899-L905)

## 7. differential-expression testing: Public group testing

The package exports differential_abundance from proteopy.tl. Its API stub and docstring describe comparisons between conditions, and the cited implementation dispatches Student and Welch t-tests and equal-variance ANOVA, then stores per-feature results. The feature is supported on this documented path.

- [Public export](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/__init__.py#L1-L7)
- [Documented tests](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L635-L658)
- [Dispatch and result storage](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L920-L988)

## 8. one-way ANOVA for multi-group comparison: ANOVA within the existing testing row

The neutral label accurately describes the standard equal-variance method. The cited documentation requires at least three groups. The public dispatcher routes anova_oneway through the ANOVA executor, and the cited helper applies scipy.stats.f_oneway per feature and adds group means. The existing differential-expression testing row already covers testing abundance differences between experimental conditions or contrasts, including this omnibus test.

- [ANOVA documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L654-L658)
- [Equal-variance method configuration](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L32-L37)
- [ANOVA calculation and means](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L486-L525)
- [Group selection and helper call](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L576-L611)

# Not run

- Runtime behavior, tests, builds and notebook execution were not checked because this review is source-only.
- Generated Sphinx API pages were not present in the pinned clone. The checked-in stubs and docstrings were available.
- The adversary harness version and backend model identifier were not exposed in the session metadata available to this review.
