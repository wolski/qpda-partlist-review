import type { Criterion, Export, Finding, Model, Part, Run, Tool, VerdictValue } from '../types.js'

// One part: criteria × tools with one verdict per model, the reasons, and the feature rows.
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

export interface CriterionRow { criterion: Criterion; cells: Mark[][]; reasons: Reason[] }

export interface FeatureRow { label: string; description: string | null; cells: FeatureMark[][] }

export interface PartDefect { tool: Tool; model: Model; summary: string; evidence: string; report: string }

export interface PartView {
  part: Part
  /** Tools whose entries include the part, in export order. */
  tools: Tool[]
  /** Tools whose entries exclude the part. */
  excluded: Tool[]
  /** Models with at least one review of the part, in export order. */
  models: Model[]
  criteria: CriterionRow[]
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

  const criteria = part.criteria.map(criterion => ({
    criterion,
    cells: tools.map(tool => models.map((model): Mark => {
      const run = runOf(tool, model)
      const verdict = run?.verdicts.find(item => item.criterion === criterion.id)
      if (!run || !verdict) return { kind: 'missing', model }
      return { kind: 'verdict', model, symbol: SYMBOLS[verdict.verdict], verdict: verdict.verdict, disputed: verdict.disputed, report: run.report }
    })),
    reasons: tools.flatMap(tool => models.flatMap(model => {
      const run = runOf(tool, model)
      const verdict = run?.verdicts.find(item => item.criterion === criterion.id)
      return run && verdict ? [{ tool, model, verdict: verdict.verdict, disputed: verdict.disputed, reason: verdict.reason, report: run.report }] : []
    }))
  }))

  const row = (label: string, description: string | null): FeatureRow => ({
    label,
    description,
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
    criteria,
    features: part.features.map(feature => row(feature.label, feature.description)),
    proposed: proposals.map(label => row(label, null)),
    defects
  }
}
