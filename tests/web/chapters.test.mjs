import assert from 'node:assert/strict'
import { test } from 'node:test'
import { currentBooks } from '../../viewer/src/qpdac/projections/books.ts'
import { chapterHtml, entryText, sourceText } from '../../viewer/src/qpdac/render/chapter-markdown.ts'
import { chaptersView } from '../../viewer/src/qpdac/shell/chapters.ts'
import { comparisonView } from '../../viewer/src/qpdac/shell/comparison.ts'
import { nothing } from '../../viewer/src/shared/lit.ts'
import { DATA } from './fixture.mjs'

test('Comparison and Chapters spell out chapter names and keep the original destinations', () => {
  const eda = { ...DATA.chapters[0], id: 'eda', short_title: 'EDA', location: 'config/standards/eda.md#L1', sections: [] }
  const data = { ...DATA, chapters: [...DATA.chapters, eda] }
  const comparison = comparisonView(data, 'eda', null, null, new Set(), () => {})
  const chapters = chaptersView({ ...data, full: { ...data, sets: [] } }, 'eda')
  const groups = comparison.values[0]
  assert.equal(groups[0].values[1], 'Book unrecorded')
  for (const [tabs, route] of [[groups[0].values[2], 'comparison'], [chapters.values[1], 'chapters']]) {
    assert.deepEqual(tabs.map(tab => [tab.values[0], tab.values[1], tab.values.at(-1)]), [
      [`#/${route}/general`, 'false', 'General'],
      [`#/${route}/qp`, 'false', 'Quantitative Proteomics'],
      [`#/${route}/eda`, 'true', 'Exploratory Data Analysis']
    ])
  }
})

test('Comparison shows all in-scope chapters under their book headings without a book selector', () => {
  const eda = { ...DATA.chapters[0], id: 'eda', short_title: 'EDA', sections: [] }
  const chapters = [...DATA.chapters, eda].map(item => ({ ...item, book: currentBooks.get(item.id) }))
  const data = { ...DATA, chapters, full: { ...DATA, chapters: [...chapters, { id: 'sp', book: currentBooks.get('sp') }] } }
  const page = comparisonView(data, 'eda', null, 'alpha', new Set(), () => {})
  const groups = page.values[0]
  assert.match(page.strings[0], /data-level="3" role="tablist" aria-label="Chapters"/)
  assert.match(page.strings[1], /data-level="4" role="tablist" aria-label="Sections"/)
  assert.deepEqual(groups.map(group => group.values[1]), [currentBooks.get('eda').title, currentBooks.get('qp').title])
  assert.deepEqual(groups.map(group => {
    const [headingId, , links] = group.values
    assert.match(group.strings[0], /<h3 id=/)
    return links.map(link => {
      const [href, selected, description] = link.values
      assert.equal(description, headingId)
      return [href, selected]
    })
  }), [
    [['#/comparison/general?tool=alpha', 'false'], ['#/comparison/eda?tool=alpha', 'true']],
    [['#/comparison/qp?tool=alpha', 'false']]
  ])
})

test('Books follows release order and shows only the selected book’s chapters on direct links', () => {
  const eda = { ...DATA.chapters[0], id: 'eda', short_title: 'EDA' }
  const chapters = [...DATA.chapters, eda].map(item => ({ ...item, book: currentBooks.get(item.id) }))
  const data = { ...DATA, chapters, full: { ...DATA, chapters, sets: [] } }
  const page = chaptersView(data, 'eda')
  assert.match(page.strings[0], /data-level="2" aria-label="Books"/)
  assert.match(page.strings[1], /data-level="3" role="tablist" aria-label="Chapters"/)
  const [books, tabs, usage] = page.values
  assert.equal(usage, nothing)
  assert.deepEqual(books.map(tab => tab.values), [
    ['#/chapters/eda', 'true', currentBooks.get('general').title],
    ['#/chapters/qp', 'false', currentBooks.get('qp').title]
  ])
  assert.deepEqual(tabs.map(tab => tab.values), [
    ['#/chapters/general', 'false', 'General'],
    ['#/chapters/eda', 'true', 'Exploratory Data Analysis']
  ])
  const [otherBooks, otherTabs] = chaptersView(data, 'qp').values
  assert.equal(otherBooks[0].values[0], '#/chapters/general')
  assert.equal(otherBooks[1].values[1], 'true')
  assert.deepEqual(otherTabs.map(tab => tab.values), [['#/chapters/qp', 'true', 'Quantitative Proteomics']])
})

test('pyOpenSci and Software Packaging are readable even when the set omits that chapter', () => {
  const sp = { ...DATA.chapters[1], id: 'sp', short_title: 'SP', text: '## Software Packaging and Usability',
    location: 'config/standards/sp.md#L1', sections: [] }
  const chapters = [...DATA.chapters, sp].map(item => ({ ...item, book: currentBooks.get(item.id) }))
  const sets = [
    { id: 'qpda', title: 'Proteomics', chapters: ['general', 'qp'] },
    { id: 'data_import', title: 'Scientific data import', chapters: ['sp'] },
    { id: 'stats', title: 'Statistical software', chapters: ['sp'] }
  ]
  const data = { ...DATA, full: { ...DATA, chapters, sets } }
  const [books, tabs, notice] = chaptersView(data, 'sp').values
  assert.deepEqual(books.map(tab => tab.values[2]), [
    currentBooks.get('general').title, currentBooks.get('qp').title, 'pyOpenSci Software Peer Review Guidebook'
  ])
  assert.deepEqual(books[2].values.slice(0, 2), ['#/chapters/sp', 'true'])
  assert.deepEqual(tabs.map(tab => tab.values), [['#/chapters/sp', 'true', 'Software Packaging']])
  assert.deepEqual(notice.values, ['Scientific data import and Statistical software'])
  assert.deepEqual(chaptersView(data, 'qp').values[2].values, ['Quantitative proteomics'])
  const comparison = comparisonView({ ...data, chapters }, 'sp', null, null, new Set(), () => {})
  assert.deepEqual(comparison.values[4].values, ['#/chapters/sp', 'Based on pyOpenSci guidance'])
})

test('chapters without verified books remain accessible alongside known books', () => {
  const [general, qp] = DATA.chapters
  const data = { ...DATA, chapters: [{ ...general, book: currentBooks.get('general') }, qp] }
  const [books, tabs, , source] = chaptersView({ ...data, full: { ...data, sets: [] } }, 'qp').values
  assert.deepEqual(books[1].values, ['#/chapters/qp', 'true', 'Book unrecorded'])
  assert.deepEqual(tabs.map(tab => tab.values[0]), ['#/chapters/qp'])
  assert.deepEqual(source.values, [qp.source])
})

const TEXT = [
  '## Chapter {#standards-chapter}',
  '',
  '### Documentation {#documentation}',
  '',
  '- [**G1.0**]{#G1_0} *Cite the primary reference.* ([original](../../standards/general.md#L60))',
  '  - Typical Y: A citation in the README.',
  ''
].join('\n')

test('a chapter document marks each block with its source line', () => {
  const page = chapterHtml(TEXT, 'https://github.com/x/y', 'abc123')
  assert.match(page, /<h2 id="L1">Chapter<\/h2>/)
  assert.match(page, /<h3 id="L3">Documentation<\/h3>/)
  assert.match(page, /<li id="L5"><strong>G1\.0<\/strong> <em>Cite the primary reference\.<\/em>/)
  assert.match(page, /<li id="L6">Typical Y: A citation in the README\.<\/li>/)
  assert.doesNotMatch(page, /\{#G1_0\}/)
})

test('links into the repository open the file at the export commit', () => {
  assert.match(chapterHtml(TEXT, 'https://github.com/x/y', 'abc123'), /href="https:\/\/github\.com\/x\/y\/blob\/abc123\/standards\/general\.md#L60"/)
  assert.match(chapterHtml(TEXT, 'https://github.com/x/y', null), /href="https:\/\/github\.com\/x\/y\/blob\/main\/standards\/general\.md#L60"/)
})

test('a standard\'s hover text has its statement and notes; a section\'s its title and introduction', () => {
  const text = [
    '### IO {#io}',
    '',
    'Reading tables and',
    '[writing](https://example.org) results.',
    '',
    '- [**QP1.0**]{#QP1_0} *Record the source* ([original](../../standards/general.md#L60))',
    '  *and its version.*',
    '  - Why: Columns differ between `versions`.',
    '    - [**QP1.0a**]{#QP1_0a} *A nested standard.*',
    '- [**QP1.1**]{#QP1_1} *Next.*',
    ''
  ].join('\n')
  assert.equal(entryText(text, 6), 'QP1.0 Record the source and its version.\n• Why: Columns differ between versions.')
  assert.equal(entryText(text, 1), 'IO\n\nReading tables and writing results.')
  const chapters = [{ location: 'config/standards/qp.md#L1', text }]
  assert.equal(sourceText(chapters, { location: 'config/standards/qp.md#L10' }), 'QP1.1 Next.')
})
