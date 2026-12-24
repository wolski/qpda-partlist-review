import { html, nothing } from '../../shared/lit.js'
import { currentBooks } from '../projections/books.js'
import { bookCitation } from '../render/book.js'
import { blankComponent, chapterDefinitions, registry, roles, sections, setDefinitions } from './model.js'
import type { Entry, Issue, Path, Preview } from './model.js'

type Edit = (path: Path, value?: unknown) => void
const id = (path: Path) => path.join('.')
const books = new Map(Object.entries(registry.chapters).map(([key, c]) => [key, currentBooks.get(c.id)]))

/** Keep related settings and their validation messages together in document order. */
export function toolForm (entry: Entry, edit: Edit, issues: Issue[]) {
  const messages = (path: Path) => issues.filter(issue => id(issue.path) === id(path))
  const error = (path: Path) => messages(path).length
    ? html`<span class="field-error" id=${`error-${id(path)}`}>${messages(path).map(issue => issue.message).join(' ')}</span>`
    : nothing
  const field = (path: Path, value: string, label: string, example = '') => {
    const key = id(path)
    const invalid = messages(path).length > 0
    return html`<div class="editor-field">
      <label for=${`tool-${key}`}>${label}</label>
      <input id=${`tool-${key}`} data-path=${key} .value=${String(value ?? '')}
        aria-invalid=${String(invalid)} aria-describedby=${invalid ? `error-${key}` : nothing}
        placeholder=${example} autocomplete="off" spellcheck="false"
        @input=${(e: Event) => {
          const text = (e.target as HTMLInputElement).value
          edit(path, key.endsWith('.review_url') && !text ? undefined : text)
        }}>
      ${error(path)}
    </div>`
  }
  const components = entry.components ?? []
  const papers = entry.papers ?? []
  return html`
    <section data-section="tool" aria-labelledby="editor-tool">
      <h2 id="editor-tool">Tool details</h2>
      <div class="editor-grid">
        ${field(['title'], entry.title, 'Display name', 'Example toolkit')}
        ${field(['tool'], entry.tool, 'Tool ID', 'example_toolkit')}
      </div>
      <p class="editor-hint">The ID sets the filename. Use lowercase letters, digits and underscores.</p>
    </section>
    <section data-section="repositories" aria-labelledby="editor-repositories">
      <div class="form-heading">
        <h2 id="editor-repositories">Repositories</h2>
        <button @click=${() => edit(['components', components.length], blankComponent)}>Add repository</button>
      </div>
      <p>Pin each repository to a tag or commit. Every run needs at least one repository.</p>
      <div data-path="components" tabindex="-1">${error(['components'])}</div>
      ${components.map((c, i) => {
        const path = ['components', i]
        const restriction = [...path, 'sections']
        return html`<fieldset class="repository">
          <legend>Repository ${i + 1}</legend>
          <div class="editor-grid component-fields">
            ${field([...path, 'name'], c.name, 'Component name')}
            ${field([...path, 'repository'], c.repository, 'Repository URL', 'https://github.com/owner/project')}
            ${field([...path, 'version'], c.version, 'Tag or full commit', 'v1.0.0')}
            ${field([...path, 'licence'], c.licence, 'Licence', 'MIT')}
            ${field([...path, 'language'], c.language, 'Language', 'Python')}
          </div>
          <div class="repo-options">
            <details>
              <summary>${c.sections?.length ? `${c.sections.length} sections selected` : 'All runs'} · Limit by section</summary>
              <p>Reviewers read this repository only for runs covering the selected sections.</p>
              ${choices(restriction, c.sections, edit)}
            </details>
            <button class="remove" aria-label=${`Remove repository ${i + 1}`}
              @click=${() => { if (confirm('Remove this repository from the draft?')) edit(path) }}>Remove</button>
          </div>
          ${error(restriction)}
        </fieldset>`
      })}
    </section>
    <section data-section="sets" aria-labelledby="editor-sets">
      <h2 id="editor-sets">Sets &amp; chapters</h2>
      <p>Choose where this tool appears. Reviewers still assess sections excluded from scoring.</p>
      <div data-path="sets" tabindex="-1">${error(['sets'])}</div>
      ${Object.entries(setDefinitions).map(([key, set]) => {
        const group = entry.sets?.[key]
        const path = ['sets', key]
        const chapters = set.properties.chapters.properties
        return html`<div class="set-card" ?data-selected=${!!group}>
          <label class="set-name"><input type="checkbox" data-path=${id(path)} .checked=${!!group}
            @change=${(e: Event) => {
              const box = e.target as HTMLInputElement
              if (group && !confirm(`Remove ${set.title} and its chapter settings?`)) { box.checked = true; return }
              edit(path, group ? undefined : { chapters: Object.hasOwn(chapters, 'general') ? { general: {} } : {} })
            }}> ${set.title}</label>
          ${!group ? nothing : html`
            <div class="editor-grid">
              <div class="editor-field">
                <label for=${`role-${key}`}>Role</label>
                <select id=${`role-${key}`} data-path=${id([...path, 'role'])}
                  @change=${(e: Event) => edit([...path, 'role'], (e.target as HTMLSelectElement).value)}>
                  ${roles.map(role => html`<option value=${role} .selected=${(group.role ?? 'member') === role}>${role === 'member' ? 'Member' : 'Reference'}</option>`)}
                </select>
                ${error([...path, 'role'])}
              </div>
              ${field([...path, 'review_url'], group.review_url ?? '', 'Peer review link (optional)', 'https://…')}
            </div>
            <div data-path=${id([...path, 'chapters'])} tabindex="-1">${error([...path, 'chapters'])}</div>
            ${Object.keys(chapters).map(chapter => {
              const scope = group.chapters?.[chapter]
              const chapterPath = [...path, 'chapters', chapter]
              const count = scope?.excluded_sections?.length ?? 0
              const exclusion = [...chapterPath, 'excluded_sections']
              const book = books.get(chapter)
              return html`<div class="chapter-choice">
                <label><input type="checkbox" data-path=${id(chapterPath)} .checked=${!!scope}
                  @change=${(e: Event) => {
                    if (count && !confirm(`Remove this chapter and its ${count} exclusions?`)) {
                      (e.target as HTMLInputElement).checked = true
                      return
                    }
                    edit(chapterPath, scope ? undefined : {})
                  }}> ${chapterDefinitions[chapter].title}</label>
                ${book ? html`<details class="book-details">
                  <summary>${book.attribution}</summary>
                  ${bookCitation(book)}
                </details>` : nothing}
                ${scope ? html`<details>
                  <summary>${count ? `${count} excluded` : 'All sections count'} · Edit exclusions</summary>
                  <p>Exclude from scoring in this set only</p>
                  ${choices(exclusion, scope.excluded_sections, edit, chapter)}
                </details>${error(exclusion)}` : nothing}
              </div>`
            })}
          `}
        </div>`
      })}
    </section>
    <section data-section="papers" aria-labelledby="editor-papers">
      <div class="form-heading">
        <h2 id="editor-papers">Papers <small>Optional</small></h2>
        <button @click=${() => edit(['papers', papers.length], { doi: '' })}>Add paper</button>
      </div>
      <p>Enter each DOI without the URL prefix.</p>
      <div data-path="papers" tabindex="-1">${error(['papers'])}</div>
      ${papers.map((paper, i) => html`<div class="paper-row">
        ${field(['papers', i, 'doi'], paper.doi, `Paper ${i + 1} DOI`, '10.1234/example')}
        <button class="remove" @click=${() => edit(['papers', i])}>Remove paper</button>
      </div>`)}
    </section>`
}

function choices (path: Path, selected: string[] | undefined, edit: Edit, chapter?: string) {
  const values = Array.isArray(selected) ? selected : []
  return html`<div class="section-choices" data-path=${id(path)} tabindex="-1">
    ${sections.filter(s => !chapter || chapter === s.chapter).map(s => html`
      <label><input type="checkbox" .checked=${values.includes(s.id)}
        @change=${(e: Event) => {
          const next = (e.target as HTMLInputElement).checked ? [...values, s.id] : values.filter(v => v !== s.id)
          edit(path, next.length ? next : undefined)
        }}> <span><b>${s.id}</b> ${s.title}</span></label>`)}
  </div>`
}

export function previewPanel (preview: Preview[], current: boolean) {
  return html`<section class="review-preview editor-card" data-section="preview" aria-labelledby="preview-title">
    <div class="card-heading"><h2 id="preview-title">Review preview</h2><small>Per reviewer</small></div>
    ${!current && preview.length ? html`<p class="editor-warning">Out of date · Showing the last valid draft.</p>` : nothing}
    ${!preview.length ? html`<p class="preview-empty">Complete the form to see runs and counted standards for each set.</p>` : html`
      <div class="preview-totals">
        ${preview.map(group => html`<div><strong>${group.title}</strong>
          <span>${group.runs.length} runs · ${group.standards} counted standards</span></div>`)}
      </div>
      <details class="run-details">
        <summary>Runs, repositories and exclusions</summary>
        <div class="run-list">
          ${preview.map(group => html`<section>
            <h3>${group.title}</h3>
            <p>${group.excluded.length ? `Excluded from scoring · ${group.excluded.join(', ')}` : 'All sections count'}</p>
            <dl>${group.runs.map(r => html`<dt>${r.title} · ${r.sections.join(', ')}</dt><dd>${r.components.join(', ')}</dd>`)}</dl>
          </section>`)}
          <small>The runner checks which reports already exist.</small>
        </div>
      </details>`}
  </section>`
}
