import { autocompletion, completionKeymap } from '@codemirror/autocomplete'
import type { Completion, CompletionContext } from '@codemirror/autocomplete'
import { defaultKeymap, history, historyKeymap } from '@codemirror/commands'
import { yaml } from '@codemirror/lang-yaml'
import { defaultHighlightStyle, syntaxHighlighting } from '@codemirror/language'
import { diffChars } from 'diff'
import { Annotation, EditorState } from '@codemirror/state'
import { EditorView, keymap, lineNumbers } from '@codemirror/view'
import type { Path } from './model.js'
import { chapterDefinitions, componentFields, roles, sections, setDefinitions } from './model.js'

/** Find parent keys of the current block, ignoring comments and siblings. */
export function references (before: string): Completion[] {
  const lines = before.split('\n')
  const current = lines.pop() ?? ''
  let indent = current.search(/\S/)
  if (indent < 0) indent = current.length
  const parents: string[] = []
  for (const line of lines.reverse()) {
    const match = /^(\s*)(?:- )?([\w_]+):/.exec(line)
    if (match && match[1].length < indent) {
      indent = match[1].length
      parents.unshift(match[2])
    }
  }
  const last = parents.at(-1)
  const field = current.match(/^\s*(?:- )?(\w+):/)?.[1] ?? last
  const option = (label: string, value: string, detail = '') => ({ label, apply: label + value, detail })
  if (field === 'role') return roles.map(label => ({ label }))
  if (field === 'sections' || field === 'excluded_sections') {
    return sections.filter(s => field === 'sections' || parents.includes(s.chapter)).map(s => ({ label: s.id, detail: s.title }))
  }
  if (last === 'sets') return Object.entries(setDefinitions).map(([k, s]) => option(k, ':\n    chapters:\n      general: {}', s.title))
  if (last === 'chapters') {
    const set = parents.at(-2) ?? ''
    if (!Object.hasOwn(setDefinitions, set)) return []
    return Object.keys(setDefinitions[set].properties.chapters.properties).map(k => option(k, ': {}', chapterDefinitions[k].title))
  }
  if (parents.includes('chapters')) return [option('excluded_sections', ': []')]
  if (parents.includes('sets')) return ['chapters', 'role', 'review_url'].map(k => option(k, ': '))
  if (parents.includes('components')) return Object.keys(componentFields).map(k => option(k, ': '))
  if (parents.includes('papers')) return [option('doi', ': ')]
  return ['schema', 'tool', 'title', 'sets', 'components', 'papers'].map(k => option(k, ': '))
}

function complete (context: CompletionContext) {
  const word = context.matchBefore(/[a-zA-Z0-9_]*/)
  if (!word || (!context.explicit && word.from === context.pos)) return null
  return { from: word.from, options: references(context.state.sliceDoc(0, context.pos)) }
}

const formField = Annotation.define<Path>()

/** Map the source selection through a form edit, keeping unchanged ranges in place. */
export function formChange (before: string, after: string, path: Path) {
  const changes: Array<{from: number; to: number; insert: string}> = []
  let from = 0
  for (const part of diffChars(before, after)) {
    if (part.added) {
      changes.push({ from, to: from, insert: part.value })
    } else {
      const to = from + part.value.length
      if (part.removed) changes.push({ from, to, insert: '' })
      from = to
    }
  }
  return { changes, annotations: formField.of(path) }
}

export function codeState (source: string, onEdit: (text: string, field?: Path) => void): EditorState {
  return EditorState.create({
    doc: source,
    extensions: [
      yaml(), lineNumbers(), history(), syntaxHighlighting(defaultHighlightStyle),
      EditorView.contentAttributes.of({ 'aria-label': 'Tool YAML', spellcheck: 'false' }),
      autocompletion({ override: [complete] }),
      keymap.of([...completionKeymap, ...historyKeymap, ...defaultKeymap]),
      EditorView.updateListener.of(update => {
        if (update.docChanged) onEdit(update.state.doc.toString(), update.transactions[0]?.annotation(formField))
      })
    ]
  })
}
