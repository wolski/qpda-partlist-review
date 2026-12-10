import type { Criterion, Export, Feature, FeatureClass, Finding, Model, Part, Run, Tool, VerdictValue } from '../types.js'
import { scoreCell } from './overview.js'
import type { Cell } from './overview.js'

// One part: tools × criteria with one verdict per model, the reasons, and the feature rows.
// Each cell lists the models in the export's model order; a model without a review shows —.

export const SYMBOLS: Record<VerdictValue, string> = { '✓': '✓', '✗': '✗', 'not claimed': 'n/c' }

export type Mark =
  | { kind: 'verdict'; model: Model; symbol: string; verdict: VerdictValue; disputed: boolean; report: string }
  | { kind: 'missing'; model: Model }

export type FeatureMark =
  | { kind: 'found'; model: Model; name: string; evidence: string; falseClaim: boolean }
  | { kind: 'not found' | 'unclear'; model: Model; report: string; note: string }
  | { kind: 'missing'; model: Model }

export interface Reason { tool: Tool; model: Model; verdict: VerdictValue; disputed: boolean; reason: string; report: string }

/** One tool's row of the criteria table: its share of ✓ in the part, and per criterion one mark per model. */
export interface ToolRow { tool: Tool; overall: Cell; cells: Mark[][] }

export interface CriterionReasons { criterion: Criterion; reasons: Reason[] }

/** The column the criteria table is ordered by: `tool`, `overall`, or a criterion id. */
export interface Sort { key: string; descending: boolean }

/** Tools in alphabetical order. */
export const DEFAULT_SORT: Sort = { key: 'tool', descending: false }

export interface FeatureRow {
  label: string
  description: string | null
  featureClass: FeatureClass
  caution: string | null
  references: string[]
  cells: FeatureMark[][]
}

export interface PartDefect { tool: Tool; model: Model; summary: string; evidence: string; report: string }

export interface PartView {
  part: Part
  /** Tools whose entries include the part, in export order. */
  tools: Tool[]
  /** Tools whose entries exclude the part. */
  excluded: Tool[]
  /** Models with at least one review of the part, in export order. */
  models: Model[]
  criteria: Criterion[]
  /** One row per tool, in export order; order them with {@link sortRows}. */
  rows: ToolRow[]
  reasons: CriterionReasons[]
  features: FeatureRow[]
  /** Features the reviews found that no row of the part covers. */
  proposed: FeatureRow[]
  defects: PartDefect[]
}

function featureMark (model: Model, run: Run | undefined, label: string): FeatureMark {
  const finding: Finding | undefined = run?.features.find(item => item.label === label)
  if (!run || !finding) return { kind: 'missing', model }
  if (finding.status === 'found') {
    return { kind: 'found', model, name: finding.name ?? finding.label, evidence: finding.evidence, falseClaim: finding.false_claim }
  }
  return { kind: finding.status, model, report: run.report, note: finding.note }
}

/** The comparison of one part across the tools that include it. */
export function partView (data: Export, partId: string): PartView {
  const part = data.parts.find(item => item.id === partId)
  if (!part) throw new Error(`No part ${partId}`)
  const tools = data.tools.filter(tool => !tool.excluded_parts.includes(part.id))
  const excluded = data.tools.filter(tool => tool.excluded_parts.includes(part.id))
  const runs = data.runs.filter(run => run.part === part.id)
  const models = data.models.filter(model => runs.some(run => run.label === model.label))
  const runOf = (tool: Tool, model: Model): Run | undefined => runs.find(run => run.tool === tool.id && run.label === model.label)

  const overall = new Map(data.scores.filter(score => score.model === null && score.part === part.id).map(score => [score.tool, score]))
  const rows = tools.map(tool => ({
    tool,
    overall: scoreCell(overall.get(tool.id)),
    cells: part.criteria.map(criterion => models.map((model): Mark => {
      const run = runOf(tool, model)
      const verdict = run?.verdicts.find(item => item.criterion === criterion.id)
      if (!run || !verdict) return { kind: 'missing', model }
      return { kind: 'verdict', model, symbol: SYMBOLS[verdict.verdict], verdict: verdict.verdict, disputed: verdict.disputed, report: run.report }
    }))
  }))
  const reasons = part.criteria.map(criterion => ({
    criterion,
    reasons: tools.flatMap(tool => models.flatMap(model => {
      const run = runOf(tool, model)
      const verdict = run?.verdicts.find(item => item.criterion === criterion.id)
      return run && verdict ? [{ tool, model, verdict: verdict.verdict, disputed: verdict.disputed, reason: verdict.reason, report: run.report }] : []
    }))
  }))

  const row = (label: string, description: string | null, feature?: Feature): FeatureRow => ({
    label,
    description,
    featureClass: feature?.class ?? 'standard',
    caution: feature?.caution ?? null,
    references: feature?.references ?? [],
    cells: tools.map(tool => models.map(model => featureMark(model, runOf(tool, model), label)))
  })
  const known = new Set(part.features.map(feature => feature.label))
  const proposals = [...new Set(runs.flatMap(run => run.features.filter(finding => finding.proposed).map(finding => finding.label)))]
    .filter(label => !known.has(label))
    .sort((a, b) => a.localeCompare(b))

  const defects = tools.flatMap(tool => models.flatMap(model => {
    const run = runOf(tool, model)
    return (run?.defects ?? []).map(defect => ({ tool, model, summary: defect.summary, evidence: defect.evidence, report: run?.report ?? '' }))
  }))

  return {
    part,
    tools,
    excluded,
    models,
    criteria: part.criteria,
    rows,
    reasons,
    features: part.features.map(feature => row(feature.label, feature.description, feature)),
    proposed: proposals.map(label => row(label, null)),
    defects
  }
}

function share (row: ToolRow, column: number | null): number | null {
  if (column === null) return row.overall.kind === 'score' ? row.overall.ticks / row.overall.votes : null
  const marks = (row.cells[column] ?? []).filter(mark => mark.kind === 'verdict')
  return marks.length === 0 ? null : marks.filter(mark => mark.verdict === '✓').length / marks.length
}

/** The rows ordered by `sort`: tools by name, or by share of ✓ overall or for one criterion.
 * Rows without a share come last either way; ties keep alphabetical order. */
export function sortRows (rows: ToolRow[], criteria: Criterion[], sort: Sort): ToolRow[] {
  const byName = (a: ToolRow, b: ToolRow): number => a.tool.title.localeCompare(b.tool.title, 'en', { sensitivity: 'base' })
  const direction = sort.descending ? -1 : 1
  if (sort.key === 'tool') return [...rows].sort((a, b) => direction * byName(a, b))
  const column = sort.key === 'overall' ? null : criteria.findIndex(criterion => criterion.id === sort.key)
  if (column === -1) throw new Error(`No criterion ${sort.key}`)
  return [...rows].sort((a, b) => {
    const [x, y] = [share(a, column), share(b, column)]
    if (x === null || y === null) return x === y ? byName(a, b) : x === null ? 1 : -1
    return direction * (x - y) || byName(a, b)
  })
}
