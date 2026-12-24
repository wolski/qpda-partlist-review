import assert from 'node:assert/strict'
import { test } from 'node:test'
import { overviewView } from '../../viewer/src/qpdac/shell/overview.ts'
import { DATA } from './fixture.mjs'

function overview (chapters) {
  return overviewView({
    ...DATA, chapters, reviewers: DATA.models, issues: [],
    comparison: { id: 'qpda', members: [], coverage: [] }
  }, null)
}

function headings (view) {
  return view.values.find(group => Array.isArray(group) && group[0]?.strings[0].includes('<th scope="col">'))
}

test('Overall explains per-tool scope and keeps counts and section links on the chapter headings', () => {
  // Alpha covers both chapters, beta only one.
  const view = overview(DATA.chapters)
  const header = view.strings.join('').split('<thead>')[1].split('</thead>')[0]
  assert.match(header, /Overall<\/span>\s*<small>Across applicable chapters<\/small>/)
  assert.doesNotMatch(header, /All .*chapters|One chapter/)
  const [general, qp] = headings(view)
  assert.deepEqual(general.values, [
    '#/comparison/general', 'Sections: Documentation · Input structures', 'General', 'rOpenSci · ', '3 standards'
  ])
  assert.deepEqual(qp.values, [
    '#/comparison/qp', 'Sections: Normalisation · UI', 'Quantitative Proteomics', 'QPDA · ', '3 standards'
  ])
})

test('Overview expands known short names in older exports and respects custom names', () => {
  for (const [id, original, expected] of [
    ['eda', 'EDA', 'Exploratory Data Analysis'],
    ['unsupervised', 'Unsupervised', 'Unsupervised Learning'],
    ['sp', 'SP', 'Software Packaging'],
    ['qp', 'Proteomics methods', 'Proteomics methods'],
    ['other', 'SP', 'SP']
  ]) {
    const chapter = { ...DATA.chapters[0], id, short_title: original }
    const [column] = headings(overview([chapter]))
    assert.equal(column.values[2], expected)
    assert.equal(chapter.short_title, original)
  }
})
