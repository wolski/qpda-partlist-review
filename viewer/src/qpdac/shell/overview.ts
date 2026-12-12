import { html, nothing } from '../../shared/lit.js'
import type { TemplateResult } from '../../shared/lit.js'
import { heatmap, levelRange, SCORE_LEVELS, tiles } from '../projections/overview.js'
import type { Cell } from '../projections/overview.js'
import { scoreBadge } from '../render/score.js'
import { routeHash } from '../routes.js'
import type { Export } from '../types.js'

function score (cell: Cell, href: string, total = false): TemplateResult {
  switch (cell.kind) {
    case 'score': return html`<td class="score-cell">${scoreBadge(cell, href, total)}</td>`
    case 'out': return html`<td class="out-of-scope" title="The tool entry does not review this chapter">Out of scope</td>`
    case 'missing': return html`<td class="missing" title="No review yet">—</td>`
  }
}

/** Tiles, the model picker and the heatmap of the share of standards met per tool and chapter. */
export function overviewView (data: Export, model: string | null): TemplateResult {
  const map = heatmap(data, model)
  const legend = Array.from({ length: SCORE_LEVELS }, (_, level) => html`<span class="score" data-level=${level}>${levelRange(level)}</span>`)
  return html`
    <section class="overview">
      <p class="tagline">QPDAC is an agentic, chapter-by-chapter comparison of analysis tools.</p>
      <p>Compare open-source tools for processing proteomics quantification tables and testing for differential
        expression. AI reviewers read each tool's code and judge, a few sections of one chapter at a time, each
        standard Y, N or NA, as rOpenSci's srr compliance assessment does. Each cell shows the share Y / (Y + N + NA)
        and, beneath it, the Y · N · NA counts; darker is better. Select a chapter for its standards and evidence, or a
        tool for its configuration.</p>
      <div class="tiles">
        ${tiles(data).map(tile => html`<div><span>${tile.label}</span><strong>${tile.value.toLocaleString('en')}</strong></div>`)}
      </div>
      <nav class="segments" aria-label="Reviewer models">
        <a href=${routeHash({ view: 'overview', model: null })} aria-current=${String(model === null)}>All models</a>
        ${data.models.map(item => html`<a href=${routeHash({ view: 'overview', model: item.label })} aria-current=${String(model === item.label)}
          title=${item.name}>${item.short}</a>`)}
      </nav>
      <p class="legend">Share of standards met: ${legend}</p>
      <div class="table-scroll">
        <table class="heatmap">
          <thead>
            <tr>
              <th scope="col">Tool</th>
              <th scope="col">Overall <small>(${map.standards})</small></th>
              ${map.columns.map(column => html`<th scope="col"><a href=${routeHash({ view: 'comparison', chapter: column.chapter, section: null, tool: null })}
                title=${column.title}>${column.label}</a> <small>(${column.standards})</small></th>`)}
              ${model === null ? html`<th scope="col">Cited by</th>` : nothing}
            </tr>
          </thead>
          <tbody>
            ${map.rows.map(row => html`
              <tr>
                <th scope="row">
                  <a href=${routeHash({ view: 'tools', tool: row.tool.id })}>${row.tool.title}</a>
                  ${model === null && row.models > 0 ? html`<span class="models">${row.models} ${row.models === 1 ? 'model' : 'models'}</span>` : nothing}
                </th>
                ${score(row.overall, routeHash({ view: 'tools', tool: row.tool.id }), true)}
                ${row.chapters.map((cell, index) => score(cell, routeHash({ view: 'comparison', chapter: map.columns[index]?.chapter ?? '', section: null, tool: row.tool.id })))}
                ${model === null
                  ? html`<td class="citations">${row.citations.length === 0
                    ? '—'
                    : row.citations.map((citation, index) => html`${index > 0 ? ' + ' : ''}<a href="https://doi.org/${citation.doi}" title=${citation.doi}>${citation.count.toLocaleString('en')}</a>`)}</td>`
                  : nothing}
              </tr>`)}
          </tbody>
        </table>
      </div>
      <details class="note">
        <summary>How the score is computed</summary>
        <p>A chapter's score is the share Y / (Y + N + NA) of the verdicts on its standards over all its runs, as
          rOpenSci computes it; <em>Overall</em> takes the verdicts of every chapter the tool is reviewed in. For
          example, Y Y N for one standard gives 2/3; NA counts in the denominator. The counts under each share are
          Y · N · NA. <em>All models</em> pools the verdicts of every model; a single model ranks tools by its own
          share.</p>
        <p>Tools reviewed by more models have more verdicts, so compare shares, not counts. The numbers beside the
          column headings show how many standards each chapter has.</p>
        <p>Verdicts on the sections a tool's entry excludes are left out of its scores; the Comparison still shows them,
          marked as excluded. Chapters a tool is not reviewed in are out of scope and skipped reviews contribute no
          votes. Disputed Y verdicts still count. An em dash (—) marks missing data. Citation counts come from
          OpenAlex.</p>
      </details>
    </section>
  `
}
