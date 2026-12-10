import { html, nothing } from '../../shared/lit.js'
import type { TemplateResult } from '../../shared/lit.js'
import type { FeatureClass } from '../types.js'

/** A disputed or unsafe feature row's class, with its caution on hover; nothing for a standard row. */
export function featureClassMark (featureClass: FeatureClass, caution: string | null): TemplateResult | typeof nothing {
  if (featureClass === 'standard') return nothing
  return html`<span class="feature-class ${featureClass}" title=${caution ?? ''}>${featureClass}</span>`
}

/** The DOI links behind a caution. */
export function referenceLinks (references: string[]): TemplateResult[] {
  return references.map(doi => html` <a href="https://doi.org/${doi}" target="_blank">${doi}</a>`)
}
