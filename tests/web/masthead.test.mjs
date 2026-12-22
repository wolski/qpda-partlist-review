import assert from 'node:assert/strict'
import { test } from 'node:test'
import { QpdacApp } from '../../viewer/src/qpdac/shell/qpdac-app.ts'
import { nothing } from '../../viewer/src/shared/lit.ts'
import { DATA } from './fixture.mjs'

const comparison = { id: 'qpda', title: 'Proteomics' }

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
