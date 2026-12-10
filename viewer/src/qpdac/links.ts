// Where the viewer links to: the guides and report pages under docs/, the rOpenSci standards,
// and files of this repository on GitHub.

/** Folder of the guides and report pages, relative to the viewer. */
export const DOCS = 'docs/'

/** The page of a report or adversary review: `reviews/a/b/c/report.md` → `docs/reviews/a/b/c/report/`. */
export function reportPage (path: string): string {
  return `${DOCS}${path.replace(/\.md$/, '/')}`
}

/** A guide page by its file name without `.md`, with an optional anchor. */
export function guidePage (name: string, anchor = ''): string {
  return `${DOCS}${name}/${anchor ? `#${anchor}` : ''}`
}

/** The anchor a heading gets on the guides, e.g. "Missing values" → "missing-values". */
export function slug (title: string): string {
  return title.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '')
}

/** One rOpenSci standard, e.g. G2.0 → `<standards>#G2_0`. */
export function standardUrl (standards: string, code: string): string {
  return `${standards}#${code.replace('.', '_')}`
}

/** A file of this repository on GitHub, at `commit` when known, else on main. */
export function repositoryFile (repository: string, commit: string | null, path: string): string {
  return `${repository}/blob/${commit ?? 'main'}/${path}`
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
