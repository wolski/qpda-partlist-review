import assert from 'node:assert/strict'
import { test } from 'node:test'
import { catalogFeatures, catalogTerms, featureSections, queryWords } from '../../viewer/src/qpdac/projections/catalog.ts'
import { chapterView } from '../../viewer/src/qpdac/projections/comparison.ts'
import { disagreementRows } from '../../viewer/src/qpdac/projections/disagreements.ts'
import { heatmap, levelRange, tiles } from '../../viewer/src/qpdac/projections/overview.ts'
import { defectGroups, reviewRows } from '../../viewer/src/qpdac/projections/reviews.ts'
import { configTable, tableLabel, tableRows } from '../../viewer/src/qpdac/projections/tables.ts'
import { toolList, toolPage } from '../../viewer/src/qpdac/projections/tools.ts'
import { DATA } from './fixture.mjs'

const ids = items => items.map(item => item.id)
const symbols = marks => marks.map(mark => mark.kind === 'verdict' ? `${mark.symbol}${mark.disputed ? '†' : ''}` : '—')

test('tiles count tools, chapters, standards, reviews and adversary checks', () => {
  assert.deepEqual(tiles(DATA).map(tile => tile.label), ['Tools compared', 'Chapters', 'Standards judged', 'Reviews', 'Adversary checks'])
  assert.deepEqual(tiles(DATA).map(tile => tile.value), [3, 2, 6, 8, 1])
})

test('the heatmap has one column per chapter, orders tools by overall share and marks chapters out of scope', () => {
  const map = heatmap(DATA, null)
  assert.deepEqual(map.columns, [
    { chapter: 'general', label: 'General', title: 'General standards', standards: 3 },
    { chapter: 'qp', label: 'QP', title: 'QPDA standards', standards: 3 }
  ])
  assert.equal(map.standards, 6)
  assert.deepEqual(map.rows.map(row => row.tool.id), ['alpha', 'beta', 'gamma'])
  const [alpha, beta, gamma] = map.rows
  assert.deepEqual(alpha.overall, { kind: 'score', percent: 45, level: 2, ticks: 5, votes: 11, counts: { Y: 5, N: 4, NA: 2 } })
  assert.deepEqual(alpha.chapters[0], { kind: 'score', percent: 17, level: 0, ticks: 1, votes: 6, counts: { Y: 1, N: 3, NA: 2 } })
  assert.deepEqual(beta.chapters.map(cell => cell.kind), ['out', 'score'])
  assert.deepEqual(beta.chapters[1].counts, { Y: 1, N: 2, NA: 1 })
  assert.deepEqual(gamma.chapters.map(cell => cell.kind), ['missing', 'missing'])
  assert.deepEqual([alpha.models, beta.models, gamma.models], [2, 2, 0])
  assert.deepEqual(alpha.citations, [{ doi: '10.1/alpha', count: 12 }])
})

test('one model shows and orders by its own scores', () => {
  const map = heatmap(DATA, 'pi-qwen')
  assert.deepEqual(map.rows.map(row => row.tool.id), ['beta', 'alpha', 'gamma'])
  assert.deepEqual(map.rows[1].overall, { kind: 'score', percent: 40, level: 2, ticks: 2, votes: 5, counts: { Y: 2, N: 2, NA: 1 } })
})

test('level ranges cover 0 to 100 percent', () => {
  assert.deepEqual([0, 1, 4].map(levelRange), ['0–19%', '20–39%', '80–100%'])
})

test('a chapter has the tools reviewed in it as columns, by chapter score, and leaves the others out', () => {
  const qp = chapterView(DATA, 'qp')
  assert.deepEqual(qp.tools.map(column => column.tool.id), ['alpha', 'beta', 'gamma'])
  assert.deepEqual(qp.tools[0].score, { kind: 'score', percent: 80, level: 4, ticks: 4, votes: 5, counts: { Y: 4, N: 1, NA: 0 } })
  assert.equal(qp.tools[2].score.kind, 'missing')
  assert.deepEqual(qp.notReviewed, [])
  assert.deepEqual(qp.models.map(model => model.label), ['codex-gpt', 'pi-qwen'])
  const general = chapterView(DATA, 'general')
  assert.deepEqual(general.tools.map(column => column.tool.id), ['alpha', 'gamma'])
  assert.deepEqual(ids(general.notReviewed), ['beta'])
  assert.throws(() => chapterView(DATA, 'eda'), /No chapter eda/)
})

test('a chapter groups its standards by section, with one mark per model and tool', () => {
  const view = chapterView(DATA, 'qp')
  assert.deepEqual(view.sections.map(group => group.section.id), ['QP1', 'QP2'])
  assert.deepEqual(view.sections.map(group => group.standards.map(row => row.standard.code)), [['QP1.0', 'QP1.1'], ['QP2.0']])
  const [reference, retention] = view.sections[0].standards
  assert.deepEqual(reference.cells.map(symbols), [['Y', 'Y'], ['N', 'N'], ['—', '—']])
  assert.deepEqual(retention.cells.map(symbols), [['N†', 'Y'], ['NA', 'Y'], ['—', '—']])
  assert.equal(retention.cells[0][0].report, 'reviews/alpha/normalisation/codex-gpt/report.md')
  assert.deepEqual(retention.reasons.map(reason => `${reason.tool.id}/${reason.model.label}`),
    ['alpha/codex-gpt', 'alpha/pi-qwen', 'beta/codex-gpt', 'beta/pi-qwen'])
  assert.deepEqual(chapterView(DATA, 'general').sections[0].standards[0].cells.map(symbols), [['Y', 'N'], ['—', '—']])
})

test('a section a tool excludes is shown with its verdicts, marked as excluded', () => {
  const [normalisation, ui] = chapterView(DATA, 'qp').sections
  assert.deepEqual(normalisation.excluded, [false, false, false])
  assert.deepEqual(ui.excluded, [false, true, false])
  assert.deepEqual(ui.standards[0].cells.map(symbols), [['Y', '—'], ['Y†', '—'], ['—', '—']])
  assert.deepEqual(ui.standards[0].reasons.map(reason => [reason.tool.id, reason.excluded]), [['alpha', false], ['beta', true]])
})

test('a chapter lists feature rows under their section, proposed rows and defects', () => {
  const view = chapterView(DATA, 'qp')
  const [normalisation, ui] = view.sections
  assert.deepEqual(ui.features, [])
  const [median] = normalisation.features
  assert.deepEqual([median.label, median.featureClass, median.caution, median.references], ['median centring', 'disputed', 'Assumes few changes.', ['10.1/x']])
  assert.deepEqual(median.cells.map(marks => marks.map(mark => mark.kind)), [['found', 'unclear'], ['not found', 'found'], ['missing', 'missing']])
  assert.deepEqual(view.proposed.map(row => row.label), ['robust z-score'])
  assert.equal(view.proposed[0].featureClass, 'standard')
  assert.deepEqual(view.proposed[0].cells[0].map(mark => mark.kind), ['found', 'missing'])
  assert.deepEqual(view.defects.map(defect => [defect.tool.id, defect.run, defect.standard, defect.summary]),
    [['alpha', 'Normalisation', null, 'Docs say mean.'], ['alpha', 'Normalisation', 'QP1.1', 'Drops NA silently.']])
  const [qp10, qp11] = normalisation.standards
  assert.deepEqual(qp10.defects, [])
  assert.deepEqual(qp11.defects.map(defect => defect.summary), ['Drops NA silently.'])
})

test('disagreements list the standards where a tool\'s models differ or an adversary disputed, most tools first', () => {
  const rows = disagreementRows(DATA)
  assert.deepEqual(rows.map(row => [row.code, row.count, row.tools]), [['QP1.1', 2, 'Beta, Alpha'], ['G1.0', 1, 'Alpha'], ['QP2.0', 1, 'Beta']])
  assert.deepEqual(rows[0], {
    code: 'QP1.1',
    label: 'Retention of raw values',
    source: 'https://github.com/wolski/qpda-partlist-review/blob/abcdef1234567/config/standards/qp.md#L12',
    chapter: 'QP',
    chapterId: 'qp',
    section: 'QP1 · Normalisation',
    count: 2,
    tools: 'Beta, Alpha'
  })
})

test('reviews list one row per review with its run and verdict counts', () => {
  const [first] = reviewRows(DATA)
  assert.deepEqual(first, {
    tool: 'Alpha',
    run: 'Normalisation',
    model: 'gpt',
    harness: 'codex 0.1',
    y: 1,
    n: 1,
    na: 0,
    checkedBy: 'Qwen: QP1.1',
    report: 'reviews/alpha/normalisation/codex-gpt/report.md'
  })
  assert.equal(reviewRows(DATA).length, 8)
  const groups = defectGroups(DATA)
  assert.deepEqual(groups.map(group => group.tool.id), ['alpha'])
  assert.equal(groups[0].items[0].run, 'Normalisation')
  assert.deepEqual(groups[0].items.map(item => item.standard), [null, 'QP1.1'])
})

test('a tool page names its chapters, its excluded sections and the sections its components are read for', () => {
  const beta = toolPage(DATA, 'beta')
  assert.deepEqual(beta.chapters, ['QPDA standards'])
  assert.deepEqual(beta.excluded, ['QP2 · UI'])
  assert.equal(beta.components[0].repository, 'https://github.com/example/beta')
  assert.equal(beta.components[0].sections, 'All runs')
  assert.equal(beta.stats[0].commits, '—')
  assert.equal(beta.yamlUrl, 'https://github.com/wolski/qpda-partlist-review/blob/abcdef1234567/tools/beta.yaml')
  const alpha = toolPage(DATA, 'alpha')
  assert.deepEqual([alpha.chapters, alpha.excluded], [['General standards', 'QPDA standards'], []])
  assert.equal(alpha.components[0].sections, 'QP1 · Normalisation')
  assert.deepEqual(toolList(DATA).map(tool => tool.id), ['alpha', 'beta', 'gamma'])
})

test('the catalog lists features by section, filtered by section and by every word of the search', () => {
  assert.deepEqual(queryWords('  MedianNormalization  scaling '), ['median', 'normalization', 'scaling'])
  assert.deepEqual(catalogFeatures(DATA, 'median scaling', '').map(group => group.section.id), ['QP1'])
  assert.deepEqual(catalogFeatures(DATA, 'normalisation', 'QP1').map(group => group.section.id), ['QP1'])
  assert.deepEqual(catalogFeatures(DATA, 'median', 'QP2'), [])
  assert.deepEqual(catalogFeatures(DATA, 'disputed', '').map(group => group.features.length), [1])
  assert.deepEqual(catalogFeatures(DATA, 'standard', ''), [])
  assert.equal(catalogFeatures(DATA, '', '')[0].features[0].references[0].term.label, 'MedianNormalization')
  assert.deepEqual(featureSections(DATA).map(group => [group.chapter.id, ids(group.sections)]), [['qp', ['QP1']]])
  assert.deepEqual(catalogTerms(DATA, 'quantiles').map(entry => entry.term.id), ['T2'])
})

test('a config table gives one object per row, keyed by its columns', () => {
  const standards = configTable(DATA, 'standards')
  assert.equal(tableLabel(standards), 'standards.tsv')
  assert.deepEqual(tableRows(standards)[1], { code: 'QP2.0', section: 'QP2', label: 'Export of settings', location: 'config/standards/qp.md#L24' })
  assert.equal(configTable(DATA, 'nowhere'), undefined)
})
