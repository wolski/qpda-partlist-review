# Books for MethodMark chapters

**Show where each chapter comes from without changing what gets reviewed.** A book identifies the source of the standards. A set chooses chapters for a comparison and can draw from several books. See the [implementation plan](PLAN_books.md).

## Local verification

The three sets retained 581 primary reviews, 158 adversary checks, eight supplementary reports, 80 feature scans and six feature checks. All 3,344 evidence file hashes matched. The complete format 12 exports matched after removing the two new attribution tables and build metadata.

| Pending output paths before and after | Reviews | Adversary checks | Feature scans | Feature checks |
| --- | ---: | ---: | ---: | ---: |
| Quantitative proteomics | 0 | 127 | 8 | 16 |
| Scientific data import | 0 | 15 | 5 | 4 |
| rOpenSci statistical software | 99 | 292 | 54 | 54 |

Each path matched individually. All four grid dry runs agreed. No reviews ran. Browser tests covered desktop and phone layouts, keyboard navigation, a single old ZIP, three new ZIPs and a mixed format 10–12 catalogue. All 13 archived ZIP downloads matched their recorded checksums.

## Reader and contributor experience

- [x] Show a linked attribution under each chapter heading in Overview. Keep the chapter link and standard count.
- [x] Put the full citation, edition, licence and adaptation note above the chapter text. Keep them readable offline.
- [x] Make **Books** accessible from the top row. Include all chapters in the release, including the pyOpenSci adaptation. Keep existing links to chapters and individual lines.
- [x] Show the same attribution under each chapter checkbox in the single Tool editor form. Keep book selection out of tool YAML.
- [x] Check Scientific data import as the example of one set using two books. General adapts rOpenSci. Software Packaging and Usability draws on pyOpenSci.

## Implementation and acceptance

- [x] Register the three [books and six chapter origins](PLAN_books.md#chapter-origins). Validate each mapping and distinguish an adaptation from an original chapter.
- [x] Include attribution in new exports and the bundled viewer. Test old ZIPs, mixed releases, the website and the portable viewer.
- [x] Prove [review reuse](PLAN_books.md#prove-review-reuse) for all three sets. Require unchanged prompts, evidence eligibility, results and pending job paths. Stop on any difference.
- [x] Update the guides and focused tests. Rebuild the viewer and run `make check`.
- [ ] Keep publication separate. Verify the same evidence checks on the runner before publishing any new results.
