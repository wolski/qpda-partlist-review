---
title: "prolfqua — Normalisation: AI-assisted part review"
author: "unattended qpda part-review run (no person named in the prompt) (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-08
qpda:
  schema: 1
  kind: review
  tool: prolfqua
  part: normalisation
  components:
    - name: prolfqua
      repository: https://github.com/fgcz/prolfqua
      version: 2e5aca0ad442a849670ff4ea53c08882c1c2f038
      commit: 2e5aca0ad442a849670ff4ea53c08882c1c2f038
    - name: prolfquapp
      repository: https://github.com/prolfqua/prolfquapp
      version: ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
      commit: ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: NRM-STD-DOC
      verdict: "✗"
      reason: "Every method's mechanism and scale assumptions are documented, but only vsn has a primary reference. See 1."
    - criterion: NRM-UNB-LABELS
      verdict: "✓"
      reason: "No normalisation entry point takes a group or factor label, and the effect of a per-sample shift on contrasts is documented and tested. See 2."
    - criterion: NRM-PRV-RAW
      verdict: "✓"
      reason: "Each method writes the normalised values into a new column and keeps the previous response column in the returned object; prolfquapp keeps the raw object alongside. See 3."
    - criterion: NRM-STD-TEST
      verdict: "✗"
      reason: "Offsets, robust scaling and centring have known-value tests, but the vsn path is only smoke-tested. See 4."
  features:
    - label: choice among several normalisation methods
      status: "found"
      implementation: "transform_lfqdata(lfqdata, method = c(\"robscale\", \"vsn\", \"log2\", \"none\", \"center_to_reference\", \"subtract_offsets\")); prolfquapp: processing_options$transform in the DEA YAML, make_DEA_config_R6(Normalization = ) and the CLI option --normalization"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L54-L97; https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_ProteinDataPrep.R#L124-L149"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/transform_lfqdata.Rd#L17-L48; https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/man/make_DEA_config_R6.Rd#L13-L36"
    - label: median or mean centring
      status: "found"
      implementation: "transform_lfqdata(lfqdata, \"robscale\"), which centres each sample at its median and adds the overall mean of the medians back (LFQDataTransformer$robscale(preserve_mean = ) exposes the choice of adding it back)"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L126-L134; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L455-L463"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/transform_lfqdata.Rd#L35-L36; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L53-L55"
    - label: quantile normalisation
      status: "not found"
    - label: variance-stabilising normalisation
      status: "found"
      implementation: "transform_lfqdata(lfqdata, \"vsn\"), which applies vsn::justvsn() to the intensity matrix and falls back to log2 with a warning for fewer than two samples"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L99-L111"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/transform_lfqdata.Rd#L37-L38; https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L267-L268"
    - label: robust scaling (e.g. z-score with robust estimators)
      status: "found"
      implementation: "transform_lfqdata(lfqdata, \"robscale\", reference = subset), which centres each sample at its median and divides by its MAD relative to the mean MAD, with the medians and MADs taken either from all features or from the reference subset"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L136-L156; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L387-L410"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/transform_lfqdata.Rd#L35-L36; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L54-L55"
  new_features:
    - label: "internal-standard (reference protein) centring"
      implementation: "transform_lfqdata(lfqdata, \"center_to_reference\", reference = subset); prolfquapp: processing_options$internal"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L92-L94; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L516-L552"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L61-L79; https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/man/ProcessingOptions.Rd#L51-L53"
    - label: "correction by per-sample offsets from external calibrants"
      implementation: "transform_lfqdata(lfqdata, \"subtract_offsets\", offsets = named numeric vector)"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L173-L192; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L266-L289"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L81-L98"
  defects:
    - summary: "The LFQDataTransformer examples call LFQData$get_Transformer(), a method that no longer exists at this commit (NEWS records its removal and that the class is no longer exported)."
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L11-L20; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/NEWS.md#L159-L159"
    - summary: "prolfquapp's zipdir_name() man page offers \"quantile\" as a normalisation value, which prolfqua rejects and prolfquapp's own NEWS records as no longer offered."
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/man/zipdir_name.Rd#L25-L37; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-transform_lfqdata.R#L63-L63"
  not_run:
    - "Nothing was installed or executed, so the normalisation methods, the vsn path (vsn is in Suggests) and the vignette's reported numbers were read, not reproduced."
    - "The prolfquapp Quarto reports (QC and DEA tabsets) were only searched for normalisation text; their rendering and the parameters they print were not checked end to end."
    - "Whether the written SummarizedExperiment/Parquet exports carry both raw and normalised columns was checked only where the code that builds them was read, not by opening any artefact."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: prolfqua
> Part: normalisation
> Components, each to be cloned at the given version:
> - prolfqua: https://github.com/fgcz/prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038
> - prolfquapp: https://github.com/prolfqua/prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin (`<repository>/skills/qpda-review`).

# Method

- Components cloned: prolfqua at `2e5aca0ad442a849670ff4ea53c08882c1c2f038`, prolfquapp at `ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6`
- Commands run, verbatim, with their exit status:
  - `git init -q src/prolfqua` / `git -C src/prolfqua fetch -q --depth 1 https://github.com/fgcz/prolfqua 2e5aca0ad442a849670ff4ea53c08882c1c2f038` / `git -C src/prolfqua checkout -q --detach FETCH_HEAD` — exit 0
  - `git init -q src/prolfquapp` / `git -C src/prolfquapp fetch -q --depth 1 https://github.com/prolfqua/prolfquapp ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6` / `git -C src/prolfquapp checkout -q --detach FETCH_HEAD` — exit 0
  - `git -C src/prolfqua rev-parse HEAD`, `git -C src/prolfquapp rev-parse HEAD` — exit 0, SHAs as above
  - `nl -ba` on `R/transform_lfqdata.R`, `R/LFQDataTransformer.R`, `man/transform_lfqdata.Rd`, `vignettes/TransformingLFQData.Rmd`, `vignettes/prolfqua.bib` (prolfqua), `tests/testthat/test-transform_lfqdata.R`, `test-centring.R`, `test-reference-implementations.R`, `test-LFQData.R` (170-310), `test-utilities-float.R`, `test-variance_explained.R` (120-161), `R/prolfqua-package.R` (150-182), `DESCRIPTION`, `README.Rmd` (110-150), `inst/CITATION`; `R/R6_ProteinDataPrep.R`, `R/R6_AppConfiguration.R` (1-120, 440-530), `tests/testthat/test-ProteinDataPrep.R`, `man/zipdir_name.Rd`, `man/make_DEA_config_R6.Rd`, `man/ProcessingOptions.Rd`, `vignettes/Grp2Analysis_V2_R6.qmd` (245-290), `vignettes/bibliography.bib` (373-380), `inst/application/CMD_DEA_CD.R`, `NEWS.md` — exit 0
  - `grep -rn` / `grep -n` over both checkouts for `normalis`, `normaliz`, `transform`, `quantile`, `robscale`, `vsn`, `center_to_reference`, `subtract_offsets`, `get_Transformer`, `HuberVSN2002`, `preprocessCore`, `add_step` — exit 0
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

prolfqua does normalisation in one exported function, `transform_lfqdata()`, with six methods (`robscale`, `vsn`, `log2`, `none`, `center_to_reference`, `subtract_offsets`); prolfquapp selects one of `none`/`vsn`/`robscale` through its YAML, its `make_DEA_config_R6()` argument or its `--normalization` CLI flag and, with `processing_options$internal`, adds reference-protein centring on top. The part is transparent about what it does and does not touch group labels, and it keeps the unnormalised column next to the normalised one, so UNB and PRV pass. The two gaps are documentary and test-related: no primary reference accompanies robust scaling, internal-standard centring or offset correction (only vsn is cited, in a prolfquapp report vignette), and the vsn path has no correctness test beyond "the result differs from log2".

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| NRM-STD-DOC | ✗ | Mechanism and scale assumptions are documented per method, but only vsn has a primary reference. See 1. |
| NRM-UNB-LABELS | ✓ | No entry point takes a group label; the consequence of a per-sample shift on contrasts is documented and tested. See 2. |
| NRM-PRV-RAW | ✓ | The normalised values go into a new response column and the previous one stays in the returned object. See 3. |
| NRM-STD-TEST | ✗ | Known-value tests exist for offsets, scaling and centring, but vsn is only smoke-tested. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| choice among several normalisation methods | found | [`transform_lfqdata(method = )`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L54-L97), [`ProteinDataPrep$transform_data()`](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_ProteinDataPrep.R#L124-L149), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/transform_lfqdata.Rd#L17-L48) |
| median or mean centring | found | [`robscale` (median centring, overall mean added back)](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L126-L134), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L53-L55) |
| quantile normalisation | not found | |
| variance-stabilising normalisation | found | [`transform_lfqdata(lfqdata, "vsn")`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L99-L111), [documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L267-L268) |
| robust scaling (e.g. z-score with robust estimators) | found | [`robscale` / `robscale_subset` (median, MAD)](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L136-L156), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/transform_lfqdata.Rd#L35-L36) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| internal-standard (reference protein) centring | [`transform_lfqdata(lfqdata, "center_to_reference", reference = )`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L92-L94) |
| correction by per-sample offsets from external calibrants | [`transform_lfqdata(lfqdata, "subtract_offsets", offsets = )`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L173-L192) |

# Details

## 1. NRM-STD-DOC: assumptions yes, primary references mostly no

The one exported entry point documents every method: the roxygen block of `transform_lfqdata()` and its generated `.Rd` describe, per method, what is done to which scale (`"robscale"` log2 then centre by median and scale by MAD with the overall mean added back; `"vsn"` matrix variance-stabilisation with a log2 fallback and a warning below two samples; `"log2"`, `"none"`, `"center_to_reference"`, `"subtract_offsets"`), which methods expect untransformed intensities, and a dedicated "Centring and contrasts" section that states how a per-sample shift moves contrasts and the average abundance. The vignette adds the modelling assumption for offsets — the caller must establish that the external measurement tracks a multiplicative effect shared by the features of that sample — and the internal-standard section states that the reference median becomes zero per sample. prolfquapp's report vignette explains the two selectable methods to the end user and states their assumption ("after normalization all samples have an equal mean and variance and a similar distribution", and the caution that normalisation can amplify systematic errors when many values are missing).

What is missing is the primary reference. `transform_lfqdata.Rd` and the `TransformingLFQData` vignette cite no literature for robust (median/MAD) scaling, for internal-standard centring or for offset correction, and the package's own standards note claims G1.0 on the strength of the package citation and the power-analysis references only. A reference for the variance-stabilising method does exist, but only on the prolfquapp side: the report vignette prints `[@HuberVSN2002]` for `vsn` and `bibliography.bib` resolves it to Huber et al. (2002). So G1.3 (terminology and assumptions clarified) is met for the selectable methods, G1.0 is met for one method and not for the rest; since not every method carries a primary reference, the criterion is not met.

- [transform_lfqdata roxygen docs](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L1-L48)
- [transform_lfqdata.Rd, method descriptions](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/transform_lfqdata.Rd#L33-L58)
- [vsn wrapper with fallback and warning](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L99-L111)
- [vignette: method table](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L51-L59)
- [vignette: internal standards](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L61-L79)
- [vignette: offsets and their assumption](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L81-L98)
- [prolfquapp report vignette: method statements, vsn citation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L253-L277)
- [bibliography entry HuberVSN2002](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/bibliography.bib#L373-L380)
- [package-level G1.0 standards note](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/prolfqua-package.R#L169-L174)

## 2. NRM-UNB-LABELS: no group label enters normalisation

`transform_lfqdata()` takes only `lfqdata`, `method`, `reference` and `offsets`; there is no factor, condition or contrast argument anywhere in the normalisation path. The scales used by `robscale` come either from all features (`get_scales()` → `.lfqdata_robscales()` splits the long response by sample only) or from a user-chosen `reference` subset, and `center_to_reference` / `subtract_offsets` use only the reference subset or the caller's offsets. prolfquapp selects the method from its configuration and, with `processing_options$internal`, restricts the reference to named protein IDs — protein IDs, not group labels.

The tool also documents and tests the consequence of a per-sample shift for the test: the "Centring and contrasts" section states that a per-sample shift moves every feature of that sample equally, that a contrast changes by the difference of the group mean offsets, and that a shift common to all samples changes `avg_abundance` but not the contrast estimates, standard errors or p-values. `test-centring.R` asserts exactly that: `preserve_mean` changes the average abundance but leaves estimate, standard error, statistic and p-value equal, a common offset of 3 shifts `avg_abundance` by 3 and leaves estimates unchanged, and a per-group offset moves one contrast by its difference. Normalisation is an explicit step, never applied inside a model, so the degrees of freedom of the test are untouched by it.

- [transform_lfqdata signature and dispatch](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L54-L97)
- ["Centring and contrasts" section](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L22-L31)
- [scales per sample only](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L412-L423)
- [test-centring.R: effect on contrasts](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-centring.R#L13-L38)
- [prolfquapp transform_data, no group input](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_ProteinDataPrep.R#L124-L149)

## 3. NRM-PRV-RAW: raw column kept next to the normalised one

Every path writes the normalised values into a new column of the long table and leaves the previous response column in place: `.transform_work_intensity()` appends `<func>_<response>` to `pdata`, which is the caller's long data; `.scale_with_subset()` appends a new column to `lfqdata$data_long()`; the matrix path joins the transformed matrix back onto `lfqdata$data_long()`; and `center_to_reference()` left-joins the reference summaries onto the data and keeps both centred columns. `LFQDataTransformer$initialize()` clones the input, `transform_lfqdata()` documents that `lfqdata` is not changed, and each result continues the provenance record with a `transform_lfqdata` step carrying its arguments (and the reference record for the subset methods).

`test-LFQData.R` pins this for the offset path: after `subtract_sample_offsets(c(B = -2, A = 1))` the adjusted column is the hand-computed `c(8, 7, 12, NA, 6, 12)` and the result restricted to the original column names is identical to the input table, i.e. the unnormalised column survives. On the prolfquapp side `ProteinDataPrep$transform_data()` renames the pre-normalisation response to `abundance` and keeps that object as `lfq_data`, while the normalised object becomes `lfq_data_transformed`; both are passed on (`lfq_raw` and the normalised object) to `DEAnalyse`, which documents `lfq_data_raw` as the raw, untransformed LFQData used for reporting.

- [docstring: new LFQData, input unchanged](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L1-L4)
- [new column appended to the long data](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L291-L330)
- [matrix path joined back onto the long data](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L466-L484)
- [provenance step recorded](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L230-L236)
- [test: raw column retained, adjusted values known](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-LFQData.R#L203-L232)
- [prolfquapp keeps the raw object](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_ProteinDataPrep.R#L124-L149)
- [prolfquapp passes raw and normalised on](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_ProteinDataPrep.R#L197-L209)

## 4. NRM-STD-TEST: known-value tests for most methods, none for vsn

Tests with fixed, hand-computed expectations exist for several methods. `test-LFQData.R` builds a six-row table, applies offsets `A = 1`, `B = -2` and expects `c(8, 7, 12, NA, 6, 12)` plus unchanged within-sample differences; `test-utilities-float.R` checks `.apply_robscales()` on a fixed matrix with a near-zero MAD against `c(-1, 0, 1)` and the warning; `test-transform_lfqdata.R` checks that each facade method equals the corresponding `LFQDataTransformer` composition, that offsets subtract per sample, that the reference is required exactly where it is used and that `method = "quantile"` is rejected, that `center_to_reference` names samples without a finite reference, and that `preserve_mean`/offsets leave contrasts intact; prolfquapp's `test-ProteinDataPrep.R` expects the hand-computed `c(-1, -1, -1, 1, 1, 1, 6, 5, 4)` for the internal-standard calibration. Randomness that enters around normalisation is seeded: the variance-explained check uses `withr::local_seed(1)` and the vignette's null-split calibration passes `seed = 1`.

The vsn path is the gap. Its test skips when `vsn` is not installed, then asserts only that the result is flagged transformed and that it differs from the log2 result, plus the one-sample fallback warning — no comparison against a known result, a stored reference or an independent implementation, which is what G5.4b/G5.4c would ask for a re-used method. The methods that compute scales themselves are covered by known values; vsn, which delegates to `vsn::justvsn()`, is not, so the criterion is not met as stated for the part's methods as a whole.

- [test-LFQData.R: offset correctness with known values](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-LFQData.R#L203-L232)
- [test-utilities-float.R: scaling against known values, zero-MAD warning](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-utilities-float.R#L26-L33)
- [test-transform_lfqdata.R: methods, argument checks, error cases](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-transform_lfqdata.R#L6-L64)
- [test-transform_lfqdata.R: vsn smoke test only](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-transform_lfqdata.R#L66-L80)
- [test-variance_explained.R: seeded check that robscale raises explained variance](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-variance_explained.R#L133-L146)
- [prolfquapp test: internal-standard calibration against known values](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-ProteinDataPrep.R#L88-L97)
- [vignette: seeded null-split calibration of a normalisation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L129-L177)

# Defects noticed

- The `@examples` block of the internal `LFQDataTransformer` class calls `lfqcopy$get_Transformer()` in several places ([R/LFQDataTransformer.R#L11-L20](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L11-L20)); no such method exists at this commit and [NEWS.md#L159](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/NEWS.md#L159-L159) records that `LFQData$get_Transformer()` was removed and `LFQDataTransformer` is no longer exported (the `NAMESPACE` exports only `transform_lfqdata` and `transform_response`). The examples also show quantile normalisation via `intensity_matrix()` with `preprocessCore::normalize.quantiles()`, which is not reachable through an exported entry point.
- prolfquapp's `zipdir_name()` man page documents `transform` with the example value `"quantile"` and uses it in an example ([man/zipdir_name.Rd#L25-L37](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/man/zipdir_name.Rd#L25-L37)), while `transform_lfqdata()` rejects `"quantile"` (asserted in [test-transform_lfqdata.R#L63](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-transform_lfqdata.R#L63-L63)) and [prolfquapp NEWS.md#L40](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/NEWS.md#L40-L40) records that `quantile` is no longer offered.
- `center_to_reference()` computes both `centered_abundance_by_mean` and `centered_abundance_by_median`, but `center_to_reference_cfg()` sets the response to the median column only ([R/LFQDataTransformer.R#L543-L582](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L543-L582)); the mean-centred column is written but not selectable and not mentioned in the documentation.

# Not run

- Nothing was installed or executed: the normalisation methods, the `vsn` path (`vsn` is in `Suggests`) and the numbers reported by the `TransformingLFQData` vignette were read, not reproduced.
- The prolfquapp Quarto reports were searched for normalisation text only; their rendering, and the full set of normalisation parameters they print, were not verified.
- Whether written artefacts (SummarizedExperiment assays, the Parquet export) carry both raw and normalised columns was judged from the code that builds them, not by opening any artefact.
- The skill's `references/criteria.md` and `references/features.md` prose copies were not read separately; the part, its criteria and its feature rows were taken from `references/partlist.yaml`.