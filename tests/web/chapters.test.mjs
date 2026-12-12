import assert from 'node:assert/strict'
import { test } from 'node:test'
import { chapterHtml, entryText, sourceText } from '../../viewer/src/qpdac/render/chapter-markdown.ts'

const TEXT = [
  '## Chapter',
  '',
  '### Documentation',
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
