import { LitElement, html, nothing } from '../../shared/lit.js'
import type { TemplateResult } from '../../shared/lit.js'
import { DOCS, ROUNDS } from '../links.js'
import { DEFAULT_SORT } from '../projections/comparison.js'
import type { Sort } from '../projections/comparison.js'
import { toolList } from '../projections/tools.js'
import { routeHash } from '../routes.js'
import type { Export, Route, ViewId } from '../types.js'
import { catalogView, termAnchor } from './catalog.js'
import { comparisonView } from './comparison.js'
import { overviewView } from './overview.js'
import { reviewsView } from './reviews.js'
import { tablesView } from './tables.js'
import { toolsView } from './tools.js'

/** One entry of the view navigation, and the route it opens. */
interface Tab { id: ViewId; label: string; route: (data: Export) => Route }

const TABS: Tab[] = [
  { id: 'overview', label: 'Overview', route: () => ({ view: 'overview', model: null }) },
  { id: 'comparison', label: 'Comparison', route: data => ({ view: 'comparison', part: data.parts[0]?.id ?? '', tool: null }) },
  { id: 'reviews', label: 'Reviews', route: () => ({ view: 'reviews' }) },
  { id: 'tools', label: 'Tool configurations', route: data => ({ view: 'tools', tool: toolList(data)[0]?.id ?? '' }) },
  { id: 'catalog', label: 'Parts catalog', route: () => ({ view: 'catalog', mode: 'features', term: null }) },
  { id: 'tables', label: 'Tables', route: data => ({ view: 'tables', table: data.tables[0]?.id ?? '' }) }
]

// The light-DOM shell renders the route it is given. Composition supplies the export and the
// route, and mounts the review table into the host the Reviews view leaves for it.
export class QpdacApp extends LitElement {
  static properties = {
    data: { attribute: false },
    route: { attribute: false },
    error: { type: String },
    open: { state: true },
    sort: { state: true },
    catalogQuery: { state: true },
    catalogPart: { state: true }
  }

  data: Export | null = null
  route: Route = { view: 'overview', model: null }
  error = ''
  /** Standards whose reasons the Comparison shows. */
  open: ReadonlySet<string> = new Set()
  /** The order of the Comparison's standards table. */
  sort: Sort = DEFAULT_SORT
  /** The parts catalog's search text and part filter. */
  catalogQuery = ''
  catalogPart = ''

  createRenderRoot (): this { return this }

  /** The element the composition root mounts a table into. */
  hostFor (id: string): HTMLElement {
    const host = this.querySelector<HTMLElement>(`[data-host="${id}"]`)
    if (!host) throw new Error(`Host "${id}" has not rendered`)
    return host
  }

  willUpdate (changed: Map<PropertyKey, unknown>): void {
    const previous = changed.get('route') as Route | undefined
    if (previous && (previous.view !== this.route.view || (previous.view === 'catalog' && this.route.view === 'catalog' && previous.mode !== this.route.mode))) {
      this.catalogQuery = ''
    }
    // A standard's column belongs to one part; ordering by tool or overall carries over to the next part.
    const standardSort = this.sort.key !== 'tool' && this.sort.key !== 'overall'
    if (previous?.view === 'comparison' && this.route.view === 'comparison' && previous.part !== this.route.part && standardSort) {
      this.sort = DEFAULT_SORT
    }
  }

  updated (changed: Map<PropertyKey, unknown>): void {
    if (!changed.has('route')) return
    const route = this.route
    if (route.view === 'catalog' && route.term) {
      document.getElementById(termAnchor(route.term.snapshot, route.term.id))?.scrollIntoView({ block: 'nearest' })
    }
  }

  #toggle (standard: string): void {
    const open = new Set(this.open)
    if (open.has(standard)) open.delete(standard)
    else open.add(standard)
    this.open = open
  }

  /** Order by `key`; the same key again reverses. Tools start A–Z, scores start highest first. */
  #order (key: string): void {
    this.sort = this.sort.key === key
      ? { key, descending: !this.sort.descending }
      : { key, descending: key !== 'tool' }
  }

  #status (data: Export): string {
    const commit = data.build.commit ? ` · commit ${data.build.commit.slice(0, 7)}${data.build.dirty ? ' with local changes' : ''}` : ''
    return `Exported ${data.build.generated.slice(0, 10)}${commit} · ${data.runs.length.toLocaleString('en')} reviews`
  }

  #view (data: Export): TemplateResult {
    const route = this.route
    switch (route.view) {
      case 'overview': return overviewView(data, route.model)
      case 'comparison': return comparisonView(data, route.part, route.tool, this.open, standard => { this.#toggle(standard) },
        this.sort, key => { this.#order(key) })
      case 'reviews': return reviewsView(data)
      case 'tools': return toolsView(data, route.tool)
      case 'tables': return tablesView(data, route.table)
      case 'catalog': return catalogView(data, route, {
        query: this.catalogQuery,
        part: this.catalogPart,
        setQuery: query => { this.catalogQuery = query },
        setPart: part => { this.catalogPart = part }
      })
    }
  }

  render (): TemplateResult {
    const data = this.data
    return html`
      <header class="masthead">
        <h1><abbr title="Quantitative Proteomics Downstream Analysis Comparison">QPDAC</abbr>
          <span>Quantitative Proteomics Downstream Analysis Comparison</span></h1>
        <span class="status ${this.error ? 'error' : ''}">${this.error || (data ? this.#status(data) : 'loading…')}</span>
      </header>
      <nav class="tabs" aria-label="Views">
        ${data
          ? TABS.map(tab => html`<a href=${routeHash(tab.route(data))} aria-current=${String(this.route.view === tab.id)}>${tab.label}</a>`)
          : nothing}
        <span class="external">
          <a href=${DOCS}>Documentation</a>
          <a href=${ROUNDS}>Review rounds</a>
          ${data ? html`<a href=${data.repository} target="_blank">GitHub</a>` : nothing}
        </span>
      </nav>
      <main>${data ? this.#view(data) : nothing}</main>
    `
  }
}

customElements.define('qpdac-app', QpdacApp)

declare global {
  interface HTMLElementTagNameMap { 'qpdac-app': QpdacApp }
}
