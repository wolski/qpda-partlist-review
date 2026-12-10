import assert from 'node:assert/strict'
import { readFileSync, readdirSync } from 'node:fs'
import { dirname, relative, resolve } from 'node:path'
import { test } from 'node:test'
import { fileURLToPath } from 'node:url'

const SOURCE = fileURLToPath(new URL('../../viewer/src/', import.meta.url))

function modules (directory = SOURCE) {
  return readdirSync(directory, { withFileTypes: true }).flatMap(entry => {
    const path = resolve(directory, entry.name)
    if (entry.isDirectory()) return modules(path)
    return entry.name.endsWith('.ts') && !entry.name.endsWith('.d.ts') ? [path] : []
  })
}

function localImports (path) {
  return [...readFileSync(path, 'utf8').matchAll(/(?:import|export)\s+(?:[^'";]+?\s+from\s+)?['"]([^'"]+)['"]/g)]
    .map(match => match[1])
    .filter(specifier => specifier.startsWith('.') && specifier.endsWith('.js'))
    .map(specifier => resolve(dirname(path), specifier.replace(/\.js$/, '.ts')))
}

const local = path => relative(SOURCE, path).replaceAll('\\', '/')

test('shared modules know no view, and projections neither render nor fetch', () => {
  for (const path of modules()) {
    const source = local(path)
    const targets = localImports(path).map(local)
    if (source.startsWith('shared/')) assert.ok(targets.every(target => target.startsWith('shared/')), `${source} imports ${targets}`)
    if (source.includes('/projections/')) {
      assert.ok(targets.every(target => !/\/(shell|render)\/|\/app\.ts$|\/data\.ts$/.test(target)), `${source} imports ${targets}`)
      assert.doesNotMatch(readFileSync(path, 'utf8'), /\bfetch\(|document\./, `${source} touches the page`)
    }
  }
})

test('module dependencies are acyclic', () => {
  const graph = new Map(modules().map(path => [path, localImports(path)]))
  const state = new Map()
  const visit = (path, trail) => {
    if (state.get(path) === 'done') return
    assert.notEqual(state.get(path), 'open', `cycle: ${[...trail, path].map(local).join(' → ')}`)
    state.set(path, 'open')
    for (const target of graph.get(path) ?? []) visit(target, [...trail, path])
    state.set(path, 'done')
  }
  for (const path of graph.keys()) visit(path, [])
})
