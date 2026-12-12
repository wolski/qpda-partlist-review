import { html, nothing } from '../../shared/lit.js'
import type { TemplateResult } from '../../shared/lit.js'
import { reportPage, standardSource } from '../links.js'
import { chapterView, SYMBOLS } from '../projections/comparison.js'
import type { ChapterDefect, ChapterView, FeatureMark, FeatureRow, Mark, StandardRow, ToolColumn } from '../projections/comparison.js'
import { featureClassMark } from '../render/feature-class.js'
import { scoreBadge } from '../render/score.js'
import { routeHash } from '../routes.js'
import type { Export } from '../types.js'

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

/** The classes of a tool's cell: the chosen tool's column, and a section its entry excludes. */
function cellClass (chosen: boolean, excluded: boolean): string {
  return [chosen ? 'chosen' : '', excluded ? 'excluded' : ''].filter(Boolean).join(' ')
}

function toolHeading (column: ToolColumn, chosen: string | null): TemplateResult {
  return html`<th scope="col" class=${column.tool.id === chosen ? 'chosen' : ''}>
    <a href=${routeHash({ view: 'tools', tool: column.tool.id })}>${column.tool.title}</a>
    ${column.score.kind === 'score' ? scoreBadge(column.score, null) : html`<span class="missing" title="No score yet">—</span>`}</th>`
}

function featureRows (rows: FeatureRow[], view: ChapterView, excluded: boolean[], chosen: string | null): TemplateResult[] {
  return rows.map(row => html`
    <tr class="feature">
      <th scope="row">${row.label}${featureClassMark(row.featureClass, row.caution)}${row.description ? html`<small>${row.description}</small>` : nothing}</th>
      ${row.cells.map((marks, index) => html`<td class=${cellClass(view.tools[index]?.tool.id === chosen, excluded[index] ?? false)}>${marks.map(featureMark)}</td>`)}
    </tr>`)
}

function standardRows (data: Export, row: StandardRow, view: ChapterView, excluded: boolean[], chosen: string | null,
  open: ReadonlySet<string>, toggle: (standard: string) => void): TemplateResult {
  const { standard } = row
  const shown = open.has(standard.code)
  return html`
    <tr>
      <th scope="row"><a href=${standardSource(data.repository, data.build.commit, standard)} target="_blank" rel="noopener"
        title="The standard's text">${standard.code}</a> ${standard.label}
        <button class="reasons-toggle" aria-expanded=${String(shown)} @click=${() => { toggle(standard.code) }}
          title="Show every tool's and model's reasons">reasons</button></th>
      ${row.cells.map((marks, index) => html`<td class=${cellClass(view.tools[index]?.tool.id === chosen, excluded[index] ?? false)}>${marks.map(mark)}</td>`)}
    </tr>
    ${shown
      ? html`<tr class="reasons-row"><td colspan=${view.tools.length + 1}>
          ${row.reasons.length === 0
            ? html`<p>No verdicts yet.</p>`
            : html`<ul>${row.reasons.map(reason => html`<li>
                <strong>${reason.tool.title}</strong>, <a href=${reportPage(reason.report)} target="_blank">${reason.model.short}</a>:
                ${reason.verdict}${reason.disputed ? DISPUTED : ''} ${reason.reason}${reason.excluded ? html` <span class="excluded-label">excluded</span>` : nothing}</li>`)}</ul>`}
          ${row.defects.length === 0
            ? nothing
            : html`<p>Defects noticed that name this standard:</p><ul class="defects">${row.defects.map(defectItem)}</ul>`}
        </td></tr>`
      : nothing}`
}

/** One chapter: its standards, by section, across the tools reviewed in it, one answer per model in each cell. */
export function comparisonView (data: Export, chapterId: string, chosen: string | null, open: ReadonlySet<string>,
  toggle: (standard: string) => void): TemplateResult {
  const view = chapterView(data, chapterId)
  const { chapter, tools, models } = view
  const chapterText = standardSource(data.repository, data.build.commit, chapter)
  return html`
    <nav class="tabs subtabs" role="tablist" aria-label="Chapters">
      ${data.chapters.map(item => html`<a role="tab" href=${routeHash({ view: 'comparison', chapter: item.id, tool: chosen })}
        aria-selected=${String(item.id === chapter.id)} title=${item.title}>${item.short_title}</a>`)}
    </nav>
    <section class="chapter">
      <h2>${chapter.title}</h2>
      <p>${chapter.source === 'rOpenSci'
        ? html`Standards from <a href=${data.standards_source.url} target="_blank">rOpenSci's statistical software standards</a>,
            in <a href=${chapterText} target="_blank" rel="noopener">our version</a>.`
        : html`QPDA's own standards: <a href=${chapterText} target="_blank" rel="noopener">their text</a>.`}</p>
      ${view.notReviewed.length > 0 ? html`<p class="out-of-scope-line">Not reviewed in this chapter · ${view.notReviewed.map(tool => tool.title).join(', ')}</p>` : nothing}
      <p class="model-order">Each cell gives one answer per model, in this order:
        ${models.map((model, index) => html`<span title=${model.name}>${index + 1}. ${model.short}</span>`)}</p>
      <details class="note">
        <summary>How to read the table</summary>
        <table class="marks">
          <tbody>
            <tr><td>${SYMBOLS.Y}</td><td>standard met; the mark opens the report</td></tr>
            <tr><td>${SYMBOLS.N}</td><td>standard not met</td></tr>
            <tr><td>${SYMBOLS.NA}</td><td>not applicable: the stage is delegated elsewhere or absent from the tool</td></tr>
            <tr><td><code>name</code></td><td>feature found; the name opens the code</td></tr>
            <tr><td>no</td><td>feature not found</td></tr>
            <tr><td>?</td><td>the reviewer could not decide</td></tr>
            <tr><td>${DISPUTED}</td><td>an adversary review disputes the answer</td></tr>
            <tr><td><span class="excluded-label">excluded</span></td><td>muted cells: the tool's entry leaves the section out of its scores; the verdicts are still shown</td></tr>
            <tr><td>${featureClassMark('disputed', null)}</td><td>feature row: a widely used method, valid only under assumptions that often fail; hover for the caution</td></tr>
            <tr><td>${featureClassMark('unsafe', null)}</td><td>feature row: a method that breaks the test's error control unless the tool accounts for it</td></tr>
            <tr><td>—</td><td>no review yet</td></tr>
          </tbody>
        </table>
      </details>

      <p class="hint">Each standard is judged on its own, Y, N or NA, as in rOpenSci's srr compliance assessment. Tools are
        ordered by their score in this chapter, given under each name with its Y · N · NA counts. "reasons" shows every
        tool's and model's reasons for a standard.</p>
      <div class="table-scroll">
        <table class="matrix chapter">
          <thead><tr><th scope="col">Standard</th>${tools.map(column => toolHeading(column, chosen))}</tr></thead>
          ${view.sections.map(group => html`
            <tbody>
              <tr class="section-row">
                <th scope="rowgroup"><a href=${standardSource(data.repository, data.build.commit, group.section)} target="_blank" rel="noopener"
                  title="The section's text">${group.section.id}</a> ${group.section.title}</th>
                ${tools.map((column, index) => html`<td class=${cellClass(column.tool.id === chosen, group.excluded[index] ?? false)}>${group.excluded[index]
                  ? html`<span class="excluded-label" title="${column.tool.title}'s entry leaves ${group.section.id} out of its scores">excluded</span>`
                  : nothing}</td>`)}
              </tr>
              ${group.standards.map(row => standardRows(data, row, view, group.excluded, chosen, open, toggle))}
              ${group.features.length > 0
                ? html`<tr class="features-heading"><th colspan=${tools.length + 1}>Features of ${group.section.id}</th></tr>
                    ${featureRows(group.features, view, group.excluded, chosen)}`
                : nothing}
            </tbody>`)}
        </table>
      </div>

      ${view.proposed.length > 0
        ? html`<details class="note"><summary>Feature rows proposed by the reviews: ${view.proposed.length}</summary>
            <div class="table-scroll">
              <table class="matrix">
                <thead><tr><th scope="col">Proposed feature (new)</th>${tools.map(column => toolHeading(column, chosen))}</tr></thead>
                <tbody>${featureRows(view.proposed, view, [], chosen)}</tbody>
              </table>
            </div></details>`
        : nothing}

      <h3>Defects noticed</h3>
      <p>Places where a tool's code contradicts its own documentation, or where code outside the documented entry points a
        standard concerns breaks it. Reviews judge the documented design, so a defect never changes a verdict; one that names
        a standard is also listed under that standard's reasons.</p>
      ${view.defects.length === 0
        ? html`<p>None noticed.</p>`
        : html`<ul class="defects">${view.defects.map(defectItem)}</ul>`}
    </section>
  `
}

/** One defect: tool, run, model's report, the standard it names, summary and evidence. */
function defectItem (defect: ChapterDefect): TemplateResult {
  return html`<li><strong>${defect.tool.title}</strong>, ${defect.run},
    <a href=${reportPage(defect.report)} target="_blank">${defect.model.short}</a>: ${defect.standard ? `${defect.standard} ` : ''}${defect.summary}
    ${/^https?:\/\/\S+$/.test(defect.evidence) ? html`(<a href=${defect.evidence} target="_blank">evidence</a>)` : html`(evidence: ${defect.evidence})`}</li>`
}
