# One tool file, a validation schema and a browser editor

**Implemented locally.** [Tool editor](#editor-workflow) now uses one form. The [checklist](TODO_tool_sets.md#single-form-editor) covers the change from six subtabs. The form uses the same schema, tool files, review selection, scoring and saved evidence.

## Local verification of the editor and migration

The [shared draft](../viewer/src/qpdac/editor/draft.ts) passed the [editor tests](../tests/web/editor.test.mjs). Browser checks covered editing from both sides, following old bookmarks, repairing invalid YAML, undo and reopening downloads. Counting QP3 in a ProteoBridge copy raised the proteomics total from 77 to 78. Scientific data import stayed at 89. Undo restored 77.

The schema 3 migration covers all 39 active tools and 40 memberships. The [tool schema](../schema/tool.schema.json) and [editor inventory](../viewer/src/qpdac/editor/registry.json) come from [one generator](../scripts/tool_schema.py). Tool IDs for collision checks come from the loaded release so adding a tool requires only its own YAML file.

Replaying all three local rounds preserved the baseline below. I compared the saved file hashes, pending paths, prompts, eligible reports, reviews, checks, scores, coverage, feature scans and issue lists. All three rounds still had zero issues. The membership and coverage comparisons use tool IDs because the retired roster also supplied a row order. Members now precede references, with tools in ID order within each role.

In a temporary copy, excluding G1 for ProteoBridge in quantitative proteomics changed only that set's G1, General and overall scores. Adding a new tool from the editor's download added five runs in quantitative proteomics and three in scientific data import. The statistical software set stayed unchanged.

Browser checks covered the website, one ZIP, three ZIPs and a mixed catalog of export formats 10, 11 and 12. Python read the downloaded entries, including the original pins and both ProteoBridge memberships. No reviews ran and no deployment or publication took place. Repeat the evidence comparison on the runner before publishing new results.

## Editor workflow

**A contributor can go from a blank entry to a validated download without changing views.** Keep **Tool editor** in MethodMark’s top navigation after the available sets. Remove its second navigation band. The editor remains independent of the last set visited.

### Desktop layout

The sketch shows [ProteoBridge](TODO_tool_sets.md#proposed-entry) with the long repository fields and YAML abbreviated for space.

```text
Home | Quantitative proteomics | Scientific data import | rOpenSci statistical software | [Tool editor]

[New tool]  [Open YAML]  [Reload original]                              [Validate]  [Download YAML]
tools/proteobridge.yaml                                                        Validated locally

Tool                                         │ YAML                 [Choose reference] [View changes]
Display name             Tool ID             │ schema: 3
ProteoBridge             proteobridge        │ tool: proteobridge
                                             │ title: ProteoBridge
Repositories                                 │ sets:
apb2 · apb-fasta · apb-catalog               │   quantitative_proteomics:
[Add repository]                             │     chapters:
                                             │       general: {}
Sets & chapters                              │       proteomics_downstream_analysis:
☑ Quantitative proteomics                    │         excluded_sections: [QP3, QP4, QP6, QP7]
  ☑ General                                  │   data_import:
  ☑ Proteomics downstream analysis           │     chapters:
    ▸ 4 sections excluded from scoring       │       software_packaging: {}
☑ Scientific data import                     │       general: {}
  ☑ Software packaging                       ├─────────────────────────────────────────────────────
  ☑ General                                  │ Review preview · per reviewer
☐ rOpenSci statistical software              │ Quantitative proteomics    5 runs · 77 standards
                                             │ Scientific data import     3 runs · 89 standards
Papers                                       │ ▸ Runs, repositories and excluded sections
[Add paper]                                  │
```

- **Left column.** Show Tool, Repositories, Sets & chapters and Papers in that order. Keep the primary fields visible. Each repository has a name, URL, pin, licence and language. Put optional section restrictions inside that repository. Show each selected set’s role, optional review link and allowed chapters. Expand exclusions under the relevant chapter. Explain that excluded sections still get reviewed.
- **Right column.** Keep editable YAML and the per-set review totals in view as the form scrolls. Let long YAML scroll within the editor. Put **View changes** next to **Choose reference** and open the diff inline. Keep the preview totals visible when the diff is open. Expand run details on demand. Counts describe configured work per reviewer. Only the runner knows which reviews are pending.
- **Shared actions.** Keep **New tool**, **Open YAML**, **Reload original**, **Validate** and **Download YAML** together above both columns. Show the destination path and validation status once. **New tool** starts with no selected sets. **Edit a copy** beside the original **Download** opens all memberships from the selected release. Preserve the existing schema 2 conversion and the prompt to choose sets for standalone legacy files.

### Editing and validation

1. Form edits update the YAML immediately. Valid YAML edits update the matching controls without moving the caret. Preserve comments, quoted versions, component order, undo history and the current scroll position.
2. On each change, disable download immediately and mark any previous preview out of date. Run validation automatically after a short pause. Keep an untouched blank form quiet. Show problems beside edited fields and list remaining issues in a linked summary. **Validate** runs the full check immediately and reveals all problems.
3. Selecting an issue expands its containing controls and focuses the field or YAML line. Invalid syntax or duplicate keys leave the exact source available for repair and pause form edits. Keep the last valid preview visibly marked as stale. Resume automatically when the document is valid.
4. Refresh the preview and enable **Download YAML** only for the current validated draft. Ignore results from earlier edits. Warn before replacing unsaved work or removing a chapter with exclusions. Keep drafts in the browser tab and retain them when visiting a comparison and returning.

### Narrow screens and keyboard use

When the columns no longer fit, stack the four form sections in the same order. Put **YAML** and **Review preview** in separate collapsible panels below them. Show per-set totals in the collapsed preview summary. Let the buttons wrap, keep errors visible and open the YAML panel when a syntax error needs attention. Reuse the same form and source editor across resizing so typing, selection and undo history survive. Use labelled controls, keyboard-operable disclosures and a status announcement that does not interrupt typing.

## 1. Record what must survive

I validated the three local rounds against `79cd1ea` using [the exporter](../src/qpda_partlist_review/export.py) in each [set workspace](../src/qpda_partlist_review/workflow.py). Reviews, supplementary reports, scores, set coverage, feature scans and issues matched the saved local exports. All three had zero issues.

| Set | Tools | Tool and run pairs | Primary reviews | Adversary reviews | Supplementary | Feature scans | Scans with checks |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Quantitative proteomics | 8 | 58 | 232 | 47 | 8 | 16 | 0 |
| Scientific data import | 5 | 15 | 60 | 15 | 0 | 10 | 6 |
| rOpenSci statistical software | 27 | 97 | 289 | 96 | 0 | 54 | 0 |
| Total | 40 memberships | 170 | 581 | 158 | 8 | 80 | 6 |

There are 39 distinct tools. ProteoBridge has two General runs in each of two independent rounds. Comparing only the 168 distinct tool and run pairs would miss that distinction.

Before conversion, capture a fresh inventory for each set from the same frozen input on both sides of the test. Record tool, run, reviewer, assigned checker, component pins, prompt and report hashes, eligibility, issue reasons, verdicts, coverage and score counts. Include shared reports, supplementary evidence, scan revisions and check paths. Keep private data outside Git.

Record the exact pending output paths for all four [workflow target functions](../src/qpda_partlist_review/workflow.py) with the same roster and filters. Current local counts with all configured harnesses are below.

| Set | Primary | Adversary | Feature scan | Feature check |
| --- | ---: | ---: | ---: | ---: |
| Quantitative proteomics | 0 | 127 | 8 | 16 |
| Scientific data import | 0 | 15 | 5 | 4 |
| rOpenSci statistical software | 99 | 292 | 54 | 54 |

**Require zero added or lost targets.** An empty queue alone cannot prove reuse. The scheduler can skip a nonempty folder even when [evidence validation](../src/qpda_partlist_review/assemble.py) rejects its report.

## 2. Separate readable names from evidence identifiers

Give each set and chapter a unique `yaml_key` in [sets.tsv](../config/sets.tsv) and [chapters.tsv](../config/chapters.tsv). Resolve keys to existing IDs once when reading the tool entry. Validate uniqueness within each namespace. Keep [set_chapters.tsv](../config/set_chapters.tsv) unchanged.

| Kind | YAML key | Stable ID |
| --- | --- | --- |
| Set | `quantitative_proteomics` | `qpda` |
| Set | `data_import` | `data_import` |
| Set | `ropensci_statistical_software` | `ropensci_stats` |
| Chapter | `exploratory_data_analysis` | `eda` |
| Chapter | `proteomics_downstream_analysis` | `qp` |
| Chapter | `software_packaging` | `sp` |
| Chapter | `unsupervised_learning` | `unsupervised` |
| Chapter | `general`, `regression` | unchanged |

Keep command selections, bookmarks, catalog IDs, run names, section codes, standards, output paths and round manifests stable. Preserve the exact [primary and adversary prompts](../src/qpda_partlist_review/prompts.py), including historical templates. [Feature scans](../src/qpda_partlist_review/features.py) depend on the set title, question, ordered rows and rendered prompt. [Feature checks](../src/qpda_partlist_review/feature_checks.py) also use the set ID and saved inputs. Keep all of those unchanged.

## 3. Attach exclusions to each chapter within a set

Follow the [ProteoBridge example](TODO_tool_sets.md#proposed-entry). Each set owns its role, review link and a nonempty mapping of chapter names to settings. A chapter with `{}` participates with no exclusions. An omitted chapter contributes no runs. Preserve `components[].sections` at tool level because it selects repositories for review.

Validate `sets.<set>.chapters.<chapter>.excluded_sections` against the section's actual parent in [sections.tsv](../config/sections.tsv). Reject unknown or repeated sections, a section from another chapter, and any exclusion list at tool or set level in schema 3. Include the YAML path and the expected chapter in errors. For example, `QP3` belongs to `proteomics_downstream_analysis` even if `general` is selected alongside it.

## 4. Generate the tool schema

1. Generate the proposed `schema/tool.schema.json` using JSON Schema Draft 2020-12, matching the dialect of the [export schema](../schema/qpdac.schema.json). The tool schema describes `schema: 3` input. The export and [catalog](../schema/catalog.schema.json) have independent versions.
2. Read the definitions from the [configuration tables](../config/) before loading any tools. Generate allowed set keys, each set's chapter keys and each chapter's section choices from their actual relationships. Give choices readable titles and descriptions. Define required fields, nonempty mappings, valid roles, unique lists and allowed properties at every level. Keep chapter settings with no exclusions valid as `{}`.
3. Commit the deterministic schema and associate it with tool files using the YAML language server comment `# yaml-language-server: $schema=../schema/tool.schema.json`. Include the comment in new downloads for use under `tools/` in a checkout. Check regeneration for drift via the [existing hook stages](../.pre-commit-config.yaml). Reuse the project's development dependency on `jsonschema` for schema tests.
4. Reject duplicate keys during parsing. Keep the [Python loader](../src/qpda_partlist_review/tools.py) and [registry](../src/qpda_partlist_review/sets.py) authoritative for repository checks such as filename agreement, unique components, run coverage and feature assignments. Use shared valid and invalid examples in Python and browser tests. Distinguish browser validation from final repository checks.
5. Start with examples for [DAPAR](../tools/dapar.yaml), [ProteoBridge](../tools/proteobridge.yaml) and [lightr](../tools/lightr.yaml), a reference with a review link. Require failures for a misspelled field, an empty chapter mapping, an unknown set, an invalid chapter for a set and a misplaced exclusion. Review generated completions before bulk conversion.

## 5. Convert the registry once

1. Use the old [registry](../src/qpda_partlist_review/sets.py) to resolve each membership before retiring the table. Write only the intersection of the tool's old chapters and the set's ordered chapters. Look up the parent of every old exclusion and place it under that chapter in each set that includes it. Stop and report any exclusion with no destination. Keep all 40 memberships, 29 reference roles, 30 review links and 10 current exclusions, including the review link on the ordinary member `prolfqua_r`.
2. Seven tools declare Software Packaging outside their active scope. Do not schedule it for them. Preserve all eight supplementary packaging reports as supplementary, including when the run is outside the new scope. Leave archived entries intact and require an explicit set choice on reactivation.
3. Update [tool parsing](../src/qpda_partlist_review/tools.py) and the registry together. Reject duplicate YAML keys before they are overwritten, unknown or empty sets, invalid roles or links, top-level `chapters` and disallowed chapters. Retain the General requirement for tools and check component coverage per scheduled run. Use set chapter order for display and existing run order for execution.
4. Remove the membership file and its table from [the SQL schema](../config/schema.sql). Replace the composite membership foreign key with registry validation. Keep the set and feature foreign keys. Validate every tool-specific [feature assignment](../config/set_features.tsv) against the resolved memberships, preserving blank-tool rows for the whole set. Report the file, row and invalid membership. Never infer a set from a chapter.
5. Update tests and fixtures that require every tool to declare Software Packaging. Verify that current import and statistical software entries retain that chapter. Check [profiling](../workflow.smk) separately because touching every YAML can refresh profiles. Reuse existing measurements when the profiled inputs are unchanged.

## 6. Score and display each chapter within its set

- Resolve exclusions per tool, set and chapter. Have [scoring](../src/qpda_partlist_review/export.py) check the current chapter before counting a verdict in section, chapter and overall totals. Keep excluded verdicts visible and keep exclusions out of prompts, run selection and review coverage.
- Propose [export format 12](../schema/qpdac.schema.json) with an ordered array of chapter records per member, each containing `id` and `excluded_sections` (empty list when none). Keep a single source for exclusions. Update [viewer scoping](../viewer/src/qpdac/projections/sets.ts), types, score tables, improvements and downloads together. Group exclusions by chapter within each set in [tool details](../viewer/src/qpdac/shell/tools.ts).
- For formats 10 and 11, group the original tool exclusions by their section's parent within each selected membership in memory. Preserve original YAML for historical downloads. Keep existing format 1 support in the [portable viewer](../src/qpda_partlist_review/portable.py). Update format checks in Python, TypeScript and the viewer artifact. Test a mixed catalog and three ZIPs loaded together.
- Update [snapshots](../src/qpda_partlist_review/snapshot.py) and archive instructions to use the exported tool YAML and resolved memberships. Remove the dependency on the deleted file from new snapshots. Keep old ZIPs, ledgers and checksums immutable. A changed export can produce a new release from saved reviews.
- Update the tool guide, README, scoring guide, configuration comments, contributor examples, changelog and project instructions. Keep the raw tables view accurate for each export generation.

## 7. Replace the editor subtabs with one form

1. **Simplify navigation.** Use `#/editor` as the single destination in [routes](../viewer/src/qpdac/routes.ts), [types](../viewer/src/qpdac/types.ts), the [app](../viewer/src/qpdac/app.ts) and the [shell](../viewer/src/qpdac/shell/qpdac-app.ts). Remove active-subtab state. Map former links such as `#/editor/sets` and `#/editor/yaml` to the corresponding section of the same form. Keep draft contents and set IDs out of the editor URL. Preserve Home and the comparison navigation.
2. **Compose the page.** Render the four existing [form sections](../viewer/src/qpdac/editor/forms.ts) together in [ToolEditor](../viewer/src/qpdac/editor/tool-editor.ts). Keep a single [CodeMirror editor](../viewer/src/qpdac/editor/source.ts) mounted alongside them. Move the diff into its panel. Split the preview into always-readable totals and expandable run details. Remove cross-tab instructions and navigation handlers. Keep the lazy import and the existing [Edit a copy action](../viewer/src/qpdac/shell/tools.ts).
3. **Synchronize one draft.** Keep the [YAML document and validator](../viewer/src/qpdac/editor/model.ts) authoritative. Apply form edits as targeted document changes. Prevent reciprocal updates from rewriting user input or resetting focus. Reuse the loaded release’s tool IDs for collision checks so typing never causes repeated export downloads. Cancel pending validation on reset and discard late results from older drafts. Keep all draft validation local.
4. **Connect errors and layout.** Replace subtab issue counts with field paths, inline messages and focus targets. Update the [editor styles](../viewer/src/qpdac/editor/editor.css) and [navigation styles](../viewer/src/qpdac/app.css) for a single navigation band, a sticky desktop preview and the stacked mobile view. Let the panels scroll with the page when the viewport is too short to keep both accessible.
5. **Verify and document.** Update the [editor tests](../tests/web/editor.test.mjs), [tool guide](../docs/tool-entry.md) and [contribution instructions](../README.md#contribute-a-review). Rebuild both viewers with `make build-web`, run `make check` and inspect the same draft on desktop and phone. This change uses the existing schema and release formats. It requires no new evidence or runner deployment.

### Acceptance checks for the single form

- Create and download a tool using only the form. Reopen it and confirm the same Python scope. Test direct entry, former editor links, browser Back and Forward, and leaving for a comparison and returning.
- Open ProteoBridge from either set. Confirm **5 runs and 77 counted standards** in quantitative proteomics and **3 runs and 89 counted standards** in scientific data import. Change an exclusion in one set and confirm only that set’s totals change. Undo the edit and check the diff and totals.
- Type malformed YAML, duplicate a key and put `QP3` under General. Verify that the error leads to the correct field or line, the draft survives and download stays disabled. Repair each error and confirm automatic recovery. Delay an ID check, change the draft and ensure the old result cannot enable download.
- Check keyboard navigation, validation focus, source selection, undo, long repository URLs and a narrow phone viewport. Verify the form stays usable without horizontal page scrolling. Repeat the create, edit, validate and reopen flows on the website and in the portable viewer with one ZIP and three ZIPs, with external network access disabled.

## 8. Verify the original migration before publication

1. Test DAPAR in one set and ProteoBridge in two. Verify 77 counted standards in proteomics and 89 in data import per model for ProteoBridge. Move `QP3` under `general` in a negative test and require rejection. In a separate fixture, exclude `G1` under `general` in just one of two sets. Verify that only its General and overall scores and affected section displays change. Keep sibling chapters, the other set, prompts and pending jobs unchanged. A new chapter must add only its own missing runs. A changed pin or prompt must still fail the original validation.
2. In isolated workspaces, replay the unchanged evidence through both versions and compare the inventories from step 1 by identity. Compare scores including Y, N and NA, exclusions, coverage, disputes and issue reasons. Require exact agreement for the migration. Run `qpdac grid <stage> --set all --dry-run` for `review`, `adversary`, `features` and `feature-adversary`. Never start a grid to test reuse.
3. Repeat the [single-form checks](#acceptance-checks-for-the-single-form) when using the redesigned viewer. Confirm that existing and new releases open together and that original downloads remain byte-for-byte unchanged.
4. Rebuild the packaged viewer and run `make check`. Follow the [release procedure](../docs/running.md#publish-methodmark) on explicit approval. Install the backward-compatible viewer first. Verify the runner separately via GitHub and Docker. Repeat the baseline comparison against 39's own saved rounds before publishing any new results.
5. Stop on any unexpected omission, new target or changed score. Keep the previous runner, catalog and viewer available. If rollback is needed, restore compatible results before reverting the viewer. Never rewrite evidence, weaken validation or force a rerun to hide a migration difference.
