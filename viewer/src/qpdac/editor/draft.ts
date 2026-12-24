import { isMap, isSeq } from 'yaml'
import { blank, editable, parse, print, validate } from './model.js'
import type { Entry, Issue, Path, Preview } from './model.js'

/** One document backs both inputs. Only the exact source that passed may be downloaded. */
export class Draft {
  source = blank
  original = blank
  initial = blank
  parsed = parse(blank)
  entry: Entry = this.parsed.doc.toJS()
  issues: Issue[] = []
  preview: Preview[] = []
  status: 'blank' | 'pending' | 'invalid' | 'valid' = 'blank'
  private timer?: ReturnType<typeof setTimeout>
  private ids?: Promise<string[]>
  private newTool = true
  private revealAll = false
  private touched = new Set<string>()

  constructor (private readonly knownIds: () => Promise<string[]>, private readonly notify: () => void) {}

  get dirty () { return this.source !== this.initial }
  get valid () { return this.status === 'valid' }
  get canEdit () { return !this.parsed.errors.length && editable(this.parsed.doc) }

  /** Delay messages for untouched inputs on a new entry until explicitly requested. */
  get visibleIssues () {
    if (this.revealAll) return this.issues
    return this.issues.filter(issue => {
      const field = issue.path.join('.')
      return [...this.touched].some(key => key === field || key.startsWith(field + '.') || field.startsWith(key + '.'))
    })
  }

  reset (original = blank, initial = original, newTool = true) {
    this.original = original.replace(/\r\n?/g, '\n')
    this.initial = initial.replace(/\r\n?/g, '\n')
    this.newTool = newTool
    this.revealAll = !newTool
    this.touched.clear()
    this.issues = []
    this.preview = []
    this.entry = parse(blank).doc.toJS()
    this.update(this.initial)
  }

  reload () {
    this.reset(this.original, this.initial, this.newTool)
  }

  /** Apply changes to the syntax tree so comments, quotes and component order survive. */
  formSource (path: Path, value?: unknown) {
    const doc = this.parsed.doc.clone()
    if (value === undefined) doc.deleteIn(path)
    else {
      const previous = doc.getIn(path, true)
      if (Array.isArray(value) && isSeq(previous)) {
        // Reuse section nodes, including comments attached to the remaining items.
        const nodes = new Map(previous.items.map((item, i) => [previous.get(i), item]))
        previous.items = value.map(id => nodes.get(id) ?? doc.createNode(id))
      } else {
        doc.setIn(path, typeof value === 'object' ? doc.createNode(value, { flow: Array.isArray(value) }) : value)
      }
      for (let i = 1; i < path.length; ++i) {
        const node = doc.getIn(path.slice(0, i), true)
        if (isMap(node) || isSeq(node)) node.flow = false
      }
    }
    return print(doc)
  }

  update (source: string, field?: Path) {
    clearTimeout(this.timer)
    if (field) this.touched.add(field.join('.'))
    else if (source !== this.initial) this.revealAll = true
    this.source = source
    this.parsed = parse(source)
    if (this.canEdit) this.entry = this.parsed.doc.toJS()
    if (this.newTool && source === blank) {
      this.status = 'blank'
      this.issues = []
      this.revealAll = false
      this.touched.clear()
    } else if (this.parsed.errors.length) {
      this.issues = this.parsed.errors
      this.status = 'invalid'
    } else {
      // Avoid collapsing and reopening the summary on every form keystroke.
      if (!field) this.issues = []
      this.status = 'pending'
      this.timer = setTimeout(() => { void this.check(false) }, 300)
    }
    this.notify()
  }

  async check (explicit = true) {
    clearTimeout(this.timer)
    if (explicit) this.revealAll = true
    const current = this.parsed
    if (current.errors.length) return
    this.status = 'pending'
    this.notify()
    let ids: string[] = []
    if (this.newTool && current.doc.get('tool')) {
      // Share a single in-flight lookup and cache a successful result for this viewer.
      const lookup = this.ids ??= this.knownIds()
      try {
        ids = await lookup
      } catch (error) {
        if (this.ids === lookup) this.ids = undefined
        if (current !== this.parsed) return
        this.status = 'invalid'
        this.issues = [{ path: ['tool'], offset: 0, message: `Cannot check existing tool IDs. ${error}` }]
        this.notify()
        return
      }
    }
    if (current !== this.parsed) return
    const { issues, preview } = validate(current.doc, ids)
    this.issues = issues
    this.status = issues.length ? 'invalid' : 'valid'
    if (this.valid) this.preview = preview
    this.notify()
  }
}
