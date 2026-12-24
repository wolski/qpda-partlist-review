import type { Chapter } from '../types.js'

const chapterNames = new Map<string, [string, string]>([
  ['eda', ['EDA', 'Exploratory Data Analysis']],
  ['unsupervised', ['Unsupervised', 'Unsupervised Learning']],
  ['qp', ['QP', 'Quantitative Proteomics']],
  ['sp', ['SP', 'Software Packaging']]
])

/** Expand the standard short names in saved releases while respecting custom labels. */
export function chapterLabel (chapter: Chapter): string {
  const names = chapterNames.get(chapter.id)
  return names && chapter.short_title === names[0] ? names[1] : chapter.short_title
}
