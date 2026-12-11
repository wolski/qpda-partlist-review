// Where the viewer links to: the guides and report pages under docs/, the round zips under
// rounds/, the rOpenSci standards, and files of this repository on GitHub.

import type { ConfigTable } from './types.js'

/** Folder of the guides and report pages, relative to the viewer. */
export const DOCS = 'docs/'

/** Folder of the review rounds' zips and their index page, relative to the viewer. */
export const ROUNDS = 'rounds/'

/** The page of a report or adversary review: `reviews/a/b/c/report.md` → `docs/reviews/a/b/c/report/`. */
export function reportPage (path: string): string {
  return `${DOCS}${path.replace(/\.md$/, '/')}`
}

/** A guide page by its file name without `.md`, with an optional anchor. */
export function guidePage (name: string, anchor = ''): string {
  return `${DOCS}${name}/${anchor ? `#${anchor}` : ''}`
}

/** A guide page with an anchor: `ropensci-general.md#G2_0` → `docs/ropensci-general/#G2_0`. */
export function guideAnchor (page: string): string {
  return `${DOCS}${page.replace(/\.md#/, '/#')}`
}

/** A file of this repository on GitHub, at `commit` when known, else on main. */
export function repositoryFile (repository: string, commit: string | null, path: string): string {
  return `${repository}/blob/${commit ?? 'main'}/${path}`
}

/** A criterion where it is defined, the only source: its row in the criteria table's file. */
export function criterionSource (repository: string, commit: string | null, tables: ConfigTable[], criterion: string): string {
  const criteria = tables.find(table => table.id === 'criteria')
  if (!criteria) throw new Error('the export has no criteria table')
  const id = criteria.columns.indexOf('id')
  const index = criteria.rows.findIndex(row => row[id] === criterion)
  return `${repositoryFile(repository, commit, criteria.path)}#L${index + 2}`
}

/** A repository URL without a trailing slash or `.git`. */
export function repositoryUrl (repository: string): string {
  return repository.replace(/\/+$/, '').replace(/\.git$/, '')
}

/** A commit page on GitHub; null for other hosts. */
export function commitUrl (repository: string, revision: string): string | null {
  const repo = repositoryUrl(repository)
  return repo.startsWith('https://github.com/') ? `${repo}/commit/${revision}` : null
}
