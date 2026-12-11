import { html } from '../../shared/lit.js'
import type { TemplateResult } from '../../shared/lit.js'

/** The standards the reviewers disagree on, in a sortable table the composition root mounts in the host. */
export function disagreementsView (): TemplateResult {
  return html`
    <section class="disagreements">
      <p>Standards on which, for at least one tool, the models give different verdicts or an adversary review disputed
        a verdict; the standards with the most such tools come first. The code opens the standard's text and the chapter
        its comparison, where "reasons" gives every model's reasons. Filter in the column headings.</p>
      <div class="table-host" data-host="disagreements"></div>
    </section>
  `
}
