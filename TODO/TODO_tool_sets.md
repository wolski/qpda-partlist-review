# One tool entry for all its sets

**A contributor can register a tool in one or more existing sets by submitting one YAML file.** They can write it in their own editor or use the [MethodMark tool editor](PLAN_tool_sets.md#editor-workflow). The [implementation plan](PLAN_tool_sets.md) records the migration checks.

## Single form editor

**Implemented locally.** Contributors can complete a tool entry on one page in the top-level Tool editor tab. See the [layout](PLAN_tool_sets.md#desktop-layout) and [acceptance checks](PLAN_tool_sets.md#acceptance-checks-for-the-single-form).

- [x] Remove the six editor subtabs. Keep `#/editor` and direct older bookmarks to the appropriate section. Preserve the draft when leaving and returning.
- [x] Stack Tool, Repositories, Sets & chapters and Papers in one continuous form. Expand repository restrictions and chapter exclusions inline.
- [x] Keep editable YAML and live review totals alongside the form on desktop. Move **View changes** into the YAML panel. Expand run details on demand.
- [x] Keep **New tool**, **Open YAML**, **Reload original**, **Validate** and **Download YAML** in one action bar. Preserve **Edit a copy** and the original download.
- [x] Synchronize both editing directions without losing comments, selection or undo. Validate automatically and link errors to their fields or lines. Block downloads and mark old totals stale until the current draft passes.
- [x] Stack the layout on narrow screens with collapsible YAML and review preview panels. Verify keyboard use and phone layout.
- [x] Test creation, copying, recovery from errors, download and reopening online and offline. Check both ProteoBridge memberships and totals. Update the guides, rebuild the viewer and run `make check`.

## Proposed entry

The relevant part of [ProteoBridge](../tools/proteobridge.yaml) now looks like this. Its repositories, versions, component restrictions and papers stay at tool level.

```yaml
schema: 3
tool: proteobridge
title: ProteoBridge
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

Each chapter lists its own exclusions for that tool and set. `general: {}` includes General with no exclusions. Omitting a chapter leaves it out of the review.

Reviewers still assess the four excluded sections. Their verdicts stay visible but contribute nothing to the downstream analysis chapter score or the overall proteomics score. Both sets retain their own General reports.

## Work

- [x] Make `sets` the only source of membership. Each set requires a nonempty `chapters` mapping and can specify `role` (default `member`, also `reference`) and an optional HTTPS `review_url`.
- [x] Allow `excluded_sections` only under a chapter. Check each section against its parent in [sections.tsv](../config/sections.tsv). An omitted list means no exclusions.
- [x] Use descriptive set and chapter names in YAML. Keep [sets.tsv](../config/sets.tsv) for set definitions and [set_chapters.tsv](../config/set_chapters.tsv) for allowed chapters and display order. Retire `config/set_tools.tsv`.
- [x] Generate a [JSON Schema for tool entries](PLAN_tool_sets.md#4-generate-the-tool-schema) from the registry before converting any active entries. Provide field descriptions and completion for valid set, chapter and section names.
- [x] Convert all active entries from their effective scope. Validate the selected chapters, exclusions, component coverage, roles, links and feature assignments.
- [x] Show each set on the tool page with exclusions listed beneath the affected chapter. Make the downloaded YAML usable as a template.
- [x] Update the [contributor instructions](../README.md#contribute-a-review) and [tool entry guide](../docs/tool-entry.md) with one-set and multi-set examples.

## Tool editor

The completed first version below records the starting point for the [single form](#single-form-editor).

- [x] Add **Tool editor** as a top-level tab after the available sets on the website and in the portable viewer. Its own navigation band contains **Tool**, **Repositories**, **Sets & chapters**, **Papers**, **YAML** and **Preview**.
- [x] Keep **New tool**, **Open YAML**, **Reload original**, **Validate**, **View changes** and **Download YAML** visible across editor subtabs.
- [x] Add **Edit a copy** beside **Download** on each tool configuration page. Open the full entry in the top-level editor and preserve the original download.
- [x] Use the Queue Generator editor's tabbed workflow, context-sensitive choices and clickable validation errors. Keep one draft across the form and YAML views.
- [x] Preview each set's runs, repositories and counted standards. Distinguish sections excluded from scoring from chapters omitted from review.
- [x] Validate locally, show changes and download one schema 3 YAML file for a GitHub contribution. Bundle the same editor and schema with the site and the portable viewer.

## Completed checks for the first version

- [x] A new tool appears in exactly its declared sets with no second registration step.
- [x] The editor opens directly without a selected set. Visiting a set and returning restores the same draft and subtab.
- [x] A contributor can create, validate, download and reopen a tool offline. The Python loader accepts the downloaded file and resolves the same scope as the preview.
- [x] Editing a copy from either of ProteoBridge's sets preserves both memberships. Invalid drafts keep their text and link back to the offending field or line.
- [x] The validator rejects `QP3` under `general` even when the same set includes `proteomics_downstream_analysis`. The error identifies the section and its correct chapter.
- [x] A shared section can count in one set and be excluded in another. Changing an exclusion leaves the underlying review and its prompt intact.
- [x] Before and after migration, the same saved evidence passes validation, produces the same scores and coverage, and leaves the same jobs pending.
- [x] Existing and new releases open together online and in the portable viewer. Published archives, review folders and release numbers remain intact.
