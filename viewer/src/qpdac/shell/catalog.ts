import { html, nothing } from '../../shared/lit.js'
import type { TemplateResult } from '../../shared/lit.js'
import { repositoryFile } from '../links.js'
import { catalogFeatures, catalogTerms } from '../projections/catalog.js'
import type { CatalogFeature } from '../projections/catalog.js'
import { featureClassMark, referenceLinks } from '../render/feature-class.js'
import { routeHash } from '../routes.js'
import type { Export, Route } from '../types.js'

type CatalogRoute = Extract<Route, { view: 'catalog' }>

/** The search, part filter and the YAML shown per part; kept by the shell across renders. */
export interface CatalogState { query: string; part: string; setQuery: (query: string) => void; setPart: (part: string) => void }

/** The anchor id of a term's entry. */
export function termAnchor (snapshot: string, id: string): string {
  return `term-${snapshot}-${id}`
}

function featureRow ({ feature, references }: CatalogFeature): TemplateResult {
  return html`<tr>
    <th scope="row">${feature.label}${feature.id ? html`<code>${feature.id}</code>` : nothing}</th>
    <td>${feature.description ?? ''}${feature.prepaired_row ? html`<small>PrePAIReD · ${feature.prepaired_row}</small>` : nothing}</td>
    <td>${references.length === 0
      ? '—'
      : references.map(ref => html`<div><a href=${routeHash({ view: 'catalog', mode: 'terms', term: { snapshot: ref.snapshot, id: ref.id } })}>${ref.term?.label ?? ref.id}</a>
          <small>${ref.relation === 'exact' ? 'Exact match' : `${ref.relation} term`}</small></div>`)}</td>
    <td>${feature.class === 'standard'
      ? ''
      : html`${featureClassMark(feature.class, feature.caution)}<small>${feature.caution}${referenceLinks(feature.references)}</small>`}</td>
  </tr>`
}

/** Feature rows with their PSI references, or the PSI terms, filtered by a search. */
export function catalogView (data: Export, route: CatalogRoute, state: CatalogState): TemplateResult {
  const query = route.term && state.query === '' ? route.term.id : state.query
  const sections = route.mode === 'features' ? catalogFeatures(data, query, state.part) : []
  const terms = route.mode === 'terms' ? catalogTerms(data, query) : []
  const count = route.mode === 'features'
    ? sections.reduce((total, section) => total + section.features.length, 0)
    : terms.length
  const noun = route.mode === 'features' ? (count === 1 ? 'feature' : 'features') : (count === 1 ? 'term' : 'terms')
  return html`
    <section class="catalog">
      <div class="catalog-toolbar">
        <nav class="segments" aria-label="Catalog views">
          <a href=${routeHash({ view: 'catalog', mode: 'features', term: null })} aria-current=${String(route.mode === 'features')}>Features</a>
          <a href=${routeHash({ view: 'catalog', mode: 'terms', term: null })} aria-current=${String(route.mode === 'terms')}>PSI terms</a>
        </nav>
        <label>Search <input type="search" placeholder="Method, definition or term ID" .value=${query}
          @input=${(event: Event) => { state.setQuery((event.currentTarget as HTMLInputElement).value) }}></label>
        ${route.mode === 'features'
          ? html`<label>Part <select @change=${(event: Event) => { state.setPart((event.currentTarget as HTMLSelectElement).value) }}>
              <option value="" ?selected=${state.part === ''}>All parts</option>
              ${data.parts.map(part => html`<option value=${part.id} ?selected=${state.part === part.id}>${part.title}</option>`)}
            </select></label>`
          : nothing}
        <span role="status" aria-live="polite">${count} ${noun}</span>
        ${data.vocabularies.map(snapshot => html`<a href=${repositoryFile(data.repository, data.build.commit, snapshot.path)} target="_blank"
          title=${snapshot.title}>PSI snapshot (TSV)</a>`)}
      </div>
      ${route.mode === 'features'
        ? sections.map(section => html`
          <section class="catalog-part">
            <h2>${section.part.title}</h2>
            <p>${section.part.covers}</p>
            <div class="table-scroll">
              <table class="plain">
                <thead><tr><th scope="col">Feature</th><th scope="col">What to look for</th><th scope="col">PSI references</th><th scope="col">Class</th></tr></thead>
                <tbody>${section.features.map(featureRow)}</tbody>
              </table>
            </div>
            <details class="note"><summary>Part definition (config/parts/${section.part.id}.yaml)</summary>
              <yaml-block .source=${section.part.yaml}></yaml-block></details>
          </section>`)
        : terms.map(({ snapshot, term }) => html`
          <details class="term" id=${termAnchor(snapshot.id, term.id)}
            ?open=${route.term?.snapshot === snapshot.id && route.term.id === term.id}>
            <summary><strong>${term.label}</strong> <span>${term.branch}</span></summary>
            <dl>
              <dt>Draft term ID</dt><dd><code>${term.id}</code></dd>
              <dt>Definition</dt><dd>${term.definition || 'No definition in this snapshot.'}</dd>
              ${term.parents ? html`<dt>Parents</dt><dd>${term.parents}</dd>` : nothing}
              ${term.synonyms ? html`<dt>Synonyms</dt><dd>${term.synonyms}</dd>` : nothing}
              ${term.psi_ms_anchor_id
                ? html`<dt>${term.psi_ms_relation === 'novel' ? 'Suggested PSI-MS parent' : 'PSI-MS term'}</dt>
                    <dd><a href="https://purl.obolibrary.org/obo/${encodeURIComponent(term.psi_ms_anchor_id.replace(':', '_'))}" target="_blank">${term.psi_ms_anchor_id}</a>
                    · ${term.psi_ms_anchor_label}</dd>`
                : nothing}
              <dt>Overlap assessment</dt><dd>${term.psi_ms_relation}</dd>
              <dt>Snapshot</dt><dd><a href=${snapshot.source_url} target="_blank">${snapshot.title}</a></dd>
            </dl>
          </details>`)}
      ${count === 0 ? html`<p>No matches.</p>` : nothing}
    </section>
  `
}
