import { html, nothing } from '../../shared/lit.js'
import type { ChapterBook } from '../types.js'

/** Show enough detail to identify the source even with external links unavailable. */
export function bookCitation (book: ChapterBook) {
  return html`<aside class="chapter-book" aria-label="Chapter source">
    <div class="book-heading">
      <span>${book.attribution}</span>
      ${book.suppliedByViewer ? html`<span>Supplied by the viewer · Chapter text verified</span>` : nothing}
    </div>
    <strong class="book-title"><a href=${book.url} target="_blank" rel="noopener">${book.title}</a></strong>
    <div class="book-authors">${book.authors} · ${book.licence === 'Unrecorded' ? 'Licence unrecorded' : book.licence}</div>
    <p>${book.note}</p>
    <div class="book-reference">
      <div><b>Citation</b> ${book.citation}</div>
      <div><b>Revision</b> <code>${book.revision}</code>
        ${book.chapterUrl ? html`<a href=${book.chapterUrl} target="_blank" rel="noopener">Source text</a>` : nothing}
      </div>
    </div>
  </aside>`
}
