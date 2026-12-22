import { html } from '../../shared/lit.js'
import type { TemplateResult } from '../../shared/lit.js'
import { comparisonTabs } from '../projections/navigation.js'
import { presentation } from '../directory.js'
import type { Directory } from '../directory.js'

export function homeView (data: Directory): TemplateResult {
  return html`
    <section class="home" aria-label="MethodMark comparisons">
      <h2 class="home-lead">How well does scientific software meet published standards?</h2>
      <ol class="review-flow" role="list" aria-label="How MethodMark works">
        <li>
          <strong>Published standards</strong>
          <span>Each standard describes what a tool should do.</span>
        </li>
        <li>
          <strong>Source code review</strong>
          <span>AI models check the code against each standard.</span>
        </li>
        <li>
          <strong>Compare tools</strong>
          <span>See which standards each tool meets.</span>
        </li>
        <li>
          <strong>Inspect evidence</strong>
          <span>Trace a verdict back to the cited code.</span>
        </li>
      </ol>
      <h2>Explore the comparisons</h2>
      <ul class="comparison-cards" role="list">
        ${comparisonTabs(data, { view: 'home' }).map(({ set, label, href }) => html`
          <li>
            <a href=${href} aria-labelledby=${`home-${set.id}-title`} aria-describedby=${`home-${set.id}-description`}>
              <strong id=${`home-${set.id}-title`}>${label}</strong>
              <span id=${`home-${set.id}-description`}>${presentation.get(set.id)?.description ?? set.question ?? 'Open comparison'}</span>
            </a>
          </li>
        `)}
      </ul>
    </section>
  `
}
