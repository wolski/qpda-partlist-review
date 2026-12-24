import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { test } from 'node:test'
import { loadExport } from '../../viewer/src/qpdac/data.ts'
import { currentBooks } from '../../viewer/src/qpdac/projections/books.ts'
import { heatmap } from '../../viewer/src/qpdac/projections/overview.ts'
import { DATA } from './fixture.mjs'

const tables = () => JSON.parse(readFileSync('viewer/src/qpdac/books.json', 'utf8')).tables
const chapter = id => ({
  ...DATA.chapters[0], id, source: 'QPDA', text: readFileSync('config/standards/' + id + '.md', 'utf8')
})

test('every current chapter has one credit, with the packaging adaptation separate from the local original', () => {
  assert.equal(currentBooks.size, 6)
  for (const id of ['general', 'eda', 'regression', 'unsupervised']) {
    const book = currentBooks.get(id)
    assert.equal(book.relationship, 'adapted')
    assert.match(book.title, /^rOpenSci /)
    assert.ok(book.chapterUrl.endsWith('/' + book.revision + '/standards/' + id + '.Rmd'))
  }
  assert.equal(currentBooks.get('qp').relationship, 'original')
  assert.equal(currentBooks.get('sp').relationship, 'adapted')
  assert.match(currentBooks.get('sp').title, /^pyOpenSci /)
  assert.match(currentBooks.get('sp').note, /QPDA/)
})

test('exports without books require both chapter ID and exact text before showing a viewer citation', async t => {
  const sp = chapter('sp')
  const chapters = [sp, { ...chapter('qp'), text: sp.text }, { ...sp, id: 'new' }]
  t.mock.method(globalThis, 'fetch', async format => Response.json({ ...DATA, chapters, tables: [], format }))
  for (const format of [10, 11, 12]) {
    const data = await loadExport(format)
    const [matching, changed, unknown] = data.chapters
    assert.equal(matching.book.attribution, 'Based on pyOpenSci guidance')
    assert.equal(matching.book.suppliedByViewer, true)
    assert.equal(changed.book, undefined)
    assert.equal(unknown.book, undefined)
    assert.equal(changed.source, 'QPDA')
    assert.equal(heatmap(data, null).columns[0].book, matching.book)
  }
})

test('a release keeps its own citation across set switches and cannot change the editor catalogue', async t => {
  const mock = tables()
  const books = mock.find(table => table.id === 'books')
  const sp = books.rows.find(row => row[0] === 'pyopensci')
  sp[books.columns.indexOf('citation')] = 'Citation from the archive'
  const release = { ...DATA, format: 12, chapters: [chapter('sp')], tables: mock }
  t.mock.method(globalThis, 'fetch', async () => Response.json(release))
  const [first] = (await loadExport('first')).chapters
  assert.equal(first.book.citation, 'Citation from the archive')
  assert.equal(first.book.suppliedByViewer, false)
  assert.notEqual(currentBooks.get('sp').citation, first.book.citation)
  release.tables = []
  const [next] = (await loadExport('next')).chapters
  assert.equal(next.book.citation, currentBooks.get('sp').citation)
  assert.equal(next.book.suppliedByViewer, true)
  assert.equal(first.book.citation, 'Citation from the archive')
})

test('unsafe links or incomplete tables keep the archived label without inventing a citation', async t => {
  const mock = tables()
  const release = { ...DATA, format: 12, chapters: [chapter('sp')], tables: mock }
  t.mock.method(globalThis, 'fetch', async () => Response.json(release))
  const links = mock.find(table => table.id === 'chapter_books')
  const sp = links.rows.find(row => row[0] === 'sp')
  sp[links.columns.indexOf('chapter_url')] = 'javascript:alert(1)'
  assert.equal((await loadExport('unsafe')).chapters[0].book, undefined)
  release.tables = [links]
  const [archived] = (await loadExport('incomplete')).chapters
  assert.equal(archived.book, undefined)
  assert.equal(archived.source, 'QPDA')
})
