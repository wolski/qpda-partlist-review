import assert from 'node:assert/strict'
import { test } from 'node:test'
import { QpdacApp } from '../../viewer/src/qpdac/shell/qpdac-app.ts'
import { nothing } from '../../viewer/src/shared/lit.ts'
import { DATA } from './fixture.mjs'

const comparison = { id: 'qpda', title: 'Proteomics' }

test('a bookmarked chapter selects Books at site level without showing any set controls', () => {
  const app = new QpdacApp()
  app.dataset = {}
  app.route = { view: 'chapters', chapter: 'qp', line: 12 }
  app.data = { ...DATA, full: { ...DATA, sets: [] }, sets: [comparison], comparison }
  const [, , , site, views, settings] = app.render().values
  const [home, sets, books, downloads, editor] = site.values
  assert.deepEqual([home, books, downloads, editor].map(tab => tab.values.at(-1)),
    ['Home', 'Books', 'Downloads', 'Tool editor'])
  assert.deepEqual(books.values.slice(0, 2), ['#/chapters/qp?line=12', 'true'])
  assert.deepEqual(sets[0].values.slice(0, 2), ['#/overview?set=qpda', 'false'])
  assert.equal(views, nothing)
  assert.equal(settings, nothing)
  app.route = { view: 'disagreements' }
  const subnav = app.render().values[5]
  assert.match(subnav.strings[0], /class="tabs subtabs" data-level="3"/)
  assert.equal(subnav.values[0], 'Configuration')
  assert.equal(subnav.values[1][0].values.at(-1), 'Tool configurations')
})

test('the Repositories bookmark activates Overview and its own subtab', () => {
  const app = new QpdacApp()
  app.dataset = {}
  app.route = { view: 'repositories' }
  app.data = { ...DATA, sets: [comparison], comparison }
  const [, , , , views, overview] = app.render().values
  assert.deepEqual(views.values[0][0].values, ['#/overview', 'true', 'result', 'Overview'])
  assert.equal(overview.values[0], 'Overview')
  assert.deepEqual(overview.values[1].map(tab => tab.values.slice(0, 2)),
    [['#/overview', 'false'], ['#/repositories', 'true']])
})

test('Home keeps the viewer revision in the header without a second introduction or an export date', () => {
  const app = new QpdacApp()
  app.dataset = { viewer: '1234567890' }
  app.directory = { sets: [comparison], comparison }
  const view = app.render()
  const header = view.strings.join('').split('</header>')[0]
  assert.match(header, /<h1>MethodMark<\/h1>\s*<div class="meta">/)
  assert.doesNotMatch(header, /motto|masthead-picture/)
  const [revision, status] = view.values
  assert.deepEqual(revision.values, ['1234567890', '1234567'])
  assert.equal(status, nothing)
})

test('the header shows export details on a comparison and gives errors priority', () => {
  const app = new QpdacApp()
  app.dataset = {}
  app.route = { view: 'reviews' }
  app.data = { ...DATA, sets: [comparison], comparison }
  const [revision, status] = app.render().values
  assert.equal(revision, nothing)
  assert.deepEqual(status.values, ['', `Exported 2026-12-10 · commit abcdef1 · ${DATA.reviews.length} reviews`])
  app.error = 'Cannot read the published comparisons'
  assert.deepEqual(app.render().values[1].values, ['error', app.error])
})
