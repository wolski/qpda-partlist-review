import assert from 'node:assert/strict'
import { createHash } from 'node:crypto'
import { test } from 'node:test'
import { loadCatalog, selectedSet, viewerSource } from '../../viewer/src/qpdac/directory.ts'
import { downloadGroups, reportPage, selectLinks } from '../../viewer/src/qpdac/links.ts'
import { loadExport } from '../../viewer/src/qpdac/data.ts'
import { comparisonTabs } from '../../viewer/src/qpdac/projections/navigation.ts'
import { homeView } from '../../viewer/src/qpdac/shell/home.ts'
import { downloadsView } from '../../viewer/src/qpdac/shell/downloads.ts'

const generation = '@' + 'a'.repeat(32)
const qpda = { id: 'qpda', title: 'Proteomics', folder: `results/${generation}-qpda/`, format: 10 }
const next = { id: 'future', title: 'New comparison', folder: 'sets/future/', format: 10 }
const publication = { generation, format: 1, default: 'qpda', sets: [qpda, next] }

test('hosted and portable viewers start on the same Home, even without a revision label', async t => {
  const requests = []
  t.mock.method(globalThis, 'fetch', async path => {
    requests.push(path)
    return Response.json(publication)
  })
  const site = await viewerSource({ viewer: 'abc123' }, '')
  const local = await viewerSource({ viewer: '', local: '' }, '')
  assert.deepEqual(local, site)
  assert.deepEqual(local, { directory: publication, defaultHash: '' })
  assert.deepEqual(await viewerSource({ viewer: 'abc123' }, '?data=one.json'),
    { directory: null, defaultHash: '#/overview' })
  assert.deepEqual(await viewerSource({}, ''), { directory: null, defaultHash: '' })
  assert.deepEqual(requests, ['sets/current/catalog.json', 'sets/current/catalog.json'])
})

test('Home and navigation use the published roster independently of the default export', async t => {
  const seen = []
  t.mock.method(globalThis, 'fetch', async path => {
    seen.push(path)
    return Response.json(publication)
  })
  const catalog = await loadCatalog()
  const selected = selectedSet(catalog, '#/overview?set=future')
  assert.equal(selected.id, 'future')
  assert.equal(selectedSet(catalog, '#/reviews?set=../bad').id, 'qpda')
  const directory = { sets: catalog.sets, comparison: selected }
  const cards = comparisonTabs(directory, { view: 'home' })
  assert.deepEqual(cards.map(c => c.label), ['Quantitative proteomics', 'New comparison'])
  assert.deepEqual(seen, ['sets/current/catalog.json'])
  selectLinks(catalog.sets, qpda)
  assert.equal(reportPage('reviews/report.md'), qpda.folder + 'docs/reviews/report/')
  assert.deepEqual(downloadGroups(directory).map(s => s.folder),
    [next.folder + 'rounds/', qpda.folder + 'rounds/'])
  selectLinks([])
})

test('Downloads uses release indexes online and mounted JSON offline without loading a comparison', t => {
  const requests = []
  t.mock.method(globalThis, 'fetch', async path => {
    requests.push(path)
    return Response.json([])
  })
  const data = { sets: publication.sets, comparison: next }
  selectLinks(publication.sets, next)
  t.after(() => selectLinks([]))
  const local = downloadsView(data, true)
  assert.deepEqual(local.values[0].map(tab => [tab.values[0], tab.values[3]]), [
    ['#/overview?set=qpda', qpda.folder + 'data/qpdac.json'],
    ['#/overview?set=future', next.folder + 'data/qpdac.json']
  ])
  assert.match(local.strings[0], /href="\/releases\/"/)
  assert.deepEqual(requests, [])
  downloadsView(data, false)
  assert.deepEqual(requests, [next.folder + 'rounds/versions.json', qpda.folder + 'rounds/versions.json'])
  selectLinks([])
  assert.equal(downloadsView(data, true).values[0][0].values[3], 'data/qpdac.json')
})

test('Home explains the review once before the cards, regardless of which sets are loaded', () => {
  const imports = { id: 'data_import', title: 'Scientific data import' }
  const stats = { id: 'ropensci_stats', title: 'rOpenSci statistical software' }
  for (const sets of [[imports], [qpda, imports, stats]]) {
    const home = homeView({ sets, comparison: imports })
    const markup = home.strings.join('')
    assert.equal(markup.match(/<ol\b/g)?.length, 1)
    assert.match(markup, /<ol\b.*published standards.*AI models.*compare tools.*cited code.*<\/ol>.*<ul\b/is)
    const cards = home.values.find(Array.isArray)
    assert.equal(cards.length, sets.length)
    for (const [index, set] of sets.entries()) {
      assert.ok(cards[index].values.includes(`#/overview?set=${set.id}`))
      assert.ok(cards[index].values.includes(set === qpda ? 'Quantitative proteomics' : set.title))
    }
  }
})

test('untrusted paths, unsupported catalogs and duplicate IDs never direct requests', async t => {
  for (const candidate of [
    { ...publication, sets: [qpda, qpda] },
    { ...publication, format: 999 },
    { ...publication, sets: [{ ...qpda, folder: 'https://bad.example/' }] }
  ]) {
    const mock = t.mock.method(globalThis, 'fetch', async () => Response.json(candidate))
    await assert.rejects(loadCatalog(), /Invalid comparison catalog/)
    mock.mock.restore()
  }
})

test('a damaged comparison does not prevent loading another published export', async t => {
  const raw = JSON.stringify({ format: 10, sets: [next], chapters: [], tables: [] })
  const sha256 = createHash('sha256').update(raw).digest('hex')
  t.mock.method(globalThis, 'fetch', async url => url === 'missing'
    ? new Response(null, { status: 404 }) : new Response(raw))
  await assert.rejects(loadExport('missing', qpda), /404/)
  await assert.rejects(loadExport('broken', { ...qpda, sha256: 'bad' }), /checksum/)
  await assert.rejects(loadExport('other', { ...qpda, sha256 }), /Missing comparison/)
  await assert.rejects(loadExport('old', { ...next, format: 999, sha256 }), /incompatible/)
  assert.equal((await loadExport('ok', { ...next, sha256 })).sets[0].id, next.id)
})
