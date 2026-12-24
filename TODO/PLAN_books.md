# Books and chapter attribution

**Books describe the origin of a chapter.** Keep the existing set → chapter → run selection. A contributor still chooses sets and chapters in one tool file. See the [TODO](TODO_books.md).

## Chapter origins

| Book | Chapters | Attribution shown to readers |
| --- | --- | --- |
| rOpenSci Statistical Software Peer Review | General, Exploratory Data Analysis, Regression, Unsupervised Learning | Adapted from rOpenSci |
| pyOpenSci Software Peer Review Guidebook | Software Packaging and Usability | Based on pyOpenSci guidance |
| MethodMark Standards | Quantitative Proteomics Downstream Analysis | Original MethodMark chapter |

Keep the historical QPDA authorship visible in the full citations for [proteomics](../config/standards/qp.md) and [packaging](../config/standards/sp.md). For packaging, credit pyOpenSci for the guidance and QPDA for the language-independent standards, numbering and verdicts. The MethodMark book groups locally authored standards.

## 1. Establish the baseline first

Use the current schema 3 tool registry and format 12 exporter as the starting point. Freeze a copy of the exact working tree and the same saved round inputs per set before changing anything. Keep private evidence outside Git. Run both versions in separate [set workspaces](../src/qpda_partlist_review/workflow.py) with identical reviewer selections and filters.

The three saved local format 11 exports match the format 12 preview for chapters, prompts, reviews, supplementary reports, scores, feature scans and issues. All six chapter texts in each export match the current [chapter files](../config/standards/).

These are pre-Books measurements. Capture fresh inventories before implementation and again on the runner, since its evidence can differ.

| Local export | Primary reviews | Adversary checks | Supplementary reports | Feature scans | Feature checks | Issues |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Quantitative proteomics | 232 | 47 | 8 | 16 | 0 | 0 |
| Scientific data import | 60 | 15 | 0 | 10 | 6 | 0 |
| rOpenSci statistical software | 289 | 96 | 0 | 54 | 0 | 0 |
| Total | 581 | 158 | 8 | 80 | 6 | 0 |

## 2. Store book metadata separately

1. Add `config/books.tsv` with a stable ID, title, authors, source URL, version or revision, licence and citation. Verify the rOpenSci pin against [sources.yaml](../config/sources.yaml) and the pyOpenSci references against the [packaging chapter](../config/standards/sp.md). Cite the local document revision for MethodMark. Mark any unverified edition or licence as unrecorded.
2. Add `config/chapter_books.tsv` with `chapter`, `book_id`, `relationship` (original or adapted), an optional chapter URL and an attribution note. Require exactly one primary book per chapter. Put additional references in the note. Validate keys, relationships and links in the [SQL schema](../config/schema.sql) and [loader](../src/qpda_partlist_review/partlist.py). Test missing, duplicate and unknown mappings with file and row diagnostics.
3. Preserve [chapter IDs, titles, locations and legacy source labels](../config/chapters.tsv), [set membership and order](../config/set_chapters.tsv), [tool entries](../tools/) and [run definitions](../config/runs.tsv). Keep the chapter documents byte-for-byte unchanged. The [prompt builder](../src/qpda_partlist_review/prompts.py) includes the chapter title, introduction and selected sections. Render citations separately in the viewer.

## 3. Serve the same attribution online and offline

- Place **Books** in the top row as described in the [navigation plan](PLAN_navigation.md). List all books and chapters in the selected release. Show which sets use each chapter and keep scoring scoped to the set. Keep existing chapter and line links working by selecting the book from the linked chapter.
- Carry both tables through the existing [format 12 tables array](../schema/qpdac.schema.json) and [exporter](../src/qpda_partlist_review/export.py). Include them in new [snapshots](../src/qpda_partlist_review/snapshot.py). Keep the tool schema, export version and existing citation fields stable.
- Generate a bundled lookup from the same registry alongside the [editor inventory](../scripts/tool_schema.py). Check it for drift in the existing hook. The editor uses the current registry. Comparison pages prefer the selected release's records.
- For formats 10–12 without book tables, match the chapter ID and exact text digest against verified bundled chapters. Label matching citations as supplied by the viewer. Otherwise keep the archived source label and omit unverified details. Never borrow another set's release metadata. Keep the separate format 1 viewer intact.
- Use one presentation for [Overview](../viewer/src/qpdac/shell/overview.ts), [Chapters](../viewer/src/qpdac/shell/chapters.ts) and the [Tool editor](../viewer/src/qpdac/editor/forms.ts). Link the short attribution to full details. Keep source URLs optional to follow, preserve line links and keep editor links outside checkbox labels. Test keyboard and phone layouts without network access.

## Prove review reuse

1. Replay the same saved evidence through [validation](../src/qpda_partlist_review/assemble.py) and export before and after. Compare by set, round, tool, run, reviewer and checker. Compare scans separately by set and tool. Require identical pins, prompt bytes, evidence hashes, eligibility, issue reasons, supplementary status, verdicts, exclusions, coverage, scores, disputes and feature results. Preserve shared evidence and historical prompt handling.
2. Compare the exact pending output paths from the [workflow](../src/qpda_partlist_review/workflow.py) for each set. Confirm with `qpdac grid <stage> --set all --dry-run` for `review`, `adversary`, `features` and `feature-adversary`. Require zero added or lost jobs. An unchanged queue alone cannot prove report eligibility.
3. Test a citation-only edit. Only attribution data, associated viewer assets and build or archive metadata may change. In separate fixtures, confirm that changed review inputs such as a repository pin or prompt still trigger the existing checks. Never force a rerun or weaken validation to make the comparison pass.
4. Run focused loader, prompt, export, snapshot and viewer tests. Run `make build-web` and `make check`. Test one ZIP, three ZIPs and a mixed catalog. Confirm that archived downloads retain their original bytes and that the same chapter has the same attribution across sets for a given release.

## Publication and rollback

Stop on any unexplained difference. Follow the [release procedure](../docs/running.md#publish-methodmark) on approval. The compatible viewer can display verified historical attributions first. Publishing the new tables separately can create a new archive identity from saved evidence. Keep prior ZIPs, checksums, release identities and the previous viewer intact for rollback. No review grid needs to run for Books.
