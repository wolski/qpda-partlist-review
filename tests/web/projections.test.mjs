import assert from 'node:assert/strict'
import { test } from 'node:test'
import { catalogFeatures, catalogTerms, queryWords } from '../../viewer/src/qpdac/projections/catalog.ts'
import { DEFAULT_SORT, partView, sortRows } from '../../viewer/src/qpdac/projections/comparison.ts'
import { heatmap, levelRange, tiles } from '../../viewer/src/qpdac/projections/overview.ts'
import { defectGroups, reviewRows } from '../../viewer/src/qpdac/projections/reviews.ts'
import { configTable, tableLabel, tableRows } from '../../viewer/src/qpdac/projections/tables.ts'
import { toolList, toolPage } from '../../viewer/src/qpdac/projections/tools.ts'
import { DATA } from './fixture.mjs'

test('tiles count tools, parts, standards, reviews and adversary checks', () => {
  assert.deepEqual(tiles(DATA).map(tile => tile.value), [3, 2, 3, 4, 0])
})

test('the heatmap orders tools by share of Y and marks excluded and missing parts', () => {
  const map = heatmap(DATA, null)
  assert.deepEqual(map.rows.map(row => row.tool.id), ['alpha', 'beta', 'gamma'])
  const [alpha, beta, gamma] = map.rows
  assert.deepEqual(alpha.overall, { kind: 'score', percent: 80, level: 4, ticks: 4, votes: 5 })
  assert.equal(alpha.models, 2)
  assert.deepEqual(beta.parts.map(cell => cell.kind), ['score', 'out'])
  assert.deepEqual(gamma.parts.map(cell => cell.kind), ['missing', 'missing'])
  assert.deepEqual(alpha.citations, [{ doi: '10.1/alpha', count: 12 }])
  assert.equal(map.standards, 3)
})

test('one model shows only its own scores', () => {
  const map = heatmap(DATA, 'pi-qwen')
  assert.deepEqual(map.rows[0].overall, { kind: 'score', percent: 100, level: 4, ticks: 2, votes: 2 })
  assert.equal(map.rows.find(row => row.tool.id === 'beta').overall.kind, 'missing')
})

test('level ranges cover 0 to 100 percent', () => {
  assert.deepEqual([0, 1, 4].map(levelRange), ['0–19%', '20–39%', '80–100%'])
})

test('a part lists one answer per model in model order, and leaves excluded tools out', () => {
  const view = partView(DATA, 'normalisation')
  assert.deepEqual(view.tools.map(tool => tool.id), ['alpha', 'beta', 'gamma'])
  assert.deepEqual(view.models.map(model => model.label), ['codex-gpt', 'pi-qwen'])
  assert.deepEqual(view.standards.map(item => item.standard.code), ['NRM-DOC', 'NRM-TEST'])
  assert.deepEqual(view.standards.map(item => item.family?.code ?? null), [null, 'PRV'])
  const [alpha, beta, gamma] = view.rows
  const symbols = marks => marks.map(mark => mark.kind === 'verdict' ? mark.symbol : '—')
  assert.deepEqual(alpha.cells.map(symbols), [['Y', 'Y'], ['N', 'Y']])
  assert.deepEqual(symbols(beta.cells[1]), ['NA', '—'])
  assert.equal(alpha.cells[1][0].disputed, true)
  assert.deepEqual(alpha.overall, { kind: 'score', percent: 75, level: 3, ticks: 3, votes: 4 })
  assert.equal(gamma.overall.kind, 'missing')
  const [documentation] = view.reasons
  assert.deepEqual(documentation.reasons.map(reason => `${reason.tool.id}/${reason.model.label}`), ['alpha/codex-gpt', 'alpha/pi-qwen', 'beta/codex-gpt'])
  const median = view.features[0]
  assert.deepEqual([median.featureClass, median.caution, median.references], ['disputed', 'Assumes few changes.', ['10.1/x']])
  assert.equal(view.proposed[0].featureClass, 'standard')
  assert.deepEqual(median.cells[0].map(mark => mark.kind), ['found', 'unclear'])
  assert.deepEqual(median.cells[1].map(mark => mark.kind), ['not found', 'missing'])
  assert.deepEqual(view.proposed.map(row => row.label), ['robust z-score'])
  assert.deepEqual(view.defects.map(defect => defect.summary), ['Docs say mean.'])
  const ui = partView(DATA, 'ui')
  assert.deepEqual(ui.excluded.map(tool => tool.id), ['beta'])
  assert.deepEqual(ui.tools.map(tool => tool.id), ['alpha', 'gamma'])
})

test('the standards table orders tools by name, overall share or one standard; tools without a share come last', () => {
  const view = partView(DATA, 'normalisation')
  const order = sort => sortRows(view.rows, view.standards, sort).map(row => row.tool.id)
  assert.deepEqual(order(DEFAULT_SORT), ['alpha', 'beta', 'gamma'])
  assert.deepEqual(order({ key: 'tool', descending: true }), ['gamma', 'beta', 'alpha'])
  assert.deepEqual(order({ key: 'overall', descending: true }), ['alpha', 'beta', 'gamma'])
  assert.deepEqual(order({ key: 'overall', descending: false }), ['beta', 'alpha', 'gamma'])
  assert.deepEqual(order({ key: 'NRM-TEST', descending: false }), ['beta', 'alpha', 'gamma'])
  assert.throws(() => order({ key: 'UI-EXPORT', descending: true }), /No standard UI-EXPORT/)
})

test('reviews list one row per run with verdict counts', () => {
  const [first] = reviewRows(DATA)
  assert.deepEqual(first, {
    tool: 'Alpha',
    part: 'Normalisation',
    model: 'gpt',
    harness: 'codex 0.1',
    y: 1,
    n: 1,
    na: 0,
    checkedBy: 'none yet',
    report: 'reviews/alpha/normalisation/codex-gpt/report.md'
  })
  assert.deepEqual(defectGroups(DATA).map(group => group.tool.id), ['alpha'])
})

test('a tool page names its excluded parts and links its YAML at the exported commit', () => {
  const page = toolPage(DATA, 'beta')
  assert.deepEqual(page.excluded, ['UI'])
  assert.equal(page.components[0].repository, 'https://github.com/example/beta')
  assert.equal(page.components[0].parts, 'All parts')
  assert.equal(page.stats[0].commits, '—')
  assert.equal(page.yamlUrl, 'https://github.com/wolski/qpda-partlist-review/blob/abcdef1234567/tools/beta.yaml')
  assert.deepEqual(toolList(DATA).map(tool => tool.id), ['alpha', 'beta', 'gamma'])
})

test('the catalog filters features and terms by every word of the search', () => {
  assert.deepEqual(queryWords('  MedianNormalization  scaling '), ['median', 'normalization', 'scaling'])
  assert.deepEqual(catalogFeatures(DATA, 'median scaling', '').map(section => section.part.id), ['normalisation'])
  assert.deepEqual(catalogFeatures(DATA, 'median', 'ui'), [])
  assert.deepEqual(catalogFeatures(DATA, 'disputed', '').map(section => section.features.length), [1])
  assert.deepEqual(catalogFeatures(DATA, 'standard', ''), [])
  assert.equal(catalogFeatures(DATA, '', '')[0].features[0].references[0].term.label, 'MedianNormalization')
  assert.deepEqual(catalogTerms(DATA, 'quantiles').map(entry => entry.term.id), ['T2'])
})

test('a part-list table gives one object per row, keyed by its columns', () => {
  const standards = configTable(DATA, 'standards')
  assert.equal(tableLabel(standards), 'standards.tsv')
  assert.deepEqual(tableRows(standards)[2], { code: 'UI-EXPORT', source: 'QPDA', label: 'Export of settings', location: '', family: 'REP' })
  assert.equal(configTable(DATA, 'nowhere'), undefined)
})
