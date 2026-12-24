import Ajv2020 from 'ajv/dist/2020.js'
import { isMap, isNode, isSeq, parseDocument, visit } from 'yaml'
import type { Document } from 'yaml'
import schema from '../../../../schema/tool.schema.json'
import inventory from './registry.json'
import { chapterScopes } from '../projections/sets.js'
import type { FullExport } from '../types.js'

export const directive = '# yaml-language-server: $schema=../schema/tool.schema.json'
export const setDefinitions: Record<string, { title: string; properties: { chapters: { properties: Record<string, unknown> } } }> = schema.properties.sets.properties
export const chapterDefinitions: Record<string, { title: string; description: string }> = schema.$defs
export const registry = inventory
export const componentFields = schema.properties.components.items.properties
export const roles = Object.values(schema.properties.sets.properties)[0].properties.role.enum
export const sections = Object.entries(inventory.chapters).flatMap(([chapter, c]) => c.sections.map(s => ({ ...s, chapter })))
const check = new Ajv2020({ allErrors: true, ownProperties: true }).compile(schema)
export type Path = Array<string | number>
export interface Issue { path: Path; message: string; offset: number }
export interface Component { name: string; repository: string; version: string; licence: string; language: string; sections?: string[] }
interface Chapter { excluded_sections?: string[] }
interface Group { role?: string; review_url?: string; chapters: Record<string, Chapter> }
export interface Entry {
  schema: number
  tool: string
  title: string
  sets: Record<string, Group>
  components: Component[]
  papers?: Array<{ doi: string }>
}
export interface Preview {
  title: string
  excluded: string[]
  standards: number
  runs: Array<{ title: string; components: string[]; sections: string[] }>
}
export const blankComponent = { name: '', repository: '', version: '', licence: '', language: '' }
export const blank = `${directive}
schema: 3
tool: ""
title: ""
sets: {}
components:
  - name: ""
    repository: ""
    version: ""
    licence: ""
    language: ""
papers: []
`

export function withDirective (text: string): string {
  return text.startsWith(directive + '\n') ? text : directive + '\n' + text.replace(/^# yaml-language-server:.*\n/gm, '')
}

export function print (doc: Document): string {
  return withDirective(doc.toString({ lineWidth: 0, flowCollectionPadding: false }))
}

export function parse (source: string) {
  // PyYAML resolves unquoted booleans and numeric pins using YAML 1.1 rules.
  const doc = parseDocument(source, { version: '1.1', uniqueKeys: true, stringKeys: true, logLevel: 'error' })
  const errors: Issue[] = [...doc.errors, ...doc.warnings].map(error => ({
    path: [], message: error.message, offset: error.pos[0]
  }))
  visit(doc, { Alias (_, node) {
    errors.push({ path: [], message: 'Expand the YAML alias before editing.', offset: node.range?.[0] ?? 0 })
  } })
  return { doc, errors }
}

function offset (doc: Document, path: Path): number {
  for (let n = path.length; n > 0; --n) {
    const node = doc.getIn(path.slice(0, n), true)
    if (isNode(node) && node.range) return node.range[0]
  }
  return 0
}

export function validate (doc: Document, knownIds: string[] = []): { issues: Issue[]; preview: Preview[] } {
  const issues: Issue[] = []
  const preview: Preview[] = []
  const report = (path: Path, message: string) => {
    issues.push({ path, message, offset: offset(doc, path) })
  }
  const value = doc.toJS({ maxAliasCount: 0 }) as Entry
  if (value && typeof value.tool === 'string' && knownIds.includes(value.tool)) {
    report(['tool'], 'This ID already exists. Choose another or edit the existing entry.')
  }
  if (!check(value)) {
    for (const error of check.errors ?? []) {
      const path = error.instancePath.split('/').slice(1).map(token => token.replaceAll('~1', '/').replaceAll('~0', '~'))
      if (error.schemaPath.includes('/anyOf/')) continue
      if (error.keyword === 'anyOf') {
        if (value.sets && Object.keys(value.sets).length) report(path, 'Include General in at least one set.')
        continue
      }
      if (error.keyword === 'required') path.push(error.params.missingProperty)
      if (error.keyword === 'additionalProperties') path.push(error.params.additionalProperty)
      if (error.keyword === 'const' && (path.includes('sections') || path.includes('excluded_sections'))) continue
      const field = path.at(-1)
      const list = path.at(-2)
      if (error.keyword === 'oneOf' && (list === 'excluded_sections' || list === 'sections')) {
        const id = doc.getIn(path)
        const parent = sections.find(s => s.id === id)?.chapter
        report(path, parent ? `${id} belongs to ${chapterDefinitions[parent].title} (${parent}).` : `Unknown section ${id}.`)
      } else {
        const message = error.keyword === 'additionalProperties' ? 'Unknown or misplaced field.'
          : error.keyword === 'required' ? 'This field is required.'
          : error.keyword === 'pattern' ? field === 'tool' ? 'Use lowercase letters, digits and underscores.'
            : field === 'review_url' ? 'Provide an HTTPS review link.' : 'Enter a value.'
          : error.keyword === 'minProperties' ? field === 'sets' ? 'Choose at least one set.' : 'Choose at least one chapter.'
          : error.message ?? 'Invalid value.'
        report(path, message)
      }
    }
    return { issues, preview }
  }
  const names = new Set<string>()
  const active = new Set(Object.values(value.sets).flatMap(s => Object.keys(s.chapters)))
  value.components.forEach((c, i) => {
    if (names.has(c.name)) report(['components', i, 'name'], 'Component names must be unique.')
    names.add(c.name)
    for (const id of c.sections ?? []) {
      if (!sections.some(s => s.id === id && active.has(s.chapter))) {
        report(['components', i, 'sections'], `${id} is outside the chosen chapters.`)
      }
    }
  })
  for (const [key, group] of Object.entries(value.sets)) {
    const excluded = Object.values(group.chapters).flatMap(c => c.excluded_sections ?? [])
    const runs = inventory.runs.filter(r => Object.hasOwn(group.chapters, r.chapter)).map(r => {
      const components = value.components.filter(c => !c.sections || c.sections.some(id => r.sections.includes(id))).map(c => c.name)
      if (!components.length) report(['components'], `No repository covers ${r.title}.`)
      return { title: r.title, components, sections: r.sections }
    })
    const standards = sections.reduce((n, s) => n + (Object.hasOwn(group.chapters, s.chapter) && !excluded.includes(s.id) ? s.standards : 0), 0)
    preview.push({ title: setDefinitions[key].title, excluded, standards, runs })
  }
  return { issues, preview }
}

/** Build a copy from the complete release, even if the viewer is scoped to one set. */
export function copySource (full: FullExport, id: string): string {
  const tool = full.tools.find(t => t.id === id)!
  const { doc, errors } = parse(tool.yaml)
  if (errors.length || doc.get('schema') !== 2) return tool.yaml
  const sets: Record<string, Group> = {}
  for (const group of full.sets) {
    const member = group.members.find(m => m.tool === id)
    if (!member) continue
    const key = Object.entries(inventory.sets).find(([, sid]) => sid === group.id)?.[0] ?? group.id
    const chapters = Object.fromEntries(chapterScopes(full, tool, member).map(c => {
      const name = Object.entries(inventory.chapters).find(([, ref]) => ref.id === c.id)?.[0] ?? c.id
      return [name, c.excluded_sections.length ? { excluded_sections: c.excluded_sections } : {}]
    }))
    sets[key] = { chapters, role: member.role, ...(member.review_url ? { review_url: member.review_url } : {}) }
  }
  const placed = new Set(Object.values(sets).flatMap(s => Object.values(s.chapters).flatMap(c => c.excluded_sections ?? [])))
  const unresolved = (doc.toJS().excluded_sections ?? []).filter((id: string) => !placed.has(id))
  doc.set('schema', 3)
  doc.delete('chapters')
  if (unresolved.length) doc.set('excluded_sections', doc.createNode(unresolved))
  else doc.delete('excluded_sections')
  doc.set('sets', doc.createNode(sets))
  return print(doc)
}

/** A local old file has no way to identify its sets. Preserve its previous scope for review. */
export function importSource (text: string): string {
  const { doc, errors } = parse(text)
  if (errors.length || doc.get('schema') !== 2) return text
  const { chapters, excluded_sections: excluded } = doc.toJS()
  if (doc.has('sets')) return text
  doc.set('schema', 3)
  doc.delete('chapters')
  doc.delete('excluded_sections')
  doc.commentBefore = `${doc.commentBefore ? doc.commentBefore + '\n' : ''} Previous chapters ${JSON.stringify(chapters)}\n Previous exclusions ${JSON.stringify(excluded ?? [])}`
  doc.set('sets', doc.createNode({}))
  return print(doc)
}

/** Refuse form mutations on malformed containers. Keep their source available for repair. */
export function editable (doc: Document): boolean {
  if (!isMap(doc.contents) || doc.get('schema') !== 3) return false
  for (const key of ['components', 'papers']) {
    const list = doc.get(key, true)
    if (list !== undefined && (!isSeq(list) || !list.items.every(item => isMap(item)))) return false
  }
  const groups = doc.get('sets', true)
  if (groups === undefined) return true
  if (!isMap(groups)) return false
  return groups.items.every(pair => {
    if (!isMap(pair.value)) return false
    const chapters = pair.value.get('chapters', true)
    return chapters === undefined || (isMap(chapters) && chapters.items.every(p => isMap(p.value)))
  })
}
