import assert from 'node:assert/strict'
import { test } from 'node:test'
import { criterionSource, guideAnchor, guidePage, reportPage, repositoryUrl, slug } from '../../viewer/src/qpdac/links.ts'
import { parseRoute, routeHash } from '../../viewer/src/qpdac/routes.ts'

const DEFAULTS = { part: 'io', tool: 'alpha' }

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
    { view: 'catalog', mode: 'terms', term: { snapshot: 'psi-quant-overlap', id: 'R8Y2' } }
  ]
  for (const route of routes) assert.deepEqual(parseRoute(routeHash(route), DEFAULTS), route)
})

test('empty and partial addresses fall back to the defaults', () => {
  assert.deepEqual(parseRoute('', DEFAULTS), { view: 'overview', model: null })
  assert.deepEqual(parseRoute('#/nowhere', DEFAULTS), { view: 'overview', model: null })
  assert.deepEqual(parseRoute('#/comparison', DEFAULTS), { view: 'comparison', part: 'io', tool: null })
  assert.deepEqual(parseRoute('#/tools/', DEFAULTS), { view: 'tools', tool: 'alpha' })
})

test('links lead to report pages, guides and standards', () => {
  assert.equal(reportPage('reviews/a/io/codex/report.md'), 'docs/reviews/a/io/codex/report/')
  assert.equal(reportPage('reviews/a/io/codex/adversary/pi/adversary.md'), 'docs/reviews/a/io/codex/adversary/pi/adversary/')
  assert.equal(guidePage('criteria', slug('Missing values')), 'docs/criteria/#missing-values')
  assert.equal(guidePage('running'), 'docs/running/')
  assert.equal(slug('Technical-effect correction'), 'technical-effect-correction')
  assert.equal(guideAnchor('ropensci-general.md#G5_8a'), 'docs/ropensci-general/#G5_8a')
  assert.equal(repositoryUrl('https://github.com/x/y.git/'), 'https://github.com/x/y')
})

test('a criterion links to its line in the part YAML', () => {
  const part = { id: 'missing_values', yaml: 'id: missing_values\ncriteria:\n  - id: MIS-STD-CHECKS\n    title: t\n  - id: MIS-STD-OPTIONS\n' }
  assert.equal(
    criterionSource('https://github.com/x/y', 'abc123', part, 'MIS-STD-OPTIONS'),
    'https://github.com/x/y/blob/abc123/config/parts/missing_values.yaml#L5'
  )
})
