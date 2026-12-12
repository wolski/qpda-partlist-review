import type { Export, Model, Prompt, Review, Run, Tool } from '../types.js'
import { toolList } from './tools.js'

// The prompts one run's reviews were sent. A prompt is its task, which names the tool and its
// repositories, then the text from the skill's SKILL.md on; reviews of a run share that text
// unless the skill or the standards changed between them, so the run's texts are its versions.

/** A review in the grid, with the text it was sent after its task and that text's number among the run's (1 = first). */
export interface PromptCell { review: Review; prompt: Prompt; version: number }

/** The review whose prompt is shown, and that prompt as it was sent. */
export interface ChosenPrompt { review: Review; tool: Tool; model: Model; version: number; text: string }

export interface PromptsView {
  run: Run
  versions: Prompt[]
  /** Models with a review in the run, in export order. */
  models: Model[]
  /** Tools with a review in the run, alphabetically; per model their review, or null. */
  rows: Array<{ tool: Tool; cells: Array<PromptCell | null> }>
  /** The review of `tool` by `model` when there is one, else the grid's first review; null if the run has none. */
  chosen: ChosenPrompt | null
}

/** The prompts of `runId`'s reviews, and the one `toolId` and `modelLabel` name. */
export function promptsView (data: Export, runId: string, toolId: string | null, modelLabel: string | null): PromptsView {
  const run = data.runs.find(item => item.id === runId)
  if (!run) throw new Error(`No run ${runId}`)
  const reviews = data.reviews.filter(review => review.run === run.id)
  const versions = data.prompts.filter(prompt => prompt.run === run.id)
  const cellOf = (review: Review): PromptCell => {
    const index = versions.findIndex(prompt => prompt.id === review.prompt)
    const prompt = versions[index]
    if (!prompt) throw new Error(`No prompt ${review.prompt}`)
    return { review, prompt, version: index + 1 }
  }
  const models = data.models.filter(model => reviews.some(review => review.label === model.label))
  const rows = toolList(data).filter(tool => reviews.some(review => review.tool === tool.id)).map(tool => ({
    tool,
    cells: models.map(model => {
      const review = reviews.find(item => item.tool === tool.id && item.label === model.label)
      return review ? cellOf(review) : null
    })
  }))

  const cells = rows.flatMap(row => models.flatMap((model, index) => {
    const cell = row.cells[index]
    return cell ? [{ tool: row.tool, model, cell }] : []
  }))
  const found = cells.find(item => item.tool.id === toolId && item.model.label === modelLabel) ?? cells[0]
  const chosen = found
    ? {
        review: found.cell.review,
        tool: found.tool,
        model: found.model,
        version: found.cell.version,
        text: `${found.cell.review.task}\n\n${found.cell.prompt.text}`
      }
    : null
  return { run, versions, models, rows, chosen }
}
