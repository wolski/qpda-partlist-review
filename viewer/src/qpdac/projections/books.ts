import bundled from '../books.json'
import type { Chapter, ChapterBook, ConfigTable } from '../types.js'
import { tableRows } from './tables.js'

/** Join by identifiers and column names, independently of the order in the ZIP. */
export function chapterBooks (tables: ConfigTable[]): Map<string, ChapterBook> {
  const books = tables.find(t => t.id === 'books')
  const links = tables.find(t => t.id === 'chapter_books')
  const result = new Map<string, ChapterBook>()
  if (!books || !links) return result
  const byId = new Map(tableRows(books).map(row => [row.id, row]))
  for (const link of tableRows(links)) {
    const book = byId.get(link.book_id)
    if (!book?.id || !book.title || !book.url || !link.attribution || !link.note) continue
    const { relationship, attribution, note } = link
    if (relationship !== 'original' && relationship !== 'adapted') continue
    const { title, authors, url, revision, licence, citation } = book
    const chapterUrl = link.chapter_url || ''
    // A portable viewer may be reading a third-party ZIP.
    if (![url, chapterUrl].every(value => value === '' || (/^https:\/\//.test(value) && URL.canParse(value)))) continue
    result.set(link.chapter, {
      id: book.id, title, authors, url, revision, licence, citation, relationship, attribution, note,
      chapterUrl, suppliedByViewer: false
    })
  }
  return result
}

/** Group the release's chapters in document order. A chapter link selects its book. */
export function booksForChapters (chapters: Chapter[], selected: string) {
  const groups = new Map<string | undefined, Chapter[]>()
  for (const chapter of chapters) {
    const id = chapter.book?.id
    const group = groups.get(id)
    if (group) group.push(chapter)
    else groups.set(id, [chapter])
  }
  return Array.from(groups.values(), items => ({
    title: items[0].book?.title ?? 'Book unrecorded',
    chapters: items,
    active: items.some(item => item.id === selected)
  }))
}

export const currentBooks = chapterBooks(bundled.tables)
export const chapterDigests = new Map(Object.entries(bundled.digests))
