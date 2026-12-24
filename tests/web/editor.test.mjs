import assert from 'node:assert/strict'
import { readFileSync, readdirSync } from 'node:fs'
import { test } from 'node:test'
import { chapterScopes, scopeExport } from '../../viewer/src/qpdac/projections/sets.ts'
import { comparisonTabs } from '../../viewer/src/qpdac/projections/navigation.ts'
import { parseRoute, routeHash } from '../../viewer/src/qpdac/routes.ts'
import { Draft } from '../../viewer/src/qpdac/editor/draft.ts'
import { codeState, formChange, references } from '../../viewer/src/qpdac/editor/source.ts'
import { blank, copySource, directive, editable, importSource, parse, print, registry, validate } from '../../viewer/src/qpdac/editor/model.ts'
import { DATA } from './fixture.mjs'

const source = name => readFileSync(`tools/${name}.yaml`, 'utf8')
function checked (text, known = []) {
  const { doc, errors } = parse(text)
  assert.deepEqual(errors, [])
  return validate(doc, known)
}

test('one editor route accepts former bookmarks without inheriting the active set', () => {
  assert.deepEqual(parseRoute('#/editor', {}), { view: 'editor' })
  assert.deepEqual(parseRoute('#/editor/unknown', {}), { view: 'editor' })
  const sets = [{ id: 'qpda', title: 'Proteomics' }]
  const directory = { sets, comparison: sets[0] }
  for (const section of ['tool', 'repositories', 'sets', 'papers', 'yaml', 'preview']) {
    const route = parseRoute('#/editor/' + section + '?set=qpda', {})
    assert.deepEqual(route, { view: 'editor', section })
    assert.equal(routeHash(route, 'qpda'), '#/editor')
    const [set] = comparisonTabs(directory, route)
    assert.equal(set.href, '#/overview?set=qpda')
    assert.equal(set.current, false)
  }
  assert.deepEqual(parse(blank).doc.toJS().sets, {})
})

test('the offline validator accepts every active tool, preserving scope and repository selection', () => {
  for (const path of readdirSync('tools').filter(f => f.endsWith('.yaml'))) {
    assert.deepEqual(checked(readFileSync('tools/' + path, 'utf8')).issues, [], path)
  }
  const { preview } = checked(source('proteobridge'))
  assert.deepEqual(preview.map(g => [g.runs.length, g.standards]), [[5, 77], [3, 89]])
  assert.deepEqual(preview[0].excluded, ['QP3', 'QP4', 'QP6', 'QP7'])
  assert.deepEqual(preview[1].excluded, [])
  assert.equal(checked(source('dapar')).preview.length, 1)
  const alpha = checked(source('alphapepttools')).preview[0]
  assert.equal(alpha.runs.length, 8)
  for (const r of alpha.runs) assert.equal(r.components.includes('alphabase'), r.sections.includes('QP1'))
  assert.match(checked(source('dapar'), ['dapar']).issues[0].message, /already exists/)
})

test('invalid input points back to the affected path and duplicate keys stop parsing', () => {
  const original = source('proteobridge')
  for (const [from, to] of [
    ['general: {}', 'general: {excluded_sections: [QP3]}'],
    ['quantitative_proteomics:', 'unknown:'],
    ['general: {}', 'software_packaging: {}'],
    ['chapters:', 'chapter:'],
    ['chapters:', 'excluded_sections: [QP3]\n    chapters:'],
    ['title:', 'unknown:'],
    ['name: apb-fasta', 'name: apb2'],
    ['chapters:', 'review_url: http://example.org\n    chapters:'],
    ['chapters:\n      software_packaging: {}\n      general: {}', 'chapters: {}']
  ]) {
    assert.ok(checked(original.replace(from, to)).issues.length, to)
  }
  const wrong = original.replace('general: {}', 'general: {excluded_sections: [QP3]}')
  const [issue] = checked(wrong).issues
  assert.match(issue.message, /QP3 belongs to .*proteomics_downstream_analysis/)
  assert.equal(issue.path.join('.'), 'sets.quantitative_proteomics.chapters.general.excluded_sections.0')
  assert.equal(wrong.slice(issue.offset, issue.offset + 3), 'QP3')
  assert.ok(parse(original + 'tool: duplicate\n').errors.length)
  assert.ok(parse('schema: [').errors.length)
  assert.equal(editable(parse('schema: 3\ncomponents: [bad]').doc), false)
  assert.match(checked(source('apb2').replace('  - name:', '  - sections: [G1]\n    name:')).issues[0].message, /No repository/)
})

test('form edits preserve comments, string pins and component order', () => {
  const { doc } = parse(source('dapar').replace('schema: 3', 'schema: 3 # retained'))
  doc.setIn(['components', 0, 'version'], '1.10')
  const yaml = print(doc)
  assert.ok(yaml.startsWith(directive))
  assert.match(yaml, /# retained/)
  assert.equal(parse(yaml).doc.getIn(['components', 0, 'version']), '1.10')
  assert.deepEqual(parse(yaml).doc.toJS().components.map(c => c.name), ['DAPAR', 'Prostar'])
})

test('a schema 2 copy uses every membership from the full release and leaves the original intact', () => {
  const original = source('proteobridge').replace(/sets:[\s\S]*?components:/, 'chapters: [general, qp, sp]\nexcluded_sections: [QP3, QP4, QP6, QP7]\ncomponents:').replace('schema: 3', 'schema: 2')
  const tool = { id: 'proteobridge', yaml: original, excluded_sections: ['QP3', 'QP4', 'QP6', 'QP7'] }
  const set = (id, chapters, role) => ({ id, members: [{ tool: tool.id, chapters, role, review_url: role === 'reference' ? 'https://example.org/review' : null }] })
  const full = {
    tools: [tool], sections: tool.excluded_sections.map(id => ({ id, chapter: 'qp' })),
    sets: [set('qpda', ['general', 'qp'], 'member'), set('data_import', ['sp', 'general'], 'reference')]
  }
  const copy = copySource(full, tool.id)
  assert.equal(tool.yaml, original)
  assert.deepEqual(checked(copy).preview.map(g => g.standards), [77, 89])
  assert.equal(parse(copy).doc.getIn(['sets', 'data_import', 'review_url']), 'https://example.org/review')
  const standalone = importSource(original)
  assert.deepEqual(parse(standalone).doc.toJS().sets, {})
  assert.match(standalone, /Previous exclusions.*QP3/)
  assert.ok(checked(standalone).issues.length)
  tool.yaml = source('proteobridge')
  assert.equal(copySource(full, tool.id), tool.yaml)
})

test('format 12 scopes General exclusions independently and 10/11 filter them by parent', () => {
  const tool = { ...DATA.tools[0], excluded_sections: ['G1', 'QP1'] }
  assert.deepEqual(chapterScopes(DATA, tool, { chapters: ['general'] }), [{ id: 'general', excluded_sections: ['G1'] }])
  const group = id => ({ id, chapters: ['general'], members: [{ tool: tool.id, runs: [], chapters: [
    { id: 'general', excluded_sections: id === 'first' ? ['G1'] : [] }
  ] }] })
  const full = { ...DATA, format: 12, tools: [{ id: tool.id }], issues: [], sets: [group('first'), group('second')] }
  assert.deepEqual(scopeExport(full, 'first').tools[0].excluded_sections, ['G1'])
  assert.deepEqual(scopeExport(full, 'second').tools[0].excluded_sections, [])
})

test('completion offers only allowed chapters and sections of the selected chapter', () => {
  const choices = text => references(text).map(c => c.label)
  assert.deepEqual(choices('sets:\n  '), Object.keys(registry.sets))
  assert.deepEqual(choices('sets:\n  data_import:\n    chapters:\n      '), ['software_packaging', 'general'])
  const ids = choices('sets:\n  data_import:\n    chapters:\n      general:\n        excluded_sections: [')
  assert.ok(ids.includes('G1'))
  assert.ok(!ids.includes('QP3'))
})

test('draft validation waits for a pause, keeps untouched fields quiet and reveals them on Validate', async () => {
  let lookups = 0
  const draft = new Draft(async () => { ++lookups; return ['dapar'] }, () => {})
  assert.equal(draft.status, 'blank')
  assert.deepEqual(draft.issues, [])
  draft.update(draft.formSource(['tool'], 'dapar'), ['tool'])
  assert.equal(draft.status, 'pending')
  await new Promise(resolve => setTimeout(resolve, 350))
  assert.equal(draft.status, 'invalid')
  assert.deepEqual(draft.visibleIssues.map(i => i.path), [['tool']])
  assert.match(draft.visibleIssues[0].message, /already exists/)
  await draft.check()
  assert.ok(draft.visibleIssues.some(i => i.path[0] === 'title'))
  assert.ok(draft.visibleIssues.some(i => i.path[0] === 'sets'))
  draft.update(source('proteobridge'))
  await draft.check()
  assert.equal(draft.valid, true)
  assert.equal(lookups, 1)
  draft.reset()
  assert.equal(draft.status, 'blank')
  assert.equal(draft.valid, false)
  assert.deepEqual(draft.preview, [])
})

test('an unfinished ID lookup cannot validate a later draft or override a reset', async () => {
  let resolve
  let lookups = 0
  const draft = new Draft(() => {
    ++lookups
    return new Promise(done => { resolve = done })
  }, () => {})
  draft.update(source('proteobridge'))
  const first = draft.check()
  draft.update(source('dapar'))
  const second = draft.check()
  assert.equal(lookups, 1)
  draft.reset()
  resolve(['dapar'])
  await Promise.all([first, second])
  assert.equal(draft.source, blank)
  assert.equal(draft.status, 'blank')
  assert.equal(draft.valid, false)
  assert.deepEqual(draft.issues, [])
  assert.deepEqual(draft.preview, [])
})

test('a failed ID lookup keeps download disabled and can be retried', async () => {
  let failed = false
  const draft = new Draft(async () => {
    if (!failed) { failed = true; throw Error('unavailable') }
    return []
  }, () => {})
  draft.update(source('dapar'))
  await draft.check()
  assert.equal(draft.valid, false)
  assert.match(draft.issues[0].message, /unavailable/)
  await draft.check()
  assert.equal(draft.valid, true)
})

test('invalid YAML pauses the form, retains the last valid preview and recovers on repair', async () => {
  const draft = new Draft(async () => assert.fail('Copy should use the release memberships'), () => {})
  const original = source('proteobridge')
  draft.reset(original, original, false)
  await draft.check()
  assert.equal(draft.valid, true)
  const totals = () => draft.preview.map(group => group.standards)
  assert.deepEqual(totals(), [77, 89])
  for (const broken of ['schema: [', original + 'tool: duplicate\n', 'schema: 3\ncomponents: [bad]']) {
    draft.update(broken)
    assert.equal(draft.valid, false)
    assert.equal(draft.canEdit, false)
    assert.equal(draft.source, broken)
    assert.equal(draft.entry.tool, 'proteobridge')
    await draft.check()
    assert.ok(draft.issues.length)
    assert.deepEqual(totals(), [77, 89])
  }
  draft.update(original.replace('title: ProteoBridge', 'title: New name'))
  assert.equal(draft.canEdit, true)
  assert.equal(draft.entry.title, 'New name')
  assert.equal(draft.dirty, true)
  await draft.check()
  assert.equal(draft.valid, true)
  draft.reload()
  assert.equal(draft.dirty, false)
  assert.equal(draft.source, original)
  await draft.check()
  assert.equal(draft.valid, true)
})

test('a form change maps the YAML selection and keeps comments and the other set intact', async () => {
  const draft = new Draft(async () => [], () => {})
  const original = source('proteobridge').replace('[QP3, QP4, QP6, QP7]', '[QP3, QP4, QP6, QP7] # retained')
  draft.reset(original.replaceAll('\n', '\r\n'), undefined, false)
  assert.equal(draft.source, original)
  const path = ['sets', 'quantitative_proteomics', 'chapters', 'proteomics_downstream_analysis', 'excluded_sections']
  const next = draft.formSource(path, ['QP4', 'QP6', 'QP7'])
  assert.equal(next, original.replace('QP3, ', ''))
  const state = codeState(original, () => {})
  const selected = state.update({ selection: { anchor: original.indexOf('apb-catalog') } }).state
  const changed = selected.update(formChange(original, next, path)).state
  assert.equal(changed.doc.toString(), next)
  assert.equal(changed.selection.main.head, next.indexOf('apb-catalog'))
  draft.update(next, path)
  await draft.check()
  assert.deepEqual(draft.preview.map(g => [g.runs.length, g.standards]), [[5, 78], [3, 89]])
  const expanded = draft.formSource(['sets', 'data_import', 'chapters', 'general', 'excluded_sections'], ['G1'])
  assert.match(expanded, /general:\n        excluded_sections: \[G1\]/)
  assert.deepEqual(checked(expanded).preview.map(g => g.excluded), [['QP4', 'QP6', 'QP7'], ['G1']])
})
