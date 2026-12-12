import type { Route } from './types.js'

// The address names the view and its selection, so any view, chapter or tool can be shared:
// #/overview?model=<label>, #/repositories, #/comparison/<chapter>?section=<id>&tool=<tool>, #/chapters/<chapter>?line=<n>,
// #/prompts/<run>?tool=<tool>&model=<label>,
// #/reviews, #/disagreements,
// #/tools/<tool>, #/catalog?view=terms&snapshot=<id>&term=<id>, #/tables/<table>.

/** What an address falls back to: the first chapter, run, tool and table. */
export interface Defaults { chapter: string; run: string; tool: string; table: string }

/** The route an address hash names; an unknown or empty hash opens the Overview. */
export function parseRoute (hash: string, defaults: Defaults): Route {
  const [path = '', search = ''] = hash.replace(/^#\/?/, '').split('?', 2)
  const [view = '', item] = path.split('/').map(decodeURIComponent)
  const query = new URLSearchParams(search)
  switch (view) {
    case 'comparison': return { view, chapter: item || defaults.chapter, section: query.get('section'), tool: query.get('tool') }
    case 'chapters': {
      const line = Number(query.get('line'))
      return { view, chapter: item || defaults.chapter, line: Number.isInteger(line) && line > 0 ? line : null }
    }
    case 'prompts': return { view, run: item || defaults.run, tool: query.get('tool'), model: query.get('model') }
    case 'repositories': return { view }
    case 'reviews': return { view }
    case 'disagreements': return { view }
    case 'tools': return { view, tool: item || defaults.tool }
    case 'tables': return { view, table: item || defaults.table }
    case 'catalog': {
      const snapshot = query.get('snapshot')
      const term = query.get('term')
      if (snapshot && term) return { view, mode: 'terms', term: { snapshot, id: term } }
      return { view, mode: query.get('view') === 'terms' ? 'terms' : 'features', term: null }
    }
    default: return { view: 'overview', model: query.get('model') }
  }
}

function withQuery (path: string, entries: Record<string, string | null>): string {
  const query = new URLSearchParams()
  for (const [key, value] of Object.entries(entries)) if (value !== null) query.set(key, value)
  const text = query.toString()
  return text ? `${path}?${text}` : path
}

/** The address hash of a route. */
export function routeHash (route: Route): string {
  switch (route.view) {
    case 'overview': return withQuery('#/overview', { model: route.model })
    case 'comparison': return withQuery(`#/comparison/${encodeURIComponent(route.chapter)}`, { section: route.section, tool: route.tool })
    case 'chapters': return withQuery(`#/chapters/${encodeURIComponent(route.chapter)}`, { line: route.line === null ? null : String(route.line) })
    case 'prompts': return withQuery(`#/prompts/${encodeURIComponent(route.run)}`, { tool: route.tool, model: route.model })
    case 'repositories': return '#/repositories'
    case 'reviews': return '#/reviews'
    case 'disagreements': return '#/disagreements'
    case 'tools': return `#/tools/${encodeURIComponent(route.tool)}`
    case 'tables': return `#/tables/${encodeURIComponent(route.table)}`
    case 'catalog':
      if (route.term) return withQuery('#/catalog', { snapshot: route.term.snapshot, term: route.term.id })
      return withQuery('#/catalog', { view: route.mode === 'terms' ? 'terms' : null })
  }
}
