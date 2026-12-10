import type { Export, Model, Run, Tool } from '../types.js'

// Every review the comparison shows, one row each, and the defects the reviews noticed.

export interface ReviewRow {
  tool: string
  part: string
  model: string
  harness: string
  met: number
  unmet: number
  notClaimed: number
  checkedBy: string
  report: string
}

export interface DefectGroup { tool: Tool; items: Array<{ part: string; model: string; summary: string; evidence: string; report: string }> }

function names (data: Export): { tool: Map<string, Tool>; part: Map<string, string>; model: Map<string, Model> } {
  return {
    tool: new Map(data.tools.map(tool => [tool.id, tool])),
    part: new Map(data.parts.map(part => [part.id, part.title])),
    model: new Map(data.models.map(model => [model.label, model]))
  }
}

function count (run: Run, verdict: string): number {
  return run.verdicts.filter(item => item.verdict === verdict).length
}

/** One row per review, in the export's order: by part, then tool and model. */
export function reviewRows (data: Export): ReviewRow[] {
  const named = names(data)
  return data.runs.map(run => ({
    tool: named.tool.get(run.tool)?.title ?? run.tool,
    part: named.part.get(run.part) ?? run.part,
    model: named.model.get(run.label)?.short ?? run.label,
    harness: run.effort ? `${run.harness}, effort ${run.effort}` : run.harness,
    met: count(run, '✓'),
    unmet: count(run, '✗'),
    notClaimed: count(run, 'not claimed'),
    checkedBy: run.adversaries.map(adversary => `${adversary.model.split('/').at(-1) ?? adversary.model}: ${adversary.findings.join(', ')}`).join('; ') || 'none yet',
    report: run.report
  }))
}

/** The defects per tool, tools in export order, without tools that have none. */
export function defectGroups (data: Export): DefectGroup[] {
  const named = names(data)
  return data.tools.map(tool => ({
    tool,
    items: data.runs.filter(run => run.tool === tool.id).flatMap(run => run.defects.map(defect => ({
      part: named.part.get(run.part) ?? run.part,
      model: named.model.get(run.label)?.short ?? run.label,
      summary: defect.summary,
      evidence: defect.evidence,
      report: run.report
    })))
  })).filter(group => group.items.length > 0)
}
