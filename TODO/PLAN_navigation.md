# MethodMark navigation

**Make the scope of each page clear.** Readers can enter Books and Downloads directly from Home. Selecting a comparison shows only the controls for that comparison.

## Page hierarchy

| Row | Destinations | Behaviour |
| --- | --- | --- |
| Site | Home · the published comparison sets · Books · Downloads · Tool editor | Highlight one destination. From a global page, each set opens its Summary. |
| Comparison set | Overview · Comparison · Features · Reviews · Configuration | Keep the selected view when switching between sets. |
| Overview | Summary · Repositories | Summary opens by default. Preserve links to repository lists and filtered results. |
| Comparison | One row of chapters grouped under book headings, then sections | Keep every chapter in the set directly accessible. Preserve tool selections and bookmarked sections. |
| Books | Book titles, then the selected book's chapters | Show all the chapters in the release, including pyOpenSci. Preserve direct links to chapters and lines. |
| Downloads | Comparison headings, then release lists | Show all published sets together. Keep a linked set first and retain access to local releases offline. |

## Implementation

1. Put the hierarchy in the navigation projection. Preserve existing routes and keep the release context of links from a comparison. Hide the comparison controls on global pages.
2. Separate utility links from the site tabs to make room for the two new destinations. Give the comparison sets a muted blue background and their three results pages a lighter blue. Use neutral backgrounds for site tools, Reviews and Configuration. Retain a dark edge, bold type, visible keyboard focus and accessible selection state.
3. Keep Home and hosted Downloads usable from the catalogue alone. Resolve Books against the chosen release. Retain the portable viewer's local archive picker and pinned releases.
4. Update the guides, focused tests and packaged viewer. Leave review evidence, tool definitions and scoring untouched.

## Acceptance

- Test each global entry from Home, every comparison view, both Overview subtabs and the Configuration children. Check browser history, shared links and a chapter with a line number.
- Check all three books, six chapters and the original comparison scopes. Verify independent downloads for each set and local access with one and several ZIPs.
- Inspect desktop and phone layouts and keyboard focus. Run viewer tests, rebuild the bundle and run `make check`. Serve the result on the existing local preview. No review jobs or production deployment.
