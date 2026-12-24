import './editor.css'
import { startCompletion } from '@codemirror/autocomplete'
import { EditorView } from '@codemirror/view'
import { structuredPatch } from 'diff'
import { LitElement, html, nothing } from '../../shared/lit.js'
import type { FullExport } from '../types.js'
import { download } from '../shell/tools.js'
import { codeState, formChange } from './source.js'
import { Draft } from './draft.js'
import { copySource, importSource, registry, setDefinitions, withDirective } from './model.js'
import type { Issue, Path } from './model.js'
import { previewPanel, toolForm } from './forms.js'

const status = { blank: 'Draft in this tab', pending: 'Checking…', invalid: 'Needs attention', valid: 'Validated locally' }

/** Keep the same form, source editor and undo history across navigation and resizing. */
export class ToolEditor extends LitElement {
  static properties = { changes: { state: true }, yamlOpen: { state: true } }
  knownIds!: () => Promise<string[]>
  sets = Object.entries(registry.sets).map(([key, id]) => ({ id, title: setDefinitions[key].title }))
  private changes = false
  private yamlOpen = false
  private draft = new Draft(() => this.knownIds(), () => this.requestUpdate())
  private updateSource = (source: string, field?: Path) => {
    this.draft.update(source, field)
    if (!this.draft.canEdit) this.yamlOpen = true
  }
  private code = new EditorView({ state: codeState(this.draft.source, this.updateSource) })

  createRenderRoot (): this { return this }

  private replaceable () { return !this.draft.dirty || confirm('Discard unsaved edits and replace the current draft?') }

  private start () {
    this.changes = false
    this.yamlOpen = !this.draft.canEdit
    this.code.setState(codeState(this.draft.source, this.updateSource))
    this.querySelector('details.editor-issues')?.removeAttribute('open')
    if (this.isConnected) this.scrollIntoView()
  }

  copy (full: FullExport, id: string): boolean {
    if (!this.replaceable()) return false
    const original = full.tools.find(t => t.id === id)!.yaml
    this.draft.reset(original, copySource(full, id), false)
    this.start()
    return true
  }

  private async open (event: Event) {
    const input = event.target as HTMLInputElement
    const file = input.files?.[0]
    input.value = ''
    if (!file) return
    const source = await file.text()
    if (!this.replaceable()) return
    const initial = importSource(source)
    this.draft.reset(source, initial, false)
    this.start()
    await this.updateComplete
    if (!this.draft.canEdit) this.reveal('yaml')
    else if (initial !== source) this.reveal('sets')
  }

  private edit = (path: Path, value?: unknown) => {
    if (!this.draft.canEdit) return
    const source = this.draft.formSource(path, value)
    this.code.dispatch(formChange(this.draft.source, source, path))
  }

  private async check () {
    await this.draft.check()
    await this.updateComplete
    const issues = this.querySelector<HTMLDetailsElement>('.editor-issues')
    if (issues) {
      issues.open = true
      issues.scrollIntoView({ block: 'nearest' })
      issues.querySelector('summary')?.focus({ preventScroll: true })
    }
  }

  private save () {
    if (this.draft.valid) download(`${this.draft.entry.tool}.yaml`, withDirective(this.draft.source))
  }

  async reveal (section: string) {
    if (section === 'yaml') this.yamlOpen = true
    await this.updateComplete
    const target = this.querySelector(`[data-section="${CSS.escape(section)}"]`)
    target?.scrollIntoView({ block: 'start' })
    if (section === 'yaml') this.code.requestMeasure()
  }

  private async jump (issue: Issue) {
    const field = this.draft.canEdit && issue.path.length &&
      this.querySelector<HTMLElement>(`[data-path="${CSS.escape(issue.path.join('.'))}"]`)
    if (field) {
      const details = field.closest('details')
      if (details) details.open = true
      field.focus({ preventScroll: true })
      field.scrollIntoView({ block: 'center' })
    } else {
      await this.reveal('yaml')
      this.code.focus()
      const anchor = Math.max(0, Math.min(this.code.state.doc.length, issue.offset))
      this.code.dispatch({ selection: { anchor }, scrollIntoView: true })
    }
  }

  private diff () {
    const { source, original } = this.draft
    if (source === original) return html`<p>No changes yet.</p>`
    const patch = structuredPatch('', '', original, source, '', '', { context: 1 })
    return patch.hunks.map(hunk => html`<pre>${hunk.lines.map(line =>
      html`<span class=${line.startsWith('+') ? 'added' : line.startsWith('-') ? 'removed' : ''}>${line}\n</span>`)}</pre>`)
  }

  private sourceView () {
    return html`<section class="yaml-panel editor-card" data-section="yaml" aria-labelledby="yaml-title" ?data-collapsed=${!this.yamlOpen}>
      <div class="card-heading">
        <h2 id="yaml-title">YAML</h2>
        <button class="mobile-toggle" aria-expanded=${String(this.yamlOpen)} aria-controls="yaml-body"
          @click=${() => { this.yamlOpen = !this.yamlOpen }}>${this.yamlOpen ? 'Hide YAML' : 'Edit YAML'}</button>
        <div class="yaml-actions">
          <button title="Show completions (Ctrl+Space)" @click=${() => { this.code.focus(); startCompletion(this.code) }}>Choose reference</button>
          <button aria-pressed=${String(this.changes)} @click=${() => { this.changes = !this.changes }}>View changes</button>
        </div>
      </div>
      <div class="source-body" id="yaml-body">
        ${this.code.dom}
        ${this.changes ? html`<div class="changes" tabindex="0"><strong>Changes from the original</strong>
          ${this.diff()}
        </div>` : nothing}
      </div>
    </section>`
  }

  render () {
    const d = this.draft
    return html`<div class="editor-wrap">
      <div class="editor-toolbar">
        <div class="editor-actions" role="group" aria-label="Draft actions">
          <button @click=${() => { if (this.replaceable()) { d.reset(); this.start() } }}>New tool</button>
          <input type="file" hidden accept=".yaml,.yml" @change=${this.open}>
          <button @click=${() => this.querySelector<HTMLInputElement>('input[type=file]')!.click()}>Open YAML</button>
          <button ?disabled=${!d.dirty} @click=${() => { if (this.replaceable()) { d.reload(); this.start() } }}>Reload original</button>
          <button class="validate" @click=${this.check}>Validate</button>
          <button class="primary" ?disabled=${!d.valid} @click=${this.save}>Download YAML</button>
        </div>
        <div class="draft-line">
          <code>tools/${d.canEdit && d.entry.tool || '<tool>'}.yaml</code>
          <span role="status" class=${d.status}>${status[d.status]}</span>
        </div>
      </div>
      ${d.original !== d.initial ? html`<p class="editor-warning">Converted a schema 2 copy. ${d.initial.includes('Previous chapters') ? 'Choose sets and restore the chapters and exclusions listed in the YAML comments.' : 'Check the memberships from this release.'} The original is unchanged.</p>` : nothing}
      ${!d.canEdit ? html`<p class="editor-warning">Form editing is paused. <button @click=${() => this.reveal('yaml')}>Repair the YAML</button> to continue.</p>` : nothing}
      ${d.issues.length ? html`<details class="editor-issues">
        <summary>${d.issues.length} ${d.issues.length === 1 ? 'issue' : 'issues'} to check</summary>
        ${d.issues.map(issue => html`<button ?disabled=${d.status === 'pending'} @click=${() => this.jump(issue)}>
          <strong>${issue.path.join('.') || 'YAML'}</strong> ${issue.message}</button>`)}
      </details>` : nothing}
      <div class="editor-columns">
        <fieldset class="editor-form" aria-label="Tool entry" ?disabled=${!d.canEdit}>
          ${toolForm(d.entry, this.edit, d.visibleIssues)}
        </fieldset>
        <aside class="editor-aside" aria-label="Source and review preview">
          ${this.sourceView()}
          ${previewPanel(d.preview, d.valid)}
        </aside>
      </div>
      <p class="editor-foot">Schema 3 · Registry ${registry.revision} · Drafts stay in this tab.
        <a target="_blank" rel="noopener" href="https://github.com/wolski/qpda-partlist-review#contribute-a-review">Contribution instructions</a>
        · Final checks run in the repository.</p>
    </div>`
  }
}

customElements.define('tool-editor', ToolEditor)
