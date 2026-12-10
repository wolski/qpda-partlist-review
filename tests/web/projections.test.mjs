import assert from 'node:assert/strict'
import { test } from 'node:test'
import { catalogFeatures, catalogTerms, queryWords } from '../../viewer/src/qpdac/projections/catalog.ts'
import { partView } from '../../viewer/src/qpdac/projections/comparison.ts'
import { heatmap, levelRange, tiles } from '../../viewer/src/qpdac/projections/overview.ts'
import { defectGroups, reviewRows } from '../../viewer/src/qpdac/projections/reviews.ts'
import { toolList, toolPage } from '../../viewer/src/qpdac/projections/tools.ts'
import { DATA } from './fixture.mjs'

test('tiles count tools, parts, criteria, reviews and adversary checks', () => {
  assert.deepEqual(tiles(DATA).map(tile => tile.value), [3, 2, 3, 4, 0])
})

test('the heatmap orders tools by share of ✓ and marks excluded and missing parts', () => {
  const map = heatmap(DATA, null)
  assert.deepEqual(map.rows.map(row => row.tool.id), ['alpha', 'beta', 'gamma'])
  const [alpha, beta, gamma] = map.rows
  assert.deepEqual(alpha.overall, { kind: 'score', percent: 80, level: 4, ticks: 4, votes: 5 })
  assert.equal(alpha.models, 2)
  assert.deepEqual(beta.parts.map(cell => cell.kind), ['score', 'out'])
  assert.deepEqual(gamma.parts.map(cell => cell.kind), ['missing', 'missing'])
  assert.deepEqual(alpha.citations, [{ doi: '10.1/alpha', count: 12 }])
  assert.equal(map.criteria, 3)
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
  const [documentation, tests] = view.criteria
  assert.deepEqual(documentation.cells[0].map(mark => mark.kind === 'verdict' ? mark.symbol : '—'), ['✓', '✓'])
  assert.deepEqual(tests.cells[1].map(mark => mark.kind === 'verdict' ? mark.symbol : '—'), ['n/c', '—'])
  assert.equal(tests.cells[0][0].disputed, true)
  assert.deepEqual(documentation.reasons.map(reason => `${reason.tool.id}/${reason.model.label}`), ['alpha/codex-gpt', 'alpha/pi-qwen', 'beta/codex-gpt'])
  const median = view.features[0]
  assert.deepEqual(median.cells[0].map(mark => mark.kind), ['found', 'unclear'])
  assert.deepEqual(median.cells[1].map(mark => mark.kind), ['not found', 'missing'])
  assert.deepEqual(view.proposed.map(row => row.label), ['robust z-score'])
  assert.deepEqual(view.defects.map(defect => defect.summary), ['Docs say mean.'])
  const ui = partView(DATA, 'ui')
  assert.deepEqual(ui.excluded.map(tool => tool.id), ['beta'])
  assert.deepEqual(ui.tools.map(tool => tool.id), ['alpha', 'gamma'])
})

test('reviews list one row per run with verdict counts', () => {
  const [first] = reviewRows(DATA)
  assert.deepEqual(first, {
    tool: 'Alpha',
    part: 'Normalisation',
    model: 'gpt',
    harness: 'codex 0.1',
    met: 1,
    unmet: 1,
    notClaimed: 0,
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
  assert.equal(catalogFeatures(DATA, '', '')[0].features[0].references[0].term.label, 'MedianNormalization')
  assert.deepEqual(catalogTerms(DATA, 'quantiles').map(entry => entry.term.id), ['T2'])
})
