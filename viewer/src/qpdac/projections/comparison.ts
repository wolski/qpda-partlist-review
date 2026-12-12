import type { Chapter, Export, Feature, FeatureClass, Finding, Model, Review, Section, Standard, Tool, Verdict, VerdictValue } from '../types.js'
import { cellShare, scoreCell } from './overview.js'
import type { Cell } from './overview.js'

// One chapter: its standards, grouped by section, across the tools reviewed in the chapter, with
// one verdict per model, the reasons, and the feature rows. Each cell lists the models in the
// export's model order; a model without a verdict shows —.

export const SYMBOLS: Record<VerdictValue, string> = { Y: 'Y', N: 'N', NA: 'NA' }

export type Mark =
  | { kind: 'verdict'; model: Model; symbol: string; verdict: VerdictValue; disputed: boolean; report: string }
  | { kind: 'missing'; model: Model }

export type FeatureMark =
  | { kind: 'found'; model: Model; name: string; evidence: string; falseClaim: boolean }
  | { kind: 'not found' | 'unclear'; model: Model; report: string; note: string }
  | { kind: 'missing'; model: Model }

/** One verdict's reason; `excluded` when the tool's entry leaves the standard's section out of its scores. */
export interface Reason {
  tool: Tool
  model: Model
  verdict: VerdictValue
  disputed: boolean
  reason: string
  report: string
  excluded: boolean
}

/** A tool's column: the tool and its score in the chapter over all models. */
export interface ToolColumn { tool: Tool; score: Cell }

/** One standard's row: per tool column one mark per model, the reasons in column order, and the defects that name it. */
export interface StandardRow { standard: Standard; cells: Mark[][]; reasons: Reason[]; defects: ChapterDefect[] }

export interface FeatureRow {
  label: string
  description: string | null
  featureClass: FeatureClass
  caution: string | null
  references: string[]
  cells: FeatureMark[][]
}

export interface SectionGroup {
  section: Section
  /** Per tool column: whether the tool's entry leaves the section out of its scores. */
  excluded: boolean[]
  standards: StandardRow[]
  features: FeatureRow[]
}

export interface ChapterDefect { tool: Tool; model: Model; run: string; summary: string; evidence: string; standard: string | null; report: string }

export interface ChapterView {
  chapter: Chapter
  /** Tools reviewed in the chapter, by their chapter score, highest first; tools without a score last. */
  tools: ToolColumn[]
  /** Tools whose entries do not review the chapter. */
  notReviewed: Tool[]
  /** Models with at least one review in the chapter, in export order. */
  models: Model[]
  sections: SectionGroup[]
  /** Features the reviews found that no row of the chapter covers. */
  proposed: FeatureRow[]
  defects: ChapterDefect[]
}

function featureMark (model: Model, reviews: Review[], label: string): FeatureMark {
  for (const review of reviews) {
    const finding: Finding | undefined = review.features.find(item => item.label === label)
    if (!finding) continue
    if (finding.status === 'found') {
      return { kind: 'found', model, name: finding.name ?? finding.label, evidence: finding.evidence, falseClaim: finding.false_claim }
    }
    return { kind: finding.status, model, report: review.report, note: finding.note }
  }
  return { kind: 'missing', model }
}

function sectionOf (data: Export, id: string): Section {
  const section = data.sections.find(item => item.id === id)
  if (!section) throw new Error(`No section ${id}`)
  return section
}

function standardOf (data: Export, code: string): Standard {
  const standard = data.standards.find(item => item.code === code)
  if (!standard) throw new Error(`No standard ${code}`)
  return standard
}

/** The comparison of one chapter across the tools reviewed in it. */
export function chapterView (data: Export, chapterId: string): ChapterView {
  const chapter = data.chapters.find(item => item.id === chapterId)
  if (!chapter) throw new Error(`No chapter ${chapterId}`)
  const runs = new Map(data.runs.filter(run => run.chapter === chapter.id).map(run => [run.id, run]))
  const reviews = data.reviews.filter(review => runs.has(review.run))
  const models = data.models.filter(model => reviews.some(review => review.label === model.label))

  const scores = new Map(data.scores.filter(score => score.model === null && score.chapter === chapter.id).map(score => [score.tool, score]))
  const columns = data.tools.filter(tool => tool.chapters.includes(chapter.id)).map(tool => ({ tool, score: scoreCell(scores.get(tool.id)) }))
  const order = new Map(columns.map((column, index) => [column, index]))
  columns.sort((a, b) => cellShare(b.score) - cellShare(a.score) || (order.get(a) ?? 0) - (order.get(b) ?? 0))
  const tools = columns.map(column => column.tool)

  /** The tool's reviews by `model` in the chapter; with `section`, only those whose run covers it. */
  const reviewsOf = (tool: Tool, model: Model, section?: string): Review[] => reviews.filter(review =>
    review.tool === tool.id && review.label === model.label && (section === undefined || runs.get(review.run)?.sections.includes(section)))
  const verdictOf = (tool: Tool, model: Model, code: string): { review: Review; verdict: Verdict } | undefined => {
    for (const review of reviewsOf(tool, model)) {
      const verdict = review.verdicts.find(item => item.standard === code)
      if (verdict) return { review, verdict }
    }
    return undefined
  }

  const defects = tools.flatMap(tool => models.flatMap(model => reviewsOf(tool, model).flatMap(review => review.defects.map(defect => ({
    tool,
    model,
    run: runs.get(review.run)?.title ?? review.run,
    summary: defect.summary,
    evidence: defect.evidence,
    standard: defect.standard,
    report: review.report
  })))))

  const standardRow = (standard: Standard): StandardRow => ({
    standard,
    cells: tools.map(tool => models.map((model): Mark => {
      const found = verdictOf(tool, model, standard.code)
      if (!found) return { kind: 'missing', model }
      const { review, verdict } = found
      return { kind: 'verdict', model, symbol: SYMBOLS[verdict.verdict], verdict: verdict.verdict, disputed: verdict.disputed, report: review.report }
    })),
    reasons: tools.flatMap(tool => models.flatMap(model => {
      const found = verdictOf(tool, model, standard.code)
      return found
        ? [{
            tool,
            model,
            verdict: found.verdict.verdict,
            disputed: found.verdict.disputed,
            reason: found.verdict.reason,
            report: found.review.report,
            excluded: tool.excluded_sections.includes(standard.section)
          }]
        : []
    })),
    defects: defects.filter(defect => defect.standard === standard.code)
  })

  const featureRow = (label: string, section: string | undefined, feature?: Feature): FeatureRow => ({
    label,
    description: feature?.description ?? null,
    featureClass: feature?.class ?? 'standard',
    caution: feature?.caution ?? null,
    references: feature?.references ?? [],
    cells: tools.map(tool => models.map(model => featureMark(model, reviewsOf(tool, model, section), label)))
  })

  const sections = chapter.sections.map(id => sectionOf(data, id)).map(section => ({
    section,
    excluded: tools.map(tool => tool.excluded_sections.includes(section.id)),
    standards: section.standards.map(code => standardRow(standardOf(data, code))),
    features: section.features.map(feature => featureRow(feature.label, section.id, feature))
  }))

  const known = new Set(sections.flatMap(group => group.section.features.map(feature => feature.label)))
  const proposals = [...new Set(reviews.flatMap(review => review.features.filter(finding => finding.proposed).map(finding => finding.label)))]
    .filter(label => !known.has(label))
    .sort((a, b) => a.localeCompare(b))

  return {
    chapter,
    tools: columns,
    notReviewed: data.tools.filter(tool => !tool.chapters.includes(chapter.id)),
    models,
    sections,
    proposed: proposals.map(label => featureRow(label, undefined)),
    defects
  }
}
