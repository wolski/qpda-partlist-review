import type { Export, Score, Tool } from '../types.js'

// The Overview: summary tiles and one heatmap row per tool. Scores come from the export; the
// projection only places and orders them.

/** Number of colour steps; step n covers n/5 up to (n+1)/5 of the verdicts. */
export const SCORE_LEVELS = 5

export type Cell =
  | { kind: 'score'; percent: number; level: number; ticks: number; votes: number }
  | { kind: 'out' }
  | { kind: 'missing' }

export interface Column { part: string; label: string; title: string; standards: number }

export interface Row { tool: Tool; models: number; overall: Cell; parts: Cell[]; citations: Array<{ doi: string; count: number }> }

export interface Tile { label: string; value: number }

export interface Heatmap { columns: Column[]; rows: Row[]; standards: number }

/** The counts above the heatmap. */
export function tiles (data: Export): Tile[] {
  return [
    { label: 'Tools compared', value: data.tools.length },
    { label: 'Analysis parts', value: data.parts.length },
    { label: 'Standards judged', value: data.parts.reduce((total, part) => total + part.standards.length, 0) },
    { label: 'Part reviews', value: data.runs.length },
    { label: 'Adversary checks', value: data.runs.reduce((total, run) => total + run.adversaries.length, 0) }
  ]
}

/** A score as a heatmap cell; no score is missing data. */
export function scoreCell (score: Score | undefined): Cell {
  if (!score) return { kind: 'missing' }
  return { kind: 'score', percent: score.percent, level: score.level, ticks: score.ticks, votes: score.votes }
}

/** The colour step boundaries, e.g. level 1 → "20–39%". */
export function levelRange (level: number): string {
  const low = Math.floor(100 * level / SCORE_LEVELS)
  const high = level === SCORE_LEVELS - 1 ? 100 : Math.floor(100 * (level + 1) / SCORE_LEVELS) - 1
  return `${low}–${high}%`
}

/** One row per tool for `model` (null: all models), ordered by share of Y verdicts; tools
 * without a verdict come last, in their export order. */
export function heatmap (data: Export, model: string | null): Heatmap {
  const scores = new Map(data.scores.filter(score => score.model === model)
    .map(score => [`${score.tool} ${score.part ?? ''}`, score]))
  const columns = data.parts.map(part => ({ part: part.id, label: part.label, title: part.title, standards: part.standards.length }))
  const rows = data.tools.map(tool => ({
    tool,
    models: new Set(data.runs.filter(run => run.tool === tool.id).map(run => run.label)).size,
    overall: scoreCell(scores.get(`${tool.id} `)),
    parts: data.parts.map(part => tool.excluded_parts.includes(part.id) ? { kind: 'out' as const } : scoreCell(scores.get(`${tool.id} ${part.id}`))),
    citations: tool.papers.flatMap(paper => paper.cited_by === null ? [] : [{ doi: paper.doi, count: paper.cited_by }])
  }))
  const share = (row: Row): number => row.overall.kind === 'score' ? row.overall.ticks / row.overall.votes : -1
  const order = new Map(rows.map((row, index) => [row, index]))
  rows.sort((a, b) => share(b) - share(a) || (order.get(a) ?? 0) - (order.get(b) ?? 0))
  return { columns, rows, standards: columns.reduce((total, column) => total + column.standards, 0) }
}
