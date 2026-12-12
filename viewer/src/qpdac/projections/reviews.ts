import type { Export, Model, Review, Tool } from '../types.js'

// Every review the comparison shows, one row each, and the defects the reviews noticed.

export interface ReviewRow {
  tool: string
  /** The run's title. */
  run: string
  model: string
  harness: string
  /** Verdicts Y, N and NA. */
  y: number
  n: number
  na: number
  checkedBy: string
  report: string
}

export interface DefectGroup { tool: Tool; items: Array<{ run: string; model: string; summary: string; evidence: string; standard: string | null; report: string }> }

function names (data: Export): { tool: Map<string, Tool>; run: Map<string, string>; model: Map<string, Model> } {
  return {
    tool: new Map(data.tools.map(tool => [tool.id, tool])),
    run: new Map(data.runs.map(run => [run.id, run.title])),
    model: new Map(data.models.map(model => [model.label, model]))
  }
}

function count (review: Review, verdict: string): number {
  return review.verdicts.filter(item => item.verdict === verdict).length
}

/** One row per review, in the export's order. */
export function reviewRows (data: Export): ReviewRow[] {
  const named = names(data)
  return data.reviews.map(review => ({
    tool: named.tool.get(review.tool)?.title ?? review.tool,
    run: named.run.get(review.run) ?? review.run,
    model: named.model.get(review.label)?.short ?? review.label,
    harness: review.effort ? `${review.harness}, effort ${review.effort}` : review.harness,
    y: count(review, 'Y'),
    n: count(review, 'N'),
    na: count(review, 'NA'),
    checkedBy: review.adversaries.map(adversary => `${adversary.model.split('/').at(-1) ?? adversary.model}: ${adversary.findings.join(', ')}`).join('; ') || 'none yet',
    report: review.report
  }))
}

/** The defects per tool, tools in export order, without tools that have none. */
export function defectGroups (data: Export): DefectGroup[] {
  const named = names(data)
  return data.tools.map(tool => ({
    tool,
    items: data.reviews.filter(review => review.tool === tool.id).flatMap(review => review.defects.map(defect => ({
      run: named.run.get(review.run) ?? review.run,
      model: named.model.get(review.label)?.short ?? review.label,
      summary: defect.summary,
      evidence: defect.evidence,
      standard: defect.standard,
      report: review.report
    })))
  })).filter(group => group.items.length > 0)
}
