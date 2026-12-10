import { html, nothing } from '../../shared/lit.js'
import type { TemplateResult } from '../../shared/lit.js'
import { guidePage, reportPage, slug, standardUrl } from '../links.js'
import { partView, SYMBOLS } from '../projections/comparison.js'
import type { FeatureMark, FeatureRow, Mark } from '../projections/comparison.js'
import { routeHash } from '../routes.js'
import type { Export, Tool } from '../types.js'

const DISPUTED = '†'

function mark (item: Mark): TemplateResult {
  if (item.kind === 'missing') return html`<span class="mark missing" title="${item.model.short}: no review yet">—</span>`
  return html`<a class="mark verdict-${item.symbol === 'n/c' ? 'nc' : item.verdict === '✓' ? 'met' : 'unmet'}" href=${reportPage(item.report)} target="_blank"
    title="${item.model.short}: ${item.verdict}${item.disputed ? ', disputed by an adversary review' : ''}">${item.symbol}${item.disputed ? DISPUTED : ''}</a>`
}

function featureMark (item: FeatureMark): TemplateResult {
  switch (item.kind) {
    case 'missing': return html`<span class="mark missing" title="${item.model.short}: no review yet">—</span>`
    case 'found': return html`<a class="mark found" href=${item.evidence} target="_blank"
      title="${item.model.short}: found${item.falseClaim ? ', a false claim according to an adversary review' : ''}"><code>${item.name}</code>${item.falseClaim ? DISPUTED : ''}</a>`
    default: return html`<a class="mark absent" href=${reportPage(item.report)} target="_blank"
      title="${item.model.short}: ${item.kind}${item.note ? ` (${item.note})` : ''}">${item.kind === 'unclear' ? '?' : 'no'}</a>`
  }
}

function toolHeading (tool: Tool, chosen: string | null): TemplateResult {
  return html`<th scope="col" class=${tool.id === chosen ? 'chosen' : ''}><a href=${routeHash({ view: 'tools', tool: tool.id })}>${tool.title}</a></th>`
}

function featureTable (heading: string, rows: FeatureRow[], tools: Tool[], chosen: string | null): TemplateResult {
  return html`
    <div class="table-scroll">
      <table class="matrix">
        <thead><tr><th scope="col">${heading}</th>${tools.map(tool => toolHeading(tool, chosen))}</tr></thead>
        <tbody>
          ${rows.map(row => html`
            <tr>
              <th scope="row">${row.label}${row.description ? html`<small>${row.description}</small>` : nothing}</th>
              ${row.cells.map((marks, index) => html`<td class=${tools[index]?.id === chosen ? 'chosen' : ''}>${marks.map(featureMark)}</td>`)}
            </tr>`)}
        </tbody>
      </table>
    </div>
  `
}

/** One part: its criteria and features across the tools, one answer per model in each cell. */
export function comparisonView (data: Export, partId: string, chosen: string | null, open: ReadonlySet<string>, toggle: (criterion: string) => void): TemplateResult {
  const view = partView(data, partId)
  const { part, tools, models } = view
  return html`
    <nav class="tabs parts" role="tablist" aria-label="Analysis parts">
      ${data.parts.map(item => html`<a role="tab" href=${routeHash({ view: 'comparison', part: item.id, tool: chosen })}
        aria-selected=${String(item.id === part.id)} title=${item.title}>${item.label}</a>`)}
    </nav>
    <section class="part">
      <h2>${part.title}</h2>
      <p>${part.covers}</p>
      ${view.excluded.length > 0 ? html`<p class="out-of-scope-line">Out of scope · ${view.excluded.map(tool => tool.title).join(', ')}</p>` : nothing}
      <p class="model-order">Each cell gives one answer per model, in this order:
        ${models.map((model, index) => html`<span title=${model.name}>${index + 1}. ${model.short}</span>`)}</p>
      <details class="note">
        <summary>How to read the tables</summary>
        <table class="marks">
          <tbody>
            <tr><td>✓</td><td>criterion met; the mark opens the report</td></tr>
            <tr><td>✗</td><td>criterion not met</td></tr>
            <tr><td>${SYMBOLS['not claimed']}</td><td>not claimed: the tool does not offer this</td></tr>
            <tr><td><code>name</code></td><td>feature found; the name opens the code</td></tr>
            <tr><td>no</td><td>feature not found</td></tr>
            <tr><td>?</td><td>the reviewer could not decide</td></tr>
            <tr><td>${DISPUTED}</td><td>an adversary review disputes the answer</td></tr>
            <tr><td>—</td><td>no review yet</td></tr>
          </tbody>
        </table>
      </details>

      <h3>Criteria</h3>
      <div class="table-scroll">
        <table class="matrix">
          <thead><tr><th scope="col">Criterion</th>${tools.map(tool => toolHeading(tool, chosen))}</tr></thead>
          <tbody>
            ${view.criteria.map(row => html`
              <tr>
                <th scope="row">
                  <button class="reasons-toggle" aria-expanded=${String(open.has(row.criterion.id))} @click=${() => { toggle(row.criterion.id) }}
                    title="Show the reasons">${row.criterion.title ?? row.criterion.id}</button>
                  <small><a href=${guidePage('criteria', slug(part.title))}>${row.criterion.id}</a>${row.criterion.status === 'candidate' ? ' · candidate' : ''}
                    ${row.criterion.standards.map(code => html` · <a href=${standardUrl(data.standards.url, code)} title=${data.standards.labels[code] ?? code}>${code}</a>`)}</small>
                </th>
                ${row.cells.map((marks, index) => html`<td class=${tools[index]?.id === chosen ? 'chosen' : ''}>${marks.map(mark)}</td>`)}
              </tr>
              ${open.has(row.criterion.id)
                ? html`<tr class="reasons"><td colspan=${tools.length + 1}>
                    <p class="statement">${row.criterion.statement}</p>
                    <ul>${row.reasons.map(reason => html`<li><strong>${reason.tool.title}</strong>, <a href=${reportPage(reason.report)} target="_blank">${reason.model.short}</a>:
                      ${reason.verdict}${reason.disputed ? DISPUTED : ''} ${reason.reason}</li>`)}</ul>
                  </td></tr>`
                : nothing}
            `)}
          </tbody>
        </table>
      </div>

      <h3>Features</h3>
      ${view.features.length > 0 ? featureTable('Feature', view.features, tools, chosen) : html`<p>No feature rows.</p>`}
      ${view.proposed.length > 0
        ? html`<details class="note"><summary>Feature rows proposed by the reviews: ${view.proposed.length}</summary>
            ${featureTable('Proposed feature (new)', view.proposed, tools, chosen)}</details>`
        : nothing}

      <h3>Defects noticed</h3>
      <p>Places where a tool's code contradicts its own documentation. Reviews judge the documented design, so a defect
        never changes a verdict.</p>
      ${view.defects.length === 0
        ? html`<p>None noticed.</p>`
        : html`<ul class="defects">${view.defects.map(defect => html`<li><strong>${defect.tool.title}</strong>,
            <a href=${reportPage(defect.report)} target="_blank">${defect.model.short}</a>: ${defect.summary}
            ${/^https?:\/\/\S+$/.test(defect.evidence) ? html`(<a href=${defect.evidence} target="_blank">evidence</a>)` : html`(evidence: ${defect.evidence})`}</li>`)}</ul>`}
    </section>
  `
}
