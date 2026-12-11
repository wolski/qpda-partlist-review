import assert from 'node:assert/strict'
import { test } from 'node:test'
import { guideAnchor, guidePage, reportPage, repositoryUrl, standardSource } from '../../viewer/src/qpdac/links.ts'
import { parseRoute, routeHash } from '../../viewer/src/qpdac/routes.ts'

const DEFAULTS = { part: 'io', tool: 'alpha', table: 'parts' }

test('routes survive a round trip through the address', () => {
  const routes = [
    { view: 'overview', model: null },
    { view: 'overview', model: 'codex-gpt-6-2-sol' },
    { view: 'comparison', part: 'missing_values', tool: null },
    { view: 'comparison', part: 'io', tool: 'prolfqua' },
    { view: 'reviews' },
    { view: 'tools', tool: 'dapar' },
    { view: 'catalog', mode: 'features', term: null },
    { view: 'catalog', mode: 'terms', term: null },
    { view: 'catalog', mode: 'terms', term: { snapshot: 'psi-quant-overlap', id: 'R8Y2' } },
    { view: 'tables', table: 'part_standards' }
  ]
  for (const route of routes) assert.deepEqual(parseRoute(routeHash(route), DEFAULTS), route)
})

test('empty and partial addresses fall back to the defaults', () => {
  assert.deepEqual(parseRoute('', DEFAULTS), { view: 'overview', model: null })
  assert.deepEqual(parseRoute('#/nowhere', DEFAULTS), { view: 'overview', model: null })
  assert.deepEqual(parseRoute('#/comparison', DEFAULTS), { view: 'comparison', part: 'io', tool: null })
  assert.deepEqual(parseRoute('#/tools/', DEFAULTS), { view: 'tools', tool: 'alpha' })
  assert.deepEqual(parseRoute('#/tables', DEFAULTS), { view: 'tables', table: 'parts' })
})

test('links lead to report pages, guides and standards', () => {
  assert.equal(reportPage('reviews/a/io/codex/report.md'), 'docs/reviews/a/io/codex/report/')
  assert.equal(reportPage('reviews/a/io/codex/adversary/pi/adversary.md'), 'docs/reviews/a/io/codex/adversary/pi/adversary/')
  assert.equal(guidePage('qpda-standards', 'flt-unb-labels'), 'docs/qpda-standards/#flt-unb-labels')
  assert.equal(guidePage('running'), 'docs/running/')
  assert.equal(guideAnchor('ropensci-general.md#G5_8a'), 'docs/ropensci-general/#G5_8a')
  assert.equal(repositoryUrl('https://github.com/x/y.git/'), 'https://github.com/x/y')
})

test('a standard links to its text: an rOpenSci line in our copy, a QPDA row of the standards table', () => {
  const tables = [{ id: 'standards', path: 'config/standards.tsv', columns: ['code', 'source'], rows: [['G1.0', 'rOpenSci'], ['IO-PRV-SOURCE', 'QPDA']] }]
  const g10 = { code: 'G1.0', source: 'rOpenSci', label: 'Primary reference', location: 'standards/general.md#L60', family: null, statement: null, why: null, typical_fail: null, references: [] }
  const own = { ...g10, code: 'IO-PRV-SOURCE', source: 'QPDA', location: null, family: 'PRV' }
  assert.equal(standardSource('https://github.com/x/y', 'abc123', tables, g10), 'https://github.com/x/y/blob/abc123/standards/general.md#L60')
  assert.equal(standardSource('https://github.com/x/y', 'abc123', tables, own), 'https://github.com/x/y/blob/abc123/config/standards.tsv#L3')
})
