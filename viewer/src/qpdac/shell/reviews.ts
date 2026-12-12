import { html } from '../../shared/lit.js'
import type { TemplateResult } from '../../shared/lit.js'
import { guidePage, reportPage } from '../links.js'
import { defectGroups } from '../projections/reviews.js'
import type { Export } from '../types.js'

/** Every review in a sortable table, which the composition root mounts in the host, and the defects. */
export function reviewsView (data: Export): TemplateResult {
  const groups = defectGroups(data)
  return html`
    <section class="reviews">
      <p>Every review the comparison shows, with the adversary reviews that checked it. Filter by tool, run or model in
        the column headings. <a href=${guidePage('running')}>How the reviews are run</a>.</p>
      <div class="table-host" data-host="reviews"></div>
      <h2>Defects noticed</h2>
      <p>Places where a tool's code contradicts its own documentation, or where code outside the documented entry points a
        standard concerns breaks it. Reviews judge the documented design, so a defect never changes a verdict; it is listed
        here for the tool's authors.</p>
      ${groups.length === 0
        ? html`<p>None noticed.</p>`
        : groups.map(group => html`
          <h3>${group.tool.title}</h3>
          <ul class="defects">${group.items.map(item => html`<li>${item.run}, <a href=${reportPage(item.report)} target="_blank">${item.model}</a>:
            ${item.standard ? `${item.standard} ` : ''}${item.summary} ${/^https?:\/\/\S+$/.test(item.evidence)
              ? html`(<a href=${item.evidence} target="_blank">evidence</a>)`
              : html`(evidence: ${item.evidence})`}</li>`)}</ul>`)}
    </section>
  `
}
