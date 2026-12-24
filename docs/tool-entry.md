# Tool entry

A tool entry tells MethodMark which code to review, which sets to include it in and which chapters apply in each set. Save one file as `tools/<tool>.yaml`. Its filename must match the `tool` ID.

## Create or edit an entry

1. Select **Tool editor** in MethodMark’s top navigation and choose **New tool** or **Open YAML**. To start from a release, choose **Configuration → Tool configurations → Edit a copy**. The copy includes all the tool's sets. **Download** on the configuration page returns the original.
2. Fill in the display name, tool ID and at least one pinned repository. Under **Sets & chapters**, select each set and the chapters it covers. Expand **Edit exclusions** under a chapter to omit sections from scoring in that set. Reviewers still assess those sections. Add any paper DOIs at the end of the form.
3. Check **Review preview** for the runs and counted standards per reviewer in each set. Expand the details to see which repositories each run uses. The runner determines which reports can be reused.
4. Choose **View changes** in the YAML panel to compare the draft with the original. Once validation passes, choose **Download YAML** and submit the file in a pull request. Save before closing or reloading the browser tab.

The form and the editable YAML share one draft. On narrow screens, expand **Edit YAML** below the form. Both the website and portable viewer check the draft after you pause typing. Choose **Validate** to check immediately and see all issues. Select an issue to jump to the field or YAML line.

Expand the source beneath a chapter checkbox to read its book citation without changing the selection. You only choose the sets and chapters. MethodMark supplies the attribution.

If the YAML cannot be read, fix it in the YAML panel to resume form editing. The preview marks the previous totals as out of date until the current draft passes.

The [tool schema](https://github.com/wolski/qpda-partlist-review/blob/main/schema/tool.schema.json) supplies completion for editors that understand the YAML language server comment. The repository checks the filename, set memberships, feature assignments and repository coverage before running reviews.

## Which code does a reviewer see?

AlphaPeptTools uses AlphaBase to read input files. Reviewers need both repositories for **data preparation**, but only AlphaPeptTools for the other runs. This is the entry in [tools/alphapepttools.yaml](https://github.com/wolski/qpda-partlist-review/blob/main/tools/alphapepttools.yaml).

```yaml
# yaml-language-server: $schema=../schema/tool.schema.json
schema: 3
tool: alphapepttools
title: AlphaPeptTools
sets:
  quantitative_proteomics:
    chapters:
      general: {}
      exploratory_data_analysis: {}
      regression: {}
      unsupervised_learning: {}
      proteomics_downstream_analysis:
        excluded_sections: [QP4, QP10]
components:
  - name: alphapepttools
    repository: https://github.com/MannLabs/alphapepttools
    version: v0.5.1
    licence: Apache-2.0
    language: Python
  - name: alphabase
    repository: https://github.com/MannLabs/alphabase
    version: v1.8.1
    licence: Apache-2.0
    language: Python
    sections: [QP1]
papers:
  - doi: 10.64898/2026.09.11.750886
```

| Setting | Effect in this example |
| --- | --- |
| `chapters` | Five chapters in quantitative proteomics give AlphaPeptTools eight runs per model. |
| `components[].sections` | The main repository has no restriction. Reviewers also get AlphaBase for the run containing QP1, which covers input and output. |
| `excluded_sections` | Reviewers still assess QP4 and QP10. MethodMark displays those verdicts and omits them from the scores. |

**For a tool with one repository**, leave out `sections` on that component. Every run needs at least one repository.

Use a Git tag or full commit hash for `version`. Read the licence from the package metadata or licence file. In <a href="../index.html#/tools/alphapepttools">Tool configurations</a> you can inspect the current YAML. Each report records the commits used for that review.

## Which chapters apply?

Select `general` in at least one set. The data import and rOpenSci statistical software sets also offer `software_packaging`. A chapter with `{}` includes every section. An omitted chapter schedules no runs in that set.

Add the following chapters when the documentation or public functions at the selected version show that the tool does this work.

| Chapter | Include it when the tool offers |
| --- | --- |
| `exploratory_data_analysis` | Summaries, quality control or exploratory plots |
| `regression` | A model the user specifies through a formula, design matrix or covariates. Fixed group comparisons alone don’t qualify. |
| `unsupervised_learning` | Dimensionality reduction such as PCA, or clustering |
| `proteomics_downstream_analysis` | Proteomics processing or analysis steps covered by the [QPDA standards](https://github.com/wolski/qpda-partlist-review/blob/main/config/standards/qp.md) |

The [run list](https://github.com/wolski/qpda-partlist-review/blob/main/config/runs.tsv) groups sections for review. Each set lists the chapters it uses for this tool. For example, the following excerpt from [ProteoBridge](https://github.com/wolski/qpda-partlist-review/blob/main/tools/proteobridge.yaml) selects two sets.

```yaml
sets:
  quantitative_proteomics:
    chapters:
      general: {}
      proteomics_downstream_analysis:
        excluded_sections: [QP3, QP4, QP6, QP7]
  data_import:
    chapters:
      software_packaging: {}
      general: {}
```

The same repositories are available to both sets. General runs in both rounds. Each exclusion belongs to one chapter within one set. Moving QP3 under General fails validation. Choose `role: reference` beside `chapters` to identify a reference tool. The default role is `member`. Either role accepts an optional HTTPS `review_url` at the same level.

## Register a comparison

For a new set, add one row with a unique ID, title, question, default flag and readable `yaml_key` to `config/sets.tsv`. Mark exactly one default with `1`. Reserve `all` for scheduling. List allowed chapters in display order in `config/set_chapters.tsv`. Add the set to each participating tool file. Keep IDs stable for saved evidence. The <a href="../index.html#/tables/sets">Tables view</a> shows the tables used for that release.

For a new chapter, register its source in `config/books.tsv` if needed. Add one row to `config/chapter_books.tsv` using the chapter ID and book ID, record `original` or `adapted`, and include a short attribution and a note on authorship. The chapter URL is optional. Keep citation edits in these tables because chapter introductions and standards enter review prompts.

After changing book records, set definitions, standards or runs, regenerate the schema, editor inventory and book catalogue with `uv run --frozen python scripts/tool_schema.py` and rebuild the viewer with `make build-web`. The pre-commit hook checks for drift.

Reuse a tool entry when comparing the same software in another set. APB2 alone and the three-component ProteoBridge suite have separate entries and reports because their scope differs. Both entries pin the same APB2 commit.

Give each set its own `prompts/<set>/review.md` and `prompts/<set>/adversary_review.md`. Preview the sets with `qpdac grid review --set all --dry-run`. Each independent round reuses its own eligible reports. Removing a membership leaves other sets intact. When the last membership ends, move the entry to `tools/archived/` and retain earlier reports in their review round. To reactivate a schema 2 file, open it in the editor and explicitly choose its sets and chapters.

## Repository statistics

`qpdac profile alphapepttools` writes `tools/alphapepttools.profile.json`. For all active tools, `qpdac grid profile --set all` creates missing profiles and updates them when measured repositories, pins, papers or the profiler change. Edits to set membership and scoring exclusions alone reuse the measurements. Each profile records its own measurement date in `measured_on`.

- <a href="../index.html#/repositories">Overview → Repositories</a> shows Git history, contributors, source lines, continuous integration files and available test coverage for each repository. AI attribution comes from commit messages. A missing coverage report leaves the percentage unknown.
- <a href="../index.html#/overview">Overview</a> shows OpenAlex citation counts for the DOIs in `papers` under **Cited by** with **All models** selected.

Profiling reads repository history and published data. It runs no review models and contributes no verdicts to the score.
