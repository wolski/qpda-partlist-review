# Review of the MethodMark navigation plan

**Proceed with the [plan](PLAN_navigation.md) and the following adjustments.** The existing routes, export and catalogue already contain the information the viewer needs.

| Finding | Decision | Verification |
| --- | --- | --- |
| The [set tabs](../viewer/src/qpdac/projections/navigation.ts) currently carry the active page to another set. That would keep readers in Books or Downloads after they chose a comparison. | From any global destination, open the set's Summary. Show a single active site tab. Keep the same view only when switching between comparisons. | Enter a set from each global page and switch sets in Repositories. |
| The [chapter page](../viewer/src/qpdac/shell/chapters.ts) describes scope relative to a comparison that will no longer be highlighted. | List which sets use the chapter, using the selected release's registry. Retain the release, chapter and line in existing links. | Open the pyOpenSci chapter from Home and a pinned ZIP. Verify the comparison still lists only scored chapters. |
| Hosted [Downloads](../viewer/src/qpdac/shell/downloads.ts) needs release indexes, but currently waits for a full export. The portable viewer serves mounted files and a local archive index instead. | Use the catalogue directly when available. Keep the online tables together. Offline, link each loaded set to its comparison and JSON and retain the local archive index. | Block the export, then one release index. Check other releases stay available. Check the portable viewer never requests hosted indexes. |
| A parent tab linked to the current child would make Overview reopen Repositories. | Keep Overview's destination on Summary and determine the active parent independently. Retain the existing repositories address. | Check Summary, Repositories, Back and direct links. |
| Seven site tabs compete with utility links for width. Colour alone would make selection ambiguous. | Move utility links into the masthead. Use a shared tint for each role and an edge, bold label, focus outline and selection attributes for state. | Inspect keyboard focus, wrapping and active bands at phone and desktop widths. |

The work stays in the viewer and its tests and documentation. The release files, review workflow and format 1 viewer remain unchanged.
