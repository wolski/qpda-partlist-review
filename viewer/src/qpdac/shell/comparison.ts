import { html, nothing } from '../../shared/lit.js'
import type { TemplateResult } from '../../shared/lit.js'
import { reportPage, standardSource } from '../links.js'
import { partView, sortRows, SYMBOLS } from '../projections/comparison.js'
import { featureClassMark } from '../render/feature-class.js'
import type { FeatureMark, FeatureRow, Mark, PartStandard, Sort } from '../projections/comparison.js'
import type { Cell } from '../projections/overview.js'
import { routeHash } from '../routes.js'
import type { Export, Tool } from '../types.js'

const DISPUTED = '†'

function mark (item: Mark): TemplateResult {
  if (item.kind === 'missing') return html`<span class="mark missing" title="${item.model.short}: no review yet">—</span>`
  return html`<a class="mark verdict-${item.verdict === 'NA' ? 'nc' : item.verdict === 'Y' ? 'met' : 'unmet'}" href=${reportPage(item.report)} target="_blank"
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

function overallCell (cell: Cell): TemplateResult {
  if (cell.kind !== 'score') return html`<td class="missing">—</td>`
  return html`<td class="score-cell"><span class="score" data-level=${cell.level} title="${cell.ticks} of ${cell.votes} verdicts are Y">${cell.percent}%</span></td>`
}

/** A column heading that orders the table by its column; a second click reverses the order. */
function sortHeading (label: TemplateResult | string, key: string, sort: Sort, order: (key: string) => void, extra: TemplateResult | typeof nothing = nothing): TemplateResult {
  const active = sort.key === key
  const state = active ? (sort.descending ? 'descending' : 'ascending') : 'none'
  return html`<th scope="col" aria-sort=${state}>
    <button class="sort" @click=${() => { order(key) }} title="Order by this column">${label}<span class="arrow">${active ? (sort.descending ? '▼' : '▲') : '↕'}</span></button>${extra}</th>`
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
              <th scope="row">${row.label}${featureClassMark(row.featureClass, row.caution)}${row.description ? html`<small>${row.description}</small>` : nothing}</th>
              ${row.cells.map((marks, index) => html`<td class=${tools[index]?.id === chosen ? 'chosen' : ''}>${marks.map(featureMark)}</td>`)}
            </tr>`)}
        </tbody>
      </table>
    </div>
  `
}

/** A standard's code, linked to its text, with its source: rOpenSci, or QPDA's family. */
function standardTag (data: Export, item: PartStandard): TemplateResult {
  const { standard, family } = item
  const source = family ? `QPDA ${family.title.toLowerCase()}${family.status === 'candidate' ? ', candidate' : ''}` : standard.source
  return html`<a href=${standardSource(data.repository, data.build.commit, data.tables, standard)} target="_blank" rel="noopener"
    >${standard.code}</a> · ${source}`
}

/** One part: its standards and features across the tools, one answer per model in each cell. */
export function comparisonView (data: Export, partId: string, chosen: string | null, open: ReadonlySet<string>,
  toggle: (standard: string) => void, sort: Sort, order: (key: string) => void): TemplateResult {
  const view = partView(data, partId)
  const { part, tools, models } = view
  const rows = sortRows(view.rows, view.standards, sort)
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
            <tr><td>${SYMBOLS.Y}</td><td>standard met; the mark opens the report</td></tr>
            <tr><td>${SYMBOLS.N}</td><td>standard not met</td></tr>
            <tr><td>${SYMBOLS.NA}</td><td>not applicable: the stage is delegated elsewhere or absent from the tool</td></tr>
            <tr><td><code>name</code></td><td>feature found; the name opens the code</td></tr>
            <tr><td>no</td><td>feature not found</td></tr>
            <tr><td>?</td><td>the reviewer could not decide</td></tr>
            <tr><td>${DISPUTED}</td><td>an adversary review disputes the answer</td></tr>
            <tr><td>${featureClassMark('disputed', null)}</td><td>feature row: a widely used method, valid only under assumptions that often fail; hover for the caution</td></tr>
            <tr><td>${featureClassMark('unsafe', null)}</td><td>feature row: a method that breaks the test's error control unless the tool accounts for it</td></tr>
            <tr><td>—</td><td>no review yet</td></tr>
          </tbody>
        </table>
      </details>

      <h3>Standards</h3>
      <p class="hint">Each standard is judged on its own, Y, N or NA, as in rOpenSci's srr compliance assessment. Click a
        column heading to order the tools; "reasons" shows the reasons for a standard.</p>
      <div class="table-scroll">
        <table class="matrix standards">
          <thead>
            <tr>
              ${sortHeading('Tool', 'tool', sort, order)}
              ${sortHeading('Overall', 'overall', sort, order)}
              ${view.standards.map(item => sortHeading(item.standard.label, item.standard.code, sort, order, html`
                <button class="reasons-toggle" aria-expanded=${String(open.has(item.standard.code))} @click=${() => { toggle(item.standard.code) }}
                  title="Show the reasons">reasons</button>
                <small>${standardTag(data, item)}</small>`))}
            </tr>
          </thead>
          <tbody>
            ${rows.map(row => html`
              <tr class=${row.tool.id === chosen ? 'chosen' : ''}>
                <th scope="row"><a href=${routeHash({ view: 'tools', tool: row.tool.id })}>${row.tool.title}</a></th>
                ${overallCell(row.overall)}
                ${row.cells.map(marks => html`<td>${marks.map(mark)}</td>`)}
              </tr>`)}
          </tbody>
        </table>
      </div>
      ${view.reasons.filter(item => open.has(item.standard.standard.code)).map(item => html`
        <section class="reasons">
          <h4>${item.standard.standard.label} <small>${standardTag(data, item.standard)}</small>
            <button class="reasons-toggle" aria-expanded="true" @click=${() => { toggle(item.standard.standard.code) }}>hide</button></h4>
          ${item.standard.standard.statement ? html`<p class="statement">${item.standard.standard.statement}</p>` : nothing}
          <ul>${rows.flatMap(row => item.reasons.filter(reason => reason.tool.id === row.tool.id)).map(reason => html`<li>
            <strong>${reason.tool.title}</strong>, <a href=${reportPage(reason.report)} target="_blank">${reason.model.short}</a>:
            ${reason.verdict}${reason.disputed ? DISPUTED : ''} ${reason.reason}</li>`)}</ul>
        </section>`)}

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
