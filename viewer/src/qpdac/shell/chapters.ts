import { html, nothing, unsafeHTML } from '../../shared/lit.js'
import type { TemplateResult } from '../../shared/lit.js'
import { presentation } from '../directory.js'
import { booksForChapters } from '../projections/books.js'
import { chapterLabel } from '../projections/chapters.js'
import { chapterHtml } from '../render/chapter-markdown.js'
import { bookCitation } from '../render/book.js'
import { routeHash } from '../routes.js'
import type { ScopedExport } from '../types.js'

/** Books open on their first chapter. Direct chapter links keep the same hierarchy. */
export function chaptersView (data: ScopedExport, id: string): TemplateResult {
  const books = booksForChapters(data.full.chapters, id)
  const chapters = books.find(book => book.active)?.chapters ?? []
  const chapter = chapters.find(item => item.id === id)
  if (!chapter) return html`<p>The export has no chapter ${id}.</p>`
  const sets = data.full.sets.filter(set => set.chapters.includes(id))
    .map(set => presentation.get(set.id)?.label ?? set.title)
  const link = (chapter: string) => routeHash({ view: 'chapters', chapter, line: null })
  return html`
    <nav class="tabs subtabs" data-level="2" aria-label="Books">
      ${books.map(book => html`<a href=${link(book.active ? id : book.chapters[0].id)}
        aria-current=${String(book.active)}>${book.title}</a>`)}
    </nav>
    <nav class="tabs subtabs" data-level="3" role="tablist" aria-label="Chapters">
      <span class="tab-label" role="presentation">Chapters</span>
      ${chapters.map(item => html`<a role="tab" href=${link(item.id)}
        aria-selected=${String(item.id === id)}>${chapterLabel(item)}</a>`)}
    </nav>
    <article class="chapter-text">
      ${sets.length ? html`<p class="book-origin">Used in ${new Intl.ListFormat('en').format(sets)}.</p>` : nothing}
      ${chapter.book ? bookCitation(chapter.book) : html`<p>Recorded source: ${chapter.source}</p>`}
      ${unsafeHTML(chapterHtml(chapter.text, data.repository, data.build.commit))}
    </article>
  `
}
