import assert from 'node:assert/strict'
import { test } from 'node:test'
import { guideAnchor, guidePage, reportPage, repositoryUrl, standardSource } from '../../viewer/src/qpdac/links.ts'
import { parseRoute, routeHash } from '../../viewer/src/qpdac/routes.ts'

const DEFAULTS = { chapter: 'general', tool: 'alpha', table: 'chapters' }

test('routes survive a round trip through the address', () => {
  const routes = [
    { view: 'overview', model: null },
    { view: 'overview', model: 'codex-gpt-6-2-sol' },
    { view: 'comparison', chapter: 'qp', tool: null },
    { view: 'comparison', chapter: 'unsupervised', tool: 'prolfqua' },
    { view: 'reviews' },
    { view: 'disagreements' },
    { view: 'tools', tool: 'dapar' },
    { view: 'catalog', mode: 'features', term: null },
    { view: 'catalog', mode: 'terms', term: null },
    { view: 'catalog', mode: 'terms', term: { snapshot: 'psi-quant-overlap', id: 'R8Y2' } },
    { view: 'tables', table: 'run_sections' }
  ]
  for (const route of routes) assert.deepEqual(parseRoute(routeHash(route), DEFAULTS), route)
})

test('empty and partial addresses fall back to the defaults', () => {
  assert.deepEqual(parseRoute('', DEFAULTS), { view: 'overview', model: null })
  assert.deepEqual(parseRoute('#/nowhere', DEFAULTS), { view: 'overview', model: null })
  assert.deepEqual(parseRoute('#/comparison', DEFAULTS), { view: 'comparison', chapter: 'general', tool: null })
  assert.equal(routeHash({ view: 'comparison', chapter: 'qp', tool: 'alpha' }), '#/comparison/qp?tool=alpha')
  assert.deepEqual(parseRoute('#/tools/', DEFAULTS), { view: 'tools', tool: 'alpha' })
  assert.deepEqual(parseRoute('#/tables', DEFAULTS), { view: 'tables', table: 'chapters' })
})

test('links lead to report pages, guides and standards', () => {
  assert.equal(reportPage('reviews/a/io/codex/report.md'), 'docs/reviews/a/io/codex/report/')
  assert.equal(reportPage('reviews/a/io/codex/adversary/pi/adversary.md'), 'docs/reviews/a/io/codex/adversary/pi/adversary/')
  assert.equal(guidePage('qpda-standards', 'flt-unb-labels'), 'docs/qpda-standards/#flt-unb-labels')
  assert.equal(guidePage('running'), 'docs/running/')
  assert.equal(guideAnchor('ropensci-general.md#G5_8a'), 'docs/ropensci-general/#G5_8a')
  assert.equal(repositoryUrl('https://github.com/x/y.git/'), 'https://github.com/x/y')
})

test('a standard or section links to its line in our version of its chapter', () => {
  const g10 = { code: 'G1.0', section: 'G1', label: 'Primary reference', location: 'config/standards/general.md#L60' }
  const qp3 = { id: 'QP3', chapter: 'qp', title: 'Normalisation', location: 'config/standards/qp.md#L32', standards: [], features: [] }
  assert.equal(standardSource('https://github.com/x/y', 'abc123', g10), 'https://github.com/x/y/blob/abc123/config/standards/general.md#L60')
  assert.equal(standardSource('https://github.com/x/y', null, qp3), 'https://github.com/x/y/blob/main/config/standards/qp.md#L32')
})
