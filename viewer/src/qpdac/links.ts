// Where the viewer links to: the guides and report pages under docs/, the round zips under
// rounds/, the rOpenSci standards, and files of this repository on GitHub.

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

/** The anchor a heading gets on the guides, e.g. "Missing values" → "missing-values". */
export function slug (title: string): string {
  return title.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '')
}

/** A guide page with an anchor: `ropensci-general.md#G2_0` → `docs/ropensci-general/#G2_0`. */
export function guideAnchor (page: string): string {
  return `${DOCS}${page.replace(/\.md#/, '/#')}`
}

/** A file of this repository on GitHub, at `commit` when known, else on main. */
export function repositoryFile (repository: string, commit: string | null, path: string): string {
  return `${repository}/blob/${commit ?? 'main'}/${path}`
}

/** A criterion where it is defined, the only source: the line `- id: <criterion>` of its part's YAML. */
export function criterionSource (repository: string, commit: string | null, part: { id: string, yaml: string }, criterion: string): string {
  const line = part.yaml.split('\n').findIndex(text => text.trim() === `- id: ${criterion}`) + 1
  return `${repositoryFile(repository, commit, `config/parts/${part.id}.yaml`)}#L${line}`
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
