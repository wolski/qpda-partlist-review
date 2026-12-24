import { html, nothing } from '../../shared/lit.js'
import type { TemplateResult } from '../../shared/lit.js'
import { guidePage } from '../links.js'
import { toolList, toolPage } from '../projections/tools.js'
import type { Link } from '../projections/tools.js'
import { routeHash } from '../routes.js'
import type { ScopedExport } from '../types.js'
import { chapterScopes } from '../projections/sets.js'
import { chapterLabel } from '../projections/chapters.js'
import { presentation } from '../directory.js'

/** A statistics cell: its text, linked where it has a page. */
export function link (item: Link): TemplateResult {
  return item.href ? html`<a href=${item.href} target="_blank">${item.text}</a>` : html`${item.text}`
}

/** Offer the entry's YAML as a file, built in the browser from the source the export holds. */
export function download (name: string, text: string): void {
  const url = URL.createObjectURL(new Blob([text], { type: 'text/yaml' }))
  const anchor = document.createElement('a')
  anchor.href = url
  anchor.download = name
  anchor.click()
  URL.revokeObjectURL(url)
}

/** The tool list, and the chosen tool's configuration, statistics and YAML. */
export function toolsView (data: ScopedExport, toolId: string): TemplateResult {
  const page = toolPage(data, toolId, data.full.sections)
  const { tool } = page
  const name = page.yamlFile.split('/').at(-1) ?? page.yamlFile
  return html`
    <div class="split">
      <nav class="item-list" aria-label="Tools">
        ${toolList(data).map(item => html`<a href=${routeHash({ view: 'tools', tool: item.id })} aria-current=${String(item.id === tool.id)}>${item.title}</a>`)}
      </nav>
      <section class="tool">
        <h2>${tool.title}</h2>
        <p>Configured inputs for new reviews. Each report records the commits it used.
          <a href=${guidePage('tool-entry')}>How a tool entry is written</a>.</p>
        ${data.full.sets.map(group => {
          const member = group.members.find(m => m.tool === tool.id)
          if (!member) return nothing
          return html`<h3>${presentation.get(group.id)?.label ?? group.title} · ${member.role}</h3>
            <ul>${chapterScopes(data.full, tool, member).map(scope => {
              const chapter = data.full.chapters.find(c => c.id === scope.id)!
              return html`<li>${chapterLabel(chapter)}
                ${scope.excluded_sections.length ? html`<ul class="out-of-scope-line">
                  ${scope.excluded_sections.map(id => html`<li>${id} ${data.full.sections.find(s => s.id === id)?.title} · Reviewed, excluded from scoring</li>`)}
                </ul>` : nothing}</li>`
            })}</ul>`
        })}
        <div class="table-scroll">
          <table class="plain">
            <thead><tr><th scope="col">Repository</th><th scope="col">Version pin</th><th scope="col">Sections</th><th scope="col">Licence</th><th scope="col">Language</th></tr></thead>
            <tbody>${page.components.map(row => html`<tr>
              <td><a href=${row.repository} target="_blank">${row.name}</a></td><td><code>${row.version}</code></td>
              <td>${row.sections}</td><td>${row.licence}</td><td>${row.language}</td></tr>`)}</tbody>
          </table>
        </div>
        ${tool.papers.length > 0
          ? html`<p>Papers · ${tool.papers.map((paper, index) => html`${index > 0 ? ', ' : ''}<a href="https://doi.org/${paper.doi}" target="_blank">${paper.doi}</a>${paper.cited_by === null ? '' : ` (cited by ${paper.cited_by.toLocaleString('en')})`}`)}</p>`
          : nothing}

        <h3>Repository statistics</h3>
        <p>Measured at the pinned revision${page.profiledOn ? ` on ${page.profiledOn}` : ''}. AI attribution counts explicit commit trailers.
          <a href=${guidePage('tool-entry', 'repository-statistics')}>How the statistics are measured</a>.</p>
        <div class="table-scroll">
          <table class="plain">
            <thead><tr><th scope="col">Repository</th><th scope="col">First commit</th><th scope="col">Last commit</th><th scope="col">Commits</th>
              <th scope="col">Contributors</th><th scope="col">Tags</th><th scope="col">First AI attribution</th><th scope="col">Source LOC</th>
              <th scope="col">CI configs</th><th scope="col">Test coverage</th></tr></thead>
            <tbody>${page.stats.map(row => html`<tr>
              <td><a href=${row.repository} target="_blank">${row.name}</a></td><td>${link(row.first)}</td><td>${link(row.last)}</td>
              <td class="number">${row.commits}</td><td class="number">${row.contributors}</td><td class="number">${row.tags}</td>
              <td>${link(row.ai)}</td><td class="number">${row.lines}</td><td class="number">${row.ci}</td><td>${link(row.coverage)}</td></tr>`)}</tbody>
          </table>
        </div>

        <h3>Tool entry</h3>
        <p class="file-actions"><code>${page.yamlFile}</code>
          <button type="button" @click=${() => { download(name, tool.yaml) }}>Download</button>
          <button type="button" @click=${(event: Event) => event.target?.dispatchEvent(
            new CustomEvent('edit-tool', { bubbles: true, detail: tool.id }))}>Edit a copy</button>
          <a href=${page.yamlUrl} target="_blank">On GitHub</a></p>
        <yaml-block .source=${tool.yaml}></yaml-block>
      </section>
    </div>
  `
}
