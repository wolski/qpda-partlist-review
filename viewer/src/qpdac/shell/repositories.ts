import { html } from '../../shared/lit.js'
import type { TemplateResult } from '../../shared/lit.js'
import { guidePage } from '../links.js'
import type { Citation } from '../projections/overview.js'
import { repositoryGroups } from '../projections/tools.js'
import { routeHash } from '../routes.js'
import type { Export } from '../types.js'
import { link } from './tools.js'

function citationCell (items: Citation[]): TemplateResult {
  return items.length === 0
    ? html`—`
    : html`${items.map((item, index) => html`${index > 0 ? ' + ' : ''}<a href="https://doi.org/${item.doi}" target="_blank" title=${item.doi}>${item.count.toLocaleString('en')}</a>`)}`
}

/** Every tool's repositories in one table: history, size, CI and coverage, and the tool's citations. */
export function repositoriesView (data: Export): TemplateResult {
  return html`
    <section class="repositories">
      <p>One row per repository, measured at the pinned revision; AI attribution counts explicit commit trailers.
        Citations count each of the tool's papers. <a href=${guidePage('tool-entry', 'repository-statistics')}>How the statistics are measured</a>.</p>
      <div class="table-scroll">
        <table class="plain">
          <thead><tr><th scope="col">Tool</th><th scope="col">Citations</th><th scope="col">Repository</th><th scope="col">First commit</th>
            <th scope="col">Last commit</th><th scope="col">Commits</th><th scope="col">Contributors</th><th scope="col">Tags</th>
            <th scope="col">First AI attribution</th><th scope="col">Source LOC</th><th scope="col">CI configs</th><th scope="col">Test coverage</th></tr></thead>
          ${repositoryGroups(data).map(group => html`<tbody>${group.stats.map((row, index) => html`<tr>
            ${index === 0
              ? html`<th scope="rowgroup" rowspan=${group.stats.length}><a href=${routeHash({ view: 'tools', tool: group.tool.id })}>${group.tool.title}</a>
                  ${group.profiledOn ? html`<small>profiled ${group.profiledOn}</small>` : ''}</th>
                <td class="number" rowspan=${group.stats.length}>${citationCell(group.citations)}</td>`
              : ''}
            <td><a href=${row.repository} target="_blank">${row.name}</a></td><td>${link(row.first)}</td><td>${link(row.last)}</td>
            <td class="number">${row.commits}</td><td class="number">${row.contributors}</td><td class="number">${row.tags}</td>
            <td>${link(row.ai)}</td><td class="number">${row.lines}</td><td class="number">${row.ci}</td><td>${link(row.coverage)}</td></tr>`)}</tbody>`)}
        </table>
      </div>
    </section>
  `
}
