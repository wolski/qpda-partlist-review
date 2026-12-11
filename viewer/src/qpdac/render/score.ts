import { html } from '../../shared/lit.js'
import type { TemplateResult } from '../../shared/lit.js'
import type { Cell } from '../projections/overview.js'

type ScoreCell = Extract<Cell, { kind: 'score' }>

/** A score's verdict counts as a tooltip, e.g. "5 Y, 1 N, 2 NA of 8 verdicts". */
export function countsTitle (cell: ScoreCell): string {
  return `${cell.counts.Y} Y, ${cell.counts.N} N, ${cell.counts.NA} NA of ${cell.votes} verdicts`
}

/** A score's share of Y with its Y · N · NA counts beneath, coloured by its level; a link when `href` is given. */
export function scoreBadge (cell: ScoreCell, href: string | null, total = false): TemplateResult {
  const content = html`${cell.percent}%<small class="counts">${cell.counts.Y} · ${cell.counts.N} · ${cell.counts.NA}</small>`
  return href === null
    ? html`<span class="score ${total ? 'total' : ''}" data-level=${cell.level} title=${countsTitle(cell)}>${content}</span>`
    : html`<a class="score ${total ? 'total' : ''}" data-level=${cell.level} href=${href} title=${countsTitle(cell)}>${content}</a>`
}
